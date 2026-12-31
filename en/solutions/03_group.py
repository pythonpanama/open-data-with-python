"""Block 3 · Group and compare with the published total (solution)."""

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
        totals[province] = totals.get(province, 0) + int(row["total"])
    return totals


def compare(calculated, published):
    """Show every difference and return how many there are."""
    differences = 0
    for province, expected in published.items():
        result = calculated.get(province, 0)
        if result != expected:
            differences += 1
            print(f"  {province}: calculated {result}, published {expected}, "
                  f"missing {expected - result}")
    print("  Differences:", differences)
    return differences


published = {
    row["provincia"]: int(row["total"].replace(",", ""))
    for row in read(REPO / "data" / "totales_publicados.csv")
}
country_total = published.pop("TOTAL")

# 1. First comparison
rows = read(OUTPUT / "clean.csv")
print("Before the fix")
compare(sum_by_province(rows), published)

# 2. Recover the missing totals by adding up the twelve months
columns = list(rows[0])
for row in read(OUTPUT / "rejected.csv"):
    if row.pop("reason") == "total is not a number":
        for month in columns[3:]:
            row[month] = 0 if row[month] == "-" else int(row[month])
        row["total"] = sum(row[month] for month in columns[3:])
        print(f"Recovered: {row['distrito']} = {row['total']}")
        rows.append(row)

# 3. Second comparison
print("After the fix")
totals = sum_by_province(rows)
compare(totals, published)
print("Country total:", sum(totals.values()), "· published:", country_total)

with open(OUTPUT / "fixed.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, columns, delimiter=";")
    writer.writeheader()
    writer.writerows(rows)
