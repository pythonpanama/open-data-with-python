"""Bloque 1 · Leer y conocer los datos (solución)."""

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ARCHIVO = REPO / "data" / "nacimientos_2021_practica.csv"

with open(ARCHIVO, encoding="utf-8", newline="") as archivo:
    filas = list(csv.DictReader(archivo, delimiter=";"))

# 1. ¿Qué columnas hay?
print("Columnas:", list(filas[0]))

# 2. ¿Cuántas filas hay?
print("Filas:", len(filas))

# 3. ¿Cómo son las tres primeras?
for fila in filas[:3]:
    print(fila["provincia"], "|", fila["distrito"], "|", fila["total"])

# 4. ¿De qué tipo es el total?
primero = filas[0]["total"]
print("Tipo del total:", type(primero))

# 5. ¿Cuántas filas tiene cada provincia o comarca?
conteo = {}
for fila in filas:
    provincia = fila["provincia"]
    conteo[provincia] = conteo.get(provincia, 0) + 1

for provincia, cantidad in conteo.items():
    print(f"{provincia}: {cantidad}")
