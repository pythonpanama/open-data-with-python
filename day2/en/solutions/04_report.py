"""Block 4. Share: build a report with calculated figures, not typed ones."""
import inspect
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data"
DAYS = {"jan": 31, "feb": 28, "mar": 31, "apr": 30, "may": 31, "jun": 30,
        "jul": 31, "aug": 31, "sep": 30, "oct": 31, "nov": 30, "dec": 31}
NAMES = {"jan": "January", "feb": "February", "mar": "March", "apr": "April", "may": "May", "jun": "June",
         "jul": "July", "aug": "August", "sep": "September", "oct": "October", "nov": "November",
         "dec": "December"}
MONTHS = list(DAYS)
SOURCE = ("INEC, live births in 2021 by month and district of residence, CC BY license, "
          "accessed December 27, 2026, "
          "<https://www.datosabiertos.gob.pa/dataset/nacimientovivos-en-la-republica-por-mes-ocurrencia-2021>")

# Step 1. Write your question and at least one limit.
QUESTION = "Which month had the most births per day in Panama in 2021?"
LIMIT = "It is a single year: it does not prove that December is always first, nor does it explain why."


def answer(valid):
    """Step 2. Copy your answer() function from 03_explore.py here."""
    births = valid[MONTHS].sum()
    daily = (births / pd.Series(DAYS)).round(1)
    return daily.rename(NAMES).sort_values(ascending=False)


def sentence(figures):
    """Step 3. A sentence that takes the name and the figure from the result."""
    return f"{figures.index[0]} came first, with {figures.iloc[0]} births per day."


def bars(figures):
    """Step 4. A bar chart made of text."""
    lines = []
    for name, value in figures.items():
        length = round(value / figures.max() * 30)
        lines.append(f"{name:<28}{'#' * length} {value}")
    return "\n".join(lines)


def load():
    """Already written. Separate the rows whose 12 months add up to the total from the rest."""
    table = pd.read_csv(DATA / "births_by_month.csv", dtype=str, keep_default_na=False)
    numbers = table[MONTHS + ["total"]].replace("-", "0").astype(int)
    table = table[["province", "district"]].join(numbers)
    matches = table[MONTHS].sum(axis=1) == table["total"]
    return table[matches], table[~matches]


def pending(figures):
    """Already written. Say which steps are still to do."""
    steps = []
    if "[" in QUESTION + LIMIT:
        steps.append("Step 1: write QUESTION and LIMIT")
    if figures is None:
        return steps + ["Step 2: copy your answer() function"]
    if not isinstance(figures, pd.Series):
        return steps + ["Step 2: answer() must return a series, with names and figures"]
    if sentence(figures) is None:
        steps.append("Step 3: write the sentence in sentence()")
    if "#" not in bars(figures):
        steps.append("Step 4: calculate the length of the bars in bars()")
    return steps


def build(valid, rejected, figures):
    """Already written. Put everything into a report that someone else can repeat."""
    ours = int(valid[MONTHS].sum().sum())
    published = int(pd.read_csv(DATA / "published_totals.csv")["births"].sum())
    return f"""# {QUESTION}

**Answer:** {sentence(figures)}

**Source:** {SOURCE}

```text
{bars(figures)}
```

## How to repeat it

1. Open a new copy of `04_report.py`.
2. Replace its `answer()` function with this one, run the file and compare the figures.

```python
{inspect.getsource(answer).strip()}
```

## How we checked it

- Our total: {ours} · Published total: {published} · Difference: {ours - published}
- Rows used: {len(valid)} · Rejected rows: {len(rejected)}

## What it does not prove

- {LIMIT}
"""


def main():
    valid, rejected = load()
    figures = answer(valid)
    steps = pending(figures)
    if steps:
        if isinstance(figures, pd.Series):
            print("Figures from answer():")
            print(figures.to_string())
        print("Still to do:")
        for step in steps:
            print("  ", step)
        return
    report = build(valid, rejected, figures)
    path = Path(__file__).with_suffix(".md")
    path.write_text(report, encoding="utf-8")
    print(report)
    print("Report saved in", path.name)


if __name__ == "__main__":
    main()
