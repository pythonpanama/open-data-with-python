---
marp: true
lang: es
paginate: true
footer: "Python Panamá · Datos abiertos con Python · Día 2"
style: |
  section { font-family: "Segoe UI", Arial, sans-serif; font-size: 32px; color: #1f2933; background: #ffffff; padding: 52px 72px; place-content: start normal; }
  h1, h2 { color: #1e415e; }
  h1 { font-size: 60px; }
  h2 { font-size: 42px; border-bottom: 3px solid #306998; padding-bottom: 8px; }
  a { color: #306998; }
  code { background: #eef2f6; color: #1f2933; }
  pre { background: #f5f7fa; border: 1px solid #cbd5e0; border-left: 6px solid #306998; font-size: 25px; }
  pre code { background: transparent; }
  table { font-size: 29px; }
  th { background: #1e415e; color: #ffffff; }
  td { background: #ffffff; }
  blockquote { border-left: 6px solid #306998; color: #1f2933; }
  footer, section::after { color: #52606d; font-size: 16px; }
  section.lead { background: #1e415e; place-content: center normal; }
  section.lead h1, section.lead h2, section.lead p { color: #ffffff; border: none; }
  section.lead footer, section.lead::after { color: #e4e7eb; }
---

<!-- _class: lead -->

# Datos abiertos con Python

## Día 2: herramientas nuevas y una pregunta propia

Python Panamá

<!-- 09:00, 10 min. Bienvenida mientras se sientan en parejas. Presenta al contacto del Código de Conducta y a su suplente. -->

---

## Hoy

1. **Repetir** una suma por grupos, primero con Python y después con pandas
2. **Revisar** un código que termina, pero está mal
3. **Explorar** una pregunta propia
4. **Compartir** un informe que otra persona pueda repetir

> Un resultado no está listo hasta que se comprueba.

<!-- Lee la regla en voz alta: vuelve en los cuatro bloques. -->

---

## Cómo trabajamos

- En parejas: una persona teclea y la otra lee y pregunta. Cambien en cada receso
- Se puede preguntar en cualquier momento
- Aplica el Código de Conducta: conozcan a la persona de contacto y a su suplente
- Sin nombres ni datos personales en ejercicios ni informes

**Ahora:** llenen la columna «Inicio» de la hoja de trabajo.

<!-- Dos minutos para la autoevaluación. Es anónima. -->

---

<!-- _class: lead -->

## 1. Repetir

De un diccionario a pandas

<!-- 09:10. La misma suma dos veces: con lo que ya conocen y con una herramienta nueva. -->

---

## Puente: sumar por grupos solo con Python

```python
totals = {}
for province, district, births in rows:
    totals[province] = totals.get(province, 0) + to_number(births)
```

| Llega | `totals` queda así |
| --- | --- |
| Herrera, 719 | `{"Herrera": 719}` |
| Los Santos, 320 | `{"Herrera": 719, "Los Santos": 320}` |
| Herrera, 174 | `{"Herrera": 893, "Los Santos": 320}` |

¿Qué hace `.get(province, 0)` la primera vez?

<!-- 09:10, 5 min. Recorre la tabla fila por fila. Respuesta: si la provincia aún no está, empieza en 0. -->

---

## Su turno: `00_puente.py`

1. Paso 1: convertir `"3,446"` en un número
2. Paso 2: acumular en el diccionario
3. Ejecuten después de cada cambio: el programa dice qué falta

**Meta:** Herrera 893, Los Santos 666, Panamá Oeste 3446

**Tiempo:** 15 minutos

<!-- 09:15, 15 min. Si dice «falta por hacer» y ya escribieron: ¿la línea empieza con return? A las 09:30 muestra la solución y sigue. -->

---

## En pandas, los datos son una tabla

| | province | district | births |
| --- | --- | --- | ---: |
| 0 | Coclé | Aguadulce | 640 |
| 1 | Coclé | Antón | 777 |
| 2 | Herrera | Chitré | 719 |

Una **columna** se toma por su nombre: `table["births"]`

Las palabras del archivo están en inglés: *province*, provincia; *district*, distrito; *births*, nacimientos.

<!-- 09:30, 10 min para esta y las dos siguientes. Teclea la tabla en vivo; el código está en la guía. -->

---

## Un filtro son dos ideas

**1. Preguntar** a cada fila: sale verdadero o falso

```python
table["births"] > 700      # False, True, True
```

**2. Quedarse** con las verdaderas: la pregunta va entre corchetes

```python
table[table["births"] > 700]      # Antón y Chitré
```

<!-- Pide la predicción en voz alta antes de ejecutar cada línea. -->

---

## Del diccionario a pandas

```python
# Con un diccionario
totals[province] = totals.get(province, 0) + births

# Con pandas
table.groupby("province")["births"].sum()
```

La idea es la misma: reunir las filas de cada provincia y sumarlas.

En la tabla pequeña: Coclé 1417, Herrera 719.

<!-- 09:37, 3 min. Pide que predigan Coclé: 640 + 777. groupby reúne, ["births"] elige y .sum() suma. -->

---

## Un texto no es un número

```python
pd.to_numeric(text, errors="coerce")
```

| Texto | Sin la coma | Resultado |
| --- | --- | --- |
| `1,504` | `1504` | 1504 |
| `n/d` | `n/d` | `NaN`: dato faltante |
| *(vacío)* | *(vacío)* | `NaN`: dato faltante |

`coerce` marca lo que no puede convertir. **Registrarlo les toca a ustedes.**

<!-- 09:40, 3 min, dentro del tiempo del ejercicio. Si proponen poner cero, guarda la pregunta para el bloque 2. -->

---

## Su turno: `01_pandas.py`

1. Quitar las filas repetidas
2. Quitar las comas
3. Convertir en números
4. Encontrar las filas rechazadas
5. Sumar por provincia
6. Comparar con lo publicado

**Meta:** 66 498 nacimientos y 0 provincias con diferencias

**40 minutos.** Un paso, una ejecución.

<!-- 09:40, 40 min. Espera el paso 4 hacia las 10:05. A las 10:10, si hace falta, resuelve los pasos 5 y 6 con el grupo. A las 10:20, puesta en común. -->

---

<!-- _class: lead -->

## 2. Revisar

Que termine no significa que esté bien

<!-- 10:45. Cambien de teclado. -->

---

## ¿Le creen a este programa?

```text
Total de nacimientos: 63532
Filas rechazadas: 0
```

Terminó sin errores ni avisos.

**Voten:** ¿usarían esta cifra en un informe?

<!-- 10:45, 10 min. Ejecuta el programa y pide que voten a mano alzada antes de pasar a la siguiente. No digas dónde está el error. -->

---

## Su turno: `02_review.py`

La fuente publicó **66 498**. El programa dice 63 532.

1. **Comparen** con la fuente: ¿a qué provincias les faltan nacimientos?
2. **Encuentren** la línea que los pierde y corríjanla
3. **Escriban** los casos que lo habrían detectado

Preparen una frase que explique el error.

**60 minutos**, con una pausa para comparar explicaciones

<!-- 10:55 paso 1, 20 min. 11:15 paso 2, 25 min. 11:40 dos parejas leen su frase, 10 min. 11:50 paso 3, 15 min. -->

---

## Cero no es lo mismo que faltante

| El código devuelve | Quien lee entiende |
| --- | --- |
| `0` | No hubo nacimientos |
| `None` o `NaN` | No sabemos cuántos hubo |

El total sigue incompleto, pero ahora **el programa lo dice**.

<!-- 12:05, 10 min para esta y la siguiente. Pregunta: ¿lo habrían notado sin el total publicado? -->

---

## ¿Aceptarían esta sugerencia?

Respuesta **simulada** de un asistente de IA:

> «Para que no tengas problemas con los datos faltantes, usa:»

```python
births = pd.to_numeric(text, errors="coerce").fillna(0)
```

Antes de aceptar un código, venga de donde venga: **expliquen cada línea y comparen con la fuente.**

<!-- Es el mismo error del bloque: fillna(0) convierte «no sabemos» en «ninguno». Es un ejemplo preparado, no una respuesta real. -->

---

<!-- _class: lead -->

## 3. Explorar

De un símbolo raro a una pregunta propia

<!-- 13:15, 5 min. Cambien de teclado y recuerden la regla del día. -->

---

## ¿Qué significa `-` en este archivo?

| district | total | jan … apr | may | jun … dec |
| --- | ---: | ---: | :---: | ---: |
| Pocrí | 25 | 8 | `-` | 17 |

¿Cero o dato faltante? ¿Cómo lo probarían con lo que hay en la fila?

<!-- 13:20, 10 min para esta y las dos siguientes. Deja que propongan la prueba antes de avanzar. -->

---

## Se suma y se compara

8 + 17 = 25. Los demás meses ya completan el total, así que aquí `-` significa **cero**.

En otro archivo podría significar otra cosa.

**El significado de un símbolo se comprueba, no se supone.**

<!-- 13:24, 2 min. No queda ningún nacimiento para mayo. El ejercicio hace la misma prueba con las 82 filas. -->

---

## Contar por día

| Mes | Nacimientos | Días | Por día |
| --- | ---: | ---: | ---: |
| Octubre | 5913 | 31 | 190.7 |
| Noviembre | 5749 | 30 | 191.6 |

¿Cuál va primero? Depende de lo que se cuente.

Un mes con más días tiene más oportunidades de sumar.

<!-- 13:26, 4 min. Por total gana octubre; por día, noviembre. Hay que decir qué se contó. -->

---

## Su turno: `03_explore.py`, pasos 1 a 3

1. Cambiar `-` por `0`
2. Marcar las filas cuyos 12 meses suman el total: `axis=1` suma cada fila
3. Dividir entre los días del mes

**Meta:** 82 filas suman su total; diciembre, 194.5 por día

**Tiempo:** 25 minutos

<!-- 13:30, 25 min. A las 13:55 proyecta los pasos resueltos para quien falte. -->

---

## Una pregunta que los datos puedan responder

- Nombra un lugar, un periodo y una cifra
- Se puede comprobar con un total publicado
- No pide causas que el archivo no contiene

| En lugar de… | Pregunten… |
| --- | --- |
| ¿Por qué hubo más nacimientos? | ¿Qué mes tuvo más por día? |
| ¿Dónde se vive mejor? | ¿Qué distritos tuvieron más nacimientos? |

<!-- 13:55, 3 min. El archivo dice cuántos, no por qué. Las causas necesitan otros datos. -->

---

## Su turno: paso 4

Elijan una pregunta del banco de la hoja de trabajo y escriban `answer()`.

- **Nivel 1:** ordenar y filtrar
- **Nivel 2:** agrupar y sospechar de un nombre
- **Nivel 3:** combinar varios pasos

Anoten la respuesta y **algo que los datos no demuestran**.

**Tiempo:** 35 minutos

<!-- 13:55 elegir, 5 min. 14:00 programar, 35 min. 14:35 dos parejas cuentan su respuesta, 10 min. -->

---

<!-- _class: lead -->

## 4. Compartir

Si otra persona no puede repetirlo, no está terminado

<!-- 15:00, 1 min. Que otra persona pueda repetirlo sin preguntarles nada. -->

---

## Un informe corto

1. Pregunta y respuesta, con una cifra
2. Fuente, enlace y licencia
3. Pasos para repetirlo
4. Cómo se comprobó y qué se rechazó
5. Qué no demuestra

En `04_informe.py`, las cifras salen del cálculo: **nadie las teclea**.

**Tiempo:** 25 minutos

<!-- 15:00 explicar, 5 min. 15:05 programar, 25 min. El informe queda en 04_informe.md. -->

---

## Repitan el informe de otra pareja

1. Cambien de asiento y abran solo su `04_informe.md`
2. Sigan los pasos en una copia nueva, sin pedir ayuda
3. Comparen las cifras y anoten qué faltaba

**20 minutos.** Después, 10 para corregir el propio.

<!-- 15:30 repetir, 20 min. 15:50 corregir, 10 min. 16:00 conversar, 10 min. -->

---

## Antes de irnos

- Llenen la columna «Final» de la hoja de trabajo
- ¿Qué comprobarían ahora que antes habrían dado por bueno?

<!-- 16:10, 10 min. Los mentores completan la rúbrica con cada pareja. -->

---

## Qué se llevan

- Un informe con su código, que otra pareja ya repitió
- Un hábito: comparar con la fuente
- Una tabla para empezar con otro archivo: «Para seguir en casa»
- Una invitación a los meetups y PyCafés de Python Panamá

Datos: INEC, nacimientos de 2021, CC BY

<!-- 16:20, 10 min. Próximos pasos y despedida. -->
