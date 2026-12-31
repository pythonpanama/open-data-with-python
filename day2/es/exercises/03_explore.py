"""Bloque 3. Explorar: ¿qué mes tuvo más nacimientos? ¿Cambia la respuesta si se cuenta por día?"""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data"
DAYS = {"jan": 31, "feb": 28, "mar": 31, "apr": 30, "may": 31, "jun": 30,
        "jul": 31, "aug": 31, "sep": 30, "oct": 31, "nov": 30, "dec": 31}
MONTHS = list(DAYS)


def read_symbol(months):
    """Paso 1. Prueba la idea de que "-" significa cero: cámbialo por "0"."""
    # TODO: Usa months.replace(lo que hay, lo que quieres)
    return None


def rows_that_match(months, total):
    """Paso 2. Marca con True las filas cuyos 12 meses suman el total publicado."""
    # TODO: months.sum(axis=1) suma cada fila. Compárala con total usando ==
    return None


def per_day(births, days):
    """Paso 3. Divide los nacimientos de cada mes entre sus días."""
    # TODO: Divide births entre days y redondea con (...).round(1)
    return None


def answer(valid):
    """Paso 4. Tu pregunta. Devuelve una serie: nombres a la izquierda y cifras a la derecha."""
    # TODO: Elige una pregunta del banco de la hoja de trabajo.
    return None


def check(step, result, what, measure, expected):
    """Avisa si un paso falta, está listo o hay que revisarlo."""
    if result is None:
        print(f"Paso {step}: falta por hacer")
        return False
    value = measure(result)
    if value != expected:
        print(f"Paso {step}: revisa. {what}: salió {value}, pero debería ser {expected}")
        return False
    print(f"Paso {step}: listo. {what}: {value}")
    return True


def main():
    table = pd.read_csv(DATA / "births_by_month.csv", dtype=str, keep_default_na=False)
    print('Celdas con "-":', int((table[MONTHS] == "-").sum().sum()))

    months = read_symbol(table[MONTHS])
    if not check(1, months, "Celdas con -", lambda some: int((some == "-").sum().sum()), 0):
        return
    months, total = months.astype(int), table["total"].astype(int)
    matches = rows_that_match(months, total)
    if not check(2, matches, "Filas que suman su total", lambda mask: int(mask.sum()), 82):
        return

    # La tabla válida: los meses y el total ya son números.
    valid = table[["province", "district"]].join(months).assign(total=total)[matches]
    births = valid[MONTHS].sum()
    daily = per_day(births, pd.Series(DAYS))
    if not check(3, daily, "Nacimientos por día en diciembre", lambda column: float(column["dec"]), 194.5):
        return
    print("Meses con más nacimientos:")
    print(births.sort_values(ascending=False).head(3).to_string())
    print("Meses con más nacimientos por día:")
    print(daily.sort_values(ascending=False).head(3).to_string())

    figures = answer(valid)
    if figures is None:
        print("Paso 4: elige una pregunta de la hoja de trabajo y escribe answer()")
        return
    print("Paso 4: tu respuesta")
    print(figures.to_string())


if __name__ == "__main__":
    main()
