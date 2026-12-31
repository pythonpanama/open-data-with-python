# Facilitator guide

[Español](../es/guia-de-facilitacion.md) · **English** · [Back to the workshop](../README.md)

## Before the workshop

- [ ] One week ahead, send the instructions to install Python and download the repository.
- [ ] Bring the repository and the Python installer on USB drives in case the connection fails.
- [ ] Run `python -m unittest discover tests` on a computer at the venue.
- [ ] Print one [worksheet](worksheet.md) per person.
- [ ] Confirm who receives [Code of Conduct](https://pythonpanama.org/codigo-de-conducta) reports and who the backup is.
- [ ] Check power outlets, projector, wheelchair access and on-screen font size.
- [ ] Ask about accessibility and dietary needs at registration.

## Pace of each block

| Minutes | Activity |
| ---: | --- |
| 10 | Question of the block and review of the previous one |
| 20 | Explanation with live coding |
| 45 | Exercise in pairs; mentors walk around |
| 10 | Two pairs show their result |
| 5 | Check and wrap-up |

In block 4, use 25 minutes for the program and 20 for another pair to reproduce it.

**Pairs:** one person types and the other verifies. They switch roles in every block.

## Where people get stuck

| Block | What happens | What to ask |
| --- | --- | --- |
| All | `No such file or directory` | Which folder did you run the command from? |
| 1 | The count is 0 or nothing is printed | Is the line inside the `for`? Look at the indentation |
| 2 | Too many rejected rows: large districts such as Changuinola | What does your function do with `"2,840"`? Test it on its own |
| 2 | The duplicate row is still there | Do you look up the key before or after adding it to `seen`? |
| 3 | Everything is 0 | Did you store the sum in the dictionary? |
| 3 | Coclé and Veraguas do not match | That is expected. Which rows did you reject in block 2? |
| 4 | "Panamá has more births, so people there have more children" | How many people live in each province? Is that in the file? |

Anyone who does not finish a block runs the matching solution and continues with the group. Anyone who finishes early can try another province, sort the results or look for another file on the portal.

## AI assistants

Participants may use them to ask for an explanation. Before accepting code, the pair must be able to say what each line does and check it against the published totals.

## Rubric

A mentor fills it in for each pair, without names.

| Criterion | Not yet | With help | On their own |
| --- | --- | --- | --- |
| Reads the file and explains its columns | | | |
| Converts the texts and explains each rejection | | | |
| Compares with the source and finds the cause of the differences | | | |
| Another pair reproduces their result | | | |
| States a valid limit of the data | | | |

## After the workshop

Only aggregate figures are reported: attendees, pairs that reached 0 differences, pairs whose analysis was reproduced, and answers to the first and last checklists. The sheets are destroyed after counting.
