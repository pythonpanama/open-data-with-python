"""Bloque 2 · Limpiar y registrar lo rechazado.

Ejecuta:  python es/ejercicios/02_limpiar.py
Meta: 83 filas leídas = aceptadas + rechazadas. Ninguna se pierde.
"""

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ARCHIVO = REPO / "data" / "nacimientos_2021_practica.csv"
SALIDA = REPO / "salida"


def a_numero(texto):
    """Convierte «2,840» en 2840. Devuelve None si no es un número."""
    limpio = texto.strip()
    # TODO 1: quita la coma de los miles con .replace(",", "")
    # TODO 2: si limpio es "-", devuelve 0 (el INEC lo usa cuando no hubo casos)
    if limpio.isdigit():
        return int(limpio)
    return None


# Prueba tu función antes de seguir. Debe mostrar: 482 2840 0 None None
print(a_numero("482"), a_numero("2,840"), a_numero("-"), a_numero("n/d"), a_numero(""))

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

    # TODO 3: si la clave ya está en vistos, agrega la fila a rechazadas
    # con el motivo "duplicada" y pasa a la siguiente con continue.
    vistos.add(clave)

    if a_numero(fila["total"]) is None:
        rechazadas.append({**fila, "motivo": "total no numérico"})
        continue

    for columna in columnas[2:]:  # total y los doce meses
        fila[columna] = a_numero(fila[columna])
    aceptadas.append(fila)


# Ya está hecho: guarda los dos archivos en la carpeta salida/.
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
# TODO 4: recorre rechazadas e imprime el distrito y el motivo de cada una.
