"""Block 1. Repeat: add up births by province with pandas, step by step."""
from pathlib import Path

try:
    import pandas as pd
except ModuleNotFoundError:
    raise SystemExit("pandas is missing. Install it with: python -m pip install -r requirements.txt")

DATA = Path(__file__).resolve().parents[2] / "data"
KEYS = ["province", "district"]


def remove_repeated(table):
    """Step 1. Return the table without repeated rows."""
    # TODO: table.drop_duplicates()
    return None


def remove_commas(rows):
    """Step 2. Return the births column without commas: "1,504" becomes "1504"."""
    # TODO: Take the column rows["births"] and add .str.replace(",", "") to it
    return None


def to_numbers(text):
    """Step 3. Turn the column into numbers. What cannot be converted becomes NaN."""
    # TODO: Use pd.to_numeric(text, errors="coerce")
    return None


def find_rejected(rows, numbers):
    """Step 4. Return only the rows whose number is missing."""
    # TODO: numbers.isna() marks the missing ones with True. Put it inside brackets: rows[...]
    return None


def add_by_province(valid):
    """Step 5. Add up the births of each province."""
    # TODO: Group with valid.groupby("province"), take the column ["births"] and add it up with .sum()
    return None


def compare(calculated, published):
    """Step 6. Subtract: calculated minus published."""
    # TODO: Columns are subtracted just like numbers.
    return None


def recover(rejected, source):
    """Already written. Look up the rejected districts in the original source."""
    found = rejected[KEYS].merge(source[KEYS + ["total"]], on=KEYS)
    return found.rename(columns={"total": "births"})


def nonzero(difference):
    """Already written. Keep only the provinces that do not match."""
    return {province: int(gap) for province, gap in difference.items() if gap != 0}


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
    table = pd.read_csv(DATA / "births_practice.csv", dtype=str, keep_default_na=False)
    published = pd.read_csv(DATA / "published_totals.csv").set_index("province")["births"]
    source = pd.read_csv(DATA / "births_by_month.csv")
    print("Rows read:", len(table))
    print(table.head(3))

    rows = remove_repeated(table)
    if not check(1, rows, "Different rows", len, 82):
        return
    text = remove_commas(rows)
    if not check(2, text, "Cells with a comma", lambda column: int(column.str.contains(",").sum()), 0):
        return
    numbers = to_numbers(text)
    if not check(3, numbers, "Cells without a number", lambda column: int(column.isna().sum()), 2):
        return
    rejected = find_rejected(rows, numbers)
    if not check(4, rejected, "Rejected rows", len, 2):
        return
    print(rejected)

    # The valid rows are the rest: the ones that do have a number.
    valid = rows.assign(births=numbers)[numbers.notna()].astype({"births": int})
    calculated = add_by_province(valid)
    if not check(5, calculated, "Total", lambda column: int(column.sum()), 63532):
        return
    difference = compare(calculated, published)
    if not check(6, difference, "Differences", nonzero, {"Coclé": -1504, "Veraguas": -1462}):
        return

    complete = pd.concat([valid, recover(rejected, source)])
    calculated = add_by_province(complete)
    print("Total with the rows recovered from the source:", int(calculated.sum()))
    print("Provinces with differences:", len(nonzero(compare(calculated, published))))


if __name__ == "__main__":
    main()
