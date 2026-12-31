"""Bloque 2. Revisar: este código termina sin avisos, pero su resultado está mal. ¿Por qué?"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"

# TODO: Paso 3. Déjalo para el final: añade los casos que habrían detectado el error.
CASES = {"1,504": 1504}


def read_rows(name):
    with open(DATA / name, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def to_number(text):
    """Convierte un texto como 1,504 en un entero."""
    try:
        return int(text.replace(",", ""))
    except ValueError:
        return 0


def add_up(rows):
    """Suma los nacimientos por provincia, sin filas repetidas."""
    totals, rejected, seen = {}, [], set()
    for row in rows:
        key = (row["province"], row["district"])
        if key in seen:
            continue
        seen.add(key)
        births = to_number(row["births"])
        totals[row["province"]] = totals.get(row["province"], 0) + births
    return totals, rejected


def compare(totals, published):
    """Devuelve cuántos nacimientos le faltan a cada provincia."""
    missing = {}
    for row in published:
        # TODO: Paso 1. Cambia el 0: a lo publicado, int(row["births"]), réstale lo calculado,
        # totals[row["province"]].
        gap = 0
        if gap:
            missing[row["province"]] = gap
    return missing


def main():
    totals, rejected = add_up(read_rows("births_practice.csv"))
    print("Total de nacimientos:", sum(totals.values()))
    print("Filas rechazadas:", len(rejected))
    for row in rejected:
        print("  ", row["province"], "·", row["district"], "·", repr(row["births"]))

    missing = compare(totals, read_rows("published_totals.csv"))
    if not missing:
        print("Paso 1: falta por hacer compare()")
        return
    print("Paso 1: a estas provincias les faltan nacimientos:", missing)
    if len(rejected) != len(missing):
        print("Paso 2: falta explicar la diferencia. ¿Dónde se perdieron esos nacimientos?")
        return
    print("Paso 2: listo. Cada diferencia tiene una fila rechazada que la explica")
    if len(CASES) < 3:
        print("Paso 3: faltan casos en CASES")
        return
    for text, expected in CASES.items():
        result = to_number(text)
        print("Paso 3:", repr(text), "da", result, "· bien" if result == expected else f"· esperaba {expected}")


if __name__ == "__main__":
    main()
