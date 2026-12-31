# Worksheet: day 2

Work in pairs. Swap the keyboard at every break. Do not write your name or personal data about anyone.

## Before starting

Rate each sentence from 1 (not yet) to 4 (I could teach it). Repeat at the end of the day.

| I can… | Start | End |
| --- | :---: | :---: |
| Analyze a file with pandas | | |
| Find an error in code that runs without warnings | | |
| Explain what my data cannot prove | | |

**Words in the file.** Place names are in Spanish: `province` includes Panama's provinces and its *comarcas*, Indigenous regions; `district` is a part of a province; `births` is live births; `total` is the total for the year; `jan` to `dec` are the months.

**Every program tells you** which step is missing. If it says "still to do" and you have written the line, check that it starts with `return`.

## 1. Repeat

**Bridge.** Complete `exercises/00_bridge.py`. What does `totals.get(province, 0)` do the first time a province appears? ______________________

**Predict before it runs.** With this small table:

| province | district | births |
| --- | --- | ---: |
| Coclé | Aguadulce | 640 |
| Coclé | Antón | 777 |
| Herrera | Chitré | 719 |

- `table["births"] > 700` → ______ ______ ______
- `table[table["births"] > 700]` → which rows remain? ______________________
- `table.groupby("province")["births"].sum()` → Coclé ______ Herrera ______

**With pandas.** Complete `exercises/01_pandas.py`, one step at a time, and run it after each one.

- Rows read: ______ Different rows: ______ Rejected rows: ______
- Which provinces do not match, and by how much? ______________________
- Total with the recovered rows: ______ Provinces with differences: ______

## 2. Review

Run `exercises/02_review.py`. **Before reading the code**, compare its total with the published one: 66,498.

- Births missing: ______ Rejected rows it reports: ______
- Step 1. Which provinces are missing births? ______________________
- Step 2. Which line causes the error? ______________________
- Our explanation in one sentence: ______________________
- Step 3. Which cases would have caught it? ______________________

After the fix, the total is still short. Why is that better than before? ______________________

## 3. Explore

Complete steps 1 to 3 of `exercises/03_explore.py`.

- Here `-` means: zero / missing. How did you prove it? ______________________
- Month with the most births: ______ Second by total: ______ Second per day: ______

**Step 4. Choose a question** and write `answer()`. All of them can be answered offline with the `valid` table.

| Level | Question | Hint |
| --- | --- | --- |
| 1 | **1.** Which five districts had the most births? | `valid.set_index("district")["total"].sort_values(ascending=False).head(5)` |
| 1 | **2.** Which districts of Chiriquí, or of a province you choose, had the most? | Filter first: `chosen = valid[valid["province"] == "Chiriquí"]`. Then do as in question 1, without `.head(5)` |
| 2 | **3.** How many births were there in Santa Fe? | Filter by `district`. Look at how many rows you get before answering |
| 2 | **4.** What percentage of births does each province have? | `groupby`, as in block 1. Divide by the sum, multiply by 100 and round |
| 3 | **5.** In how many provinces was each month the first in births per day? | `groupby("province")[MONTHS].sum()`, divide by `pd.Series(DAYS)` and continue with `.idxmax(axis=1)` and `.value_counts()` |
| 3 | **6.** How many districts, from largest to smallest, make up half of the births? | `.cumsum()` keeps a running total |

- Our question: ______________________
- Our answer, with a figure: ______________________
- Something these data do **not** prove: ______________________

## 4. Share

Complete `exercises/04_report.py`. It saves the report in `04_report.md`, in the same folder.

**Swap seats with another pair.** Open their `04_report.md`, follow the steps in a new copy and do not ask for help.

- [ ] We got the same figures.
- [ ] We found the source and the license.
- [ ] The conclusion does not go beyond the data.
- What was missing: ______________________

## pandas cheat sheet

| To… | Write |
| --- | --- |
| See the first rows | `table.head()` |
| Take a column | `table["births"]` |
| Filter rows | `table[table["births"] > 700]` |
| Add up by group | `table.groupby("province")["births"].sum()` |
| Sort from largest to smallest | `series.sort_values(ascending=False)` |
| Turn text into numbers | `pd.to_numeric(series, errors="coerce")` |
| Find the missing ones | `series.isna()` |

## To continue at home

Choose a file from the [open data portal](https://www.datosabiertos.gob.pa/) and answer before you program:

| | My file |
| --- | --- |
| Publisher, link and license | |
| What does one row represent? | |
| My question: a place, a period and a figure | |
| Total I can compare with the source | |
| Odd symbols, and how I will find out what they mean | |
