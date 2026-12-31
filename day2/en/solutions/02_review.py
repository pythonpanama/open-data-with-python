"""Block 2. Review: this code runs without warnings, but its result is wrong. Why?"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"

# Step 3. Each text, with the result that to_number() must give.
CASES = {"1,504": 1504, "n/d": None, "": None}


def read_rows(name):
    with open(DATA / name, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def to_number(text):
    """Convert a text such as 1,504 to an integer."""
    try:
        return int(text.replace(",", ""))
    except ValueError:
        return None


def add_up(rows):
    """Add up births by province, without repeated rows."""
    totals, rejected, seen = {}, [], set()
    for row in rows:
        key = (row["province"], row["district"])
        if key in seen:
            continue
        seen.add(key)
        births = to_number(row["births"])
        if births is None:
            rejected.append(row)
            continue
        totals[row["province"]] = totals.get(row["province"], 0) + births
    return totals, rejected


def compare(totals, published):
    """Return how many births each province is missing."""
    missing = {}
    for row in published:
        gap = int(row["births"]) - totals[row["province"]]
        if gap:
            missing[row["province"]] = gap
    return missing


def main():
    totals, rejected = add_up(read_rows("births_practice.csv"))
    print("Total births:", sum(totals.values()))
    print("Rejected rows:", len(rejected))
    for row in rejected:
        print("  ", row["province"], "·", row["district"], "·", repr(row["births"]))

    missing = compare(totals, read_rows("published_totals.csv"))
    if not missing:
        print("Step 1: compare() is still to do")
        return
    print("Step 1: these provinces are missing births:", missing)
    if len(rejected) != len(missing):
        print("Step 2: the difference is still unexplained. Where did those births go?")
        return
    print("Step 2: done. Every difference has a rejected row that explains it")
    if len(CASES) < 3:
        print("Step 3: CASES still needs more cases")
        return
    for text, expected in CASES.items():
        result = to_number(text)
        print("Step 3:", repr(text), "gives", result, "· good" if result == expected else f"· expected {expected}")


if __name__ == "__main__":
    main()
