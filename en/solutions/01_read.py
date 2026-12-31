"""Block 1 · Read and get to know the data (solution)."""

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SOURCE = REPO / "data" / "nacimientos_2021_practica.csv"

with open(SOURCE, encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file, delimiter=";"))

# 1. Which columns are there?
print("Columns:", list(rows[0]))

# 2. How many rows are there?
print("Rows:", len(rows))

# 3. What do the first three look like?
for row in rows[:3]:
    print(row["provincia"], "|", row["distrito"], "|", row["total"])

# 4. What type is the total?
first = rows[0]["total"]
print("Type of the total:", type(first))

# 5. How many rows does each province or comarca have?
counts = {}
for row in rows:
    province = row["provincia"]
    counts[province] = counts.get(province, 0) + 1

for province, count in counts.items():
    print(f"{province}: {count}")
