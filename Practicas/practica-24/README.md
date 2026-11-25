# Práctica 24 - Transformaciones y agregaciones en PySpark

## Descripción

En esta práctica he trabajado con **PySpark** para entender cómo funciona Spark por dentro y cómo transformar y
resumir datos con DataFrames.

- **Clase 26 · Arquitectura y DataFrames:** cómo se organiza Spark (driver, executors, particiones), la diferencia
  entre transformaciones y acciones, la evaluación perezosa (*lazy evaluation*) y las operaciones básicas con
  DataFrames: crear y leer datos, definir el esquema, seleccionar y filtrar columnas, y crear columnas nuevas.
- **Clase 27 · Agregaciones y joins:** cómo resumir los datos con `groupBy` y `agg` (recuentos, sumas, medias…),
  cómo combinar DataFrames con los distintos tipos de `join` y cómo hacer cálculos más avanzados sobre los datos
  agrupados.

## Estructura del repositorio

```
practica-24/
├── clase_26_pyspark_arquitectura_dataframe....ipynb   Arquitectura de Spark y operaciones con DataFrames
├── clase_27_pyspark_agregaciones_joins_ve....ipynb    Agregaciones, joins y cálculos sobre datos agrupados
└── README.md
```

## Cómo ejecutarlo

Abrir los notebooks en Jupyter (o en Databricks / Google Colab) con PySpark instalado y ejecutar las celdas en orden.
