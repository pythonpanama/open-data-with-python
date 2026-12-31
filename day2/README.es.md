# Día 2: herramientas nuevas y una pregunta propia

**Español** · [English](README.md) · [Volver al taller](../README.es.md)

El primer día, los participantes limpian y suman un archivo público solo con Python. En este segundo día repiten el análisis con [pandas](https://pandas.pydata.org/), encuentran un error en un código que termina sin avisos, responden una pregunta propia y comparten un informe que otra pareja puede repetir.

El día empieza con un puente de 15 minutos que repasa lo necesario, así que también se puede dar por separado.

> [!NOTE]
> Borrador v0.3, todavía sin pilotar: los tiempos son una estimación.

| Material | Para quién | Español | English |
| --- | --- | --- | --- |
| Plan de estudios | Todos | [Plan de estudios](es/PLAN_DE_ESTUDIOS.md) | [Curriculum](en/CURRICULUM.md) |
| Diapositivas | Todos | [PDF](es/DIAPOSITIVAS.pdf) · [fuente](es/DIAPOSITIVAS.md) | [PDF](en/SLIDES.pdf) · [source](en/SLIDES.md) |
| Hoja de trabajo | Participantes, impresa | [Hoja de trabajo](es/HOJA_DE_TRABAJO.md) | [Worksheet](en/WORKSHEET.md) |
| Ejercicios | Participantes | [es/exercises](es/exercises) | [en/exercises](en/exercises) |
| Guía de facilitación | Mentores: **empezar aquí** | [Guía de facilitación](es/GUIA_DE_FACILITACION.md) | [Facilitator guide](en/FACILITATOR_GUIDE.md) |
| Guion del expositor | Quien expone | [Guion del expositor](es/GUION_DEL_EXPOSITOR.md) | [Speaker script](en/SPEAKER_SCRIPT.md) |
| Soluciones | Mentores | [es/solutions](es/solutions) | [en/solutions](en/solutions) |

| Ejercicio | Bloque | Qué se practica |
| --- | --- | --- |
| `00_puente.py` | 1 | Sumar por grupos con un diccionario, sin pandas |
| `01_pandas.py` | 1 | El mismo análisis con pandas, en seis pasos |
| `02_review.py` | 2 | Encontrar un error que no avisa |
| `03_explore.py` | 3 | Probar qué significa un símbolo y responder una pregunta propia |
| `04_informe.py` | 4 | Armar un informe con cifras calculadas |

## Preparación

Hace falta Python 3.11 o posterior. Instala pandas **antes** del taller; después no se necesita conexión. Los comandos se ejecutan desde la carpeta `day2`:

```bash
cd day2
python -m pip install -r requirements.txt
python es/exercises/01_pandas.py
```

Cada ejercicio funciona tal como se entrega y dice qué paso falta. Si `python` no responde, prueba `py` en Windows o `python3` en macOS y Linux. También puedes abrir los archivos en IDLE y pulsar F5.

## Diapositivas

Están escritas en Markdown con [Marp](https://marp.app/), y los comentarios son notas para quien presenta. Para exportarlas de nuevo hacen falta [Node.js](https://nodejs.org/) y Chrome, Edge o Firefox:

```bash
npx @marp-team/marp-cli es/DIAPOSITIVAS.md --pdf -o es/DIAPOSITIVAS.pdf
npx @marp-team/marp-cli es/DIAPOSITIVAS.md -o diapositivas.html
```

En el archivo HTML, la tecla `p` abre la vista de presentador con las notas.

## Comprobar los materiales

```bash
python -m unittest discover -s tests
```

Las pruebas ejecutan todos los programas, comparan los resultados con los 66 498 nacimientos que publica la fuente, comprueban que cada bloque dure 90 minutos y vigilan que los dos idiomas digan lo mismo. Si cambias un idioma, cambia también el otro.

Los datos son del INEC, con licencia CC BY. Consulta [la fuente](data/FUENTE.md).
