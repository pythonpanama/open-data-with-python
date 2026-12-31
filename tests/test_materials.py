"""Check that the data and every script work: python -m unittest discover tests"""

import csv
import re
import subprocess
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "data"
MONTHS = slice(3, 15)
LANGUAGES = {
    "es": ("ejercicios", "soluciones", "salida", "corregido.csv", "rechazadas.csv"),
    "en": ("exercises", "solutions", "output", "fixed.csv", "rejected.csv"),
}


def read(path):
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.reader(file, delimiter=";"))[1:]


def number(text):
    return 0 if text == "-" else int(text.replace(",", ""))


def run(path):
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(path)],
        capture_output=True, text=True, encoding="utf-8",
    )
    assert result.returncode == 0, f"{path}\n{result.stderr}"
    return result.stdout


class DataTest(unittest.TestCase):
    def test_districts_match_the_published_totals(self):
        published = {name: number(total) for name, total in read(DATA / "totales_publicados.csv")}
        rows = read(DATA / "nacimientos_2021.csv")
        self.assertEqual(len(rows), 82)
        totals = dict.fromkeys(published, 0)
        for row in rows:
            self.assertEqual(number(row[2]), sum(map(number, row[MONTHS])), row[1])
            totals[row[0]] += number(row[2])
            totals["TOTAL"] += number(row[2])
        self.assertEqual(totals, published)
        self.assertEqual(published["TOTAL"], 66498)

    def test_practice_file_only_adds_the_documented_errors(self):
        original = read(DATA / "nacimientos_2021.csv")
        practice = read(DATA / "nacimientos_2021_practica.csv")
        self.assertEqual(len(practice), len(original) + 1)
        changed = [row for row in practice if row not in original]
        self.assertEqual(
            sorted((row[1], row[2]) for row in changed),
            [("  David ", "2,200"), ("Penonomé", "n/d"), ("Santiago", "")],
        )


class ScriptsTest(unittest.TestCase):
    def test_exercises_and_solutions_run_in_order(self):
        for language, (exercises, solutions, output, fixed, rejected) in LANGUAGES.items():
            with self.subTest(language=language):
                starters = sorted((REPO / language / exercises).glob("*.py"))
                answers = sorted((REPO / language / solutions).glob("*.py"))
                self.assertEqual([p.name for p in starters], [p.name for p in answers])
                self.assertEqual(len(answers), 4)
                texts = []
                for starter, answer in zip(starters, answers):
                    run(starter)  # must run even before completing the TODOs
                    texts.append(run(answer))
                self.assertIn("83", texts[0])
                self.assertIn("66498", texts[2])
                self.assertRegex(texts[2], r"(Diferencias|Differences): 2[\s\S]+: 0\n")
                self.assertIn("7760", texts[3])
                self.assertEqual(len(read(REPO / output / rejected)), 3)
                rows = read(REPO / output / fixed)
                self.assertEqual(len(rows), 82)
                self.assertEqual(sum(int(row[2]) for row in rows), 66498)


class DocumentsTest(unittest.TestCase):
    def test_relative_links_exist(self):
        for page in REPO.rglob("*.md"):
            for target in re.findall(r"\]\(([^)#\s]+)", page.read_text(encoding="utf-8")):
                if not target.startswith(("http", "mailto:")):
                    self.assertTrue((page.parent / target).exists(), f"{page}: {target}")


if __name__ == "__main__":
    unittest.main()
