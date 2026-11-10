# DP-750 Lab 07 - Ingest Data into Unity Catalog

## 📌 Descripción del Laboratorio
En este laboratorio se diseñaron e implementaron diversas estrategias de ingesta de datos en Azure Databricks y Unity Catalog para **Solaris Energy**, una compañía de energía renovable con instalaciones eólicas y solares en Europa. 

Se abordaron los siguientes métodos y técnicas principales de ingesta:
- **Carga en Lote con PySpark DataFrames:** Lectura de archivos CSV crudos almacenados en un volumen administrado de Unity Catalog, inferencia de esquema y persistencia como tablas Delta en la capa Bronze.
- **Ingesta SQL Idempotente con `COPY INTO`:** Carga incremental de logs de eventos de turbinas eólicas evitando la duplicación de archivos procesados previamente.
- **Agregación e Ingesta CTAS:** Construcción de tablas resumidas en la capa Silver mediante `CREATE TABLE AS SELECT` (CTAS) agregando métricas diarias por sitio.
- **Streaming Continuo con Auto Loader:** Ingesta continua de archivos mediante la fuente `cloudFiles` con `spark.readStream`, detección automática de nuevos archivos en el volumen y procesamiento exacto una vez (*exactly-once*) utilizando marcas de control (*checkpoints*).

---

## 📁 Estructura del Proyecto

```text
DP-750 Lab 07 - Ingest Data into Unity Catalog/
├── README.md
├── DP-750 Lab 07 - Ingest Data into Unity Catalog.md
├── DP-750 Lab 07 - Ingest Data into Unity Catalog.pdf
└── media/
    ├── evidence_01_volume_setup.png
    ├── evidence_02_pyspark_batch_load.png
    ├── evidence_03_copy_into_idempotency.png
    ├── evidence_04_silver_ctas_summary.png
    └── evidence_05_autoloader_stream.png
```

---

## 📋 Resumen de Pasos Realizados

1. **Ejercicio 1: Configuración de la Jerarquía de Unity Catalog**
   - Creación de los esquemas `bronze_solaris` y `silver_solaris` en el catálogo activo.
   - Creación del volumen administrado `raw_files` para la recepción de archivos CSV crudos (`solar_readings.csv` y `turbine_events.csv`).

2. **Ejercicio 2: Ingesta en Lote mediante PySpark DataFrames**
   - Carga de datos solares con `spark.read` especificando inferencia de esquema y encabezado.
   - Análisis de esquema y persistencia en tabla Delta administrada en modo `overwrite`.

3. **Ejercicio 3: Ingesta Basada en SQL con `COPY INTO` y CTAS**
   - Definición del esquema explícito para la tabla `turbine_events`.
   - Ingesta incremental idempotente desde el volumen mediante `COPY INTO`.
   - Demostración de idempotencia re-ejecutando la ingesta sin generación de duplicados.
   - Generación de la tabla de resumen de capa Silver `daily_solar_production` mediante CTAS.

4. **Ejercicio 4: Ingesta Continua con Auto Loader**
   - Simulación de oleadas de archivos en el volumen `incoming/`.
   - Configuración de `spark.readStream` con el formato `cloudFiles`.
   - Escritura de stream continuo hacia la tabla Delta activada con `trigger(availableNow=True)` y punto de control (*checkpoint*).