# Curriculum: day 1

[Español](../es/plan-de-estudios.md) · **English** · [Back to the workshop](../README.md)

- **Length:** 6 hours of instruction in four 90-minute blocks, not counting breaks or lunch
- **Audience:** adults with little or no programming experience
- **Suggested group:** 30 participants, with at least one mentor for every 10
- **Language of instruction:** Spanish; the materials are also available in English
- **Needed:** a computer with [Python 3.11 or later](https://www.python.org/downloads/) and a text editor; no libraries to install

## Why this workshop

The [Python Developers Survey 2026](https://www.jetbrains.com/lp/python-developers-survey-2026/use-cases/), by the Python Software Foundation and JetBrains, gathered more than 15,000 responses from over 180 countries. Three results explain the design:

| Result | What the workshop does |
| --- | --- |
| Students make up 32% of respondents, up from 18% in 2024 | Starts from zero and requires no experience |
| 61% of professionals use Python mainly for data work, and 51% of professional data analysts have two years or less of Python experience | Teaches programming with a real data file |
| 47% of students use AI to learn about new tools, up from 35% in 2024 | Teaches how to check a result against its source, no matter who wrote the code |

The survey does not publish separate figures for Panama. The link between each result and the workshop is our own interpretation.

## Learning outcomes

By the end of the day, each participant will be able to:

1. **Describe** a public data file: who publishes it, under which license and what each column means.
2. **Read** a CSV file with Python and count its rows.
3. **Clean** texts that should be numbers and **log** rejected rows instead of silently deleting them.
4. **Group** the data and **compare** the result with the totals published by the source.
5. **Reproduce** someone else's analysis and **explain** what cannot be concluded.

## Schedule

| Time | Block | Python concepts | Evidence |
| --- | --- | --- | --- |
| 09:00–10:30 | **1. Read.** License, origin and columns; open the file | Variables, strings, lists, dictionaries, `for` | Column guide and an initial count of 83 rows |
| 10:45–12:15 | **2. Clean.** Numbers with commas, blanks and duplicates | Functions, `if`, `None`, sets | 80 accepted and 3 rejected rows, with the reason |
| 13:15–14:45 | **3. Group.** Totals by province, checked against the source | Accumulating in a dictionary, comparing, fixing | 0 differences and 66,498 births in total |
| 15:00–16:30 | **4. Conclude.** A question, a text chart and its limits | `max`, `sum`, string formatting | A conclusion that another pair could reproduce |

## Block 1. Read

**Question:** what is in this file, and may we use it?

- What open data is and what a Creative Commons Attribution license allows.
- A CSV file is text: rows, columns and a separator.
- Exercise: [01_read.py](exercises/01_read.py)
- **Check:** why is `2,840` a text and not a number?

## Block 2. Clean

**Question:** which rows cannot be used yet, and why?

- Write and test a small function before using it on the whole file.
- The difference between zero, empty and "not available".
- Exercise: [02_clean.py](exercises/02_clean.py)
- **Check:** accepted + rejected = read.

## Block 3. Group

**Question:** does our result match the source?

- Add up by province and compare with the published totals.
- Use the difference as a clue: 1,504 are missing in Coclé and 1,462 in Veraguas.
- Recover the totals by adding up the twelve months.
- Exercise: [03_group.py](exercises/03_group.py)
- **Check:** 0 differences.

## Block 4. Conclude

**Question:** what can we claim, and what can we not?

- Choose a province or comarca, add up each month and draw a text chart.
- Swap programs with another pair: they must get the same figures.
- Write a conclusion with the result, one limit and the source.
- Exercise: [04_conclude.py](exercises/04_conclude.py)
- **Check:** another pair ran the program and got the same result.

## Assessment

The [worksheet](worksheet.md) collects the evidence of each block. Mentors use the rubric in the [facilitator guide](facilitator-guide.md#rubric). There is no grade: it shows what needs more practice. Results are only reported as aggregate figures, without names.

## What comes next

- Repeat the analysis with another file from the [open data portal](https://www.datosabiertos.gob.pa/).
- Do the same with pandas on the [second day](../day2/README.md).
- Join the activities of [Python Panamá](https://pythonpanama.org/).
