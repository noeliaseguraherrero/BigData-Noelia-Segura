# DP-800 Lab 04: Configuración de herramientas asistidas por IA para el desarrollo de bases de datos

Este repositorio contiene la documentación, scripts y la estructura de archivos correspondiente al **Laboratorio 4** de la certificación **DP-800**. En este laboratorio, exploramos cómo integrar **GitHub Copilot** y directrices de desarrollo personalizadas en **Visual Studio Code** para optimizar y estandarizar la creación de código T-SQL sobre una base de datos en **Azure SQL**.

## Estructura del Repositorio

```text
├── .github/                       # Configuraciones e instrucciones personalizadas para GitHub Copilot
│   └── copilot-instructions.md    # Estándares de código T-SQL, convenciones de nombres y reglas de seguridad
├── .sql/                          # Scripts de T-SQL generados y utilizados durante la práctica
│   ├── usp_GetCustomerOrderSummary.sql  # Procedimiento almacenado de resumen de pedidos de clientes
│   ├── vw_ProductSalesAnalysis.sql      # Vista de análisis de ventas de productos
│   └── query_optimization.sql           # Script de ejemplo para optimización de consultas
├── images/                        # Capturas de pantalla de los pasos y resultados del laboratorio
├── DP-800 Lab 04 - Configure AI-assisted tools...md  # Archivo Markdown con la guía completa de la práctica
└── DP-800 Lab 04 - Configure AI-assisted tools...pdf # Versión en PDF exportada con los pasos y resultados
```

## Resumen de Pasos del Laboratorio

1. **Aprovisionar una Base de Datos Azure SQL:** Creación de una Azure SQL Database (`AdventureWorksLT`) con datos de ejemplo, entorno de desarrollo y conectividad pública.

2. **Configurar Visual Studio Code con GitHub Copilot:** Instalación de las extensiones requeridas (`GitHub Copilot Chat` y `SQL Server (mssql)`) y autenticación con una cuenta de GitHub con acceso a Copilot.

3. **Conectarse a la Base de Datos Azure SQL:** Establecimiento de la conexión desde Visual Studio Code hacia la base de datos utilizando autenticación SQL (`SQL Login`).

4. **Crear un Archivo de Instrucciones Personalizadas:** Configuración de `.github/copilot-instructions.md` para definir convenciones de nombres, estilo T-SQL, normas de seguridad y comentarios obligatorios.

5. **Generar Procedimientos Almacenados y Vistas con Copilot:** Uso del chat de Copilot en modo *Ask* para crear objetos que sigan estrictamente las directrices del equipo.

6. **Explicación y Optimización de Código:** Análisis de código existente (como CTEs recursivas) y obtención de sugerencias de optimización para mejorar el rendimiento de consultas complejas.

7. **Limpieza de Recursos (*Cleanup*):** Eliminación del grupo de recursos en Azure para evitar cargos innecesarios.

## Requisitos Previos

* Una suscripción activa de **Azure**.
* **Visual Studio Code** con las extensiones *SQL Server (mssql)* y *GitHub Copilot Chat*.
* Una cuenta de GitHub con suscripción activa a **GitHub Copilot**.