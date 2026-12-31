"""Checks for the day 2 materials. Run: python -m unittest discover -s tests"""
import ast
import contextlib
import csv
import functools
import importlib.util
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
MISSING = {"Coclé": 1504, "Veraguas": 1462}
TOTAL = 66498
BROKEN_ON_PURPOSE = {("02_review", "to_number"), ("02_review", "add_up")}
SCRIPTS = {  # Spanish name: English name
    "exercises": {"00_puente": "00_bridge", "01_pandas": "01_pandas", "02_review": "02_review",
                  "03_explore": "03_explore", "04_informe": "04_report"},
    "solutions": {"00_puente": "00_bridge", "01_pandas": "01_pandas", "02_review": "02_review",
                  "03_explore": "03_explore", "03_preguntas": "03_questions", "04_informe": "04_report"},
}
DOCS = {"PLAN_DE_ESTUDIOS": "CURRICULUM", "GUIA_DE_FACILITACION": "FACILITATOR_GUIDE",
        "GUION_DEL_EXPOSITOR": "SPEAKER_SCRIPT", "HOJA_DE_TRABAJO": "WORKSHEET", "DIAPOSITIVAS": "SLIDES"}


def scripts(lang, kind):
    names = SCRIPTS[kind]
    return list(names) if lang == "es" else list(names.values())


def load(lang, kind, number):
    """Import a script by its position, so that the same check covers both languages."""
    name = scripts(lang, kind)[number]
    spec = importlib.util.spec_from_file_location(f"{lang}_{kind}_{name}", ROOT / lang / kind / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rows(name):
    with open(DATA / name, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def text(lang, name):
    return (ROOT / lang / f"{name if lang == 'es' else DOCS[name]}.md").read_text(encoding="utf-8")


def both_languages(test):
    """Run a test once per language and name the language if it fails."""
    @functools.wraps(test)
    def run(self):
        for lang in ("es", "en"):
            with self.subTest(lang=lang):
                test(self, lang)
    return run


class DataTest(unittest.TestCase):
    def test_source_adds_up(self):
        published = {r["province"]: int(r["births"]) for r in rows("published_totals.csv")}
        self.assertEqual(sum(published.values()), TOTAL)
        totals = {}
        for r in rows("births_by_month.csv"):
            values = [0 if v == "-" else int(v) for v in list(r.values())[3:]]
            self.assertEqual(sum(values), int(r["total"]), r["district"])
            totals[r["province"]] = totals.get(r["province"], 0) + sum(values)
        self.assertEqual(totals, published)

    def test_example_of_the_symbol(self):
        row = next(r for r in rows("births_by_month.csv") if r["district"] == "Pocrí")
        values = list(row.values())[3:]
        self.assertEqual((sum(map(int, values[:4])), values[4], sum(map(int, values[5:])), row["total"]),
                         (8, "-", 17, "25"))


class RunTest(unittest.TestCase):
    """Run every script as a participant would, in a copy, so that reports do not end up in the repository."""

    @classmethod
    def setUpClass(cls):
        cls.folder = tempfile.TemporaryDirectory()
        copy = Path(cls.folder.name)
        for name in ("data", "es", "en"):
            shutil.copytree(ROOT / name, copy / name, ignore=shutil.ignore_patterns("__pycache__"))
        env = {**os.environ, "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1"}
        cls.paths = [copy / lang / kind / f"{name}.py"
                     for lang in ("es", "en") for kind in SCRIPTS for name in scripts(lang, kind)]

        def run(path):
            return subprocess.run([sys.executable, str(path)], capture_output=True, text=True,
                                  encoding="utf-8", env=env, timeout=50)

        with ThreadPoolExecutor(4) as pool:
            cls.done = dict(zip(cls.paths, pool.map(run, cls.paths)))

    @classmethod
    def tearDownClass(cls):
        cls.folder.cleanup()

    def test_no_script_is_left_out(self):
        self.assertEqual({p.relative_to(self.folder.name) for p in self.paths},
                         {p.relative_to(ROOT) for p in ROOT.glob("e[ns]/*/*.py")})

    def test_scripts_finish_and_say_what_is_missing(self):
        for path, done in self.done.items():
            with self.subTest(path=str(path.relative_to(self.folder.name))):
                self.assertEqual((done.returncode, done.stderr), (0, ""))
                pending = re.search(r"[Ff]alta por hacer|[Ss]till to do", done.stdout)
                self.assertEqual(bool(pending), path.parent.name == "exercises", done.stdout)

    def test_report_is_saved(self):
        for lang, name in (("es", "04_informe"), ("en", "04_report")):
            folder = Path(self.folder.name) / lang
            self.assertFalse((folder / "exercises" / f"{name}.md").exists())
            report = (folder / "solutions" / f"{name}.md").read_text(encoding="utf-8")
            self.assertIn("194.5", report)
            self.assertIn("def answer(valid):", report)
            self.assertEqual(report.count(str(TOTAL)), 2)


class SolutionsTest(unittest.TestCase):
    @both_languages
    def test_bridge(self, lang):
        m = load(lang, "solutions", 0)
        self.assertEqual(m.add_up(m.ROWS), {"Herrera": 893, "Los Santos": 666, "Panamá Oeste": 3446})

    @both_languages
    def test_pandas(self, lang):
        m = load(lang, "solutions", 1)
        table = pd.read_csv(DATA / "births_practice.csv", dtype=str, keep_default_na=False)
        different = m.remove_repeated(table)
        numbers = m.to_numbers(m.remove_commas(different))
        rejected = m.find_rejected(different, numbers)
        self.assertEqual((len(table), len(different)), (83, 82))
        self.assertEqual(list(rejected["district"]), ["Penonomé", "Santiago"])
        valid = different.assign(births=numbers)[numbers.notna()]
        published = pd.read_csv(DATA / "published_totals.csv").set_index("province")["births"]
        gaps = m.nonzero(m.compare(m.add_by_province(valid), published))
        self.assertEqual(gaps, {province: -gap for province, gap in MISSING.items()})
        districts = valid.groupby("province")["births"].count()
        self.assertEqual([districts[p] for p in ("Chiriquí", "Veraguas", "Coclé")], [14, 11, 5])

    @both_languages
    def test_review_shows_the_error_and_the_fix(self, lang):
        data, published = rows("births_practice.csv"), rows("published_totals.csv")
        broken, fixed = load(lang, "exercises", 2), load(lang, "solutions", 2)
        totals, rejected = broken.add_up(data)
        self.assertEqual((fixed.compare(totals, published), rejected), (MISSING, []))
        totals, rejected = fixed.add_up(data)
        self.assertEqual([r["district"] for r in rejected], ["Penonomé", "Santiago"])
        self.assertEqual((fixed.compare(totals, published), sum(totals.values())), (MISSING, 63532))
        self.assertTrue(all(fixed.to_number(t) == n for t, n in fixed.CASES.items()))
        self.assertFalse(all(broken.to_number(t) == n for t, n in fixed.CASES.items()))

    def test_review_extension_with_santa_fe(self):
        seen, total = set(), 0
        for row in rows("births_practice.csv"):
            if row["district"] not in seen:
                seen.add(row["district"])
                total += load("es", "solutions", 2).to_number(row["births"]) or 0
        self.assertEqual((total, 63532 - total), (63108, 424))

    @both_languages
    def test_explore(self, lang):
        table = pd.read_csv(DATA / "births_by_month.csv", dtype=str, keep_default_na=False)
        total = table["total"].astype(int)
        m = load(lang, "solutions", 3)
        months = m.read_symbol(table[m.MONTHS]).astype(int)
        self.assertEqual(int(m.rows_that_match(months, total).sum()), 82)
        wrong = table[m.MONTHS].replace("-", "1").astype(int)
        self.assertEqual(int(m.rows_that_match(wrong, total).sum()), 78)
        births = months.sum()
        daily = m.per_day(births, pd.Series(m.DAYS))
        self.assertEqual(births.nlargest(3).to_dict(), {"dec": 6031, "oct": 5913, "aug": 5815})
        self.assertEqual(daily.nlargest(3).to_dict(), {"dec": 194.5, "nov": 191.6, "oct": 190.7})

    @both_languages
    def test_question_bank(self, lang):
        m = load(lang, "solutions", 4)
        one, two, three, four, five, six = [question(m.load()) for question in m.QUESTIONS]
        self.assertEqual(one.to_dict(), {"Panamá": 15591, "San Miguelito": 4008, "Arraiján": 3843,
                                         "Colón": 3832, "La Chorrera": 3446})
        self.assertEqual((len(two), two.head(3).to_dict()), (14, {"David": 2200, "Bugaba": 1079, "Barú": 1004}))
        self.assertEqual(three.to_dict(), {"Veraguas": 424, "Darién": 377})
        self.assertEqual(four.head(3).to_dict(), {"Panamá": 31.5, "Panamá Oeste": 12.9, "Chiriquí": 11.7})
        self.assertEqual((five["dec"], five["sep"], five["jul"], five.max(), five.sum()), (3, 2, 2, 3, 13))
        self.assertEqual((len(six), six.iloc[-1]), (6, 50.5))
        guide = text(lang, "GUIA_DE_FACILITACION")
        for figures in (one, two.head(3), three, four.head(3)):
            for name, figure in figures.items():
                self.assertRegex(guide, rf"{name} {figure}|{figure} (en|in) {name}")

    @both_languages
    def test_every_question_fits_in_the_report(self, lang):
        report, bank = load(lang, "solutions", 5), load(lang, "solutions", 4)
        valid, rejected = report.load()
        for question in bank.QUESTIONS:
            self.assertIn("#", report.build(valid, rejected, question(valid)).split("```")[1])

    @both_languages
    def test_a_new_copy_shows_the_figures(self, lang):
        """Whoever repeats a report only pastes answer(): the program must show the figures anyway."""
        copy, output = load(lang, "exercises", 4), io.StringIO()
        copy.answer = load(lang, "solutions", 5).answer
        with contextlib.redirect_stdout(output):
            copy.main()
        self.assertIn("194.5", output.getvalue())


def shape(path):
    """The code without its words: same steps, same names, any language."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.JoinedStr):
            node.values = [v for v in node.values if isinstance(v, ast.FormattedValue)]
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            node.value = ""
    return ast.dump(tree)


def outline(document):
    """Headings, tables, code, lists and slides of a document, in order."""
    marks = []
    for line in document.splitlines():
        found = re.match(r"#+ |```\w*|- \[ \]|- |\d+\. |> |---$|<!-- _class", line)
        if found:
            marks.append(found.group(0))
        elif line.startswith("|"):
            marks.append(line.count("|") - line.count("\\|"))
    return marks


class ParityTest(unittest.TestCase):
    def test_code(self):
        for kind, names in SCRIPTS.items():
            for spanish, english in names.items():
                with self.subTest(script=english, kind=kind):
                    self.assertEqual(shape(ROOT / "es" / kind / f"{spanish}.py"),
                                     shape(ROOT / "en" / kind / f"{english}.py"))

    def test_exercises_only_differ_in_the_steps(self):
        """Every function without a TODO must be identical in the exercise and in its solution."""
        def functions(path):
            source = path.read_text(encoding="utf-8")
            return {node.name: ast.get_source_segment(source, node)
                    for node in ast.parse(source).body if isinstance(node, ast.FunctionDef)}
        for lang in ("es", "en"):
            for name in scripts(lang, "exercises"):
                exercise = functions(ROOT / lang / "exercises" / f"{name}.py")
                solution = functions(ROOT / lang / "solutions" / f"{name}.py")
                self.assertEqual(list(exercise), list(solution))
                for function, code in exercise.items():
                    if "TODO" not in code and (name, function) not in BROKEN_ON_PURPOSE:
                        with self.subTest(lang=lang, script=name, function=function):
                            self.assertEqual(code, solution[function])

    def test_documents(self):
        for name in DOCS:
            with self.subTest(document=name):
                self.assertEqual(outline(text("es", name)), outline(text("en", name)))

    def test_slides_look_the_same(self):
        styles = [re.search(r"style: \|\n(?:  .*\n)+", text(lang, "DIAPOSITIVAS")).group(0) for lang in ("es", "en")]
        self.assertEqual(*styles)

    def test_figures(self):
        """Every number of three digits or more appears the same number of times in both languages."""
        def figures(document):
            document = re.sub(r"2026|2021", "", document)
            return sorted(re.findall(r"\d{3,}(?:\.\d+)?", re.sub(r"(?<=\d)[ ,](?=\d{3}\b)", "", document)))
        for name in DOCS:
            with self.subTest(document=name):
                self.assertEqual(figures(text("es", name)), figures(text("en", name)))


class ScriptTest(unittest.TestCase):
    @both_languages
    def test_script_follows_the_slides(self, lang):
        slides = text(lang, "DIAPOSITIVAS").split("\n---\n")[1:]
        titles = [re.search(r"^#+ (.+)$", slide, re.M).group(1) for slide in slides]
        script = re.findall(r"^### (\d+\. .+)$", text(lang, "GUION_DEL_EXPOSITOR"), re.M)
        self.assertEqual(script, [f"{number}. {title}" for number, title in enumerate(titles, start=1)])

    @both_languages
    def test_every_slide_has_a_note(self, lang):
        for slide in text(lang, "DIAPOSITIVAS").split("\n---\n")[1:]:
            self.assertRegex(slide, r"<!-- (?!_class)", slide)

    @both_languages
    def test_code_in_the_script_comes_from_the_solutions(self, lang):
        folder = ROOT / lang / "solutions"
        solutions = "\n".join(path.read_text(encoding="utf-8") for path in folder.glob("*.py"))
        blocks = re.findall(r"^```python\n(.*?)^```", text(lang, "GUION_DEL_EXPOSITOR"), re.M | re.S)
        self.assertTrue(blocks)
        for line in "".join(blocks).splitlines():
            self.assertIn(line.strip(), solutions)


class ScheduleTest(unittest.TestCase):
    @both_languages
    def test_every_block_lasts_90_minutes(self, lang):
        guide = re.findall(r"^\| (\d\d):(\d\d) \| (\d+) \|", text(lang, "GUIA_DE_FACILITACION"), re.M)
        times = [(int(h) * 60 + int(m), int(length)) for h, m, length in guide]
        starts, blocks = [], []
        for start, length in times:
            if not starts or start != end:
                starts.append(start)
                blocks.append(0)
            blocks[-1] += length
            end = start + length
        self.assertEqual(starts, [9 * 60, 10 * 60 + 45, 13 * 60 + 15, 15 * 60])
        self.assertEqual(blocks, [90] * 4)

    @both_languages
    def test_plan_adds_up(self, lang):
        table = re.findall(r"^\| \**[^|]+\| \**(\d+) min\** \| \**(\d+) min\** \| \**(\d+) min\** \| \**(\d+) min",
                           text(lang, "PLAN_DE_ESTUDIOS"), re.M)
        table = [list(map(int, row)) for row in table]
        self.assertEqual(len(table), 5)
        self.assertTrue(all(sum(row[:3]) == row[3] for row in table))
        self.assertEqual([sum(column) for column in zip(*table[:4])], table[4])


if __name__ == "__main__":
    unittest.main()
