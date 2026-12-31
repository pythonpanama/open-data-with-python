"""Block 4 · Answer a question and state its limits (solution)."""

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PROVINCE = "Chiriquí"  # change the province and run it again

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
    bar = "█" * round(count / largest * 40)
    print(f"{month:<11}{bar} {count}")

# 3. Work out the share of the country total
province_total = sum(by_month.values())
country_total = sum(int(r["total"]) for r in rows)
top_month = max(by_month, key=by_month.get)

# 4. Write a conclusion that someone else can check
print()
print(f"In 2021, {PROVINCE} recorded {province_total} births: "
      f"{province_total / country_total:.1%} of the {country_total} in the country.")
print(f"The month with the most births was {top_month}, with {by_month[top_month]}.")
print("Limit: these are counts, not rates. Without the population we cannot say "
      "where more babies are born per person.")
print("Source: INEC, Vital Statistics 2021 (CC BY).")
