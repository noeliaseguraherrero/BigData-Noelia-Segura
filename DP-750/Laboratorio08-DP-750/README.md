# Lab 08_ Cleanse, transform, and load data into Unity Catalog

## 📌 Descripción del Laboratorio
En este laboratorio se aplicaron técnicas avanzadas de limpieza, transformación, tipado y estructuración de datos para la agencia inmobiliaria **Pristine Properties**. Se procesaron conjuntos de datos crudos provenientes de diversas sucursales en los Países Bajos, corrigiendo imprecisiones y problemas de calidad de datos para alimentar dashboards analíticos y modelos de mercado.

Entre las técnicas trabajadas destacan:
- **Perfilado de Datos:** Evaluación estadística de tablas con `ANALYZE TABLE`, `DESCRIBE TABLE EXTENDED` y PySpark `.describe()`.
- **Selección Estricta de Tipos de Datos:** Comparación de imprecisión entre `DOUBLE` y `DECIMAL`, evaluación de `TIMESTAMP` vs `TIMESTAMP_NTZ`, y estructuración de atributos complejas mediante `ARRAY`, `MAP` y `STRUCT`.
- **Tratamiento de Duplicados y Valores Faltantes:** Deduplicación SQL con `ROW_NUMBER()` y `QUALIFY`, deduplicación PySpark con `dropDuplicates()`, e imputación/eliminación de nulos con `dropna()` y `fillna()`.
- **Combinación Relacional de Tablas:** Joins internos y externos (*Left Joins*) para identificar agentes sin propiedades asignadas y listados sin ventas asociadas.
- **Remodelado de Datos (Pivot & Unpivot):** Transformación de filas a columnas (`PIVOT`) para conteo de propiedades y desnormalización de estructuras anchas a largas (`UNPIVOT`) sobre estadísticas de mercado.

---

## 📁 Estructura del Proyecto

```text
Lab 08_ Cleanse, transform, and load data into Unity Catalog/
├── README.md
├── Lab 08_ Cleanse, transform, and load data into Unity Catalog.md
├── Lab 08_ Cleanse, transform, and load data into Unity Catalog.pdf
└── media/
    ├── evidence_01_data_profiling.png
    ├── evidence_02_typed_tables_decimal.png
    ├── evidence_03_complex_types.png
    ├── evidence_04_deduplication_null_handling.png
    ├── evidence_05_joins_agents_sales.png
    └── evidence_06_pivot_unpivot_results.png
```

---

## 📋 Resumen de Pasos Realizados

1. **Ejercicio 1: Configuración de la Plataforma Pristine Properties**
   - Creación de la estructura de capas `bronze_realestate` y `silver_realestate` en Unity Catalog.
   - Carga de los 4 archivos CSV base (`listings`, `agents`, `sales`, `market_stats`) en el volumen administrado y en tablas Delta Bronze.

2. **Ejercicio 2: Profilado de Datos de Publicaciones**
   - Recolección de estadísticas de columnas con `ANALYZE TABLE ... COMPUTE STATISTICS FOR ALL COLUMNS`.
   - Extracción de métricas descriptivas con PySpark.

3. **Ejercicio 3: Selección de Tipos de Datos Correctos**
   - Corrección de precisión numérica mediante el casteo a `DECIMAL(12,2)`.
   - Evaluación del comportamiento de zonas horarias.
   - Manipulación y consulta de tipos complejos (`ARRAY`, `MAP`, `STRUCT` con `named_struct`).

4. **Ejercicio 4: Manejo de Duplicados y Valores Nulos**
   - Detección de duplicados en `property_id` y filtrado del registro más reciente con `QUALIFY ROW_NUMBER()`.
   - Deduplicación en PySpark y limpieza combinada de nulos con `dropna` y `fillna`.

5. **Ejercicio 5: Joins de Publicaciones con Agentes y Ventas**
   - `Inner join` entre publicaciones y agentes.
   - `Left join` con filtro de nulos para identificar agentes inactivos y publicaciones no vendidas.

6. **Ejercicio 6: Pivot y Unpivot de Estadísticas de Mercado**
   - Rotación de filas a columnas mediante `PIVOT` para contar propiedades activas por tipo.
   - Transformación de columnas mensuales a filas mediante `UNPIVOT`.