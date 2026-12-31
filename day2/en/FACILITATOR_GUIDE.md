# Facilitator guide: day 2

Updated: December 30, 2026. Draft v0.3, not piloted: the times are an estimate. Write down the real ones.

With this guide, the [worksheet](WORKSHEET.md) and the [slides](SLIDES.md), someone who did not write the workshop should be able to teach it. The comments in the slides are reminders of the time and the essentials.

**If you are presenting, read the [speaker script](SPEAKER_SCRIPT.md) too:** it explains every slide and every exercise, with what to say, what to ask and what to answer.

**The idea of the day:** a result is not finished until it has been checked. If you must choose between moving on and checking, check.

## Before the day

- [ ] Ask each participant to install Python 3.11 or later and pandas, and to run `01_pandas.py`. They should see `Rows read: 83` and `Step 1: still to do`.
- [ ] Ask which editor they used on the first day. Any editor works. IDLE comes with Python: open the file and press F5.
- [ ] Copy this folder **without `solutions/`, this guide or the speaker script** to USB drives, one per mentor. The answers stay with the team.
- [ ] Add pandas to the drives for offline installation. On a computer with the same system and Python version, run `python -m pip download -r requirements.txt -d packages`. To install: `python -m pip install --no-index --find-links packages -r requirements.txt`.
- [ ] Do all the exercises and run `solutions/03_questions.py`: it has the answers to the question bank.
- [ ] Export the slides to a file that opens offline. The commands are in the [README](../README.md).
- [ ] Print one worksheet per person, and some in large print.
- [ ] Confirm who the Code of Conduct contact and the backup are.

**So that everyone can take part.** Project the code in large type and read it aloud. In each pair, one person can dictate while the other types. Answers can be written or spoken.

## Block 1. Repeat

| Time | Min | What to do | What you should see |
| --- | ---: | --- | --- |
| 09:00 | 10 | Welcome, Code of Conduct contact, pairs and initial self-assessment | Everyone filled in the "Start" column |
| 09:10 | 5 | Recall variable, function, loop and dictionary with the bridge slide | Someone explains what `.get(province, 0)` does |
| 09:15 | 15 | `00_bridge.py` in pairs | `Herrera 893`, `Los Santos 666`, `Panamá Oeste 3446` |
| 09:30 | 10 | Demo: table, column and filter. They predict before each line | They say `False`, `True`, `True` before it runs |
| 09:40 | 40 | `01_pandas.py`, one step at a time | Step 4 around 10:05; at the end, 66498 and 0 differences |
| 10:20 | 10 | Share: what was easier with pandas, and what was harder? | They name Coclé and Veraguas and know which rows were missing |

Demo code, to type live:

```python
import pandas as pd

table = pd.DataFrame({
    "province": ["Coclé", "Coclé", "Herrera"],
    "district": ["Aguadulce", "Antón", "Chitré"],
    "births": [640, 777, 719],
})
print(table["births"] > 700)
print(table[table["births"] > 700])
print(table.groupby("province")["births"].sum())
```

The filter keeps Antón and Chitré. The sums are Coclé 1417 and Herrera 719.

| If this happens | Ask or suggest |
| --- | --- |
| It says "still to do", but they wrote the line | Does the line start with `return`? |
| `object of type 'method' has no len()` | What is missing at the end of `drop_duplicates`? The parentheses |
| `Cells with a comma: got 12` | Is `.str` before `.replace`? Without it, pandas looks for cells that are only a comma |
| `Unable to parse string 'n/d'` | What should pandas do with what it cannot convert? `errors="coerce"` is missing |
| `Rejected rows: got 82` | That is the list of `True` and `False`. Where does it go in order to filter? |
| The differences are positive | Which one is subtracted from which? |
| They want to replace missing values with 0 | How would the reader know that a figure was missing? Save the question: it is block 2 |

**If you are running late.** At 09:30, show the solved bridge and move on. At 10:10, do steps 5 and 6 with the whole group on the screen. The minimum is step 4: seeing the two rejected rows.

**If they finish early.** In a copy, replace `.sum()` with `.count()` to find how many valid districts each province has. Chiriquí has 14. Veraguas shows 11 and Coclé 5: each one is missing its rejected district.

## Block 2. Review

Do not reveal that the error is in `to_number`. Finding it is the lesson.

| Time | Min | What to do | What you should see |
| --- | ---: | --- | --- |
| 10:45 | 10 | Run `02_review.py` without reading the code. Vote: do you believe it? | 63532 births, 0 rejected rows |
| 10:55 | 20 | Step 1: compare with the source | 1504 missing in Coclé and 1462 in Veraguas |
| 11:15 | 25 | Step 2: find the cause and fix it | 2 rejected rows: Penonomé and Santiago |
| 11:40 | 10 | Two pairs read their one-sentence explanation | "It turned 'we do not know' into 'none'" |
| 11:50 | 15 | Step 3: write the cases that would have caught it | `'n/d'` and `''` give `None` |
| 12:05 | 10 | Close: zero and missing, and the simulated suggestion on the slide | They reject `fillna(0)` and say why |

The cause is `return 0` in the `except`. The fix has two parts: return `None` and, in `add_up`, store the row in `rejected` and skip it:

```python
if births is None:
    rejected.append(row)
    continue
```

The total stays at 63532, but now the program says what is missing. The missing births are 2966.

| If this happens | Ask or suggest |
| --- | --- |
| They do not know where to start | Which provinces fail? Look for their rows in `births_practice.csv` |
| `unsupported operand type(s) for +: 'int' and 'NoneType'` | Good progress: the error is no longer silent. What should `add_up` do when it receives `None`? |
| They type 1504 and 1462 by hand | What if the file changes tomorrow? |
| An AI assistant gave them the solution | They explain every line they accepted and compare with the source. No personal data goes into the assistant |

**If you are running late.** Do step 3 out loud: "which two texts would you have tested?".

**If they finish early.** In `add_up`, change the key to `key = row["district"]`. Predict what happens. The total drops by 424 without any warning, to 63108: there is a Santa Fe district in Darién and another in Veraguas, and the second one is removed as if it were a repetition.

**Closing question:** would you have noticed without the published total?

## Block 3. Explore

| Time | Min | What to do | What you should see |
| --- | ---: | --- | --- |
| 13:15 | 5 | Back from lunch, swap the keyboard, recall the rule of the day | The other person types |
| 13:20 | 10 | Explain `-` with Pocrí, and total against per day | They propose adding up the 12 months |
| 13:30 | 25 | `03_explore.py`, steps 1 to 3 | 82 rows add up to their total; December, 194.5 per day |
| 13:55 | 5 | Present the bank and choose a question | Each pair wrote down its question |
| 14:00 | 35 | Step 4: write `answer()` | A list with names and figures |
| 14:35 | 10 | Two pairs share their answer; everyone writes a limit | Worksheet with question, figure and limit |

In this file, `-` does mean zero, and it can be proved: all 82 rows add up to their total. If `-` were 1, only 78 would. **The meaning of a symbol is checked, not assumed.**

December is first both ways: 6031 births and 194.5 per day. October is second by total, but November is second per day (191.6 against 190.7), because it has 30 days.

### Answers to the question bank

| Question | Answer | To discuss |
| --- | --- | --- |
| 1. Five districts with the most | Panamá 15591, San Miguelito 4008, Arraiján 3843, Colón 3832, La Chorrera 3446 | Do more births mean more births per person? The file does not include population |
| 2. Districts of Chiriquí | David 2200, Bugaba 1079, Barú 1004 and eleven more | For another province, change the name in the filter |
| 3. Santa Fe | Two answers: 424 in Veraguas and 377 in Darién | A name does not always identify a row |
| 4. Percentage by province | Panamá 31.5%, Panamá Oeste 12.9%, Chiriquí 11.7% | Rounded percentages may not add up to 100 |
| 5. First month in each province | December in 3 of 13; September and July in 2 | The first in the country is not the first everywhere |
| 6. Half of the births | 6 of 82 districts reach 50.5% | What changes when we count by district instead of by province? |

| If this happens | Ask or suggest |
| --- | --- |
| `Can only compare identically-labeled Series objects` | Did you add up columns or rows? `axis=1` is missing |
| `got 194.5483870967742` | It still needs rounding: `.round(1)` |
| The filtered table is empty | Is the name written the same way, with accents and capital letters? |
| The question asks for causes | "Why?" cannot be answered with this file. Which place, period and figure can? |
| They stop at Taboga, with 3 births | With such small figures, do not talk about patterns or try to find out who the people are |

**If you are running late.** At 13:55, project the solved steps for anyone who needs them. The minimum is one level 1 question.

**If they finish early.** Another question from a higher level. With a connection, they can look for a file on the [open data portal](https://www.datosabiertos.gob.pa/) and fill in the "To continue at home" table. It must not contain names, ID numbers or other personal data.

## Block 4. Share

| Time | Min | What to do | What you should see |
| --- | ---: | --- | --- |
| 15:00 | 5 | The five parts of a report | |
| 15:05 | 25 | `04_report.py` | `04_report.md` is created |
| 15:30 | 20 | Swap seats and repeat another pair's report | Same figures, or a list of what was missing |
| 15:50 | 10 | Go back and improve their own report | At least one improvement |
| 16:00 | 10 | Discuss: what was missing from the report you repeated? | |
| 16:10 | 10 | Final self-assessment, and rubric with the mentor | Everyone filled in the "End" column |
| 16:20 | 10 | What they take with them, next steps and goodbye | |

The program takes the figures from the result: nobody types them. If the data changes, the report changes too.

**How to repeat a report.** The other pair reads only `04_report.md`. They copy the original exercise from the USB drive under another name, such as `copy_1.py`, in the same folder; paste the `answer()` function from the report, and run it. The program shows the figures even if the other steps are missing. What they have to ask is what the report is missing.

Example, with `solutions/04_report.py`:

> **Which month had the most births per day in Panama in 2021?** December came first, with 194.5 births per day. Source: INEC, CC BY. The 82 rows add up to 66,498, the same as the published total, and none was rejected. It is a single year: it does not prove that December is always first, nor does it explain why.

| If this happens | Ask or suggest |
| --- | --- |
| `Step 2: answer() must return a series` | What did it return in `03_explore.py`? Copy it in full, up to the `return` |
| The sentence says "births per day", but the figure is something else | Read the sentence aloud. What does your number measure? |
| All the bars look the same | That is correct: the months are similar. Starting at zero avoids exaggerating the difference |
| The limit says "there may be errors" | Which specific question cannot be answered with this file? |

**If you are running late.** Dictate the lines for steps 3 and 4. Do not cut the exchange: it is the evidence for this block.

**If they finish early.** Add a second question in another copy, or repeat a third pair's report.

## If something fails

| Failure | What to do |
| --- | --- |
| No internet | Nothing changes. The whole day works with the files in the folder |
| Someone cannot install pandas | They work on their partner's computer. One per pair is enough. `00_bridge.py` and `02_review.py` do not use pandas |
| The power or the projector fails | Continue with the printed worksheet: the small table and the questions can be discussed on paper |
| A mentor is missing | A pair that has finished helps with questions, without touching anyone else's keyboard. Use the cuts in "If you are running late" |

## Rubric

| Criterion | Not yet | Achieved | Can teach it |
| --- | --- | --- | --- |
| Result | Does not match and the reason is unknown | Matches, or the difference is explained | Proposes another way to check it |
| Cleaning | Rows disappear without a record | Every rejected row has a reason | Explains the difference between zero and missing |
| Review | Trusts code because it runs | Finds and fixes the error | Writes the cases that would catch it |
| Report | Cannot be repeated | Another pair gets the same figures | States limits without being asked |

## After the day

Record only totals: attendance, pairs that reached 66,498, reports repeated, and self-assessment before and after. Do not collect names on the worksheets. Write down the real time of each block and which step stopped the most pairs: that is what will allow this guide to be improved.
