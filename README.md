# Big Data — Noelia Segura

¡Hola! Este repositorio contiene todas las prácticas, ejercicios y proyectos desarrollados para la asignatura de Big Data. Aquí iré organizando el contenido por carpetas a medida que avancemos en el curso.

## 📂 Prácticas Disponibles

### [Práctica 04: Desplegar un recurso real y medir su coste en Azure](./Practicas/practica-04/)
*   **Resumen:** Despliegue de una máquina virtual Linux (Ubuntu) en Microsoft Azure, configurando parámetros de creación, gestión de claves de acceso seguro (SSH) y estimación/medición de los costes de infraestructura.
*   **Tecnologías:** Microsoft Azure, Ubuntu, SSH (`.pem`), Calculadora de costes.
*   **Contenido principal:** Guía paso a paso en PDF, capturas de pantalla, estimación en Excel y clave de acceso.

### [Práctica 05: Roles y servicios de datos de Azure](./Practicas/practica-05/)
*   **Resumen:** Resolución de ejercicios prácticos sobre clasificación de fuentes de datos, elección de formatos optimizados (Parquet, Delta, Avro), diferencias entre sistemas OLTP y OLAP, y distribución de responsabilidades entre roles del ecosistema de datos (Data Engineer, Analytics Engineer, Científico de datos, etc.). Incluye también arquitecturas multi-nube y un caso práctico completo para "Grupo Alimenta".
*   **Tecnologías:** Microsoft Fabric, Databricks, AWS, GCP, Open Source, Delta Lake, Purview.
*   **Contenido principal:** Documento PDF con la resolución detallada de los bloques teóricos, arquitecturas en capas (Medallón), esquemas en estrella y el test de repaso de conceptos.

### [Práctica 06: Servicios de Azure para DB SQL y NoSQL](./Practicas/practica-06/)
*   **Resumen:** Creación y gestión de bases de datos relacionales con Azure SQL Database, exploración de almacenamiento en la nube mediante Blob Storage y Data Lake Gen2, configuración de recursos compartidos con Azure Files, y despliegue de bases de datos NoSQL orientadas a documentos usando Azure Cosmos DB.
*   **Tecnologías:** Azure SQL Database, Azure Storage, Data Lake Gen2, Azure Files, Azure Cosmos DB (NoSQL), SQL, JSON.
*   **Contenido principal:** Documento PDF y Markdown con la práctica paso a paso, scripts de prueba (JSON) y consultas SQL/NoSQL.

### [Práctica 07: Caso de Estudio SonoraDB](./Practicas/practica-07/)
*   **Resumen:** Desarrollo integral de consultas SQL avanzadas y administración de bases de datos sobre el caso de estudio **SonoraDB** (plataforma de streaming musical). Abarca desde filtros básicos, manejo de nulos y funciones de agregación, hasta cruces complejos (`JOIN`, `Self Join`), uniones verticales (`UNION`), definición de esquemas DDL (`CREATE TABLE`, `ALTER TABLE`), restricciones de integridad y control de transacciones.
*   **Tecnologías:** SQL Server 2022, SSMS (SQL Server Management Studio), T-SQL, DDL, DML, Transacciones.
*   **Contenido principal:** Documento PDF y Markdown con los ejercicios paso a paso, diagrama entidad-relación de la base de datos, carpeta con los scripts `.sql` ejecutables y capturas de pantalla de los resultados.

### [Laboratorio 04 - DP-800: Configuración de herramientas asistidas por IA](./DP-800/Laboratorio04-DP-800/)
*   **Resumen:** Implementación y configuración de herramientas de desarrollo de bases de datos asistidas por inteligencia artificial. Abarca el aprovisionamiento de bases de datos Azure SQL, configuración de GitHub Copilot en Visual Studio Code, creación de archivos de instrucciones personalizadas (`copilot-instructions.md`), generación de procedimientos almacenados y vistas mediante prompts, explicación de código y optimización de consultas SQL.
*   **Tecnologías:** Azure SQL Database, Visual Studio Code, GitHub Copilot, GitHub Copilot Chat, T-SQL, SQL Server (mssql).
*   **Contenido principal:** Guía paso a paso en PDF y Markdown, carpeta de configuración `.github`, scripts de T-SQL (`.sql`) y capturas de pantalla de los resultados (`images/`).

### [Laboratorio 05 - DP-800: Implementación de seguridad y cumplimiento en SQL](./DP-800/Laboratorio05-DP-800/)
*   **Resumen:** Implementación de medidas avanzadas de seguridad y cumplimiento normativo en bases de datos Azure SQL. Abarca el aprovisionamiento de la base de datos, inserción de datos sensibles, configuración de enmascaramiento dinámico de datos (Dynamic Data Masking) para ocultar información confidencial a usuarios sin privilegios, y la aplicación de seguridad a nivel de fila (Row-Level Security - RLS) basada en la región de ventas.
*   **Tecnologías:** Microsoft Azure, Azure SQL Database, Visual Studio Code, T-SQL, Enmascaramiento Dinámico de Datos, Seguridad a Nivel de Fila (RLS).
*   **Contenido principal:** Guía paso a paso en PDF y Markdown, scripts de T-SQL, y capturas de pantalla de los resultados y validaciones de seguridad (`images/`).

### [Práctica 08: Subqueries, CTEs y Vistas en SQL Server](./Practicas/practica-08/)
*   **Resumen:** Desarrollo avanzado de consultas analíticas sobre **SonoraDB**, enfocándose en modularización de código, pipeline de transformación de datos y optimización. Incluye subconsultas (escalares, correlacionadas y anti-joins con `NOT EXISTS`), expresiones de tabla comunes (CTEs simples, encadenadas y recursivas para jerarquías y árboles de géneros), control de transacciones, uso de `WITH CHECK OPTION`, blindaje con `SCHEMABINDING`, vistas indizadas y la construcción de la capa de BI (`vw_bi_*`) para integración con Power BI.
*   **Tecnologías:** SQL Server 2025 / 2022, SSMS (SQL Server Management Studio), T-SQL, CTEs Recursivas, Vistas Indizadas (`NOEXPAND`), `SCHEMABINDING`, `WITH CHECK OPTION`.
*   **Contenido principal:** Documento fuente en Markdown, guía completa en PDF con resolución detallada y capturas de pantalla de resultados, carpeta de imágenes (`images/`) y capa completa de vistas para cuadro de mando.

### [Laboratorio 06 - DP-800: Optimización del Rendimiento de Bases de Datos](./DP-800/Laboratorio06-DP-800/)
*   **Resumen:** Diagnóstico y optimización del rendimiento en Azure SQL Database mediante herramientas avanzadas. Abarca el aprovisionamiento con datos de muestra (80,000 pedidos), activación y análisis con Query Store, identificación de lecturas lógicas y creación de índices de cobertura no agrupados, identificación de consultas costosas vía DMVs, detección y mitigación de regresiones de plan (*Parameter Sniffing*) mediante *Force Plan*, control de concurrencia con *Query Store Hints* (`MAXDOP 1`) y diagnóstico/resolución de bloqueos y transacciones huérfanas.
*   **Tecnologías:** Azure SQL Database (Hyperscale Serverless), SSMS (SQL Server Management Studio), T-SQL, Query Store (*Force Plan*, *Hints*), DMVs (`sys.dm_exec_requests`, `sys.dm_db_missing_index_*`).
*   **Contenido principal:** Documento fuente en Markdown (`lab06.md`), memoria técnica en PDF y DOCX, carpeta de capturas de pantalla (`images/`) y scripts de diagnóstico y forzado de planes.

### [Laboratorio 07 - DP-800: Implementación de CI/CD para Proyectos de Bases de Datos SQL](./DP-800/Laboratorio07-DP-800/)
-   **Resumen:** Implementación de un flujo completo de integración y despliegue continuo (CI/CD) para bases de datos utilizando Azure SQL Database y GitHub Actions. Abarca el aprovisionamiento de bases de datos Azure SQL, configuración del entorno de desarrollo con Git, creación y estructuración de proyectos de bases de datos SQL (`sqlproj`), compilación local de artefactos `.dacpac`, configuración de secretos en GitHub y automatización de despliegues mediante canalizaciones.
-   **Tecnologías:** Microsoft Azure, Azure SQL Database, Visual Studio Code, Git, GitHub Actions, .NET SDK, SQL Server Database Projects (`.sqlproj`).
-   **Contenido principal:** Guía paso a paso en documento Markdown (`.md`), versión en PDF de los pasos con sus respectivas capturas de verificación, y carpeta con las capturas de los pasos realizados (`media/`).

### [Práctica 10: CTAS, Tablas Temporales, Procedimientos Almacenados y Triggers](./Practicas/practica-10/)
-   **Resumen:** Creación y gestión avanzada de objetos y lógica de programación en SQL Server utilizando el caso de estudio **SonoraDB**. Abarca la clonación de datos con CTAS, el manejo de tablas temporales locales y globales (`#` y `##`), variables de tabla, el desarrollo modular mediante procedimientos almacenados con control de transacciones y manejo de errores (`TRY...CATCH`), y la automatización con triggers de filas (`inserted` / `deleted`), `INSTEAD OF` y triggers DDL a nivel de base de datos.
-   **Tecnologías:** SQL Server, SSMS (SQL Server Management Studio), T-SQL, CTAS, Tablas Temporales, Stored Procedures, Triggers DDL y DML.
-   **Contenido principal:** Documento en Markdown y PDF con la resolución de los ejercicios paso a paso, explicaciones detalladas, scripts ejecutables y la carpeta `media/` con todas las capturas de pantalla de la ejecución y salida de las consultas.

### [Laboratorio 08 - DP-800: Integración de soluciones SQL con servicios de Azure (Data API Builder)](./DP-800/Laboratorio08-DP-800/)
-   **Resumen:** Configuración y despliegue de Data API Builder (DAB) para exponer bases de datos relacionales en Azure SQL / SQL Server como APIs modernas (REST y GraphQL). Abarca la creación de una base de datos de ejemplo con tablas y vistas, instalación y uso de la DAB CLI, definición de configuraciones iniciales, establecimiento de mapeos de campos y relaciones bidireccionales, adición de vistas como entidades de solo lectura, y pruebas de funcionamiento local.
-   **Tecnologías:** Microsoft Azure, SQL Server, Data API Builder (DAB CLI), .NET SDK, REST, GraphQL, JSON.
-   **Contenido principal:** Guía paso a paso en documento Markdown (`.md`), memoria técnica en PDF con los enunciados y capturas de pantalla de la solución, y la carpeta de recursos gráficos (`imagenes/`).

### [Práctica 11: Implementación de Modelo Data Vault en SQL Server](./Practicas/practica-11/)
-   **Resumen:** Diseño e implementación práctica de una arquitectura **Data Vault** en SQL Server 2025. Abarca desde la capa Stage y la creación de Hubs, Satellites y Links en el Raw Vault con control histórico de versiones, hasta la construcción del Business Vault y vistas de consumo en el Data Mart, incluyendo rutinas de carga incremental.
-   **Tecnologías:** SQL Server 2025, SSMS (SQL Server Management Studio), T-SQL, Arquitectura Data Vault (Hub, Satellite, Link), Business Vault, Data Mart.
-   **Contenido principal:** Documento PDF con los enunciados y capturas de pantalla, archivo de origen, scripts T-SQL ejecutables y carpeta con capturas de resultados.

### [Laboratorio 09 - DP-800: Generación y actualización de embeddings en Azure SQL Database](./DP-800/Laboratorio09-DP-800/)
-   **Resumen:** Implementación de capacidades de Inteligencia Artificial y búsqueda semántica directamente en bases de datos relacionales. Abarca el aprovisionamiento de Azure SQL Database con datos de muestra (AdventureWorksLT), configuración de proyectos en Microsoft Foundry e implementación de modelos de OpenAI (`gpt-5.4-mini` y `text-embedding-3-small`), establecimiento de acceso seguro mediante identidades administradas, creación de tablas vectoriales y generación de embeddings en lotes usando T-SQL, validación de búsqueda por similitud con `VECTOR_DISTANCE`, y gestión del mantenimiento de vectores obsoletos.
-   **Tecnologías:** Microsoft Azure, Azure SQL Database (Hyperscale Serverless), Microsoft Foundry, Azure OpenAI, T-SQL, Vectores (`VECTOR(1536)`), Identidades Administradas.
-   **Contenido principal:** Guía paso a paso en documento Markdown (`.md`), memoria técnica en PDF (`DP-800 Lab 09 - Generate and update embeddings in Azure SQL Database.pdf`) con los pasos y capturas de evidencia, y la carpeta `imagenes/` con los recursos gráficos del proceso.

### [Laboratorio 00 - DP-750: Configuración del entorno de Azure Databricks](./DP-750/Laboratorio00-DP-750/)
-   **Resumen:** Preparación del entorno de Azure Databricks para los laboratorios de la certificación DP-750. Abarca el uso de Azure Cloud Shell, la revisión de las políticas de la suscripción para identificar las regiones permitidas, y la ejecución de un script en Bash que registra el proveedor de Databricks y prueba las regiones una a una hasta desplegar el grupo de recursos `rg-dp750` y el workspace Premium `adb-dp750` en Norway East (Italy North no admite Azure Databricks).
-   **Tecnologías:** Microsoft Azure, Azure Cloud Shell, Azure CLI, Bash, Azure Policy, Azure Databricks (Premium).
-   **Contenido principal:** Memoria del laboratorio en Markdown (`.md`) y PDF (`DP-750 Lab 00 - Set up your Azure Databricks environment.pdf`) con los pasos y capturas de evidencia, y la carpeta `images/` con los recursos gráficos del proceso.

### [Laboratorio 01 - DP-750: Exploración de Azure Databricks](./DP-750/Laboratorio01-DP-750/)
-   **Resumen:** Primer contacto con el workspace de Azure Databricks. Abarca la exploración de la interfaz, el uso de Genie Code (asistente de IA integrado), la creación del volumen gestionado `lab_data` en Unity Catalog y la subida del dataset `routes.csv` de CityMoves Transit, la importación de un notebook conectado a cómputo Serverless y la resolución de ejercicios con Python, SQL mediante el comando mágico `%sql` y documentación en Markdown.
-   **Tecnologías:** Azure Databricks, Unity Catalog (volúmenes), Genie Code, Notebooks, Serverless Compute, Python, SQL, Markdown.
-   **Contenido principal:** Memoria del laboratorio en Markdown (`.md`) y PDF (`DP-750 Lab 01 - Explore Azure Databricks.pdf`) con los pasos y capturas de evidencia, y la carpeta `images/` con los recursos gráficos del proceso.

### [Laboratorio 02 - DP-750: Selección y configuración de cómputo en Azure Databricks](./DP-750/Laboratorio02-DP-750/)
-   **Resumen:** Laboratorio dedicado a seleccionar y configurar recursos de cómputo en Azure Databricks. Se importó el notebook `02-select-and-configure-compute.ipynb` en el Workspace mediante Import > File. **Incidencia:** la suscripción de Azure no disponía de cuota suficiente de núcleos (vCPU) para aprovisionar el clúster all-purpose requerido, por lo que el laboratorio no pudo completarse.
-   **Tecnologías:** Azure Databricks, Notebooks, Clústeres all-purpose, Cuotas de vCPU de Azure.
-   **Contenido principal:** Memoria del laboratorio en Markdown (`.md`) y PDF (`DP-750 Lab 02 - Select and Configure Compute in Azure Databricks.pdf`) con los pasos realizados y la incidencia, y la carpeta `images/` con los recursos gráficos del proceso.

---
*Repositorio actualizado y gestionado por Noelia Segura.*
