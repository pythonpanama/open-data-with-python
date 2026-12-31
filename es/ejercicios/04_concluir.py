"""Bloque 4 · Responder una pregunta y decir sus límites.

Ejecuta:  python es/ejercicios/04_concluir.py
Necesita el archivo que crea el bloque 3. Si no lo terminaste, ejecuta
antes:  python es/soluciones/03_agrupar.py
"""

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PROVINCIA = "Chiriquí"  # TODO 1: elige con tu pareja otra provincia o comarca

with open(REPO / "salida" / "corregido.csv", encoding="utf-8", newline="") as archivo:
    lector = csv.DictReader(archivo, delimiter=";")
    meses = lector.fieldnames[3:]
    filas = list(lector)

# 1. Sumar cada mes de la provincia elegida
por_mes = {}
for mes in meses:
    por_mes[mes] = sum(int(f[mes]) for f in filas if f["provincia"] == PROVINCIA)

# 2. Dibujar un gráfico de texto
mayor = max(por_mes.values())
print(f"Nacimientos por mes de ocurrencia · {PROVINCIA} · 2021")
for mes, cantidad in por_mes.items():
    # TODO 2: crea una barra con "█" * round(cantidad / mayor * 40)
    # e imprímela entre el mes y la cantidad.
    print(f"{mes:<11}{cantidad}")

# 3. Calcular la participación en el total del país
# TODO 3: suma los meses de la provincia y los totales de todas las filas.

# 4. Escribir una conclusión que otra persona pueda comprobar
# TODO 4: imprime tres líneas: el resultado con sus cifras, un límite y la fuente.
