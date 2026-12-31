---
marp: true
theme: default
paginate: true
size: 16:9
lang: en
title: Open Data with Python
style: |
  section { font-family: "Helvetica Neue", Arial, sans-serif; font-size: 30px; color: #1f2d3a; padding: 56px 72px; }
  h1 { color: #23527c; font-size: 46px; }
  h2 { color: #23527c; }
  code { background: #eef2f6; }
  pre { font-size: 25px; background: #f4f6f8; }
  a { color: #23527c; }
  table { font-size: 27px; }
  section.block { background: #23527c; color: #ffffff; justify-content: center; }
  section.block h1 { color: #ffffff; font-size: 60px; }
  section.block p { color: #dfe8f1; font-size: 34px; }
---

<!-- _class: block -->
<!-- _paginate: false -->

# Open Data with Python

Day 1 · Python Panamá

---

# Today you will answer a question with real data

How many babies were born in each province of Panama in 2021, and in which month were most of them born?

The number is not the only thing that matters: you must also **be able to show that it is right**.

<!-- Ask who has used public data before. Avoid long introductions. -->

---

# The day

| Time | Block | By the end you have… |
| --- | --- | --- |
| 09:00 | 1. Read | a column guide and a count |
| 10:45 | 2. Clean | usable data and a list of rejections |
| 13:15 | 3. Group | totals that match the source |
| 15:00 | 4. Conclude | an analysis that another pair repeated |

---

# How we work

- In pairs: one person types and the other verifies. Switch in every block.
- Asking questions is part of the workshop. So is making mistakes.
- We follow the [Code of Conduct](https://pythonpanama.org/codigo-de-conducta). If something makes you uncomfortable, talk to the contact person.

<!-- Introduce the contact person and the backup by name. -->

---

<!-- _class: block -->

# 1. Read

What is in this file, and may we use it?

---

# Open data: three questions before you start

1. **Who publishes it?** INEC, on the open data portal.
2. **May we use it?** Yes: Creative Commons Attribution. We must credit the source.
3. **Is it about individuals?** No: it has counts by district.

---

# A CSV file is text

```text
provincia;distrito;total;enero;febrero
Bocas del Toro;Changuinola;2,840;213;173
Bocas del Toro;Chiriquí Grande;453;32;24
```

Each line is a row. Here the separator is `;`.

---

# Python keeps each row as a dictionary

```python
row = {"distrito": "Changuinola", "total": "2,840"}

print(row["distrito"])     # Changuinola
print(type(row["total"]))  # <class 'str'>
```

`for` repeats an action with every row:

```python
for row in rows:
    print(row["distrito"])
```

---

# Your turn · 45 minutes

```bash
python en/exercises/01_read.py
```

Complete the TODOs one by one and fill in part 1 of the worksheet.

**Check:** why is `2,840` a text and not a number?

<!-- The count must be 83. There are really 82 districts or comarcas: keep the surprise for block 2. -->

---

<!-- _class: block -->

# 2. Clean

Which rows cannot be used yet, and why?

---

# Not everything that looks like a number is one

| In the file | What it means | What we do |
| --- | --- | --- |
| `2,840` | two thousand eight hundred forty | remove the comma |
| `-` | zero cases | use 0 |
| `n/d` | not available | reject and log |
| *(empty)* | we do not know | reject and log |

**Empty is not zero.**

---

# A small function that can be tested

```python
def to_number(text):
    clean = text.strip().replace(",", "")
    if clean == "-":
        return 0
    if clean.isdigit():
        return int(clean)
    return None
```

Test it on its own before using it on the whole file.

---

# Finding duplicates with a set

```python
seen = set()

for row in rows:
    key = (row["provincia"], row["distrito"])
    if key in seen:
        print("Duplicate:", key)
    seen.add(key)
```

First look it up, then add it.

---

# Your turn · 45 minutes

```bash
python en/exercises/02_clean.py
```

**Rule:** nothing is deleted silently. Every rejection has a reason.

**Check:** accepted + rejected = read

<!-- 80 + 3 = 83. Rejected: Changuinola duplicate, Penonomé n/d, Santiago empty. -->

---

<!-- _class: block -->

# 3. Group

Does our result match the source?

---

# Adding up by province

```python
totals = {}

for row in rows:
    province = row["provincia"]
    totals[province] = totals.get(province, 0) + int(row["total"])
```

It is the same pattern you used to count in block 1.

---

# A difference is a clue

| Province | Calculated | Published | Missing |
| --- | ---: | ---: | ---: |
| Coclé | 2205 | 3709 | 1504 |
| Veraguas | 2390 | 3852 | 1462 |

Which rows did you reject in those provinces? Is there another way to find their total?

<!-- Wait for answers. The key: the twelve months are complete and add up to the total. -->

---

# Your turn · 45 minutes

```bash
python en/exercises/03_group.py
```

**Goal:** 0 differences and 66,498 births in the whole country.

Write down on the worksheet how you recovered the totals.

---

<!-- _class: block -->

# 4. Conclude

What can we claim, and what can we not?

---

# A good conclusion has three parts

1. **The result, with its figures.** "In 2021, Chiriquí recorded 7,760 births, 11.7% of the country."
2. **A limit.** "These are counts, not rates."
3. **The source.** "INEC, Vital Statistics 2021, CC BY."

---

# What can we not claim?

- "People in Panamá have more children than in Darién." **The population is missing.**
- "Births are going down." **It is a single year.**
- "More babies are always born in December." **It is a single year.**

---

# Your turn · 25 + 20 minutes

```bash
python en/exercises/04_conclude.py
```

1. Choose another province or comarca and write your conclusion.
2. Swap programs with another pair: do they get the same figures?
3. Fix what they point out.

---

# What you did today

- You read a public file and checked its license.
- You cleaned the data without losing a single row.
- You showed that your total matches the published one.
- Someone else repeated your analysis.

**That is an analysis that can be checked.**

---

# What comes next

- Another file: [datosabiertos.gob.pa](https://www.datosabiertos.gob.pa/)
- The same analysis with [pandas](https://pandas.pydata.org/docs/getting_started/index.html)
- The community: [pythonpanama.org](https://pythonpanama.org/)

Go back to the list at the start of your worksheet: what can you tick now?

<small>Data: INEC, CC BY. Materials: Python Panamá, CC BY 4.0.</small>
