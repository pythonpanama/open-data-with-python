"""Block 1 · Read and get to know the data.

Run:  python en/exercises/01_read.py
Complete each TODO and run it again after every change.
"""

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SOURCE = REPO / "data" / "nacimientos_2021_practica.csv"

# Already done: open the file and keep each row as a dictionary.
with open(SOURCE, encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file, delimiter=";"))

# 1. Which columns are there?
print("Columns:", list(rows[0]))

# 2. How many rows are there?
# TODO: use len() to count the rows and print the result.

# 3. What do the first three look like?
for row in rows[:3]:
    print(row["provincia"])
    # TODO: also print the district ("distrito") and the total.

# 4. What type is the total?
first = rows[0]["total"]
# TODO: print type(first). Is it a number or a text?

# 5. How many rows does each province or comarca have?
counts = {}
for row in rows:
    province = row["provincia"]
    # TODO: add 1 to the count of this province.
    # Hint: counts.get(province, 0) returns 0 if it is not there yet.

for province, count in counts.items():
    print(f"{province}: {count}")
