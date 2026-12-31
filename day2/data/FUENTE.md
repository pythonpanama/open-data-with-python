# Data source · Fuente de los datos

**Publisher · Publica:** Instituto Nacional de Estadística y Censo (INEC), Contraloría General de la República de Panamá
**Dataset · Conjunto de datos:** [Nacimientos vivos en la República, por mes de ocurrencia, según provincia, comarca indígena y distrito de residencia: año 2021](https://www.datosabiertos.gob.pa/dataset/nacimientovivos-en-la-republica-por-mes-ocurrencia-2021)
**License · Licencia:** Creative Commons Attribution (CC BY), as stated on the dataset page · según la página del conjunto de datos
**Accessed · Consulta:** 2026-12-27

| File · Archivo | English | Español |
| --- | --- | --- |
| `births_by_month.csv` | 82 rows, rearranged from the source as one row per district. `-` is kept as published and means zero | 82 filas, reordenadas desde la fuente con un distrito por fila. Se conserva `-` como se publicó: significa cero |
| `published_totals.csv` | The 13 published totals, by province and comarca. They add up to 66,498 | Los 13 totales publicados, por provincia y comarca. Suman 66 498 |
| `births_practice.csv` | **Changed for teaching.** Penonomé reads `n/d`, Santiago is empty and Arraiján is repeated. Do not cite it | **Modificado para practicar.** Penonomé dice `n/d`, Santiago está vacío y Arraiján se repite. No se debe citar |

Comarca Kuna Yala has no districts in the source, so its row says `(sin distrito)`. The source text lost its accents; district names were restored by hand. Every row, province and month was checked against the published totals.

La comarca Kuna Yala no tiene distritos en la fuente; por eso su fila dice `(sin distrito)`. El texto de la fuente llegó sin acentos y los nombres de los distritos se restauraron a mano. Cada fila, provincia y mes se comprobó con los totales publicados.
