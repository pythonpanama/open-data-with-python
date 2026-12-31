# Open Data with Python

[Español](README.es.md) · **English**

A free, two-day, hands-on workshop by [Python Panamá](https://pythonpanama.org/) for adults who are new to programming. It has 12 hours of instruction and uses a real file of public statistics.

- **Day 1, plain Python:** read the file, clean it, add it up, check the result against the figures published by the source, and explain what the data cannot say.
- **[Day 2](day2/README.md), pandas:** repeat the analysis with a new tool, find an error that gives no warning, answer a question of your own, and write a report that someone else can repeat.

Everything needed to teach or follow the workshop is here, in Spanish and in English.

## Day 1

| Material | Español | English |
| --- | --- | --- |
| Curriculum and learning outcomes | [Plan de estudios](es/plan-de-estudios.md) | [Curriculum](en/curriculum.md) |
| Slides | [Diapositivas (PDF)](es/diapositivas.pdf) · [fuente](es/diapositivas.md) | [Slides (PDF)](en/slides.pdf) · [source](en/slides.md) |
| Worksheet to print | [Hoja de trabajo](es/hoja-de-trabajo.md) | [Worksheet](en/worksheet.md) |
| Exercises with TODOs | [es/ejercicios](es/ejercicios) | [en/exercises](en/exercises) |
| Solutions | [es/soluciones](es/soluciones) | [en/solutions](en/solutions) |
| Facilitator guide and rubric | [Guía de facilitación](es/guia-de-facilitacion.md) | [Facilitator guide](en/facilitator-guide.md) |
| Data, license and planted errors | [Datos](data/README.es.md) | [Data](data/README.md) |

The materials for the second day are in [day2](day2/README.md).

## Quick start

You need [Python 3.11 or later](https://www.python.org/downloads/) and nothing else for the first day: its exercises only use the standard library. The second day also uses pandas; see [how to install it](day2/README.md#set-up). Download this repository, open a terminal in its folder and run:

```bash
python en/exercises/01_read.py
```

On macOS and Linux the command may be `python3`. Once the files are downloaded, the workshop works without an internet connection.

To check all the materials:

```bash
python -m unittest discover tests
python -m pip install -r day2/requirements.txt
python -m unittest discover day2/tests
```

## The data

Births in Panama in 2021 by month, province and district, published by the National Institute of Statistics and Census (INEC) on the government's [open data portal](https://www.datosabiertos.gob.pa/) under a Creative Commons Attribution license. The file only has aggregated counts; there is no information about individuals. See [the data notes](data/README.md).

## Code of Conduct

Every participant, mentor and organizer follows the [Python Panamá Code of Conduct](https://pythonpanama.org/codigo-de-conducta), which includes how to report a problem.

## License

Code: [MIT](LICENSE). Texts, slides and worksheets: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Data: INEC, CC BY. You may reuse and adapt the workshop in your community if you credit the source.

Please do not add names, contact details, photos or assessment answers of participants to this repository.
