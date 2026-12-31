"""Bloque 1. Repetir: suma los nacimientos por provincia con pandas, paso a paso."""
from pathlib import Path

try:
    import pandas as pd
except ModuleNotFoundError:
    raise SystemExit("Falta pandas. Instálalo con: python -m pip install -r requirements.txt")

DATA = Path(__file__).resolve().parents[2] / "data"
KEYS = ["province", "district"]


def remove_repeated(table):
    """Paso 1. Devuelve la tabla sin filas repetidas."""
    # TODO: table.drop_duplicates()
    return None


def remove_commas(rows):
    """Paso 2. Devuelve la columna births sin comas: "1,504" pasa a "1504"."""
    # TODO: Toma la columna rows["births"] y añádele .str.replace(",", "")
    return None


def to_numbers(text):
    """Paso 3. Convierte la columna en números. Lo que no se puede convertir queda como NaN."""
    # TODO: Usa pd.to_numeric(text, errors="coerce")
    return None


def find_rejected(rows, numbers):
    """Paso 4. Devuelve solo las filas cuyo número falta."""
    # TODO: numbers.isna() marca con True los que faltan. Ponlo entre corchetes: rows[...]
    return None


def add_by_province(valid):
    """Paso 5. Suma los nacimientos de cada provincia."""
    # TODO: Agrupa con valid.groupby("province"), toma la columna ["births"] y súmala con .sum()
    return None


def compare(calculated, published):
    """Paso 6. Resta: lo calculado menos lo publicado."""
    # TODO: Las columnas se restan como los números.
    return None


def recover(rejected, source):
    """Ya está escrita. Busca en la fuente original los distritos rechazados."""
    found = rejected[KEYS].merge(source[KEYS + ["total"]], on=KEYS)
    return found.rename(columns={"total": "births"})


def nonzero(difference):
    """Ya está escrita. Deja solo las provincias que no coinciden."""
    return {province: int(gap) for province, gap in difference.items() if gap != 0}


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
    table = pd.read_csv(DATA / "births_practice.csv", dtype=str, keep_default_na=False)
    published = pd.read_csv(DATA / "published_totals.csv").set_index("province")["births"]
    source = pd.read_csv(DATA / "births_by_month.csv")
    print("Filas leídas:", len(table))
    print(table.head(3))

    rows = remove_repeated(table)
    if not check(1, rows, "Filas distintas", len, 82):
        return
    text = remove_commas(rows)
    if not check(2, text, "Celdas con coma", lambda column: int(column.str.contains(",").sum()), 0):
        return
    numbers = to_numbers(text)
    if not check(3, numbers, "Celdas sin número", lambda column: int(column.isna().sum()), 2):
        return
    rejected = find_rejected(rows, numbers)
    if not check(4, rejected, "Filas rechazadas", len, 2):
        return
    print(rejected)

    # Las filas válidas son las demás: las que sí tienen número.
    valid = rows.assign(births=numbers)[numbers.notna()].astype({"births": int})
    calculated = add_by_province(valid)
    if not check(5, calculated, "Total", lambda column: int(column.sum()), 63532):
        return
    difference = compare(calculated, published)
    if not check(6, difference, "Diferencias", nonzero, {"Coclé": -1504, "Veraguas": -1462}):
        return

    complete = pd.concat([valid, recover(rejected, source)])
    calculated = add_by_province(complete)
    print("Total con las filas recuperadas de la fuente:", int(calculated.sum()))
    print("Provincias con diferencias:", len(nonzero(compare(calculated, published))))


if __name__ == "__main__":
    main()
