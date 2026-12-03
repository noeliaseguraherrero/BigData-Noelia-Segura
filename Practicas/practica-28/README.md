# Práctica 28 - Kafka y Optimizaciones

## Descripción

En esta práctica he trabajado con dos temas de PySpark (Clase 29): **Structured Streaming con Apache Kafka** y
**optimización de jobs**.

## Estructura

```
practica-28/
├── kafka.ipynb            Sesión 1: Structured Streaming con Kafka
├── optimizaciones.ipynb   Sesión 2: optimización de jobs
└── README.md
```

## Kafka (`kafka.ipynb`)

- Publicar y leer mensajes en **topics**, y ver cómo se reparten por clave en las particiones.
- Leer Kafka como flujo y convertir los mensajes **JSON en columnas**.
- Controlar los **offsets** y el **checkpoint** para retomar un job donde se quedó.
- Usar **ventanas de tiempo** y **watermarks** con los datos de Kafka.
- Usar **Kafka como destino**, publicando alertas en otro topic.
- Ver los **servicios de Azure** para streaming, como Stream Analytics (consulta de referencia).
- Montar un **pipeline completo** con pagos con tarjeta.

## Optimizaciones (`optimizaciones.ipynb`)

- Saber qué operaciones provocan un **shuffle**.
- **Particionado:** `repartition()` frente a `coalesce()` y el problema de los ficheros pequeños.
- **Shuffles:** `spark.sql.shuffle.partitions`, AQE, **broadcast join** y datos sesgados con **salting**.
- **Serialización:** UDF de Python frente a funciones de Spark, y tamaño en CSV frente a Parquet.
- **Persistencia:** `cache()` y `persist()`.
- Comparar un **pipeline antes y después de optimizar**.

## Cómo ejecutarlo

Abrir los notebooks en Jupyter (clúster Docker o Spark local) o en Databricks y ejecutar las celdas en orden.
El notebook de Kafka necesita además un broker de Kafka en marcha (o Azure Event Hubs en Databricks).
