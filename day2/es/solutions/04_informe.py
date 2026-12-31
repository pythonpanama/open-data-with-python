"""Bloque 4. Compartir: arma un informe con cifras calculadas, no tecleadas."""
import inspect
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data"
DAYS = {"jan": 31, "feb": 28, "mar": 31, "apr": 30, "may": 31, "jun": 30,
        "jul": 31, "aug": 31, "sep": 30, "oct": 31, "nov": 30, "dec": 31}
NAMES = {"jan": "enero", "feb": "febrero", "mar": "marzo", "apr": "abril", "may": "mayo", "jun": "junio",
         "jul": "julio", "aug": "agosto", "sep": "septiembre", "oct": "octubre", "nov": "noviembre",
         "dec": "diciembre"}
MONTHS = list(DAYS)
SOURCE = ("INEC, nacimientos vivos de 2021 por mes y distrito de residencia, licencia CC BY, "
          "consultado el 27 de diciembre de 2026, "
          "<https://www.datosabiertos.gob.pa/dataset/nacimientovivos-en-la-republica-por-mes-ocurrencia-2021>")

# Paso 1. Escribe tu pregunta y al menos un límite.
QUESTION = "¿Qué mes tuvo más nacimientos por día en Panamá en 2021?"
LIMIT = "Es un solo año: no demuestra que diciembre sea siempre el primero ni explica la causa."


def answer(valid):
    """Paso 2. Copia aquí tu función answer() de 03_explore.py."""
    births = valid[MONTHS].sum()
    daily = (births / pd.Series(DAYS)).round(1)
    return daily.rename(NAMES).sort_values(ascending=False)


def sentence(figures):
    """Paso 3. Una frase que toma el nombre y la cifra del resultado."""
    return f"{figures.index[0]} fue el primero, con {figures.iloc[0]} nacimientos por día."


def bars(figures):
    """Paso 4. Un gráfico de barras hecho con texto."""
    lines = []
    for name, value in figures.items():
        length = round(value / figures.max() * 30)
        lines.append(f"{name:<28}{'#' * length} {value}")
    return "\n".join(lines)


def load():
    """Ya está escrita. Separa las filas cuyos 12 meses suman el total de las que no."""
    table = pd.read_csv(DATA / "births_by_month.csv", dtype=str, keep_default_na=False)
    numbers = table[MONTHS + ["total"]].replace("-", "0").astype(int)
    table = table[["province", "district"]].join(numbers)
    matches = table[MONTHS].sum(axis=1) == table["total"]
    return table[matches], table[~matches]


def pending(figures):
    """Ya está escrita. Dice qué pasos faltan."""
    steps = []
    if "[" in QUESTION + LIMIT:
        steps.append("Paso 1: escribe QUESTION y LIMIT")
    if figures is None:
        return steps + ["Paso 2: copia tu función answer()"]
    if not isinstance(figures, pd.Series):
        return steps + ["Paso 2: answer() debe devolver una serie, con nombres y cifras"]
    if sentence(figures) is None:
        steps.append("Paso 3: escribe la frase en sentence()")
    if "#" not in bars(figures):
        steps.append("Paso 4: calcula el largo de las barras en bars()")
    return steps


def build(valid, rejected, figures):
    """Ya está escrita. Une todo en un informe que otra persona puede repetir."""
    ours = int(valid[MONTHS].sum().sum())
    published = int(pd.read_csv(DATA / "published_totals.csv")["births"].sum())
    return f"""# {QUESTION}

**Respuesta:** {sentence(figures)}

**Fuente:** {SOURCE}

```text
{bars(figures)}
```

## Cómo repetirlo

1. Abre una copia nueva de `04_informe.py`.
2. Cambia su función `answer()` por esta, ejecuta el archivo y compara las cifras.

```python
{inspect.getsource(answer).strip()}
```

## Cómo lo comprobamos

- Nuestro total: {ours} · Total publicado: {published} · Diferencia: {ours - published}
- Filas usadas: {len(valid)} · Filas rechazadas: {len(rejected)}

## Qué no demuestra

- {LIMIT}
"""


def main():
    valid, rejected = load()
    figures = answer(valid)
    steps = pending(figures)
    if steps:
        if isinstance(figures, pd.Series):
            print("Cifras de answer():")
            print(figures.to_string())
        print("Falta por hacer:")
        for step in steps:
            print("  ", step)
        return
    report = build(valid, rejected, figures)
    path = Path(__file__).with_suffix(".md")
    path.write_text(report, encoding="utf-8")
    print(report)
    print("Informe guardado en", path.name)


if __name__ == "__main__":
    main()
