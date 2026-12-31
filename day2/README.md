# Day 2: new tools and a question of your own

[Español](README.es.md) · **English** · [Back to the workshop](../README.md)

On the first day, participants clean and add up a public file with plain Python. On this second day they repeat the analysis with [pandas](https://pandas.pydata.org/), find an error in code that runs without warnings, answer a question of their own and share a report that another pair can repeat.

The day starts with a 15-minute bridge that reviews what is needed, so it can also be taught on its own.

> [!NOTE]
> Draft v0.3, not piloted yet: the times are an estimate.

| Material | For | Español | English |
| --- | --- | --- | --- |
| Curriculum | Everyone | [Plan de estudios](es/PLAN_DE_ESTUDIOS.md) | [Curriculum](en/CURRICULUM.md) |
| Slides | Everyone | [PDF](es/DIAPOSITIVAS.pdf) · [fuente](es/DIAPOSITIVAS.md) | [PDF](en/SLIDES.pdf) · [source](en/SLIDES.md) |
| Worksheet | Participants, printed | [Hoja de trabajo](es/HOJA_DE_TRABAJO.md) | [Worksheet](en/WORKSHEET.md) |
| Exercises | Participants | [es/exercises](es/exercises) | [en/exercises](en/exercises) |
| Facilitator guide | Mentors: **start here** | [Guía de facilitación](es/GUIA_DE_FACILITACION.md) | [Facilitator guide](en/FACILITATOR_GUIDE.md) |
| Speaker script | Presenter | [Guion del expositor](es/GUION_DEL_EXPOSITOR.md) | [Speaker script](en/SPEAKER_SCRIPT.md) |
| Solutions | Mentors | [es/solutions](es/solutions) | [en/solutions](en/solutions) |

| Exercise | Block | What is practiced |
| --- | --- | --- |
| `00_bridge.py` | 1 | Adding up by groups with a dictionary, without pandas |
| `01_pandas.py` | 1 | The same analysis with pandas, in six steps |
| `02_review.py` | 2 | Finding an error that gives no warning |
| `03_explore.py` | 3 | Proving what a symbol means and answering your own question |
| `04_report.py` | 4 | Building a report with calculated figures |

## Set up

You need Python 3.11 or later. Install pandas **before** the workshop; after that, no connection is needed. Run the commands from the `day2` folder:

```bash
cd day2
python -m pip install -r requirements.txt
python en/exercises/01_pandas.py
```

Every exercise runs as delivered and says which step is missing. If `python` does not respond, try `py` on Windows or `python3` on macOS and Linux. You can also open the files in IDLE and press F5.

## Slides

They are written in Markdown with [Marp](https://marp.app/), and the comments are speaker notes. To export them again you need [Node.js](https://nodejs.org/) and Chrome, Edge or Firefox:

```bash
npx @marp-team/marp-cli en/SLIDES.md --pdf -o en/SLIDES.pdf
npx @marp-team/marp-cli en/SLIDES.md -o slides.html
```

In the HTML file, the `p` key opens the presenter view with the notes.

## Check the materials

```bash
python -m unittest discover -s tests
```

The tests run every program, compare the results with the 66,498 births published by the source, check that every block lasts 90 minutes and make sure that both languages say the same. If you change one language, change the other.

The data come from INEC under a CC BY license. See [the source](data/FUENTE.md).
