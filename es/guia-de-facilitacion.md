# Guía de facilitación

**Español** · [English](../en/facilitator-guide.md) · [Volver al taller](../README.es.md)

## Antes del taller

- [ ] Enviar con una semana de anticipación las instrucciones para instalar Python y descargar el repositorio.
- [ ] Llevar el repositorio y el instalador de Python en memorias USB, por si falla la conexión.
- [ ] Ejecutar `python -m unittest discover tests` en una computadora del recinto.
- [ ] Imprimir una [hoja de trabajo](hoja-de-trabajo.md) por persona.
- [ ] Confirmar quién recibe los reportes del [Código de Conducta](https://pythonpanama.org/codigo-de-conducta) y quién es su suplente.
- [ ] Revisar enchufes, proyector, acceso para silla de ruedas y tamaño de letra en pantalla.
- [ ] Preguntar en la inscripción por necesidades de accesibilidad y alimentación.

## Ritmo de cada bloque

| Minutos | Actividad |
| ---: | --- |
| 10 | Pregunta del bloque y repaso de lo anterior |
| 20 | Explicación con código en vivo |
| 45 | Ejercicio en pareja; los mentores circulan |
| 10 | Dos parejas muestran su resultado |
| 5 | Comprobación y cierre |

En el bloque 4, usa 25 minutos para el programa y 20 para que otra pareja lo reproduzca.

**Parejas:** una persona escribe y la otra verifica. Cambian de rol en cada bloque.

## Dónde se suelen atascar

| Bloque | Qué pasa | Qué preguntar |
| --- | --- | --- |
| Todos | `No such file or directory` | ¿Desde qué carpeta ejecutaste el comando? |
| 1 | El conteo sale en 0 o no imprime nada | ¿Está la línea dentro del `for`? Mira la sangría |
| 2 | Se rechazan de más: distritos grandes como Changuinola | ¿Qué hace tu función con `"2,840"`? Pruébala sola |
| 2 | La fila duplicada sigue ahí | ¿Preguntas por la clave antes o después de agregarla a `vistos`? |
| 3 | Todo da 0 | ¿Guardaste la suma en el diccionario? |
| 3 | Coclé y Veraguas no cuadran | Es lo esperado. ¿Qué filas rechazaste en el bloque 2? |
| 4 | «Panamá tiene más nacimientos, así que allí la gente tiene más hijos» | ¿Cuántas personas viven en cada provincia? ¿Está en el archivo? |

Quien no termine un bloque ejecuta la solución correspondiente y sigue con el grupo. Quien termine antes puede probar otra provincia, ordenar los resultados o buscar otro archivo en el portal.

## Asistentes de IA

Se pueden usar para pedir una explicación. Antes de aceptar código, la pareja debe poder decir qué hace cada línea y comprobarlo con los totales publicados.

## Rúbrica

Un mentor la completa por pareja, sin nombres.

| Criterio | Todavía no | Con ayuda | Sin ayuda |
| --- | --- | --- | --- |
| Lee el archivo y explica sus columnas | | | |
| Convierte los textos y explica cada rechazo | | | |
| Compara con la fuente y encuentra la causa de las diferencias | | | |
| Otra pareja reproduce su resultado | | | |
| Expresa un límite válido de los datos | | | |

## Después del taller

Se informa solo en cifras agregadas: asistentes, parejas que llegaron a 0 diferencias, parejas cuyo análisis se reprodujo y respuestas de la lista inicial y final. Las hojas se destruyen después de contarlas.
