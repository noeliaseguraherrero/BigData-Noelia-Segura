# Práctica 21 - Arquitecturas Lambda y Kappa

## Descripción

En esta práctica se implementan con **PySpark** en **Databricks** las dos arquitecturas clásicas de procesamiento de datos en Big Data:

- **Arquitectura Lambda:** combina una capa *batch* (datos históricos), una capa *speed* (tiempo real con Spark Structured Streaming) y una capa *serving* que unifica ambas vistas.
- **Arquitectura Kappa:** procesa todo como un único flujo de streaming sobre un log inmutable de eventos, y permite reprocesar el historial completo (*replay*) cuando cambia la lógica.

Además, se comparan distintos **formatos de almacenamiento de datos** (CSV, JSON, Parquet, Avro...) y se analizan sus ventajas e inconvenientes.

## Estructura

```
practica-21/
├── 01_arquitectura_lambda_pyspark   # Caso práctico de arquitectura Lambda (batch + speed + serving)
├── 02_arquitectura_kappa_pyspark    # Caso práctico de arquitectura Kappa (log inmutable + replay)
├── 03_formatos_datos_pyspark        # Comparativa de formatos de datos con PySpark
└── README.md
```
