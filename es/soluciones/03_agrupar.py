"""Bloque 3 · Agrupar y comparar con el total publicado (solución)."""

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
        totales[provincia] = totales.get(provincia, 0) + int(fila["total"])
    return totales


def comparar(calculados, publicados):
    """Muestra cada diferencia y devuelve cuántas hay."""
    diferencias = 0
    for provincia, publicado in publicados.items():
        calculado = calculados.get(provincia, 0)
        if calculado != publicado:
            diferencias += 1
            print(f"  {provincia}: calculado {calculado}, publicado {publicado}, "
                  f"faltan {publicado - calculado}")
    print("  Diferencias:", diferencias)
    return diferencias


publicados = {
    fila["provincia"]: int(fila["total"].replace(",", ""))
    for fila in leer(REPO / "data" / "totales_publicados.csv")
}
total_pais = publicados.pop("TOTAL")

# 1. Primera comparación
filas = leer(SALIDA / "limpio.csv")
print("Antes de corregir")
comparar(sumar_por_provincia(filas), publicados)

# 2. Recuperar los totales que faltan sumando los doce meses
columnas = list(filas[0])
for fila in leer(SALIDA / "rechazadas.csv"):
    if fila.pop("motivo") == "total no numérico":
        for mes in columnas[3:]:
            fila[mes] = 0 if fila[mes] == "-" else int(fila[mes])
        fila["total"] = sum(fila[mes] for mes in columnas[3:])
        print(f"Recuperado: {fila['distrito']} = {fila['total']}")
        filas.append(fila)

# 3. Segunda comparación
print("Después de corregir")
totales = sumar_por_provincia(filas)
comparar(totales, publicados)
print("Total del país:", sum(totales.values()), "· publicado:", total_pais)

with open(SALIDA / "corregido.csv", "w", encoding="utf-8", newline="") as archivo:
    escritor = csv.DictWriter(archivo, columnas, delimiter=";")
    escritor.writeheader()
    escritor.writerows(filas)
