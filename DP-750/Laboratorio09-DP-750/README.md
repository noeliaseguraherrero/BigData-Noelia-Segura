# Laboratorio DP-750: Implement and Manage Data Quality Constraints in Unity Catalog

Este repositorio y entorno recogen la implementación de un pipeline de datos de calidad industrial utilizando **Azure Databricks**, **Lakeflow Spark Declarative Pipelines (DLT)** y **Unity Catalog**, siguiendo el caso de estudio de *ClearCover Insurance*.

## 📋 Descripción de la Práctica Realizada

Durante este laboratorio se ha diseñado y ejecutado una arquitectura Medallion completa para asegurar la calidad, la integridad y la evolución de esquemas en el procesamiento de reclamaciones de seguros:

* **1. Configuración del Entorno y Datos Base (`Bronze`):**
  * Creación y gestión de estructuras de datos (catálogos, esquemas y volúmenes) en Unity Catalog para el almacenamiento seguro y controlado de la información de origen.
  * Ingesta de un conjunto de datos iniciales en bruto (`claims_raw`) simulando la recepción de sistemas externos.

* **2. Exploración y Validación de Calidad de Datos (`Silver`):**
  * Implementación de reglas y expectativas avanzadas en el flujo de datos (`@dlt.expect_or_drop`, `@dlt.expect` y `@dlt.expect_or_fail`) para garantizar que campos críticos como identificadores, estados y montos cumplan con los estándares de negocio sin corromper el flujo principal.

* **3. Conversión de Tipos de Datos:**
  * Transformación de campos de texto no estructurados a tipos nativos seguros (`DATE` y `DECIMAL(12,2)`) utilizando funciones de casendos (`cast()`), descartando automáticamente aquellos registros con formatos corruptos o inválidos.

* **4. Manejo de Derivas de Esquema con Auto Loader (`Schema Evolution`):**
  * Configuración de Auto Loader (`cloudFiles`) con el modo de rescate (`schemaEvolutionMode='rescue'`) y la columna `_rescued_data`, permitiendo capturar columnas imprevistas o nuevas sin interrumpir ni bloquear el funcionamiento del pipeline.

* **5. Agregación y Analítica (`Gold`):**
  * Creación de vistas materializadas agregadas (`gold_claims_summary`) para consolidar conteos y montos totales de reclamaciones agrupadas por tipo y estado, facilitando la creación de informes y tableros analíticos.

* **6. Monitorización y Verificación:**
  * Análisis visual del grafo de ejecución de datos (DAG) en Databricks y validación final de los registros procesados mediante consultas analíticas independientes.

## 📂 Estructura del Repositorio

La organización de los archivos y recursos de esta práctica es la siguiente:

```text
Laboratorio09-DP-750/
├── README.md
├── DP-750 Lab 09 - Implement and Manage Data Quality Constraints in Unity Catalog.md
├── DP-750 Lab 09 - Implement and Manage Data Quality Constraints in Unity Catalog.pdf
└── media/
    └── (capturas de pantalla y evidencias del pipeline y consultas)
```
