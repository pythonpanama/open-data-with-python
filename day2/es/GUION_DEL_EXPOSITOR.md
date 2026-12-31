# Guion del expositor: día 2

Actualizado: 30 de diciembre de 2026. Borrador v0.3, sin pilotar: los tiempos son una estimación.

Este guion acompaña cada una de las 28 [diapositivas](DIAPOSITIVAS.md), en el mismo orden y con el mismo número. Explica lo que se enseña, propone qué decir y da las respuestas. La [guía de facilitación](GUIA_DE_FACILITACION.md) sirve para otra cosa: preparar el día, ayudar a las parejas y decidir qué recortar si van tarde.

> [!CAUTION]
> Contiene las respuestas de los ejercicios. Es solo para el equipo: no se copia en las memorias de los participantes.

## Cómo usar este guion

| Parte | Para qué sirve |
| --- | --- |
| **Qué enseñas** | La idea explicada para ti. Léela antes del taller; no se lee en voz alta |
| **Di** | Texto sugerido. Dilo con tus palabras: importa la idea, no la frase exacta |
| **Pregunta** | Haz la pregunta y espera unos diez segundos en silencio. Después está la respuesta |
| **Haz** | Lo que tecleas, muestras o señalas |
| **Si preguntan** | Dudas probables, con una respuesta corta |
| **Pasa a la siguiente** | La frase que une una diapositiva con otra |

Si no sabes una respuesta, dilo: «No lo sé; veamos cómo comprobarlo». Es justo lo que enseña este día.

### La historia del día

Todo el día cuenta una sola historia. Si te pierdes, vuelve a ella:

1. **Repetir.** Sumamos los nacimientos de 2021 por provincia. El total no coincide con el publicado, y averiguamos por qué: faltan dos cifras.
2. **Revisar.** Otro programa hace la misma suma, falla igual y no avisa. Aprendemos a desconfiar de un resultado que «se ve bien».
3. **Explorar.** Con el archivo completo, probamos qué significa un símbolo y respondemos una pregunta propia.
4. **Compartir.** Escribimos la respuesta de modo que otra persona pueda repetirla.

### Palabras que vas a usar

| Palabra | Cómo explicarla en una frase |
| --- | --- |
| Datos abiertos | Datos que cualquiera puede usar y compartir, con una licencia que lo permite |
| Variable | Un nombre para un valor que queremos usar después |
| Función | Unos pasos con nombre: recibe algo y, con `return`, devuelve un resultado |
| Ciclo | Repetir los mismos pasos con cada elemento de una lista |
| Diccionario | Parejas de clave y valor: buscas la provincia y encuentras su total |
| pandas | Una biblioteca de Python para trabajar con tablas |
| Tabla o `DataFrame` | Filas y columnas, como una hoja de cálculo |
| Serie | Una sola columna, con una etiqueta en cada fila |
| `NaN` | La marca de pandas para «aquí falta un número» |
| Fila rechazada | Una fila que no pudimos usar y que dejamos anotada |

## Bloque 1. Repetir (09:00–10:30)

### 1. Datos abiertos con Python

**09:00 · 2 min.** Déjala en pantalla mientras se sientan.

**Di:**

> Buenos días y bienvenidos al segundo día. Hoy vamos a trabajar con datos reales: los nacimientos que se registraron en Panamá en 2021, publicados por el Instituto Nacional de Estadística y Censo. No hace falta recordar todo lo del primer día: empezamos con un repaso. Siéntense en parejas, con una computadora por pareja.

**Haz.** Preséntate y presenta al contacto del Código de Conducta y a su suplente. Pide que se pongan de pie para que todos los reconozcan.

### 2. Hoy

**09:02 · 3 min.**

**Qué enseñas.** El hábito que da sentido al día: comprobar. pandas es la herramienta; comprobar es la lección.

**Di:**

> El día tiene cuatro partes. Primero repetimos una suma. Después revisamos un programa que termina sin errores, pero está mal. Por la tarde, cada pareja responde una pregunta propia y, al final, la comparte. En las cuatro vale la misma regla: un resultado no está listo hasta que se comprueba.

**Pregunta.** «¿Alguna vez una hoja de cálculo les dio un número que resultó equivocado?» Escucha una o dos historias cortas, sin nombres de personas ni de empresas.

### 3. Cómo trabajamos

**09:05 · 5 min.**

**Qué enseñas.** A trabajar en pareja. Quien teclea se ocupa de la línea que escribe; quien lee piensa en lo que sigue y detecta errores. Los dos programan.

**Di:**

> Una persona teclea y la otra lee, pregunta y propone. Cambian en cada receso. Si algo no se entiende, pregunten en ese momento: casi seguro otra persona tiene la misma duda. Ahora, cada quien llena la columna «Inicio» de la hoja. Es anónima y no es un examen: sirve para que ustedes vean cuánto avanzaron.

**Haz.** Da dos minutos para la autoevaluación. Mientras tanto, busca a quien no tenga pareja.

### 4. 1. Repetir

**09:10 · unos segundos.** Es solo una portada.

**Di:**

> Vamos a hacer la misma suma dos veces: primero con lo que ya conocen y después con una herramienta nueva. Así se ve qué hace la herramienta por nosotros.

### 5. Puente: sumar por grupos solo con Python

**09:10 · 5 min.**

**Qué enseñas.** El acumulador: un diccionario que guarda un total por provincia. Es como tener un sobre por provincia: llega una fila, buscas su sobre y añades la cantidad. Si el sobre no existe, lo abres con cero.

```python
totals[province] = totals.get(province, 0) + to_number(births)
```

Se lee de derecha a izquierda. `totals.get(province, 0)` busca lo que ya había y, si no hay nada, da `0`. Se le suma la cifra nueva. El resultado se guarda en `totals[province]`.

**Di:**

> Lean conmigo la tabla. Llega Herrera con 719: no había nada, así que empieza en cero y queda en 719. Llega Los Santos con 320: también es nueva. Llega otra vez Herrera, con 174.

**Pregunta.** «¿Cuánto queda en Herrera?» → 893, porque 719 + 174 = 893. «¿Y qué hace `.get(province, 0)` la primera vez?» → Da 0, porque la provincia todavía no está.

**Si preguntan.** «¿Por qué no escribir `totals[province]`?» → Porque la primera vez esa clave no existe y Python se detiene con `KeyError`.

### 6. Su turno: `00_puente.py`

**09:15 · 15 min.** Trabajan en parejas.

**Di:**

> Abran `00_puente.py`. Busquen la palabra `TODO`: ahí falta una línea. Escriban la del paso 1, guarden y ejecuten. El programa les dice si el paso está listo o qué salió. No escriban todo de una vez: un cambio, una ejecución.

**La solución, explicada.**

```python
return int(text.replace(",", ""))
```

`"3,446"` llega entre comillas: es texto, no un número. `.replace(",", "")` cambia la coma por nada y deja `"3446"`. `int(...)` convierte ese texto en el número 3446. El paso 2 es la línea de la diapositiva anterior.

**Pregunta al terminar.** «¿Por qué hay que quitar la coma?» → `int("3,446")` falla: Python no usa la coma para separar los miles.

**Pasa a la siguiente:**

> Con cinco filas funciona muy bien. El archivo de verdad trae todos los distritos del país y tiene errores. Para eso usaremos pandas.

### 7. En pandas, los datos son una tabla

**09:30 · 3 min.** Empieza la demostración en vivo, que abarca las diapositivas 7, 8 y 9.

**Qué enseñas.** Que pandas trabaja con la tabla completa. Una tabla es un `DataFrame`; una columna sola es una serie. Los números de la izquierda (0, 1, 2) son el índice: la etiqueta de cada fila, no un dato.

**Haz.** Teclea la tabla pequeña; el código está en la guía, en el bloque 1. Léelo en voz alta mientras escribes. Después escribe `print(table["births"])`.

**Di:**

> Piensen en una hoja de cálculo. Tiene columnas con nombre y una fila por distrito. Si quiero una columna, la pido por su nombre, entre corchetes y comillas.

**Si preguntan.** «¿Qué es `pd`?» → Un apodo para pandas, que se define en `import pandas as pd`. Casi todo el mundo usa el mismo.

### 8. Un filtro son dos ideas

**09:33 · 4 min.**

**Qué enseñas.** Es lo más difícil del bloque, así que sepáralo en dos. Primero, la pregunta se hace a todas las filas a la vez y produce una lista de `True` y `False`. Después, esa lista va entre corchetes y pandas conserva las filas que tienen `True`.

**Pregunta antes de ejecutar.** «Aguadulce tiene 640, Antón 777 y Chitré 719. ¿Quién tiene más de 700?» → No, sí, sí: `False, True, True`.

**Di:**

> Todavía no hemos quitado ninguna fila: solo hicimos una pregunta. Ahora pongo la pregunta dentro de los corchetes y le digo a pandas: quédate con las que respondieron que sí.

**Si preguntan.** «¿Por qué se escribe `table` dos veces?» → La de adentro hace la pregunta; la de afuera es la tabla de la que se toman las filas.

### 9. Del diccionario a pandas

**09:37 · 3 min.**

**Qué enseñas.** Que `groupby` hace lo mismo que el puente. Tiene tres partes: `groupby("province")` reúne las filas de cada provincia, `["births"]` elige la columna y `.sum()` la suma.

**Di:**

> Arriba está lo que escribieron hace un momento; abajo, lo mismo con pandas. Los sobres siguen ahí: ahora los abre pandas. Por eso empezamos con el diccionario: para que esta línea no parezca magia.

**Pregunta antes de ejecutar.** «¿Cuánto debe dar Coclé?» → 640 + 777 = 1417. Herrera queda en 719, porque solo tiene una fila.

### 10. Un texto no es un número

**09:40 · 3 min.** Este tiempo sale de los 40 minutos del ejercicio.

**Qué enseñas.** Los archivos reales mezclan números con textos como `n/d` («no disponible») o celdas vacías. Por defecto, `pd.to_numeric` se detiene al encontrar uno. Con `errors="coerce"` sigue adelante y pone `NaN` en su lugar.

**Di:**

> `n/d` no es un cero: alguien nos está diciendo que no tiene el dato. Con `coerce`, pandas marca ese lugar y sigue. Pero no nos avisa: saber cuántas filas quedaron marcadas, y cuáles son, nos toca a nosotros.

**Si preguntan.** «¿Y si pongo cero?» → «Excelente pregunta; guárdala para el bloque 2». No la respondas ahora: es la lección que sigue.

### 11. Su turno: `01_pandas.py`

**09:43 · 37 min.** A las 10:20, puesta en común de 10 minutos.

**Di:**

> Este archivo está preparado para practicar: tiene una fila repetida, comas y dos cifras que faltan. Son seis pasos, y cada uno es una sola línea. Escriban, ejecuten y lean lo que responde el programa antes de seguir.

**La solución, explicada.**

| Paso | Línea | Qué hace y qué se ve |
| ---: | --- | --- |
| 1 | `table.drop_duplicates()` | Quita las filas idénticas. De 83 quedan 82: Arraiján estaba dos veces |
| 2 | `rows["births"].str.replace(",", "")` | `.str` aplica el cambio dentro de cada texto. Había 12 cifras con coma |
| 3 | `pd.to_numeric(text, errors="coerce")` | Convierte en números. Quedan 2 celdas con `NaN` |
| 4 | `rows[numbers.isna()]` | Es un filtro como el de la demostración: la pregunta es «¿falta?». Salen Penonomé y Santiago |
| 5 | `valid.groupby("province")["births"].sum()` | Suma por provincia. El total es 63532 |
| 6 | `calculated - published` | Resta provincia por provincia. Coclé da -1504 y Veraguas, -1462 |

En el paso 6, pandas empareja las provincias por su nombre, no por su posición: no importa que las dos listas tengan otro orden. El signo negativo significa que nos faltan nacimientos.

Al final, el programa busca las dos filas rechazadas en la fuente original, las recupera y llega a 66 498 con 0 diferencias. Esa parte ya está escrita: basta con explicar qué hace.

**Pregunta en la puesta en común.** «¿Qué fue más fácil con pandas y qué más difícil?» Cualquier respuesta sincera sirve. «¿Por qué no coincidían Coclé y Veraguas?» → Porque les faltaban las cifras de Penonomé y de Santiago.

**Pasa a la siguiente:**

> Este programa nos avisó de que faltaban dos filas. Después del receso veremos otro que no avisa. Al volver, cambien de teclado.

## Bloque 2. Revisar (10:45–12:15)

### 12. 2. Revisar

**10:45 · 1 min.**

**Qué enseñas.** La diferencia entre un error que detiene el programa y uno silencioso. El primero molesta, pero avisa. El segundo es más peligroso: entrega una cifra falsa con total normalidad.

**Di:**

> ¿Cambiaron de teclado? Que un programa termine no significa que esté bien. Vamos a comprobarlo.

### 13. ¿Le creen a este programa?

**10:46 · 9 min.**

**Haz.** Ejecuta `02_review.py` y pide que cada pareja también lo haga, sin leer el código. Pide el voto a mano alzada y anota el resultado donde todos lo vean.

**Di:**

> El programa terminó. No hay mensajes en rojo. Dice 63532 nacimientos y cero filas rechazadas. Levanten la mano: ¿quién usaría esta cifra en un informe? ¿Quién no? ¿Por qué?

**Pregunta.** «¿Qué necesitarían para decidir?» → Algo con qué comparar, por ejemplo, el total publicado. Si alguien recuerda que 63532 ya salió en el bloque 1, felicita la observación y pide que la compruebe.

**No digas** dónde está el error ni que tiene que ver con los ceros. Descubrirlo es la lección.

### 14. Su turno: `02_review.py`

**10:55 · 70 min.** Son 60 de trabajo y una pausa de 10 a las 11:40.

**Di:**

> La fuente publicó 66 498. Hay una diferencia de casi tres mil nacimientos y el programa no dijo nada. Primero averigüen en qué provincias faltan. Después busquen la línea que los pierde. Trabajen como detectives: una pista a la vez.

**La solución, explicada.**

**Paso 1 (10:55).** En `compare`, a lo publicado se le resta lo calculado. Resultado: 1504 en Coclé y 1462 en Veraguas. Aquí los números salen positivos porque se pregunta cuánto falta; en el bloque 1 la resta iba al revés.

```python
gap = int(row["births"]) - totals[row["province"]]
```

**Paso 2 (11:15).** El error está en `to_number`. `try` intenta convertir el texto; si no puede, Python salta a `except`. Ahí el programa devolvía `0`, y la suma seguía como si nada. La corrección tiene dos partes. La primera es devolver `None`, que significa «no hay valor»:

```python
except ValueError:
    return None
```

La segunda es que `add_up` anote esa fila y no la sume. `continue` significa «pasa a la fila siguiente»:

```python
if births is None:
    rejected.append(row)
    continue
```

El total no cambia: sigue en 63532. Lo que cambia es que el programa ahora dice qué falta. Prepárate para explicarlo, porque muchas parejas esperan ver 66 498.

**Pausa (11:40).** Dos parejas leen su frase. Una buena respuesta: «Convertía “no sabemos” en “ninguno”».

**Paso 3 (11:50).** Un caso de prueba es una entrada con la respuesta que esperamos. El programa original solo probaba `"1,504"`, que funciona. Faltaba probar lo que puede salir mal:

```python
CASES = {"1,504": 1504, "n/d": None, "": None}
```

**Pistas, de menor a mayor.** Da solo la que haga falta:

1. «¿Qué provincias fallan? Busquen sus filas en `births_practice.csv`».
2. «¿Qué tienen de raro Penonomé y Santiago?»
3. «¿Qué devuelve `to_number("n/d")`? Pruébenlo con un `print`».

**Si preguntan.** «¿Por qué no buscamos la cifra y la ponemos?» → En el bloque 1 la recuperamos de la fuente. Se puede hacer, siempre que quede escrito de dónde salió. Teclearla a mano en el código, no.

### 15. Cero no es lo mismo que faltante

**12:05 · 5 min.**

**Qué enseñas.** La idea central del bloque. Cero es un dato: alguien contó y no hubo. Faltante es la ausencia de un dato. Si se confunden, el total baja y nadie se entera.

**Di:**

> Imaginen un termómetro dañado. Si anoto cero grados, alguien creerá que hizo un frío terrible. Si anoto «sin lectura», sabrá que no lo sé. Con los nacimientos pasa lo mismo.

**Pregunta.** «¿Lo habrían notado sin el total publicado?» → Casi seguro que no. Por eso conviene buscar siempre una cifra con la que comparar.

### 16. ¿Aceptarían esta sugerencia?

**12:10 · 5 min.**

**Qué enseñas.** `fillna(0)` cambia cada `NaN` por cero. Es el mismo error del bloque, escrito en una línea que parece profesional. Aclara que la respuesta es **simulada**: la preparó el equipo y no es una crítica a ninguna herramienta.

**Di:**

> Un asistente de IA puede ayudar mucho. Pero no sabe qué significa un hueco en su archivo; ustedes sí pueden averiguarlo. ¿Aceptarían esta línea? Hablen un minuto con su pareja.

**Pregunta.** «¿Qué le responderían al asistente?» → Por ejemplo: «Un dato faltante no es cero. Cuenta las filas que faltan y muéstramelas».

**Si preguntan.** «¿`fillna(0)` siempre está mal?» → No. Sirve cuando se ha comprobado que un hueco significa cero. Después del almuerzo veremos un caso parecido.

**Pasa a la siguiente:**

> Volvemos a la 13:15 con un símbolo misterioso.

## Bloque 3. Explorar (13:15–14:45)

### 17. 3. Explorar

**13:15 · 5 min.**

**Di:**

> ¿Qué tal el almuerzo? Cambien de teclado. ¿Quién me recuerda la regla del día? Un resultado no está listo hasta que se comprueba. Ahora ustedes van a elegir la pregunta.

### 18. ¿Qué significa `-` en este archivo?

**13:20 · 4 min.**

**Qué enseñas.** Por la mañana, un cero escondía un dato faltante. Aquí puede ocurrir lo contrario: que un símbolo raro sea de verdad un cero. No se decide por intuición: se busca una prueba.

**Di:**

> Este es otro archivo: la fuente completa, mes por mes. Pocrí es un distrito pequeño de Los Santos. Tuvo 25 nacimientos en el año y en mayo aparece un guion. ¿Es cero o es que no se sabe? No adivinen: ¿cómo lo probarían con lo que hay en la fila?

**Haz.** Espera a que propongan sumar los meses. Si nadie lo dice, pregunta: «¿Qué relación hay entre los meses y el total?».

### 19. Se suma y se compara

**13:24 · 2 min.**

**Di:**

> De enero a abril hubo 8; de junio a diciembre, 17. Suman 25, que es el total del año. No queda ningún nacimiento para mayo, así que el guion significa cero.

**Qué enseñas.** Una fila no basta para todo el archivo; por eso el paso 2 del ejercicio hace la misma prueba con las 82. Hay 13 guiones, repartidos en cuatro distritos: Pocrí, Balboa, Chimán y Taboga.

**Si preguntan.** «¿Y si el total también estuviera mal?» → Buena duda. Por eso también se comparan los totales de provincia con los publicados. Una comprobación reduce la duda, no la elimina.

### 20. Contar por día

**13:26 · 4 min.**

**Qué enseñas.** Para comparar periodos de distinta duración hace falta una medida común. Es como comparar precios por libra y no por paquete.

**Pregunta.** «¿Cuál va primero, octubre o noviembre?» → Por total, octubre: 5913 frente a 5749. Por día, noviembre: 191.6 frente a 190.7, porque tiene un día menos.

**Di:**

> Las dos respuestas son correctas, pero contestan preguntas distintas. Por eso, en el informe hay que escribir qué se contó.

### 21. Su turno: `03_explore.py`, pasos 1 a 3

**13:30 · 25 min.**

**Di:**

> Los tres primeros pasos hacen con todo el archivo lo que acabamos de hacer con Pocrí. Cuando terminen, tendrán una tabla comprobada para responder su propia pregunta.

**La solución, explicada.**

| Paso | Línea | Qué hace y qué se ve |
| ---: | --- | --- |
| 1 | `months.replace("-", "0")` | Cambia el guion por cero. Quedan 0 celdas con guion |
| 2 | `months.sum(axis=1) == total` | Suma cada fila y la compara con su total. Las 82 coinciden |
| 3 | `(births / days).round(1)` | Divide cada mes entre sus días y deja un decimal. Diciembre: 194.5 |

- **Por qué aquí no lleva `.str`:** en el bloque 1 se cambiaba una coma *dentro* de un texto, como `"1,504"`. Aquí se cambia la celda *entera*, que solo contiene `-`.
- **Qué es `axis=1`:** `sum()` suma hacia abajo y da un total por columna. Con `axis=1` suma de lado a lado y da un total por fila. Muéstralo con la mano sobre la tabla proyectada.
- **Por qué `==` y no `=`:** `=` guarda un valor; `==` pregunta si dos valores son iguales.

**Pregunta.** «¿Y si el guion valiera 1?» → Solo sumarían bien 78 filas: fallarían justo las cuatro que tienen guiones.

### 22. Una pregunta que los datos puedan responder

**13:55 · 3 min.**

**Qué enseñas.** A convertir una curiosidad en una pregunta que se pueda contestar: un lugar, un periodo y una cifra. El archivo cuenta cuántos nacimientos hubo; no dice por qué.

**Di:**

> «¿Por qué hubo más nacimientos en diciembre?» es interesante, pero este archivo no lo sabe. «¿Qué mes tuvo más por día?» sí lo puede responder. Primero la pregunta que se puede contestar; las causas necesitan otros datos.

**Si preguntan.** «¿No será por algo que pasó nueve meses antes?» → Es una idea, no un resultado. Con un solo año y sin más datos no se puede afirmar. Sirve como ejemplo de límite para la hoja.

### 23. Su turno: paso 4

**13:58 · 47 min.** Dos para elegir, 35 para programar desde las 14:00 y 10 para compartir desde las 14:35.

**Di:**

> En la hoja hay seis preguntas en tres niveles. Elijan una que les dé curiosidad, no la más difícil. Escriban la función `answer()`, y que devuelva nombres y cifras. Después anoten la respuesta y algo que estos datos no demuestran.

**Un ejemplo para explicar en pantalla.** Es la pregunta 1:

```python
return valid.set_index("district")["total"].sort_values(ascending=False).head(5)
```

Se lee de izquierda a derecha, un punto a la vez: usa el distrito como etiqueta de cada fila, toma la columna `total`, ordena de mayor a menor y quédate con las cinco primeras.

**Lo nuevo de las otras preguntas**, por si te piden ayuda:

- **Pregunta 3, Santa Fe:** salen dos filas, 424 en Veraguas y 377 en Darién. Son dos distritos con el mismo nombre. Sumarlas daría una cifra sin sentido.
- **Pregunta 4, porcentajes:** cada parte entre el total, por 100.
- **Pregunta 5, primer mes:** `idxmax(axis=1)` da el nombre del mes con la cifra más alta de cada fila, y `value_counts()` cuenta cuántas veces sale cada mes.
- **Pregunta 6, la mitad:** `cumsum()` va acumulando: el primero, el primero más el segundo, y así. Bastan 6 distritos para pasar del 50 %.

El código completo está en `solutions/03_preguntas.py`, y las respuestas, en la guía.

**Al compartir (14:35).** Pide a dos parejas de niveles distintos que digan su pregunta, su cifra y su límite. Responde siempre con: «¿Cómo lo comprobaron?».

**Pasa a la siguiente:**

> Guarden su función `answer()`: después del receso la van a convertir en un informe.

## Bloque 4. Compartir (15:00–16:30)

### 24. 4. Compartir

**15:00 · 1 min.**

**Di:**

> Ya tienen una respuesta. Falta que otra persona pueda confiar en ella, y la mejor manera es que pueda repetirla sin preguntarles nada.

### 25. Un informe corto

**15:01 · 4 min para explicar y 25 para programar**, desde las 15:05.

**Qué enseñas.** Un análisis reproducible: quien lo lee tiene los datos, los pasos y el código para obtener las mismas cifras. Las cinco partes responden a cinco dudas de quien lee: ¿qué encontraron?, ¿de dónde sale?, ¿cómo lo repito?, ¿por qué debo creerlo? y ¿hasta dónde llega?

**Di:**

> Nadie teclea las cifras: salen del cálculo. Si mañana se corrige un dato, volvemos a ejecutar y el informe se corrige solo. Si las copiáramos a mano, tarde o temprano una quedaría vieja.

**La solución, explicada.**

- **Paso 1:** la pregunta y el límite se escriben entre comillas, en `QUESTION` y `LIMIT`.
- **Paso 2:** se copia `answer()` completa desde `03_explore.py`.
- **Paso 3:** la `f` antes de las comillas permite poner valores dentro de una frase, entre llaves. `figures.index[0]` es el primer nombre y `figures.iloc[0]`, su cifra. Hay que adaptar las palabras a la pregunta:

```python
return f"{figures.index[0]} fue el primero, con {figures.iloc[0]} nacimientos por día."
```

- **Paso 4:** una regla de tres. La cifra más alta mide 30 signos `#` y las demás, lo que les corresponda:

```python
length = round(value / figures.max() * 30)
```

**Si preguntan.** «¿Por qué las barras salen casi iguales?» → Porque los meses se parecen: por día, van de 168.3 en marzo a 194.5 en diciembre. Las barras empiezan en cero para no exagerar la diferencia.

### 26. Repitan el informe de otra pareja

**15:30 · 40 min.** Repetir, 20; corregir el propio, 10 desde las 15:50; conversar, 10 desde las 16:00.

**Qué enseñas.** Que la claridad se prueba con lectores. Es la evidencia más importante del bloque: no la recortes.

**Di:**

> Cambien de asiento. Lean solo el informe, como si sus autores estuvieran en otro país. Si necesitan preguntar algo, no lo pregunten: anótenlo. Esa nota es el mejor regalo que le pueden hacer a la otra pareja. Revisamos el informe, no a las personas.

**Haz.** Muestra una vez cómo empezar: copiar el ejercicio original con otro nombre en la misma carpeta, pegar la función `answer()` del informe y ejecutar.

**Pregunta al conversar.** «¿Qué le faltaba al informe que repitieron?» → Suele faltar qué se contó, el lugar o el año, o un límite concreto.

### 27. Antes de irnos

**16:10 · 10 min.**

**Di:**

> Llenen la columna «Final» sin mirar mucho la de «Inicio». Después respondan con su pareja: ¿qué comprobarían ahora que esta mañana habrían dado por bueno?

**Haz.** Los mentores pasan por cada pareja con la rúbrica de la guía. Escucha dos respuestas en voz alta.

### 28. Qué se llevan

**16:20 · 10 min.**

**Di:**

> Esta mañana sumaron con un diccionario. Ahora tienen un informe con datos públicos que otra pareja ya repitió. Si se quedan con una sola cosa, que sea esta: antes de creer una cifra, búsquenle con qué compararla. En la hoja hay una tabla para empezar en casa con otro archivo. Y nos vemos en los encuentros de Python Panamá. ¡Gracias!

**Haz.** Recuerda la fuente y la licencia: INEC, CC BY, que permite usar los datos citando a quien los publica. Agradece a los mentores y a la sede. Recoge las hojas solo si no tienen nombres.

## Para ensayar

1. Lee **Qué enseñas** de un bloque y explícaselo en voz alta a alguien, sin mirar.
2. Teclea la demostración de las 09:30 hasta que te salga sin copiar.
3. Resuelve los ejercicios antes de leer su explicación: así sabrás dónde se atascan.
4. Cronometra los bloques 1 y 2, que son los más apretados, y anota el tiempo real.
