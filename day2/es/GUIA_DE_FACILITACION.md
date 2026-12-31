# Guía de facilitación: día 2

Actualizado: 30 de diciembre de 2026. Borrador v0.3, sin pilotar: los tiempos son una estimación. Anota los reales.

Con esta guía, la [hoja de trabajo](HOJA_DE_TRABAJO.md) y las [diapositivas](DIAPOSITIVAS.md), alguien que no escribió el taller debería poder impartirlo. Los comentarios de las diapositivas recuerdan la hora y lo esencial.

**Si vas a exponer, lee también el [guion del expositor](GUION_DEL_EXPOSITOR.md):** explica cada diapositiva y cada ejercicio, con qué decir, qué preguntar y qué responder.

**La idea del día:** un resultado no está listo hasta que se comprueba. Si hay que elegir entre avanzar y comprobar, comprueben.

## Antes del día

- [ ] Pide a cada participante que instale Python 3.11 o posterior y pandas, y que ejecute `01_pandas.py`. Debe ver `Filas leídas: 83` y `Paso 1: falta por hacer`.
- [ ] Pregunta qué editor usaron el primer día. Sirve cualquiera. IDLE viene con Python: abrir el archivo y pulsar F5.
- [ ] Copia esta carpeta **sin `solutions/`, sin esta guía y sin el guion del expositor** en memorias USB, una por cada mentor. Las respuestas se quedan con el equipo.
- [ ] Añade pandas a las memorias para instalar sin conexión. En una computadora con el mismo sistema y la misma versión de Python, ejecuta `python -m pip download -r requirements.txt -d packages`. Para instalar: `python -m pip install --no-index --find-links packages -r requirements.txt`.
- [ ] Haz todos los ejercicios y ejecuta `solutions/03_preguntas.py`: son las respuestas del banco de preguntas.
- [ ] Exporta las diapositivas a un archivo que abra sin conexión. Los comandos están en el [README](../README.es.md).
- [ ] Imprime una hoja de trabajo por persona, y algunas en letra grande.
- [ ] Confirma quién es el contacto del Código de Conducta y quién su suplente.

**Para que todos puedan participar.** Proyecta el código en letra grande y léelo en voz alta. En cada pareja, una persona puede dictar y la otra teclear. Se puede responder por escrito o de palabra.

## Bloque 1. Repetir

| Hora | Min | Qué hacer | Qué se debe ver |
| --- | ---: | --- | --- |
| 09:00 | 10 | Bienvenida, contacto del Código de Conducta, parejas y autoevaluación inicial | Cada persona llenó la columna «Inicio» |
| 09:10 | 5 | Recordar variable, función, ciclo y diccionario con la diapositiva del puente | Alguien explica qué hace `.get(province, 0)` |
| 09:15 | 15 | `00_puente.py` en parejas | `Herrera 893`, `Los Santos 666`, `Panamá Oeste 3446` |
| 09:30 | 10 | Demostración: tabla, columna y filtro. Predicen antes de cada línea | Dicen `False`, `True`, `True` antes de ejecutar |
| 09:40 | 40 | `01_pandas.py`, un paso a la vez | Paso 4 hacia las 10:05; al final, 66498 y 0 diferencias |
| 10:20 | 10 | Puesta en común: ¿qué fue más fácil con pandas y qué más difícil? | Nombran Coclé y Veraguas y saben qué filas faltaban |

Código de la demostración, para teclear en vivo:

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

El filtro deja Antón y Chitré. Las sumas son Coclé 1417 y Herrera 719.

| Si pasa esto | Pregunta o sugiere |
| --- | --- |
| Dice «falta por hacer», pero ya escribieron la línea | ¿La línea empieza con `return`? |
| `object of type 'method' has no len()` | ¿Qué le falta al final a `drop_duplicates`? Los paréntesis |
| `Celdas con coma: salió 12` | ¿Está `.str` antes de `.replace`? Sin él, pandas busca celdas que sean solo una coma |
| `Unable to parse string 'n/d'` | ¿Qué debe hacer pandas con lo que no puede convertir? Falta `errors="coerce"` |
| `Filas rechazadas: salió 82` | Eso es la lista de `True` y `False`. ¿Dónde se pone para filtrar? |
| Las diferencias salen positivas | ¿Quién se resta de quién? |
| Quieren cambiar los faltantes por 0 | ¿Cómo sabría quien lee que faltaba una cifra? Guarda la pregunta: es el bloque 2 |

**Si van tarde.** A las 09:30, muestra el puente resuelto y sigue. A las 10:10, haz los pasos 5 y 6 con todo el grupo en la pantalla. Lo mínimo es el paso 4: ver las dos filas rechazadas.

**Si terminan antes.** Cambien `.sum()` por `.count()` en una copia para saber cuántos distritos válidos tiene cada provincia. Chiriquí tiene 14. Veraguas da 11 y Coclé, 5: a cada una le falta el distrito rechazado.

## Bloque 2. Revisar

No adelantes que el error está en `to_number`. Descubrirlo es la lección.

| Hora | Min | Qué hacer | Qué se debe ver |
| --- | ---: | --- | --- |
| 10:45 | 10 | Ejecuten `02_review.py` sin leer el código. Voten: ¿le creen? | 63532 nacimientos, 0 filas rechazadas |
| 10:55 | 20 | Paso 1: comparar con la fuente | Faltan 1504 en Coclé y 1462 en Veraguas |
| 11:15 | 25 | Paso 2: encontrar la causa y corregirla | 2 filas rechazadas: Penonomé y Santiago |
| 11:40 | 10 | Dos parejas leen su explicación de una frase | «Convertía "no sabemos" en "ninguno"» |
| 11:50 | 15 | Paso 3: escribir los casos que lo habrían detectado | `'n/d'` y `''` dan `None` |
| 12:05 | 10 | Cierre: cero y faltante, y la sugerencia simulada de la diapositiva | Rechazan `fillna(0)` y dicen por qué |

La causa es el `return 0` del `except`. La corrección tiene dos partes: devolver `None` y, en `add_up`, guardar la fila en `rejected` y saltarla:

```python
if births is None:
    rejected.append(row)
    continue
```

El total sigue en 63532, pero ahora el programa dice qué falta. Los nacimientos que faltan son 2966.

| Si pasa esto | Pregunta o sugiere |
| --- | --- |
| No saben por dónde empezar | ¿Qué provincias fallan? Busquen sus filas en `births_practice.csv` |
| `unsupported operand type(s) for +: 'int' and 'NoneType'` | Buen avance: el error dejó de ser silencioso. ¿Qué debe hacer `add_up` cuando recibe `None`? |
| Escriben 1504 y 1462 a mano | ¿Y si el archivo cambia mañana? |
| Un asistente de IA les dio la solución | Que expliquen cada línea que aceptaron y comparen con la fuente. No se le escriben datos personales |

**Si van tarde.** Haz el paso 3 de palabra: «¿qué dos textos habrían probado?».

**Si terminan antes.** En `add_up`, cambien la clave por `key = row["district"]`. Predigan qué pasa. El total baja 424 sin ningún aviso, a 63108: hay un distrito Santa Fe en Darién y otro en Veraguas, y el segundo se borra como si fuera una repetición.

**Pregunta de cierre:** ¿lo habrían notado sin el total publicado?

## Bloque 3. Explorar

| Hora | Min | Qué hacer | Qué se debe ver |
| --- | ---: | --- | --- |
| 13:15 | 5 | Volver del almuerzo, cambiar de teclado, recordar la regla del día | Teclea la otra persona |
| 13:20 | 10 | Explicar `-` con Pocrí, y la diferencia entre total y por día | Proponen sumar los 12 meses |
| 13:30 | 25 | `03_explore.py`, pasos 1 a 3 | 82 filas suman su total; diciembre, 194.5 por día |
| 13:55 | 5 | Presentar el banco y elegir una pregunta | Cada pareja anotó su pregunta |
| 14:00 | 35 | Paso 4: escribir `answer()` | Sale una lista con nombres y cifras |
| 14:35 | 10 | Dos parejas cuentan su respuesta; todas escriben un límite | Hoja con pregunta, cifra y límite |

En este archivo, `-` sí significa cero, y se puede probar: las 82 filas suman su total. Si `-` valiera 1, solo sumarían 78. **El significado de un símbolo se comprueba, no se supone.**

Diciembre es el primero de las dos formas: 6031 nacimientos y 194.5 por día. Octubre es segundo por total, pero noviembre lo es por día (191.6 frente a 190.7), porque tiene 30 días.

### Respuestas del banco de preguntas

| Pregunta | Respuesta | Para conversar |
| --- | --- | --- |
| 1. Cinco distritos con más | Panamá 15591, San Miguelito 4008, Arraiján 3843, Colón 3832, La Chorrera 3446 | ¿Más nacimientos significa más nacimientos por habitante? El archivo no trae la población |
| 2. Distritos de Chiriquí | David 2200, Bugaba 1079, Barú 1004 y once más | Para otra provincia, cambien el nombre en el filtro |
| 3. Santa Fe | Dos respuestas: 424 en Veraguas y 377 en Darién | Un nombre no siempre identifica una fila |
| 4. Porcentaje por provincia | Panamá 31.5 %, Panamá Oeste 12.9 %, Chiriquí 11.7 % | Los porcentajes redondeados pueden no sumar 100 |
| 5. Primer mes en cada provincia | Diciembre en 3 de 13; septiembre y julio en 2 | El primero del país no es el primero en todas partes |
| 6. La mitad de los nacimientos | 6 de 82 distritos llegan al 50.5 % | ¿Qué cambia al contar por distrito y no por provincia? |

| Si pasa esto | Pregunta o sugiere |
| --- | --- |
| `Can only compare identically-labeled Series objects` | ¿Sumaron columnas o filas? Falta `axis=1` |
| `salió 194.5483870967742` | Falta redondear: `.round(1)` |
| La tabla filtrada sale vacía | ¿El nombre está escrito igual, con tildes y mayúsculas? |
| La pregunta pide causas | «¿Por qué?» no se responde con este archivo. ¿Qué lugar, periodo y cifra sí? |
| Se detienen en Taboga, con 3 nacimientos | Con cifras tan pequeñas no se habla de patrones ni se intenta saber de quién se trata |

**Si van tarde.** A las 13:55, proyecta los pasos resueltos para quien falte. Lo mínimo es una pregunta de nivel 1.

**Si terminan antes.** Otra pregunta de un nivel más alto. Con conexión, pueden buscar un archivo en el [portal de datos abiertos](https://www.datosabiertos.gob.pa/) y llenar la tabla «Para seguir en casa». Que no contenga nombres, cédulas ni otros datos personales.

## Bloque 4. Compartir

| Hora | Min | Qué hacer | Qué se debe ver |
| --- | ---: | --- | --- |
| 15:00 | 5 | Las cinco partes de un informe | |
| 15:05 | 25 | `04_informe.py` | Se crea `04_informe.md` |
| 15:30 | 20 | Cambiar de asiento y repetir el informe de otra pareja | Mismas cifras, o una lista de lo que faltaba |
| 15:50 | 10 | Volver y corregir el informe propio | Al menos una mejora |
| 16:00 | 10 | Conversar: ¿qué le faltaba al informe que repitieron? | |
| 16:10 | 10 | Autoevaluación final y rúbrica con el mentor | Cada persona llenó la columna «Final» |
| 16:20 | 10 | Qué se llevan, próximos pasos y despedida | |

El programa toma las cifras del resultado: nadie las teclea. Así, si cambia el dato, cambia el informe.

**Cómo se repite un informe.** La otra pareja lee solo `04_informe.md`. Copia el ejercicio original de la memoria USB con otro nombre, por ejemplo `copia.py`, en la misma carpeta; pega la función `answer()` del informe y ejecuta. El programa muestra las cifras aunque falten los demás pasos. Lo que tengan que preguntar es lo que le falta al informe.

Ejemplo, con `solutions/04_informe.py`:

> **¿Qué mes tuvo más nacimientos por día en Panamá en 2021?** Diciembre fue el primero, con 194.5 nacimientos por día. Fuente: INEC, CC BY. Las 82 filas suman 66 498, igual que lo publicado, y no se rechazó ninguna. Es un solo año: no demuestra que diciembre sea siempre el primero ni explica la causa.

| Si pasa esto | Pregunta o sugiere |
| --- | --- |
| `Paso 2: answer() debe devolver una serie` | ¿Qué devolvía en `03_explore.py`? Cópienla completa, hasta el `return` |
| La frase dice «nacimientos por día», pero su cifra es otra cosa | Lean la frase en voz alta. ¿Qué mide su número? |
| Todas las barras parecen iguales | Es correcto: los meses se parecen. Empezar en cero evita exagerar la diferencia |
| El límite dice «puede haber errores» | ¿Qué pregunta concreta no se puede responder con este archivo? |

**Si van tarde.** Dicta las líneas de los pasos 3 y 4. No recortes el intercambio: es la evidencia del bloque.

**Si terminan antes.** Añadan una segunda pregunta en otra copia, o repitan el informe de una tercera pareja.

## Si algo falla

| Falla | Qué hacer |
| --- | --- |
| No hay internet | Nada cambia. Todo el día funciona con los archivos de la carpeta |
| Alguien no puede instalar pandas | Trabaja en la computadora de su pareja. Basta una por pareja. `00_puente.py` y `02_review.py` no usan pandas |
| Se va la luz o falla el proyector | Sigue con la hoja impresa: la tabla pequeña y las preguntas se pueden discutir en papel |
| Falta un mentor | Una pareja que ya terminó ayuda con preguntas, sin tocar el teclado ajeno. Usa los recortes de «Si van tarde» |

## Rúbrica

| Criterio | Todavía no | Logrado | Puede enseñarlo |
| --- | --- | --- | --- |
| Resultado | No coincide y no se sabe por qué | Coincide, o se explica la diferencia | Propone otra forma de comprobarlo |
| Limpieza | Desaparecen filas sin registro | Cada fila rechazada tiene un motivo | Explica la diferencia entre cero y faltante |
| Revisión | Confía en el código porque termina | Encuentra y corrige el error | Escribe los casos que lo detectarían |
| Informe | No se puede repetir | Otra pareja obtiene las mismas cifras | Dice los límites sin que se los pidan |

## Después del día

Registra solo totales: asistencia, parejas que llegaron a 66 498, informes repetidos y autoevaluación antes y después. No recojas nombres en las hojas. Anota la hora real de cada bloque y qué paso atascó a más parejas: es lo que permitirá corregir esta guía.
