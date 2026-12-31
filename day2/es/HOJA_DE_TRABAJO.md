# Hoja de trabajo: día 2

Trabajen en parejas y cambien de teclado en cada receso. No escriban su nombre ni datos personales de nadie.

## Antes de empezar

Califica cada frase de 1 (todavía no) a 4 (podría enseñarlo). Repite al final del día.

| Puedo… | Inicio | Final |
| --- | :---: | :---: |
| Analizar un archivo con pandas | | |
| Encontrar un error en un código que termina sin avisos | | |
| Explicar qué no pueden demostrar mis datos | | |

**Palabras del archivo.** Los nombres de las columnas están en inglés: `province` provincia, `district` distrito, `births` nacimientos, `total` total del año, `jan` a `dec` enero a diciembre.

**Cada programa avisa** qué paso falta. Si dice «falta por hacer» y ya escribieron la línea, revisen que empiece con `return`.

## 1. Repetir

**Puente.** Completen `exercises/00_puente.py`. ¿Qué hace `totals.get(province, 0)` la primera vez que aparece una provincia? ______________________

**Predigan antes de que se ejecute.** Con esta tabla pequeña:

| province | district | births |
| --- | --- | ---: |
| Coclé | Aguadulce | 640 |
| Coclé | Antón | 777 |
| Herrera | Chitré | 719 |

- `table["births"] > 700` → ______ ______ ______
- `table[table["births"] > 700]` → ¿qué filas quedan? ______________________
- `table.groupby("province")["births"].sum()` → Coclé ______ Herrera ______

**Con pandas.** Completen `exercises/01_pandas.py`, un paso a la vez, y ejecútenlo después de cada uno.

- Filas leídas: ______ Filas distintas: ______ Filas rechazadas: ______
- ¿Qué provincias no coinciden y por cuánto? ______________________
- Total con las filas recuperadas: ______ Provincias con diferencias: ______

## 2. Revisar

Ejecuten `exercises/02_review.py`. **Antes de leer el código**, comparen su total con el publicado: 66 498.

- Nacimientos que faltan: ______ Filas rechazadas que informa: ______
- Paso 1. ¿A qué provincias les faltan? ______________________
- Paso 2. ¿Qué línea causa el error? ______________________
- Nuestra explicación en una frase: ______________________
- Paso 3. ¿Qué casos lo habrían detectado? ______________________

Después de corregirlo, al total le siguen faltando nacimientos. ¿Por qué es mejor que antes? ______________________

## 3. Explorar

Completen los pasos 1 a 3 de `exercises/03_explore.py`.

- Aquí `-` significa: cero / dato faltante. ¿Cómo lo demostraron? ______________________
- Mes con más nacimientos: ______ Segundo por total: ______ Segundo por día: ______

**Paso 4. Elijan una pregunta** y escriban `answer()`. Todas se responden sin conexión con la tabla `valid`.

| Nivel | Pregunta | Pista |
| --- | --- | --- |
| 1 | **1.** ¿Qué cinco distritos tuvieron más nacimientos? | `valid.set_index("district")["total"].sort_values(ascending=False).head(5)` |
| 1 | **2.** ¿Qué distritos de Chiriquí, o de la provincia que elijan, tuvieron más? | Primero filtren: `chosen = valid[valid["province"] == "Chiriquí"]`. Después, como en la 1, sin `.head(5)` |
| 2 | **3.** ¿Cuántos nacimientos hubo en Santa Fe? | Filtren por `district`. Miren cuántas filas salen antes de responder |
| 2 | **4.** ¿Qué porcentaje de los nacimientos corresponde a cada provincia? | `groupby`, como en el bloque 1. Dividan entre la suma, multipliquen por 100 y redondeen |
| 3 | **5.** ¿En cuántas provincias fue cada mes el primero en nacimientos por día? | `groupby("province")[MONTHS].sum()`, dividan entre `pd.Series(DAYS)` y sigan con `.idxmax(axis=1)` y `.value_counts()` |
| 3 | **6.** ¿Cuántos distritos, de mayor a menor, reúnen la mitad de los nacimientos? | `.cumsum()` va acumulando la suma |

- Nuestra pregunta: ______________________
- Nuestra respuesta, con una cifra: ______________________
- Algo que estos datos **no** demuestran: ______________________

## 4. Compartir

Completen `exercises/04_informe.py`. Guarda el informe en `04_informe.md`, en la misma carpeta.

**Cambien de asiento con otra pareja.** Abran su `04_informe.md`, sigan los pasos en una copia nueva y no pidan ayuda.

- [ ] Obtuvimos las mismas cifras.
- [ ] Encontramos la fuente y la licencia.
- [ ] La conclusión no va más allá de los datos.
- Qué faltaba: ______________________

## Chuleta de pandas

| Para… | Escriban |
| --- | --- |
| Ver las primeras filas | `table.head()` |
| Tomar una columna | `table["births"]` |
| Filtrar filas | `table[table["births"] > 700]` |
| Sumar por grupo | `table.groupby("province")["births"].sum()` |
| Ordenar de mayor a menor | `serie.sort_values(ascending=False)` |
| Convertir texto en número | `pd.to_numeric(serie, errors="coerce")` |
| Encontrar los que faltan | `serie.isna()` |

## Para seguir en casa

Elijan un archivo del [portal de datos abiertos](https://www.datosabiertos.gob.pa/) y respondan antes de programar:

| | Mi archivo |
| --- | --- |
| Quién lo publica, enlace y licencia | |
| ¿Qué representa una fila? | |
| Mi pregunta: un lugar, un periodo y una cifra | |
| Total que puedo comparar con la fuente | |
| Símbolos raros y cómo sabré qué significan | |
