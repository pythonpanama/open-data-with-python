"""Bloque 1. Puente: suma los nacimientos de cada provincia solo con Python."""

ROWS = [
    ("Herrera", "Chitré", "719"),
    ("Los Santos", "Las Tablas", "320"),
    ("Herrera", "Ocú", "174"),
    ("Panamá Oeste", "La Chorrera", "3,446"),
    ("Los Santos", "Los Santos", "346"),
]


def to_number(text):
    """Convierte un texto como "3,446" en el número 3446."""
    return int(text.replace(",", ""))


def add_up(rows):
    """Devuelve un diccionario con el total de cada provincia."""
    totals = {}
    for province, district, births in rows:
        totals[province] = totals.get(province, 0) + to_number(births)
    return totals


def check(step, result, expected):
    """Avisa si un paso falta, está listo o hay que revisarlo."""
    if not result:
        print(f"Paso {step}: falta por hacer")
    elif result != expected:
        print(f"Paso {step}: revisa. Esperaba {expected!r} y salió {result!r}")
    else:
        print(f"Paso {step}: listo")
    return result == expected


def main():
    if not check(1, to_number("3,446"), 3446):
        return
    if not check(2, add_up(ROWS), {"Herrera": 893, "Los Santos": 666, "Panamá Oeste": 3446}):
        return
    for province, births in add_up(ROWS).items():
        print("  ", province, births)


if __name__ == "__main__":
    main()
