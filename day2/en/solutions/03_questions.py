"""Block 3. Answers to the question bank in the worksheet. For mentors only."""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data"
DAYS = {"jan": 31, "feb": 28, "mar": 31, "apr": 30, "may": 31, "jun": 30,
        "jul": 31, "aug": 31, "sep": 30, "oct": 31, "nov": 30, "dec": 31}
MONTHS = list(DAYS)


def question_1(valid):
    """Which five districts had the most births?"""
    return valid.set_index("district")["total"].sort_values(ascending=False).head(5)


def question_2(valid):
    """Which districts of Chiriquí had the most births?"""
    chosen = valid[valid["province"] == "Chiriquí"]
    return chosen.set_index("district")["total"].sort_values(ascending=False)


def question_3(valid):
    """How many births were there in Santa Fe?"""
    chosen = valid[valid["district"] == "Santa Fe"]
    return chosen.set_index("province")["total"].sort_values(ascending=False)


def question_4(valid):
    """What percentage of births does each province have?"""
    totals = valid.groupby("province")["total"].sum()
    return (totals / totals.sum() * 100).round(1).sort_values(ascending=False)


def question_5(valid):
    """In how many provinces was each month the first in births per day?"""
    daily = valid.groupby("province")[MONTHS].sum() / pd.Series(DAYS)
    return daily.idxmax(axis=1).value_counts()


def question_6(valid):
    """How many districts, from largest to smallest, make up half of the births?"""
    ordered = valid.set_index("district")["total"].sort_values(ascending=False)
    share = (ordered.cumsum() / ordered.sum() * 100).round(1)
    return share.head(int((share < 50).sum()) + 1)


QUESTIONS = [question_1, question_2, question_3, question_4, question_5, question_6]


def load():
    """Read the file with "-" as zero and the months as numbers."""
    table = pd.read_csv(DATA / "births_by_month.csv", dtype=str, keep_default_na=False)
    numbers = table[MONTHS + ["total"]].replace("-", "0").astype(int)
    return table[["province", "district"]].join(numbers)


def main():
    valid = load()
    for number, question in enumerate(QUESTIONS, start=1):
        print(f"{number}. {question.__doc__}")
        print(question(valid).to_string())
        print()


if __name__ == "__main__":
    main()
