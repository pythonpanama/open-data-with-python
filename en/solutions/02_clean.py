"""Block 2 · Clean the data and log what was rejected (solution)."""

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SOURCE = REPO / "data" / "nacimientos_2021_practica.csv"
OUTPUT = REPO / "output"


def to_number(text):
    """Turn "2,840" into 2840. Return None if it is not a number."""
    clean = text.strip().replace(",", "")
    if clean == "-":  # INEC writes a dash when there were no cases
        return 0
    if clean.isdigit():
        return int(clean)
    return None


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

    if key in seen:
        rejected.append({**row, "reason": "duplicate"})
        continue
    seen.add(key)

    if to_number(row["total"]) is None:
        rejected.append({**row, "reason": "total is not a number"})
        continue

    for column in columns[2:]:  # total and the twelve months
        row[column] = to_number(row[column])
    accepted.append(row)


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
for row in rejected:
    print(" -", row["distrito"], "→", row["reason"])

# No row is lost: the two parts add up to what was read.
assert len(accepted) + len(rejected) == len(rows)
