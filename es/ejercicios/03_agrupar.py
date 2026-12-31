"""Bloque 3 · Agrupar y comparar con el total publicado.

Ejecuta:  python es/ejercicios/03_agrupar.py
Necesita los archivos que crea el bloque 2. Si no lo terminaste, ejecuta
antes:  python es/soluciones/02_limpiar.py
"""

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SALIDA = REPO / "salida"


def leer(ruta):
    with open(ruta, encoding="utf-8", newline="") as archivo:
        return list(csv.DictReader(archivo, delimiter=";"))


def sumar_por_provincia(filas):
    totales = {}
    for fila in filas:
        provincia = fila["provincia"]
        # TODO 1: suma int(fila["total"]) al total de esta provincia.
        # Es el mismo patrón del conteo del bloque 1.
    return totales


def comparar(calculados, publicados):
    """Muestra cada diferencia y devuelve cuántas hay."""
    diferencias = 0
    for provincia, publicado in publicados.items():
        calculado = calculados.get(provincia, 0)
        # TODO 2: si calculado y publicado no son iguales, suma 1 a
        # diferencias e imprime la provincia, los dos valores y lo que falta.
        # Ojo: mientras no lo completes, siempre dirá 0 diferencias.
    print("  Diferencias:", diferencias)
    return diferencias


# Ya está hecho: lee los totales que publicó el INEC.
publicados = {
    fila["provincia"]: int(fila["total"].replace(",", ""))
    for fila in leer(REPO / "data" / "totales_publicados.csv")
}
total_pais = publicados.pop("TOTAL")

# 1. Primera comparación. ¿Qué provincias no cuadran? ¿Por qué?
filas = leer(SALIDA / "limpio.csv")
print("Antes de corregir")
comparar(sumar_por_provincia(filas), publicados)

# 2. Recuperar los totales que faltan sumando los doce meses
columnas = list(filas[0])
for fila in leer(SALIDA / "rechazadas.csv"):
    if fila.pop("motivo") == "total no numérico":
        for mes in columnas[3:]:
            fila[mes] = 0 if fila[mes] == "-" else int(fila[mes])
        # TODO 3: calcula fila["total"] con la suma de los doce meses,
        # imprime lo que recuperaste y agrega la fila a filas con append.

# 3. Segunda comparación. Meta: 0 diferencias y 66498 en total.
print("Después de corregir")
totales = sumar_por_provincia(filas)
comparar(totales, publicados)
print("Total del país:", sum(totales.values()), "· publicado:", total_pais)

with open(SALIDA / "corregido.csv", "w", encoding="utf-8", newline="") as archivo:
    escritor = csv.DictWriter(archivo, columnas, delimiter=";")
    escritor.writeheader()
    escritor.writerows(filas)
