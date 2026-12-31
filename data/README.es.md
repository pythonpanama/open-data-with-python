# Datos

**Español** · [English](README.md) · [Volver al taller](../README.es.md)

## Fuente

- **Conjunto de datos:** [nacimientos vivos en la República, por mes de ocurrencia, según provincia, comarca indígena y distrito de residencia, año 2021](https://www.datosabiertos.gob.pa/dataset/nacimientovivos-en-la-republica-por-mes-ocurrencia-2021)
- **Publica:** INEC, Contraloría General de la República de Panamá
- **Licencia:** Creative Commons Atribución, según el portal
- **Descarga:** 25 de diciembre de 2026
- **Datos personales:** ninguno; el archivo solo tiene cantidades por distrito

## Archivos

| Archivo | Filas | Qué es |
| --- | ---: | --- |
| [original/inec-hechos-vitales-nacimientos-mes.csv](original/inec-hechos-vitales-nacimientos-mes.csv) | — | El archivo tal como se descargó, sin cambios |
| [nacimientos_2021.csv](nacimientos_2021.csv) | 82 | Una fila por distrito, con los mismos valores |
| [nacimientos_2021_practica.csv](nacimientos_2021_practica.csv) | 83 | El archivo de los ejercicios, con errores agregados |
| [totales_publicados.csv](totales_publicados.csv) | 14 | Totales por provincia y del país, como se publicaron |

Los tres últimos se crean con [prepare_data.py](../scripts/prepare_data.py). El programa pasa el texto a UTF-8, quita las líneas vacías y los encabezados repetidos de cada página, y agrega la provincia a cada distrito.

## Columnas

| Columna | Significado |
| --- | --- |
| `provincia` | Provincia o comarca indígena de residencia |
| `distrito` | Distrito de residencia |
| `total` | Nacimientos en 2021 |
| `enero` … `diciembre` | Nacimientos de cada mes |

El separador es el punto y coma, y los miles llevan coma (`2,840`). Un guion (`-`) equivale a cero: leído así, los doce meses de cada distrito suman su total.

## Errores agregados

Solo están en el archivo de práctica, para que cada participante tenga algo que encontrar:

1. La fila de Changuinola aparece dos veces.
2. El total de Penonomé dice `n/d` (no disponible).
3. El total de Santiago está vacío.
4. David tiene espacios de más alrededor del nombre.

Los valores mensuales no se tocaron, así que los dos totales que faltan se pueden recuperar.

## Límites

- Son cantidades, no tasas. Para comparar provincias de forma justa hace falta su población.
- Cubren un solo año, así que no muestran una tendencia.
- Kuna Yala se publica sin distritos. Se conserva la grafía de la fuente.
