"""Bloque 1 · Leer y conocer los datos.

Ejecuta:  python es/ejercicios/01_leer.py
Completa cada TODO y vuelve a ejecutar después de cada cambio.
"""

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ARCHIVO = REPO / "data" / "nacimientos_2021_practica.csv"

# Ya está hecho: abre el archivo y guarda cada fila como un diccionario.
with open(ARCHIVO, encoding="utf-8", newline="") as archivo:
    filas = list(csv.DictReader(archivo, delimiter=";"))

# 1. ¿Qué columnas hay?
print("Columnas:", list(filas[0]))

# 2. ¿Cuántas filas hay?
# TODO: usa len() para contar las filas e imprime el resultado.

# 3. ¿Cómo son las tres primeras?
for fila in filas[:3]:
    print(fila["provincia"])
    # TODO: imprime también el distrito y el total.

# 4. ¿De qué tipo es el total?
primero = filas[0]["total"]
# TODO: imprime type(primero). ¿Es un número o un texto?

# 5. ¿Cuántas filas tiene cada provincia o comarca?
conteo = {}
for fila in filas:
    provincia = fila["provincia"]
    # TODO: suma 1 al conteo de esta provincia.
    # Pista: conteo.get(provincia, 0) devuelve 0 si todavía no está.

for provincia, cantidad in conteo.items():
    print(f"{provincia}: {cantidad}")
