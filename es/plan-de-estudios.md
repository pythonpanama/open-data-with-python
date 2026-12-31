# Plan de estudios: día 1

**Español** · [English](../en/curriculum.md) · [Volver al taller](../README.es.md)

- **Duración:** 6 horas de clase en cuatro bloques de 90 minutos, sin contar los recesos ni el almuerzo
- **Público:** personas adultas con poca o ninguna experiencia en programación
- **Cupo sugerido:** 30 participantes, con al menos un mentor por cada 10
- **Idioma:** español
- **Hace falta:** una computadora con [Python 3.11 o posterior](https://www.python.org/downloads/) y un editor de texto; no se instala ninguna biblioteca

## Por qué este taller

La [Python Developers Survey 2026](https://www.jetbrains.com/lp/python-developers-survey-2026/use-cases/), de la Python Software Foundation y JetBrains, reunió más de 15 000 respuestas de más de 180 países. Tres resultados explican el diseño:

| Resultado | Qué hace el taller |
| --- | --- |
| Los estudiantes son el 32 % de quienes respondieron; en 2024 eran el 18 % | Empieza desde cero y no pide experiencia |
| El 61 % de los profesionales usa Python sobre todo para trabajar con datos, y el 51 % de los analistas de datos profesionales lleva dos años o menos con Python | Enseña a programar con un archivo de datos real |
| El 47 % de los estudiantes usa IA para aprender herramientas nuevas; en 2024 era el 35 % | Enseña a comprobar el resultado con la fuente, sin importar quién escribió el código |

La encuesta no publica cifras separadas de Panamá. La relación entre cada resultado y el taller es una interpretación nuestra.

## Resultados de aprendizaje

Al terminar, cada participante podrá:

1. **Describir** un archivo de datos públicos: quién lo publica, con qué licencia y qué significa cada columna.
2. **Leer** un archivo CSV con Python y contar sus filas.
3. **Limpiar** textos que deberían ser números y **registrar** las filas rechazadas en vez de borrarlas sin aviso.
4. **Agrupar** los datos y **comparar** el resultado con los totales que publicó la fuente.
5. **Reproducir** el análisis de otra persona y **explicar** qué no se puede concluir.

## Programa

| Hora | Bloque | Python que se aprende | Evidencia |
| --- | --- | --- | --- |
| 09:00–10:30 | **1. Leer.** Licencia, origen y columnas; abrir el archivo | Variables, textos, listas, diccionarios, `for` | Guía de columnas y conteo inicial de 83 filas |
| 10:45–12:15 | **2. Limpiar.** Números con coma, vacíos y duplicados | Funciones, `if`, `None`, conjuntos | 80 filas aceptadas y 3 rechazadas, con su motivo |
| 13:15–14:45 | **3. Agrupar.** Totales por provincia y cotejo con la fuente | Acumular en un diccionario, comparar, corregir | 0 diferencias y 66 498 nacimientos en total |
| 15:00–16:30 | **4. Concluir.** Una pregunta, un gráfico de texto y sus límites | `max`, `sum`, formato de texto | Conclusión que otra pareja pudo reproducir |

## Bloque 1. Leer

**Pregunta:** ¿qué hay en este archivo y se puede usar?

- Qué son los datos abiertos y qué permite una licencia Creative Commons Atribución.
- Un CSV es texto: filas, columnas y un separador.
- Ejercicio: [01_leer.py](ejercicios/01_leer.py)
- **Comprobación:** ¿por qué `2,840` es un texto y no un número?

## Bloque 2. Limpiar

**Pregunta:** ¿qué filas no se pueden usar todavía y por qué?

- Escribir y probar una función pequeña antes de usarla con todo el archivo.
- La diferencia entre cero, vacío y «no disponible».
- Ejercicio: [02_limpiar.py](ejercicios/02_limpiar.py)
- **Comprobación:** aceptadas + rechazadas = leídas.

## Bloque 3. Agrupar

**Pregunta:** ¿nuestro resultado coincide con el de la fuente?

- Sumar por provincia y comparar con los totales publicados.
- Usar la diferencia como pista: faltan 1504 en Coclé y 1462 en Veraguas.
- Recuperar los totales con la suma de los doce meses.
- Ejercicio: [03_agrupar.py](ejercicios/03_agrupar.py)
- **Comprobación:** 0 diferencias.

## Bloque 4. Concluir

**Pregunta:** ¿qué se puede afirmar y qué no?

- Elegir una provincia o comarca, sumar cada mes y dibujar un gráfico de texto.
- Intercambiar el programa con otra pareja: debe obtener las mismas cifras.
- Escribir una conclusión con el resultado, un límite y la fuente.
- Ejercicio: [04_concluir.py](ejercicios/04_concluir.py)
- **Comprobación:** otra pareja ejecutó el programa y obtuvo lo mismo.

## Evaluación

La [hoja de trabajo](hoja-de-trabajo.md) recoge la evidencia de cada bloque. Los mentores usan la rúbrica de la [guía de facilitación](guia-de-facilitacion.md#rúbrica). No hay nota: sirve para saber qué reforzar. Los resultados se informan solo en cifras agregadas y sin nombres.

## Cómo seguir

- Repetir el análisis con otro archivo del [portal de datos abiertos](https://www.datosabiertos.gob.pa/).
- Hacer lo mismo con pandas en el [segundo día](../day2/README.es.md).
- Participar en las actividades de [Python Panamá](https://pythonpanama.org/).
