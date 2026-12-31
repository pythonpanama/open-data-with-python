"""Bloque 2 · Limpiar y registrar lo rechazado (solución)."""

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ARCHIVO = REPO / "data" / "nacimientos_2021_practica.csv"
SALIDA = REPO / "salida"


def a_numero(texto):
    """Convierte «2,840» en 2840. Devuelve None si no es un número."""
    limpio = texto.strip().replace(",", "")
    if limpio == "-":  # el INEC escribe un guion cuando no hubo casos
        return 0
    if limpio.isdigit():
        return int(limpio)
    return None


with open(ARCHIVO, encoding="utf-8", newline="") as archivo:
    lector = csv.DictReader(archivo, delimiter=";")
    columnas = lector.fieldnames
    filas = list(lector)

aceptadas = []
rechazadas = []
vistos = set()

for fila in filas:
    fila["distrito"] = fila["distrito"].strip()
    clave = (fila["provincia"], fila["distrito"])

    if clave in vistos:
        rechazadas.append({**fila, "motivo": "duplicada"})
        continue
    vistos.add(clave)

    if a_numero(fila["total"]) is None:
        rechazadas.append({**fila, "motivo": "total no numérico"})
        continue

    for columna in columnas[2:]:  # total y los doce meses
        fila[columna] = a_numero(fila[columna])
    aceptadas.append(fila)


def guardar(nombre, encabezado, datos):
    SALIDA.mkdir(exist_ok=True)
    with open(SALIDA / nombre, "w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, encabezado, delimiter=";")
        escritor.writeheader()
        escritor.writerows(datos)


guardar("limpio.csv", columnas, aceptadas)
guardar("rechazadas.csv", [*columnas, "motivo"], rechazadas)

print("Leídas:", len(filas))
print("Aceptadas:", len(aceptadas))
print("Rechazadas:", len(rechazadas))
for fila in rechazadas:
    print(" -", fila["distrito"], "→", fila["motivo"])

# Ninguna fila se pierde: las dos partes suman lo que se leyó.
assert len(aceptadas) + len(rechazadas) == len(filas)
