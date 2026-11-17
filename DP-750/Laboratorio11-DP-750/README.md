# Laboratorio 11: Implement Lakeflow Jobs with Azure Databricks (DP-750)

## 📌 Descripción del Laboratorio
En este laboratorio implementamos y automatizamos una canalización de ingeniería de datos utilizando una arquitectura de medallón (**Bronze → Silver → Gold**) para procesar registros de llamadas CDR (*Call Detail Records*) de la compañía TelConnect. 

El flujo principal consistió en:
1. **Preparación y Procesamiento (Notebook):** Creación de la estructura en Unity Catalog, ingestión y limpieza de datos en la capa Bronze y Silver, y agregación de métricas de red en la capa Gold.
2. **Orquestación (Lakeflow Jobs):** Automatización del flujo mediante un trabajo de Azure Databricks estructurado con dependencias de tareas (Notebook + SQL Query), triggers basados en eventos de llegada de archivos y programación horaria mediante expresiones cron.
3. **Resiliencia y Monitoreo:** Configuración de políticas de reintentos automáticos, umbrales de tiempo de expiración (*timeouts*) y notificaciones ante fallos para asegurar la robustez operativa.

---

## 🚀 Resumen de Fases del Lab
- Parte 1: Configuración del entorno de Unity Catalog e implementación de las transformaciones de datos en la arquitectura de medallón a través de cuadernos de PySpark.

- Parte 2: Creación y parametrización de tareas en Lakeflow Jobs, integración de consultas de SQL Warehouse, configuración de activadores de almacenamiento/cron y gestión de políticas de reintentos y alertas.

---

## 📂 Estructura del Repositorio

El repositorio se encuentra organizado de la siguiente manera:

```text
Laboratorio11-DP-750/
│
├── README.md                                                 # Documentación general y descripción del repositorio
├── DP-750 Lab 11 - Implement Lakeflow Jobs with Azure Databricks.md    # Documento detallado en Markdown con los ejercicios, pasos y capturas
├── DP-750 Lab 11 - Implement Lakeflow Jobs with Azure Databricks.pdf   # Versión exportada en PDF con el informe completo del laboratorio
│
└── media/                                                    # Carpeta contenedora de los recursos visuales e imágenes de soporte
    └── (Capturas de pantalla de la ejecución y configuración en Databricks)