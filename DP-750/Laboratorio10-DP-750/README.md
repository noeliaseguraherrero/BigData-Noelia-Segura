# DP-750 Lab 10: Design and Implement Data Pipelines with Azure Databricks

## 📋 Descripción del Laboratorio
Este repositorio documenta el desarrollo del **Laboratorio 10** de la certificación **DP-750** (*Design and implement data pipelines with Azure Databricks*). El escenario se basa en **GlobStay**, un grupo hotelero que gestiona reservas a través de múltiples propiedades. El objetivo principal es diseñar, implementar y orquestar un pipeline de datos de extremo a extremo utilizando una **arquitectura en capas (Medallion: Bronze → Silver → Gold)** sobre Unity Catalog, automatizado mediante **Azure Databricks Lakeflow Jobs**.

---

## 🛠️ Resumen de la Práctica Realizada

### Parte 1: Desarrollo del Notebook (Arquitectura Medallón y Lógica)
1. **Capa Bronze (Ingesta):** Creación del catálogo y esquemas en Unity Catalog e ingesta de datos en bruto (*raw data*) con anomalías intencionadas.
2. **Capa Silver (Limpieza y Validación):** Aplicación de reglas de negocio para eliminar registros duplicados por `booking_id`, excluir nulos en `room_type`, validar la correcta secuencia de fechas (`check_out > check_in`) y filtrar tarifas inválidas ($\le 0$).
3. **Capa Gold (Analítica):** Construcción de tablas agregadas orientadas a negocio (`property_performance` y `channel_performance`) para calcular ingresos totales, pernoctaciones y rendimiento por canal de venta mediante Spark SQL.
4. **Manejo de Errores y Robustez:** Implementación de bloques `try/except` con clases de error de PySpark (`PySparkException`) y uso de `dbutils.notebook.exit()` para reportar estados al orquestador.
5. **Parametrización:** Uso de widgets (`dbutils.widgets`) para recibir parámetros en tiempo de ejecución y transferencia de variables entre tareas con `dbutils.jobs.taskValues`.

### Parte 2: Orquestación con Lakeflow Jobs
1. **Creación del Pipeline:** Configuración de un trabajo multipasos denominado `GlobStay Booking Pipeline`.
2. **Definición de Tareas Secuenciales (DAG):**
   - `ingest_bronze`: Ingesta inicial de datos en bruto.
   - `clean_silver`: Limpieza parametrizada (`layer=silver`) con política de reintentos automáticos (2 reintentos con intervalo de 60 segundos).
   - `aggregate_gold`: Agregación analítica final parametrizada (`layer=gold`).
3. **Monitoreo y Notificaciones:** Configuración de alertas automáticas ante fallos (`On failure`) y ejecución exitosa de extremo a extremo.

---

## 📂 Estructura del Repositorio

```text
Laboratorio10-DP-750/
│
├── README.md                                                                    # Documentación principal del repositorio
├── DP-750 Lab 10 - Design and implement data pipelines with Azure Databricks.md # Documento detallado en Markdown
├── DP-750 Lab 10 - Design and implement data pipelines with Azure Databricks.pdf # Informe oficial en formato PDF
│
└── media/ # Carpeta de recursos visuales y capturas
```
