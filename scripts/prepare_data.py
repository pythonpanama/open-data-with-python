"""Build the workshop files from the original INEC file.

Genera los archivos del taller a partir del archivo original del INEC.

    python scripts/prepare_data.py

It writes three files in data/:
  nacimientos_2021.csv           one row per district, no changes to the values
  nacimientos_2021_practica.csv  the same rows plus three planted errors
  totales_publicados.csv         province totals exactly as INEC published them
"""

import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
ORIGINAL = DATA / "original" / "inec-hechos-vitales-nacimientos-mes.csv"
MONTHS = [
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
]
COLUMNS = ["provincia", "distrito", "total", *MONTHS]


def read_original():
    """Return (district rows, published totals) keeping the values as text."""
    districts, published = [], []
    province = None
    with open(ORIGINAL, encoding="cp1252", newline="") as file:
        for row in csv.reader(file, delimiter=";"):
            name, values = row[0], row[1:14]
            # Skip blank lines and the headers repeated on every printed page.
            if not name.strip() or not values[0].strip()[:1].isdigit():
                continue
            if name.strip() == "TOTAL":
                published.append(["TOTAL", values[0]])
            elif name.startswith("  "):  # indented name: a district
                districts.append([province, name.strip(), *values])
            else:  # not indented: a province or comarca
                province = name.strip()
                published.append([province, values[0]])
                if province == "Comarca Kuna Yala":  # published without districts
                    districts.append([province, "(sin desglose)", *values])
    return districts, published


def plant_errors(rows):
    """Copy the rows and add the three errors that participants must find."""
    practice = [list(row) for row in rows]
    for row in practice:
        if row[1] == "Penonomé":
            row[2] = "n/d"
        elif row[1] == "Santiago":
            row[2] = ""
        elif row[1] == "David":
            row[1] = "  David "
    position = next(i for i, row in enumerate(practice) if row[1] == "Changuinola")
    practice.insert(position + 3, list(practice[position]))
    return practice


def write(name, header, rows):
    with open(DATA / name, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, delimiter=";", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)
    print(f"{name}: {len(rows)} rows")


if __name__ == "__main__":
    district_rows, totals = read_original()
    write("nacimientos_2021.csv", COLUMNS, district_rows)
    write("nacimientos_2021_practica.csv", COLUMNS, plant_errors(district_rows))
    write("totales_publicados.csv", ["provincia", "total"], totals)
