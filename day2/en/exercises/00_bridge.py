"""Block 1. Bridge: add up the births of each province with plain Python."""

ROWS = [
    ("Herrera", "Chitré", "719"),
    ("Los Santos", "Las Tablas", "320"),
    ("Herrera", "Ocú", "174"),
    ("Panamá Oeste", "La Chorrera", "3,446"),
    ("Los Santos", "Los Santos", "346"),
]


def to_number(text):
    """Turn a text such as "3,446" into the number 3446."""
    # TODO: Step 1. Remove the comma with text.replace(",", "") and convert the text with int(...).
    return None


def add_up(rows):
    """Return a dictionary with the total of each province."""
    totals = {}
    for province, district, births in rows:
        # TODO: Step 2. Take what was already there, totals.get(province, 0), add to_number(births)
        # and store it in totals[province]. Then delete the line pass.
        pass
    return totals


def check(step, result, expected):
    """Say whether a step is still to do, done, or needs another look."""
    if not result:
        print(f"Step {step}: still to do")
    elif result != expected:
        print(f"Step {step}: look again. Expected {expected!r} and got {result!r}")
    else:
        print(f"Step {step}: done")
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
