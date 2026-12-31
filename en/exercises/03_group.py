"""Block 3 · Group and compare with the published total.

Run:  python en/exercises/03_group.py
It needs the files created in block 2. If you did not finish it, first
run:  python en/solutions/02_clean.py
"""

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUTPUT = REPO / "output"


def read(path):
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file, delimiter=";"))


def sum_by_province(rows):
    totals = {}
    for row in rows:
        province = row["provincia"]
        # TODO 1: add int(row["total"]) to the total of this province.
        # It is the same pattern as the count in block 1.
    return totals


def compare(calculated, published):
    """Show every difference and return how many there are."""
    differences = 0
    for province, expected in published.items():
        result = calculated.get(province, 0)
        # TODO 2: if result and expected are not equal, add 1 to differences
        # and print the province, both values and how many are missing.
        # Careful: until you complete it, it always says 0 differences.
    print("  Differences:", differences)
    return differences


# Already done: read the totals published by INEC.
published = {
    row["provincia"]: int(row["total"].replace(",", ""))
    for row in read(REPO / "data" / "totales_publicados.csv")
}
country_total = published.pop("TOTAL")

# 1. First comparison. Which provinces do not match? Why?
rows = read(OUTPUT / "clean.csv")
print("Before the fix")
compare(sum_by_province(rows), published)

# 2. Recover the missing totals by adding up the twelve months
columns = list(rows[0])
for row in read(OUTPUT / "rejected.csv"):
    if row.pop("reason") == "total is not a number":
        for month in columns[3:]:
            row[month] = 0 if row[month] == "-" else int(row[month])
        # TODO 3: set row["total"] to the sum of the twelve months,
        # print what you recovered and append the row to rows.

# 3. Second comparison. Goal: 0 differences and 66498 in total.
print("After the fix")
totals = sum_by_province(rows)
compare(totals, published)
print("Country total:", sum(totals.values()), "· published:", country_total)

with open(OUTPUT / "fixed.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, columns, delimiter=";")
    writer.writeheader()
    writer.writerows(rows)
