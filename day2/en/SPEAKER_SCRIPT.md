# Speaker script: day 2

Updated: December 30, 2026. Draft v0.3, not piloted: the times are an estimate.

This script goes with each of the 28 [slides](SLIDES.md), in the same order and with the same number. It explains what is being taught, suggests what to say and gives the answers. The [facilitator guide](FACILITATOR_GUIDE.md) has a different job: preparing the day, helping the pairs and deciding what to cut if you are running late.

> [!CAUTION]
> It contains the answers to the exercises. It is only for the team: do not copy it to the participants' USB drives.

## How to use this script

| Part | What it is for |
| --- | --- |
| **What you are teaching** | The idea, explained to you. Read it before the workshop, not aloud |
| **Say** | Suggested text. Use your own words: the idea matters, not the exact sentence |
| **Ask** | Ask the question and wait about ten seconds in silence. The answer comes after it |
| **Do** | What you type, show or point at |
| **If they ask** | Likely questions, with a short answer |
| **Move on** | The sentence that links one slide to the next |

If you do not know an answer, say so: "I don't know; let's see how we could check." That is exactly what this day teaches.

### The story of the day

The whole day tells a single story. If you get lost, come back to it:

1. **Repeat.** We add up the births of 2021 by province. The total does not match the published one, and we find out why: two figures are missing.
2. **Review.** Another program does the same sum, fails in the same way and says nothing. We learn to distrust a result that "looks fine".
3. **Explore.** With the complete file, we prove what a symbol means and answer a question of our own.
4. **Share.** We write the answer so that someone else can repeat it.

### Words you will use

| Word | How to explain it in one sentence |
| --- | --- |
| Open data | Data that anyone can use and share, under a license that allows it |
| Variable | A name for a value we want to use later |
| Function | Steps with a name: it receives something and, with `return`, gives back a result |
| Loop | Repeating the same steps with each item in a list |
| Dictionary | Pairs of key and value: you look up the province and find its total |
| pandas | A Python library for working with tables |
| Table or `DataFrame` | Rows and columns, like a spreadsheet |
| Series | A single column, with a label on each row |
| `NaN` | The pandas mark for "a number is missing here" |
| Rejected row | A row we could not use and that we wrote down |

## Block 1. Repeat (09:00–10:30)

### 1. Open Data with Python

**09:00 · 2 min.** Leave it on the screen while people sit down.

**Say:**

> Good morning, and welcome to the second day. Today we will work with real data: the births registered in Panama in 2021, published by the National Institute of Statistics and Census. You do not need to remember everything from the first day: we start with a review. Please sit in pairs, with one computer per pair.

**Do.** Introduce yourself, the Code of Conduct contact and the backup. Ask them to stand up so that everyone can recognize them.

### 2. Today

**09:02 · 3 min.**

**What you are teaching.** The habit that gives the day its meaning: checking. pandas is the tool; checking is the lesson.

**Say:**

> The day has four parts. First we repeat a sum. Then we review a program that finishes without errors but is wrong. In the afternoon, each pair answers a question of its own and, at the end, shares it. The same rule applies to all four: a result is not finished until it has been checked.

**Ask.** "Has a spreadsheet ever given you a number that turned out to be wrong?" Listen to one or two short stories, without names of people or companies.

### 3. Working together

**09:05 · 5 min.**

**What you are teaching.** How to work in pairs. The person typing takes care of the current line; the person reading thinks about what comes next and spots errors. Both of them are programming.

**Say:**

> One person types and the other reads, asks and suggests. Swap at every break. If something is unclear, ask right then: someone else almost certainly has the same question. Now, each of you fills in the "Start" column of the worksheet. It is anonymous and it is not an exam: it is there so you can see how far you have come.

**Do.** Give them two minutes for the self-assessment. Meanwhile, look for anyone without a partner.

### 4. 1. Repeat

**09:10 · a few seconds.** It is only a title slide.

**Say:**

> We are going to do the same sum twice: first with what you already know and then with a new tool. That way we can see what the tool does for us.

### 5. Bridge: sum by groups with plain Python

**09:10 · 5 min.**

**What you are teaching.** The accumulator: a dictionary that keeps one total per province. It is like having one envelope per province: a row arrives, you find its envelope and add the amount. If there is no envelope, you open one with zero.

```python
totals[province] = totals.get(province, 0) + to_number(births)
```

Read it from right to left. `totals.get(province, 0)` looks up what was already there and, if there is nothing, gives `0`. The new figure is added. The result is stored in `totals[province]`.

**Say:**

> Read the table with me. Herrera arrives with 719: there was nothing yet, so it starts at zero and becomes 719. Los Santos arrives with 320: it is also new. Then Herrera comes again, with 174.

**Ask.** "How much does Herrera have now?" → 893, because 719 + 174 = 893. "And what does `.get(province, 0)` do the first time?" → It gives 0, because the province is not there yet.

**If they ask.** "Why not write `totals[province]`?" → Because the first time that key does not exist, and Python stops with a `KeyError`.

### 6. Your turn: `00_bridge.py`

**09:15 · 15 min.** They work in pairs.

**Say:**

> Open `00_bridge.py`. Look for the word `TODO`: a line is missing there. Write the one for step 1, save and run. The program tells you whether the step is done or what it got. Do not write everything at once: one change, one run.

**The solution, explained.**

```python
return int(text.replace(",", ""))
```

`"3,446"` arrives in quotation marks: it is text, not a number. `.replace(",", "")` replaces the comma with nothing and leaves `"3446"`. `int(...)` turns that text into the number 3446. Step 2 is the line on the previous slide.

**Ask when they finish.** "Why do we have to remove the comma?" → `int("3,446")` fails: Python does not use a comma to separate thousands.

**Move on:**

> With five rows this works very well. The real file has every district in the country, and it has errors. For that we will use pandas.

### 7. In pandas, data is a table

**09:30 · 3 min.** The live demo starts here and covers slides 7, 8 and 9.

**What you are teaching.** That pandas works with the whole table. A table is a `DataFrame`; a single column is a series. The numbers on the left (0, 1, 2) are the index: the label of each row, not data.

**Do.** Type the small table; the code is in the guide, in block 1. Read it aloud as you type. Then type `print(table["births"])`.

**Say:**

> Think of a spreadsheet. It has columns with names and one row per district. If I want a column, I ask for it by name, in brackets and quotation marks.

**If they ask.** "What is `pd`?" → A nickname for pandas, defined in `import pandas as pd`. Almost everyone uses the same one.

### 8. A filter is two ideas

**09:33 · 4 min.**

**What you are teaching.** This is the hardest part of the block, so split it in two. First, the question is asked of all the rows at once and produces a list of `True` and `False`. Then that list goes inside the brackets, and pandas keeps the rows marked `True`.

**Ask before running.** "Aguadulce has 640, Antón 777 and Chitré 719. Which ones have more than 700?" → No, yes, yes: `False, True, True`.

**Say:**

> We have not removed any rows yet: we only asked a question. Now I put the question inside the brackets and tell pandas: keep the ones that said yes.

**If they ask.** "Why is `table` written twice?" → The inner one asks the question; the outer one is the table the rows are taken from.

### 9. From a dictionary to pandas

**09:37 · 3 min.**

**What you are teaching.** That `groupby` does the same as the bridge. It has three parts: `groupby("province")` gathers the rows of each province, `["births"]` chooses the column and `.sum()` adds it up.

**Say:**

> At the top is what you wrote a moment ago; at the bottom, the same thing with pandas. The envelopes are still there: now pandas opens them. That is why we started with the dictionary: so that this line does not look like magic.

**Ask before running.** "What should Coclé give?" → 640 + 777 = 1417. Herrera stays at 719, because it has only one row.

### 10. Text is not a number

**09:40 · 3 min.** This time comes out of the 40 minutes for the exercise.

**What you are teaching.** Real files mix numbers with text such as `n/d` (Spanish for "not available") or empty cells. By default, `pd.to_numeric` stops when it finds one. With `errors="coerce"` it carries on and puts `NaN` in its place.

**Say:**

> `n/d` is not a zero: someone is telling us that they do not have the figure. With `coerce`, pandas marks that place and carries on. But it does not warn us: finding out how many rows were marked, and which ones, is up to us.

**If they ask.** "What if I use zero?" → "Excellent question; save it for block 2." Do not answer it now: it is the next lesson.

### 11. Your turn: `01_pandas.py`

**09:43 · 37 min.** At 10:20, share for 10 minutes.

**Say:**

> This file was prepared for practice: it has a repeated row, commas and two missing figures. There are six steps, and each one is a single line. Write, run and read what the program answers before you continue.

**The solution, explained.**

| Step | Line | What it does and what you see |
| ---: | --- | --- |
| 1 | `table.drop_duplicates()` | Removes identical rows. 83 become 82: Arraiján was there twice |
| 2 | `rows["births"].str.replace(",", "")` | `.str` applies the change inside each text. 12 figures had a comma |
| 3 | `pd.to_numeric(text, errors="coerce")` | Converts to numbers. 2 cells are left with `NaN` |
| 4 | `rows[numbers.isna()]` | It is a filter like the one in the demo: the question is "is it missing?". Penonomé and Santiago appear |
| 5 | `valid.groupby("province")["births"].sum()` | Adds up by province. The total is 63532 |
| 6 | `calculated - published` | Subtracts province by province. Coclé gives -1504 and Veraguas, -1462 |

In step 6, pandas matches the provinces by name, not by position: it does not matter that the two lists are in a different order. The minus sign means that we are missing births.

At the end, the program looks up the two rejected rows in the original source, recovers them and reaches 66,498 with 0 differences. That part is already written: just explain what it does.

**Ask when sharing.** "What was easier with pandas, and what was harder?" Any honest answer is useful. "Why did Coclé and Veraguas not match?" → Because the figures for Penonomé and Santiago were missing.

**Move on:**

> This program told us that two rows were missing. After the break we will see one that does not. When you come back, swap the keyboard.

## Block 2. Review (10:45–12:15)

### 12. 2. Review

**10:45 · 1 min.**

**What you are teaching.** The difference between an error that stops the program and a silent one. The first is annoying, but it warns you. The second is more dangerous: it hands you a false figure as if nothing had happened.

**Say:**

> Did you swap the keyboard? A program that finishes is not necessarily right. Let's check.

### 13. Do you believe this program?

**10:46 · 9 min.**

**Do.** Run `02_review.py` and ask each pair to run it too, without reading the code. Ask for a show of hands and write the result where everyone can see it.

**Say:**

> The program finished. There are no red messages. It says 63532 births and zero rejected rows. Raise your hand: who would use this figure in a report? Who would not? Why?

**Ask.** "What would you need in order to decide?" → Something to compare with, such as the published total. If someone remembers that 63532 already came up in block 1, praise the observation and ask them to check it.

**Do not say** where the error is or that it has to do with zeros. Finding it is the lesson.

### 14. Your turn: `02_review.py`

**10:55 · 70 min.** That is 60 of work and a 10-minute break to compare at 11:40.

**Say:**

> The source published 66,498. There is a difference of almost three thousand births, and the program said nothing. First, find out which provinces are missing them. Then look for the line that loses them. Work like detectives: one clue at a time.

**The solution, explained.**

**Step 1 (10:55).** In `compare`, the calculated figure is subtracted from the published one. Result: 1504 in Coclé and 1462 in Veraguas. Here the numbers are positive because the question is how many are missing; in block 1 the subtraction went the other way.

```python
gap = int(row["births"]) - totals[row["province"]]
```

**Step 2 (11:15).** The error is in `to_number`. `try` attempts to convert the text; if it cannot, Python jumps to `except`. There the program returned `0`, and the sum went on as if nothing had happened. The fix has two parts. The first is to return `None`, which means "there is no value":

```python
except ValueError:
    return None
```

The second is for `add_up` to write that row down and not add it. `continue` means "go to the next row":

```python
if births is None:
    rejected.append(row)
    continue
```

The total does not change: it is still 63532. What changes is that the program now says what is missing. Be ready to explain this, because many pairs expect to see 66,498.

**Break to compare (11:40).** Two pairs read their sentence. A good answer: "It turned 'we do not know' into 'none'."

**Step 3 (11:50).** A test case is an input with the answer we expect. The original program only tested `"1,504"`, which works. What was missing was testing what can go wrong:

```python
CASES = {"1,504": 1504, "n/d": None, "": None}
```

**Hints, from smallest to largest.** Give only the one they need:

1. "Which provinces fail? Look for their rows in `births_practice.csv`."
2. "What is odd about Penonomé and Santiago?"
3. "What does `to_number("n/d")` return? Try it with a `print`."

**If they ask.** "Why don't we look up the figure and put it in?" → In block 1 we recovered it from the source. That is fine, as long as it is written down where it came from. Typing it by hand into the code is not.

### 15. Zero is not the same as missing

**12:05 · 5 min.**

**What you are teaching.** The central idea of the block. Zero is data: someone counted and there were none. Missing is the absence of data. If the two are confused, the total drops and nobody finds out.

**Say:**

> Imagine a broken thermometer. If I write down zero degrees, someone will think it was freezing. If I write "no reading", they will know that I do not know. It is the same with births.

**Ask.** "Would you have noticed without the published total?" → Almost certainly not. That is why it is worth always looking for a figure to compare with.

### 16. Would you accept this suggestion?

**12:10 · 5 min.**

**What you are teaching.** `fillna(0)` replaces every `NaN` with zero. It is the same error as in this block, written in one line that looks professional. Make it clear that the answer is **simulated**: the team prepared it, and it is not a criticism of any tool.

**Say:**

> An AI assistant can help a lot. But it does not know what a gap in your file means; you can find out. Would you accept this line? Talk to your partner for a minute.

**Ask.** "What would you reply to the assistant?" → For example: "A missing figure is not zero. Count the missing rows and show them to me."

**If they ask.** "Is `fillna(0)` always wrong?" → No. It is fine when you have checked that a gap means zero. After lunch we will see a similar case.

**Move on:**

> We are back at 13:15 with a mysterious symbol.

## Block 3. Explore (13:15–14:45)

### 17. 3. Explore

**13:15 · 5 min.**

**Say:**

> How was lunch? Swap the keyboard. Who can remind me of the rule of the day? A result is not finished until it has been checked. Now you get to choose the question.

### 18. What does `-` mean in this file?

**13:20 · 4 min.**

**What you are teaching.** In the morning, a zero was hiding a missing figure. Here the opposite may happen: an odd symbol may really be a zero. We do not decide by intuition: we look for proof.

**Say:**

> This is another file: the complete source, month by month. Pocrí is a small district in Los Santos. It had 25 births in the year, and in May there is a dash. Is it zero, or is it unknown? Do not guess: how would you prove it with what is in the row?

**Do.** Wait until they suggest adding up the months. If nobody says it, ask: "How are the months related to the total?"

### 19. Add up and compare

**13:24 · 2 min.**

**Say:**

> From January to April there were 8; from June to December, 17. That makes 25, which is the total for the year. There are no births left for May, so the dash means zero.

**What you are teaching.** One row is not enough for the whole file; that is why step 2 of the exercise runs the same test on all 82. There are 13 dashes, spread over four districts: Pocrí, Balboa, Chimán and Taboga.

**If they ask.** "What if the total is wrong too?" → Good question. That is why the province totals are also compared with the published ones. One check reduces the doubt; it does not remove it.

### 20. Counting per day

**13:26 · 4 min.**

**What you are teaching.** To compare periods of different lengths we need a common measure. It is like comparing prices per pound instead of per package.

**Ask.** "Which comes first, October or November?" → By total, October: 5913 against 5749. Per day, November: 191.6 against 190.7, because it has one day less.

**Say:**

> Both answers are correct, but they answer different questions. That is why the report has to say what was counted.

### 21. Your turn: `03_explore.py`, steps 1 to 3

**13:30 · 25 min.**

**Say:**

> The first three steps do to the whole file what we have just done with Pocrí. When you finish, you will have a checked table to answer your own question.

**The solution, explained.**

| Step | Line | What it does and what you see |
| ---: | --- | --- |
| 1 | `months.replace("-", "0")` | Replaces the dash with zero. 0 cells are left with a dash |
| 2 | `months.sum(axis=1) == total` | Adds up each row and compares it with its total. All 82 match |
| 3 | `(births / days).round(1)` | Divides each month by its days and keeps one decimal. December: 194.5 |

- **Why there is no `.str` here:** in block 1 we replaced a comma *inside* a text, such as `"1,504"`. Here we replace the *whole* cell, which contains only `-`.
- **What `axis=1` is:** `sum()` adds downwards and gives one total per column. With `axis=1` it adds sideways and gives one total per row. Show it with your hand on the projected table.
- **Why `==` and not `=`:** `=` stores a value; `==` asks whether two values are equal.

**Ask.** "What if the dash were 1?" → Only 78 rows would add up: exactly the four with dashes would fail.

### 22. A question the data can answer

**13:55 · 3 min.**

**What you are teaching.** How to turn curiosity into a question that can be answered: a place, a period and a figure. The file counts how many births there were; it does not say why.

**Say:**

> "Why were there more births in December?" is interesting, but this file does not know. "Which month had the most per day?" is something it can answer. Start with the question that can be answered; causes need other data.

**If they ask.** "Couldn't it be because of something that happened nine months earlier?" → That is an idea, not a result. With a single year and no other data, we cannot claim it. It is a good example of a limit for the worksheet.

### 23. Your turn: step 4

**13:58 · 47 min.** Two to choose, 35 to code from 14:00 and 10 to share from 14:35.

**Say:**

> The worksheet has six questions in three levels. Choose one that makes you curious, not the hardest one. Write the `answer()` function so that it returns names and figures. Then write down the answer and something these data do not prove.

**An example to explain on the screen.** It is question 1:

```python
return valid.set_index("district")["total"].sort_values(ascending=False).head(5)
```

Read it from left to right, one dot at a time: use the district as the label of each row, take the `total` column, sort from largest to smallest and keep the first five.

**What is new in the other questions**, in case they ask for help:

- **Question 3, Santa Fe:** two rows appear, 424 in Veraguas and 377 in Darién. They are two districts with the same name. Adding them would give a meaningless figure.
- **Question 4, percentages:** each part divided by the total, times 100.
- **Question 5, first month:** `idxmax(axis=1)` gives the name of the month with the highest figure in each row, and `value_counts()` counts how many times each month appears.
- **Question 6, half:** `cumsum()` keeps a running total: the first, the first plus the second, and so on. Just 6 districts are enough to pass 50%.

The complete code is in `solutions/03_questions.py`, and the answers are in the guide.

**When sharing (14:35).** Ask two pairs from different levels for their question, their figure and their limit. Always reply with: "How did you check it?"

**Move on:**

> Save your `answer()` function: after the break you will turn it into a report.

## Block 4. Share (15:00–16:30)

### 24. 4. Share

**15:00 · 1 min.**

**Say:**

> You already have an answer. Now someone else has to be able to trust it, and the best way is for them to repeat it without asking you anything.

### 25. A short report

**15:01 · 4 min to explain and 25 to code**, from 15:05.

**What you are teaching.** A reproducible analysis: the reader has the data, the steps and the code to get the same figures. The five parts answer five doubts the reader has: what did you find? Where does it come from? How do I repeat it? Why should I believe it? How far does it go?

**Say:**

> Nobody types the figures: they come from the calculation. If a figure is corrected tomorrow, we run it again and the report corrects itself. If we copied them by hand, sooner or later one of them would be out of date.

**The solution, explained.**

- **Step 1:** the question and the limit are written in quotation marks, in `QUESTION` and `LIMIT`.
- **Step 2:** copy the whole `answer()` function from `03_explore.py`.
- **Step 3:** the `f` before the quotation marks lets us put values inside a sentence, in curly braces. `figures.index[0]` is the first name and `figures.iloc[0]`, its figure. The words have to be adapted to the question:

```python
return f"{figures.index[0]} came first, with {figures.iloc[0]} births per day."
```

- **Step 4:** a simple proportion. The highest figure is 30 `#` signs long, and the others get their share:

```python
length = round(value / figures.max() * 30)
```

**If they ask.** "Why are the bars almost the same?" → Because the months are similar: per day, they go from 168.3 in March to 194.5 in December. The bars start at zero so as not to exaggerate the difference.

### 26. Repeat another pair's report

**15:30 · 40 min.** Repeat, 20; improve their own, 10 from 15:50; discuss, 10 from 16:00.

**What you are teaching.** That clarity is tested with readers. It is the most important evidence of the block: do not cut it.

**Say:**

> Swap seats. Read only the report, as if its authors were in another country. If you need to ask something, do not ask: write it down. That note is the best gift you can give the other pair. We are reviewing the report, not the people.

**Do.** Show once how to start: copy the original exercise under another name in the same folder, paste the `answer()` function from the report and run it.

**Ask in the discussion.** "What was missing from the report you repeated?" → Usually what was counted, the place or the year, or a specific limit.

### 27. Before we leave

**16:10 · 10 min.**

**Say:**

> Fill in the "End" column without looking too much at "Start". Then discuss with your partner: what would you check now that you would have accepted this morning?

**Do.** The mentors visit each pair with the rubric in the guide. Listen to two answers out loud.

### 28. What you take with you

**16:20 · 10 min.**

**Say:**

> This morning you added up with a dictionary. Now you have a report with public data that another pair has already repeated. If you keep only one thing, let it be this: before you believe a figure, find something to compare it with. The worksheet has a table to start at home with another file. And we hope to see you at the Python Panamá meetups. Thank you!

**Do.** Mention the source and the license: INEC, CC BY, which allows the data to be used as long as the publisher is credited. Thank the mentors and the venue. Collect the worksheets only if they have no names.

## To rehearse

1. Read **What you are teaching** for one block and explain it aloud to someone, without looking.
2. Type the 09:30 demo until you can do it without copying.
3. Solve the exercises before reading their explanation: that way you will know where people get stuck.
4. Time blocks 1 and 2, which are the tightest, and write down the real time.
