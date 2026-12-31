"""Block 3. Explore: which month had the most births? Does the answer change if we count per day?"""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data"
DAYS = {"jan": 31, "feb": 28, "mar": 31, "apr": 30, "may": 31, "jun": 30,
        "jul": 31, "aug": 31, "sep": 30, "oct": 31, "nov": 30, "dec": 31}
MONTHS = list(DAYS)


def read_symbol(months):
    """Step 1. Test the idea that "-" means zero: replace it with "0"."""
    # TODO: Use months.replace(what is there, what you want)
    return None


def rows_that_match(months, total):
    """Step 2. Mark with True the rows whose 12 months add up to the published total."""
    # TODO: months.sum(axis=1) adds up each row. Compare it with total using ==
    return None


def per_day(births, days):
    """Step 3. Divide the births of each month by its days."""
    # TODO: Divide births by days and round with (...).round(1)
    return None


def answer(valid):
    """Step 4. Your question. Return a series: names on the left and figures on the right."""
    # TODO: Choose a question from the question bank in the worksheet.
    return None


def check(step, result, what, measure, expected):
    """Say whether a step is still to do, done, or needs another look."""
    if result is None:
        print(f"Step {step}: still to do")
        return False
    value = measure(result)
    if value != expected:
        print(f"Step {step}: look again. {what}: got {value}, but it should be {expected}")
        return False
    print(f"Step {step}: done. {what}: {value}")
    return True


def main():
    table = pd.read_csv(DATA / "births_by_month.csv", dtype=str, keep_default_na=False)
    print('Cells with "-":', int((table[MONTHS] == "-").sum().sum()))

    months = read_symbol(table[MONTHS])
    if not check(1, months, "Cells with -", lambda some: int((some == "-").sum().sum()), 0):
        return
    months, total = months.astype(int), table["total"].astype(int)
    matches = rows_that_match(months, total)
    if not check(2, matches, "Rows that add up to their total", lambda mask: int(mask.sum()), 82):
        return

    # The valid table: the months and the total are now numbers.
    valid = table[["province", "district"]].join(months).assign(total=total)[matches]
    births = valid[MONTHS].sum()
    daily = per_day(births, pd.Series(DAYS))
    if not check(3, daily, "Births per day in December", lambda column: float(column["dec"]), 194.5):
        return
    print("Months with the most births:")
    print(births.sort_values(ascending=False).head(3).to_string())
    print("Months with the most births per day:")
    print(daily.sort_values(ascending=False).head(3).to_string())

    figures = answer(valid)
    if figures is None:
        print("Step 4: choose a question from the worksheet and write answer()")
        return
    print("Step 4: your answer")
    print(figures.to_string())


if __name__ == "__main__":
    main()
