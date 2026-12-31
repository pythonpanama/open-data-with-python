---
marp: true
lang: en
paginate: true
footer: "Python Panamá · Open Data with Python · Day 2"
style: |
  section { font-family: "Segoe UI", Arial, sans-serif; font-size: 32px; color: #1f2933; background: #ffffff; padding: 52px 72px; place-content: start normal; }
  h1, h2 { color: #1e415e; }
  h1 { font-size: 60px; }
  h2 { font-size: 42px; border-bottom: 3px solid #306998; padding-bottom: 8px; }
  a { color: #306998; }
  code { background: #eef2f6; color: #1f2933; }
  pre { background: #f5f7fa; border: 1px solid #cbd5e0; border-left: 6px solid #306998; font-size: 25px; }
  pre code { background: transparent; }
  table { font-size: 29px; }
  th { background: #1e415e; color: #ffffff; }
  td { background: #ffffff; }
  blockquote { border-left: 6px solid #306998; color: #1f2933; }
  footer, section::after { color: #52606d; font-size: 16px; }
  section.lead { background: #1e415e; place-content: center normal; }
  section.lead h1, section.lead h2, section.lead p { color: #ffffff; border: none; }
  section.lead footer, section.lead::after { color: #e4e7eb; }
---

<!-- _class: lead -->

# Open Data with Python

## Day 2: new tools and a question of your own

Python Panamá

<!-- 09:00, 10 min. Welcome people while they sit in pairs. Introduce the Code of Conduct contact and the backup. -->

---

## Today

1. **Repeat** a sum by groups, first with plain Python and then with pandas
2. **Review** code that runs but is wrong
3. **Explore** a question of your own
4. **Share** a report that someone else can repeat

> A result is not finished until it has been checked.

<!-- Read the rule aloud: it comes back in all four blocks. -->

---

## Working together

- In pairs: one person types, the other reads and asks. Swap at every break
- Questions are welcome at any time
- The Code of Conduct applies: meet the contact person and the backup
- No names or personal data in exercises or reports

**Now:** fill in the "Start" column of the worksheet.

<!-- Two minutes for the self-assessment. It is anonymous. -->

---

<!-- _class: lead -->

## 1. Repeat

From a dictionary to pandas

<!-- 09:10. The same sum twice: with what they already know and with a new tool. -->

---

## Bridge: sum by groups with plain Python

```python
totals = {}
for province, district, births in rows:
    totals[province] = totals.get(province, 0) + to_number(births)
```

| Next row | `totals` becomes |
| --- | --- |
| Herrera, 719 | `{"Herrera": 719}` |
| Los Santos, 320 | `{"Herrera": 719, "Los Santos": 320}` |
| Herrera, 174 | `{"Herrera": 893, "Los Santos": 320}` |

What does `.get(province, 0)` do the first time?

<!-- 09:10, 5 min. Go through the table row by row. Answer: if the province is not there yet, it starts at 0. -->

---

## Your turn: `00_bridge.py`

1. Step 1: turn `"3,446"` into a number
2. Step 2: add up in the dictionary
3. Run it after every change: the program says what is missing

**Goal:** Herrera 893, Los Santos 666, Panamá Oeste 3446

**Time:** 15 minutes

<!-- 09:15, 15 min. If it says "still to do" and they have written the line: does it start with return? At 09:30 show the solution and move on. -->

---

## In pandas, data is a table

| | province | district | births |
| --- | --- | --- | ---: |
| 0 | Coclé | Aguadulce | 640 |
| 1 | Coclé | Antón | 777 |
| 2 | Herrera | Chitré | 719 |

Take a **column** by its name: `table["births"]`

Panama is divided into provinces and *comarcas*, Indigenous regions. Most of them have districts.

<!-- 09:30, 10 min for this slide and the next two. Type the table live; the code is in the guide. -->

---

## A filter is two ideas

**1. Ask** every row: the answer is true or false

```python
table["births"] > 700      # False, True, True
```

**2. Keep** the true ones: put the question inside brackets

```python
table[table["births"] > 700]      # Antón and Chitré
```

<!-- Ask for a prediction out loud before running each line. -->

---

## From a dictionary to pandas

```python
# With a dictionary
totals[province] = totals.get(province, 0) + births

# With pandas
table.groupby("province")["births"].sum()
```

The idea is the same: gather the rows of each province and add them up.

In the small table: Coclé 1417, Herrera 719.

<!-- 09:37, 3 min. Ask them to predict Coclé: 640 + 777. groupby gathers, ["births"] chooses and .sum() adds up. -->

---

## Text is not a number

```python
pd.to_numeric(text, errors="coerce")
```

| Text | Without the comma | Result |
| --- | --- | --- |
| `1,504` | `1504` | 1504 |
| `n/d` | `n/d` | `NaN`: missing |
| *(empty)* | *(empty)* | `NaN`: missing |

`coerce` marks what it cannot convert. **Recording it is up to you.**

<!-- 09:40, 3 min, within the time for the exercise. If they suggest using zero, save the question for block 2. -->

---

## Your turn: `01_pandas.py`

1. Remove repeated rows
2. Remove the commas
3. Convert to numbers
4. Find the rejected rows
5. Add up by province
6. Compare with the published totals

**Goal:** 66,498 births and 0 provinces with differences

**40 minutes.** One step, one run.

<!-- 09:40, 40 min. Expect step 4 around 10:05. At 10:10, if needed, solve steps 5 and 6 with the whole group. At 10:20, share. -->

---

<!-- _class: lead -->

## 2. Review

Finishing does not mean being right

<!-- 10:45. Swap the keyboard. -->

---

## Do you believe this program?

```text
Total births: 63532
Rejected rows: 0
```

It finished without errors or warnings.

**Vote:** would you use this figure in a report?

<!-- 10:45, 10 min. Run the program and ask for a show of hands before moving to the next slide. Do not say where the error is. -->

---

## Your turn: `02_review.py`

The source published **66,498**. The program says 63,532.

1. **Compare** with the source: which provinces are missing births?
2. **Find** the line that loses them, and fix it
3. **Write** the cases that would have caught it

Prepare one sentence that explains the error.

**60 minutes**, with a break to compare explanations

<!-- 10:55 step 1, 20 min. 11:15 step 2, 25 min. 11:40 two pairs read their sentence, 10 min. 11:50 step 3, 15 min. -->

---

## Zero is not the same as missing

| The code returns | The reader understands |
| --- | --- |
| `0` | There were no births |
| `None` or `NaN` | We do not know how many there were |

The total is still incomplete, but now **the program says so**.

<!-- 12:05, 10 min for this slide and the next. Ask: would you have noticed without the published total? -->

---

## Would you accept this suggestion?

**Simulated** answer from an AI assistant:

> "To avoid problems with missing data, use:"

```python
births = pd.to_numeric(text, errors="coerce").fillna(0)
```

Before accepting code, wherever it comes from: **explain every line and compare with the source.**

<!-- It is the same error as in this block: fillna(0) turns "we do not know" into "none". This is a prepared example, not a real answer. -->

---

<!-- _class: lead -->

## 3. Explore

From an odd symbol to a question of your own

<!-- 13:15, 5 min. Swap the keyboard and recall the rule of the day. -->

---

## What does `-` mean in this file?

| district | total | jan … apr | may | jun … dec |
| --- | ---: | ---: | :---: | ---: |
| Pocrí | 25 | 8 | `-` | 17 |

Zero or missing? How would you prove it with what is in the row?

<!-- 13:20, 10 min for this slide and the next two. Let them propose the test before moving on. -->

---

## Add up and compare

8 + 17 = 25. The other months already make up the total, so here `-` means **zero**.

In another file it could mean something else.

**The meaning of a symbol is checked, not assumed.**

<!-- 13:24, 2 min. There are no births left for May. The exercise runs the same test on all 82 rows. -->

---

## Counting per day

| Month | Births | Days | Per day |
| --- | ---: | ---: | ---: |
| October | 5913 | 31 | 190.7 |
| November | 5749 | 30 | 191.6 |

Which one comes first? It depends on what you count.

A month with more days has more chances to add up.

<!-- 13:26, 4 min. October wins by total; November, per day. We have to say what was counted. -->

---

## Your turn: `03_explore.py`, steps 1 to 3

1. Replace `-` with `0`
2. Mark the rows whose 12 months add up to the total: `axis=1` adds up each row
3. Divide by the days of the month

**Goal:** 82 rows add up to their total; December, 194.5 per day

**Time:** 25 minutes

<!-- 13:30, 25 min. At 13:55 project the solved steps for anyone who needs them. -->

---

## A question the data can answer

- Names a place, a period and a figure
- Can be checked against a published total
- Does not ask for causes that are not in the file

| Instead of… | Ask… |
| --- | --- |
| Why were there more births? | Which month had the most per day? |
| Where is life better? | Which districts had the most births? |

<!-- 13:55, 3 min. The file says how many, not why. Causes need other data. -->

---

## Your turn: step 4

Choose a question from the bank in the worksheet and write `answer()`.

- **Level 1:** sort and filter
- **Level 2:** group, and distrust a name
- **Level 3:** combine several steps

Write down the answer and **something the data do not prove**.

**Time:** 35 minutes

<!-- 13:55 choose, 5 min. 14:00 code, 35 min. 14:35 two pairs share their answer, 10 min. -->

---

<!-- _class: lead -->

## 4. Share

If someone else cannot repeat it, it is not finished

<!-- 15:00, 1 min. Someone else should be able to repeat it without asking them anything. -->

---

## A short report

1. Question and answer, with a figure
2. Source, link and license
3. Steps to repeat it
4. How it was checked and what was rejected
5. What it does not prove

In `04_report.py`, the figures come from the calculation: **nobody types them**.

**Time:** 25 minutes

<!-- 15:00 explain, 5 min. 15:05 code, 25 min. The report is saved in 04_report.md. -->

---

## Repeat another pair's report

1. Swap seats and open only their `04_report.md`
2. Follow the steps in a new copy, without asking for help
3. Compare the figures and write down what was missing

**20 minutes.** Then 10 to improve your own.

<!-- 15:30 repeat, 20 min. 15:50 improve, 10 min. 16:00 discuss, 10 min. -->

---

## Before we leave

- Fill in the "End" column of the worksheet
- What would you check now that you would have accepted before?

<!-- 16:10, 10 min. Mentors complete the rubric with each pair. -->

---

## What you take with you

- A report with its code, already repeated by another pair
- A habit: compare with the source
- A table to start with another file: "To continue at home"
- An invitation to Python Panamá meetups and PyCafés

Data: INEC, births in 2021, CC BY

<!-- 16:20, 10 min. Next steps and goodbye. -->
