---
marp: true
theme: default
paginate: true
size: 16:9
lang: es
title: Datos abiertos con Python
style: |
  section { font-family: "Helvetica Neue", Arial, sans-serif; font-size: 30px; color: #1f2d3a; padding: 56px 72px; }
  h1 { color: #23527c; font-size: 46px; }
  h2 { color: #23527c; }
  code { background: #eef2f6; }
  pre { font-size: 25px; background: #f4f6f8; }
  a { color: #23527c; }
  table { font-size: 27px; }
  section.block { background: #23527c; color: #ffffff; justify-content: center; }
  section.block h1 { color: #ffffff; font-size: 60px; }
  section.block p { color: #dfe8f1; font-size: 34px; }
---

<!-- _class: block -->
<!-- _paginate: false -->

# Datos abiertos con Python

Día 1 · Python Panamá

---

# Hoy vas a responder una pregunta con datos reales

¿Cuántos bebés nacieron en cada provincia de Panamá en 2021 y en qué mes nacieron más?

Lo importante no es solo el número: también **poder demostrar que es correcto**.

<!-- Pregunta quién ha usado datos públicos antes. No pidas presentaciones largas. -->

---

# El día

| Hora | Bloque | Al terminar tienes… |
| --- | --- | --- |
| 09:00 | 1. Leer | una guía de columnas y un conteo |
| 10:45 | 2. Limpiar | datos listos y una lista de rechazos |
| 13:15 | 3. Agrupar | totales que coinciden con la fuente |
| 15:00 | 4. Concluir | un análisis que otra pareja repitió |

---

# Cómo trabajamos

- En pareja: una persona escribe y la otra verifica. Cambian en cada bloque.
- Preguntar es parte del taller. Equivocarse también.
- Seguimos el [Código de Conducta](https://pythonpanama.org/codigo-de-conducta). Si algo te incomoda, habla con la persona de contacto.

<!-- Presenta por su nombre a la persona de contacto y a su suplente. -->

---

<!-- _class: block -->

# 1. Leer

¿Qué hay en este archivo y se puede usar?

---

# Datos abiertos: tres preguntas antes de empezar

1. **¿Quién los publica?** El INEC, en el portal de datos abiertos.
2. **¿Se pueden usar?** Sí: Creative Commons Atribución. Hay que citar la fuente.
3. **¿Hablan de personas?** No: son cantidades por distrito.

---

# Un CSV es texto

```text
provincia;distrito;total;enero;febrero
Bocas del Toro;Changuinola;2,840;213;173
Bocas del Toro;Chiriquí Grande;453;32;24
```

Cada línea es una fila. Aquí el separador es `;`.

---

# Python guarda cada fila como un diccionario

```python
fila = {"distrito": "Changuinola", "total": "2,840"}

print(fila["distrito"])   # Changuinola
print(type(fila["total"]))  # <class 'str'>
```

`for` repite una acción con cada fila:

```python
for fila in filas:
    print(fila["distrito"])
```

---

# Tu turno · 45 minutos

```bash
python es/ejercicios/01_leer.py
```

Completa los TODO uno por uno y llena la parte 1 de la hoja.

**Comprobación:** ¿por qué `2,840` es un texto y no un número?

<!-- Debe salir 83 filas. En realidad hay 82 distritos o comarcas: guarda la sorpresa para el bloque 2. -->

---

<!-- _class: block -->

# 2. Limpiar

¿Qué filas no se pueden usar todavía y por qué?

---

# No todo lo que parece un número lo es

| En el archivo | Qué significa | Qué hacemos |
| --- | --- | --- |
| `2,840` | dos mil ochocientos cuarenta | quitar la coma |
| `-` | cero casos | usar 0 |
| `n/d` | no disponible | rechazar y anotar |
| *(vacío)* | no sabemos | rechazar y anotar |

**Vacío no es cero.**

---

# Una función pequeña que se puede probar

```python
def a_numero(texto):
    limpio = texto.strip().replace(",", "")
    if limpio == "-":
        return 0
    if limpio.isdigit():
        return int(limpio)
    return None
```

Pruébala sola antes de usarla con todo el archivo.

---

# Encontrar repetidos con un conjunto

```python
vistos = set()

for fila in filas:
    clave = (fila["provincia"], fila["distrito"])
    if clave in vistos:
        print("Repetida:", clave)
    vistos.add(clave)
```

Primero se pregunta y después se agrega.

---

# Tu turno · 45 minutos

```bash
python es/ejercicios/02_limpiar.py
```

**Regla:** nada se borra en silencio. Cada rechazo lleva su motivo.

**Comprobación:** aceptadas + rechazadas = leídas

<!-- 80 + 3 = 83. Rechazos: Changuinola duplicada, Penonomé n/d, Santiago vacío. -->

---

<!-- _class: block -->

# 3. Agrupar

¿Nuestro resultado coincide con el de la fuente?

---

# Sumar por provincia

```python
totales = {}

for fila in filas:
    provincia = fila["provincia"]
    totales[provincia] = totales.get(provincia, 0) + int(fila["total"])
```

Es el mismo patrón que usaste para contar en el bloque 1.

---

# Una diferencia es una pista

| Provincia | Calculado | Publicado | Falta |
| --- | ---: | ---: | ---: |
| Coclé | 2205 | 3709 | 1504 |
| Veraguas | 2390 | 3852 | 1462 |

¿Qué filas rechazaste en esas provincias? ¿Hay otra forma de saber su total?

<!-- Espera respuestas. La clave: los doce meses están completos y suman el total. -->

---

# Tu turno · 45 minutos

```bash
python es/ejercicios/03_agrupar.py
```

**Meta:** 0 diferencias y 66 498 nacimientos en todo el país.

Anota en la hoja cómo recuperaste los totales.

---

<!-- _class: block -->

# 4. Concluir

¿Qué se puede afirmar y qué no?

---

# Una buena conclusión tiene tres partes

1. **El resultado, con sus cifras.** «En 2021, Chiriquí registró 7760 nacimientos, el 11.7 % del país».
2. **Un límite.** «Son cantidades, no tasas».
3. **La fuente.** «INEC, Hechos Vitales 2021, CC BY».

---

# ¿Qué no se puede afirmar?

- «En Panamá la gente tiene más hijos que en Darién». **Falta la población.**
- «Los nacimientos están bajando». **Es un solo año.**
- «En diciembre siempre nacen más». **Es un solo año.**

---

# Tu turno · 25 + 20 minutos

```bash
python es/ejercicios/04_concluir.py
```

1. Elige otra provincia o comarca y escribe tu conclusión.
2. Intercambia tu programa con otra pareja: ¿obtiene las mismas cifras?
3. Corrige lo que te señalen.

---

# Lo que hiciste hoy

- Leíste un archivo público y revisaste su licencia.
- Limpiaste los datos sin perder ninguna fila.
- Demostraste que tu total coincide con el publicado.
- Otra persona repitió tu análisis.

**Eso es un análisis que se puede comprobar.**

---

# Cómo seguir

- Otro archivo: [datosabiertos.gob.pa](https://www.datosabiertos.gob.pa/)
- El mismo análisis con [pandas](https://pandas.pydata.org/docs/getting_started/index.html)
- La comunidad: [pythonpanama.org](https://pythonpanama.org/)

Vuelve a la lista del inicio de tu hoja: ¿qué puedes marcar ahora?

<small>Datos: INEC, CC BY. Materiales: Python Panamá, CC BY 4.0.</small>
