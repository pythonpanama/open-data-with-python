# Data

[Español](README.es.md) · **English** · [Back to the workshop](../README.md)

## Source

- **Dataset:** [live births in Panama by month of occurrence, by province, indigenous comarca and district of residence, 2021](https://www.datosabiertos.gob.pa/dataset/nacimientovivos-en-la-republica-por-mes-ocurrencia-2021)
- **Publisher:** INEC, Office of the Comptroller General of the Republic of Panama
- **License:** Creative Commons Attribution, as stated on the portal
- **Downloaded:** December 25, 2026
- **Personal information:** none; the file only has counts by district

## Files

| File | Rows | What it is |
| --- | ---: | --- |
| [original/inec-hechos-vitales-nacimientos-mes.csv](original/inec-hechos-vitales-nacimientos-mes.csv) | — | The file as downloaded, unchanged |
| [nacimientos_2021.csv](nacimientos_2021.csv) | 82 | One row per district, same values |
| [nacimientos_2021_practica.csv](nacimientos_2021_practica.csv) | 83 | The file used in the exercises, with planted errors |
| [totales_publicados.csv](totales_publicados.csv) | 14 | Province totals and country total, as published |

The last three are created by [prepare_data.py](../scripts/prepare_data.py). It converts the text to UTF-8, removes blank lines and repeated page headers, and adds the province to each district row.

## Columns

| Column | Meaning |
| --- | --- |
| `provincia` | Province or indigenous comarca of residence |
| `distrito` | District of residence |
| `total` | Births in 2021 |
| `enero` … `diciembre` | Births in each month, January to December |

The separator is a semicolon, and thousands use a comma (`2,840`). A dash (`-`) stands for zero: with that reading, the twelve months of every district add up to its total.

## Planted errors

Only in the practice file, so that participants have something to find:

1. The row for Changuinola appears twice.
2. The total for Penonomé says `n/d` (not available).
3. The total for Santiago is empty.
4. David has extra spaces around its name.

The monthly values were not touched, so the two missing totals can be recovered.

## Limits

- These are counts, not rates. Comparing provinces fairly requires their population.
- They cover a single year, so they do not show a trend.
- Kuna Yala is published without districts. We keep the spelling used in the source.
