# DP-750 Lab 06 - Design and implement data modeling with Azure Databricks

## 📌 Descripción del Laboratorio
En este laboratorio se diseñó e implementó una plataforma de lakehouse analítica orientada a la entidad financiera **Northbank Financial**. El proyecto aborda requerimientos clave de ingeniería de datos para reporte regulatorio y cumplimiento normativo (FCA y Basilea III), incluyendo:
- **Gestión de Dimensión de Clientes (SCD Tipo 2):** Implementación del patrón de Slowly Changing Dimensions Tipo 2 mediante la sentencia `MERGE INTO` e `INSERT` secuencial para mantener la validez histórica de atributos que cambian con el tiempo.
- **Modelado de Hechos y Agrupamiento Líquido:** Almacenamiento eficiente de millones de transacciones bancarias mediante Delta Lake, optimizado con **Liquid Clustering** (`CLUSTER BY`) multi-clave.
- **Trazabilidad y Auditoría (Change Data Feed):** Configuración de Change Data Feed (CDF) para auditoría continua de modificaciones en registros mediante `table_changes()`.
- **Recuperación de Datos Históricos (Time Travel):** Consulta de versiones anteriores de datos mediante `VERSION AS OF` y restauración rápida del estado anterior de una tabla usando `RESTORE TABLE`.

---

## 📁 Estructura del Proyecto

```text
DP-750 Lab 06 - Design and implement data modeling with Azure Databricks/
├── README.md
├── DP-750 Lab 06 - Design and implement data modeling with Azure Databricks.md
├── DP-750 Lab 06 - Design and implement data modeling with Azure Databricks.pdf
└── media/
    ├── evidence_01_catalog_tables.png
    ├── evidence_02_scd2_merge.png
    ├── evidence_03_cdf_audit.png
    └── evidence_04_time_travel_restore.png
```

---

## 📋 Resumen de Pasos Realizados

1. **Ejercicio 1: Creación del Modelo de Datos en Unity Catalog**
   - Configuración del catálogo y esquema de capa Silver (`labs_databricks.silver`).
   - Creación de la tabla `dim_customer` con clave sustituta autogenerada (`IDENTITY`), Liquid Clustering por `customer_id` y Change Data Feed habilitado.
   - Creación de la tabla `fact_transactions` con Liquid Clustering por `(customer_id, transaction_date)` y CDF activo.

2. **Ejercicio 2: Implementación de SCD Tipo 2 para la Dimensión de Clientes**
   - Carga inicial de datos de clientes con vigencia predeterminada.
   - Proceso en dos pasos: expiración de versiones anteriores mediante `MERGE INTO` e inserción de nuevos estados/clientes con `INSERT INTO`.
   - Consultas de auditoría de historial completo y búsquedas puntuales en el tiempo (*Point-in-Time Lookup*).

3. **Ejercicio 3: Change Data Feed & Traza de Auditoría FCA**
   - Carga de transacciones e inserción de correcciones reales.
   - Extracción de la traza de auditoría con la función `table_changes()`.
   - Aislamiento de eventos de actualización (`update_postimage`) para informes regulatorios.

4. **Ejercicio 4: Delta Lake Time Travel**
   - Inspección del historial de commits mediante `DESCRIBE HISTORY`.
   - Consulta del estado previo de transacciones usando `VERSION AS OF`.
   - Reversión de cambios accidentales mediante `RESTORE TABLE`.