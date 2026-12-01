# Práctica 27 - Structured Streaming en PySpark

## Descripción

En esta práctica he trabajado con **Structured Streaming**, la parte de PySpark que procesa datos que van llegando de
forma continua, en lugar de una foto fija como en batch. Resuelve los ejemplos de la **Clase 28**.

- **Del batch al streaming:** `spark.read` frente a `spark.readStream`, `isStreaming`, y por qué un flujo necesita
  esquema explícito y no admite `show()` ni `count()`.
- **Arquitectura:** fuente, transformaciones, sink, trigger (`availableNow`) y checkpoint; `maxFilesPerTrigger`,
  sink `memory` y `recentProgress`.
- **Checkpoint:** ingesta incremental sin procesar dos veces el mismo fichero.
- **Agregaciones y modos de salida:** `complete`, `update` y `append`, y `foreachBatch`.
- **Ventanas de tiempo:** fijas (`window`), deslizantes y de sesión (`session_window`).
- **Watermarks:** datos que llegan tarde, escritura en Parquet con `append` y `dropDuplicatesWithinWatermark`.
- **Joins flujo-estático:** `inner` y `left_anti` contra una tabla de dimensión.
- **Monitorización:** `lastProgress`, `stateOperators` y consultas activas.
- **Pipeline incremental completo:** extracción, limpieza, enriquecimiento, agregación y doble carga (tabla y Parquet).

## Estructura del repositorio

```
practica-27/
├── clase_28_pyspark_structured_streaming.ipynb   Ejemplos 1.1 a 9.1 resueltos y ejecutados
└── README.md
```

## Ejemplos incluidos

| Sección | Ejemplo | Caso |
|---|---|---|
| 1 | 1.1 | Viajes de una empresa de patinetes eléctricos |
| 2 | 2.1 | Pedidos de comida a domicilio |
| 3 | 3.1 | Tickets de una red de gasolineras |
| 4 | 4.1 / 4.2 | Incidencias de una operadora / entradas de una cadena de cines |
| 5 | 5.1 / 5.2 / 5.3 | Cámaras frigoríficas / visitas de un periódico / sesiones de una tienda online |
| 6 | 6.1 / 6.2 / 6.3 | Viajes de VTC / contadores de agua / pagos duplicados |
| 7 | 7.1 | Carrito de un supermercado online |
| 8 | 8.1 | Planta embotelladora |
| 9 | 9.1 | Cargadores de vehículos eléctricos |

## Cómo ejecutarlo

Abrir el notebook en Jupyter (clúster Docker o Spark local) o en Databricks y ejecutar las celdas en orden. La primera
celda detecta el entorno y la segunda define las funciones auxiliares. La versión del repositorio se ejecutó en el
clúster Docker (Spark 4.1.4) y las salidas coinciden con las de la clase.
