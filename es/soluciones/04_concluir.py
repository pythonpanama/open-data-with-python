"""Bloque 4 · Responder una pregunta y decir sus límites (solución)."""

import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PROVINCIA = "Chiriquí"  # cambia la provincia y vuelve a ejecutar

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
    barra = "█" * round(cantidad / mayor * 40)
    print(f"{mes:<11}{barra} {cantidad}")

# 3. Calcular la participación en el total del país
provincia = sum(por_mes.values())
pais = sum(int(f["total"]) for f in filas)
mes_mayor = max(por_mes, key=por_mes.get)

# 4. Escribir una conclusión que otra persona pueda comprobar
print()
print(f"En 2021, {PROVINCIA} registró {provincia} nacimientos: "
      f"{provincia / pais:.1%} de los {pais} del país.")
print(f"El mes con más nacimientos fue {mes_mayor}, con {por_mes[mes_mayor]}.")
print("Límite: son cantidades, no tasas. Sin la población no se puede decir "
      "dónde nacen más bebés por habitante.")
print("Fuente: INEC, Hechos Vitales 2021 (CC BY).")
