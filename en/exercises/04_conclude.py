"""Block 4 · Answer a question and state its limits.

Run:  python en/exercises/04_conclude.py
It needs the file created in block 3. If you did not finish it, first
run:  python en/solutions/03_group.py
"""

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PROVINCE = "Chiriquí"  # TODO 1: choose another province or comarca with your partner

with open(REPO / "output" / "fixed.csv", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file, delimiter=";")
    months = reader.fieldnames[3:]
    rows = list(reader)

# 1. Add up each month for the chosen province
by_month = {}
for month in months:
    by_month[month] = sum(int(r[month]) for r in rows if r["provincia"] == PROVINCE)

# 2. Draw a text chart
largest = max(by_month.values())
print(f"Births by month of occurrence · {PROVINCE} · 2021")
for month, count in by_month.items():
    # TODO 2: create a bar with "█" * round(count / largest * 40)
    # and print it between the month and the count.
    print(f"{month:<11}{count}")

# 3. Work out the share of the country total
# TODO 3: add up the months of the province and the totals of all the rows.

# 4. Write a conclusion that someone else can check
# TODO 4: print three lines: the result with its figures, one limit and the source.
