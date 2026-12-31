"""Block 2 · Clean the data and log what was rejected.

Run:  python en/exercises/02_clean.py
Goal: 83 rows read = accepted + rejected. None gets lost.
"""

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SOURCE = REPO / "data" / "nacimientos_2021_practica.csv"
OUTPUT = REPO / "output"


def to_number(text):
    """Turn "2,840" into 2840. Return None if it is not a number."""
    clean = text.strip()
    # TODO 1: remove the thousands comma with .replace(",", "")
    # TODO 2: if clean is "-", return 0 (INEC uses it when there were no cases)
    if clean.isdigit():
        return int(clean)
    return None


# Test your function before moving on. It must show: 482 2840 0 None None
print(to_number("482"), to_number("2,840"), to_number("-"), to_number("n/d"), to_number(""))

with open(SOURCE, encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file, delimiter=";")
    columns = reader.fieldnames
    rows = list(reader)

accepted = []
rejected = []
seen = set()

for row in rows:
    row["distrito"] = row["distrito"].strip()
    key = (row["provincia"], row["distrito"])

    # TODO 3: if the key is already in seen, append the row to rejected
    # with the reason "duplicate" and move on with continue.
    seen.add(key)

    if to_number(row["total"]) is None:
        rejected.append({**row, "reason": "total is not a number"})
        continue

    for column in columns[2:]:  # total and the twelve months
        row[column] = to_number(row[column])
    accepted.append(row)


# Already done: save both files in the output/ folder.
def save(name, header, data):
    OUTPUT.mkdir(exist_ok=True)
    with open(OUTPUT / name, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, header, delimiter=";")
        writer.writeheader()
        writer.writerows(data)


save("clean.csv", columns, accepted)
save("rejected.csv", [*columns, "reason"], rejected)

print("Read:", len(rows))
print("Accepted:", len(accepted))
print("Rejected:", len(rejected))
# TODO 4: loop over rejected and print the district and the reason of each one.
