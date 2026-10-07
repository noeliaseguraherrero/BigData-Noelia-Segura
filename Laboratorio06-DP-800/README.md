# DP-800: Laboratorio 06 - Optimización del Rendimiento de Bases de Datos

Este repositorio contiene la documentación completa, las capturas de pantalla y los scripts T-SQL utilizados durante la realización del **Laboratorio 06 (Optimización del Rendimiento de Bases de Datos)** de la certificación de Microsoft **DP-800: Administering Active Directory Domain Services and Workloads**.

---

## Descripción de la Práctica

En esta práctica guiada se han abordado técnicas avanzadas de diagnóstico, monitoreo y optimización de rendimiento sobre **Azure SQL Database** utilizando **SQL Server Management Studio (SSMS)**. 

### Objetivos y tareas realizadas:
1. **Aprovisionamiento de Azure SQL Database:** Creación e inicialización de la base de datos `AdventureWorksLT` en un entorno Serverless Hyperscale.
2. **Generación de Carga de Trabajo (Workload):** Creación de la tabla `dbo.OrderHistory` poblada con 80,000 registros para realizar pruebas reales de consulta.
3. **Configuración de Query Store:** Habilitación, purgado y ajuste del modo de captura de métricas del Query Store en la base de datos.
4. **Análisis de Planes de Ejecución e Índices:** Diagnóstico de consultas con alto costo de I/O (*Clustered Index Scan*) y creación de un índice de cobertura no agrupado (`IX_OrderHistory_CustomerDate`) para optimizar lecturas (*Index Seek*).
5. **Uso de Vistas de Gestión Dinámica (DMVs):** Identificación de las consultas más costosas a nivel de CPU y consulta de las DMVs de sugerencias de índices faltantes (`sys.dm_db_missing_index_*`).
6. **Simulación y Detección de Regresiones (Parameter Sniffing):**
   * Inducción de una regresión de rendimiento mediante procedimientos almacenados (`dbo.GetCustomerOrders`).
   * Diagnóstico a través de la interfaz gráfica de Query Store (*Top Resource Consuming Queries*).
   * Solución mediante la aplicación de **Force Plan** sobre el plan con *Index Seek*.
7. **Uso de Hints de Query Store:** Aplicación de un Query Store Hint (`OPTION (MAXDOP 1)`) para forzar la ejecución mono-hilo de consultas con agregaciones complejas sin modificar el código fuente.
8. **Diagnóstico y Resolución de Bloqueos:** Identificación de cadenas de bloqueo y sesiones inactivas con transacciones pendientes (*head blockers*) utilizando `sys.dm_exec_requests` y `sys.dm_exec_sessions`, resolviendo el conflicto mediante `ROLLBACK TRANSACTION`.

---

## Estructura del Repositorio

A continuación se detalla la estructura de archivos del proyecto:

```text
Laboratorio06-DP-800/
│
├── images/                                     # Carpeta con las capturas de pantalla de cada paso
│   ├── image1.png
│   ├── image2.png
│   └── ...
│
├── DP-800 Lab 06 - Optimize database performance.pdf    # Versión PDF lista para lectura o impresión
├── DP-800 Lab 06 - Optimize database performance.md     # Memoria técnica detallada de los pasos ejecutados en Markdown