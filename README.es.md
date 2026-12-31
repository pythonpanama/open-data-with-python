# Datos abiertos con Python

**Español** · [English](README.md)

Taller gratuito y práctico de dos días, organizado por [Python Panamá](https://pythonpanama.org/), para personas adultas que empiezan a programar. Son 12 horas de clase con un archivo real de estadísticas públicas.

- **Día 1, solo con Python:** leer el archivo, limpiarlo, sumarlo, comprobar el resultado con las cifras que publicó la fuente y explicar qué no se puede saber con esos datos.
- **[Día 2](day2/README.es.md), con pandas:** repetir el análisis con una herramienta nueva, encontrar un error que no avisa, responder una pregunta propia y escribir un informe que otra persona pueda repetir.

Aquí está todo lo necesario para dar o seguir el taller, en español y en inglés.

## Día 1

| Material | Español | English |
| --- | --- | --- |
| Plan de estudios y resultados de aprendizaje | [Plan de estudios](es/plan-de-estudios.md) | [Curriculum](en/curriculum.md) |
| Diapositivas | [PDF](es/diapositivas.pdf) · [fuente](es/diapositivas.md) | [PDF](en/slides.pdf) · [source](en/slides.md) |
| Hoja de trabajo para imprimir | [Hoja de trabajo](es/hoja-de-trabajo.md) | [Worksheet](en/worksheet.md) |
| Ejercicios para completar | [es/ejercicios](es/ejercicios) | [en/exercises](en/exercises) |
| Soluciones | [es/soluciones](es/soluciones) | [en/solutions](en/solutions) |
| Guía de facilitación y rúbrica | [Guía de facilitación](es/guia-de-facilitacion.md) | [Facilitator guide](en/facilitator-guide.md) |
| Datos, licencia y errores agregados | [Datos](data/README.es.md) | [Data](data/README.md) |

Los materiales del segundo día están en [day2](day2/README.es.md).

## Cómo empezar

Para el primer día solo necesitas [Python 3.11 o posterior](https://www.python.org/downloads/): los ejercicios usan únicamente la biblioteca estándar. El segundo día usa también pandas; mira [cómo instalarlo](day2/README.es.md#preparación). Descarga este repositorio, abre una terminal en su carpeta y ejecuta:

```bash
python es/ejercicios/01_leer.py
```

En macOS y Linux, el comando puede ser `python3`. Con los archivos descargados, el taller funciona sin conexión a internet.

Para comprobar todos los materiales:

```bash
python -m unittest discover tests
python -m pip install -r day2/requirements.txt
python -m unittest discover day2/tests
```

## Los datos

Nacimientos en Panamá en 2021 por mes, provincia y distrito, publicados por el Instituto Nacional de Estadística y Censo (INEC) en el [portal de datos abiertos](https://www.datosabiertos.gob.pa/) del Gobierno, con licencia Creative Commons Atribución. El archivo solo tiene cantidades agregadas; no contiene información de personas. Consulta las [notas sobre los datos](data/README.es.md).

## Código de Conducta

Participantes, mentores y organizadores siguen el [Código de Conducta de Python Panamá](https://pythonpanama.org/codigo-de-conducta), que explica cómo reportar un problema.

## Licencia

Código: [MIT](LICENSE). Textos, diapositivas y hojas de trabajo: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Datos: INEC, CC BY. Puedes reutilizar y adaptar el taller en tu comunidad si citas la fuente.

No agregues a este repositorio nombres, contactos, fotos ni respuestas de evaluación de participantes.
