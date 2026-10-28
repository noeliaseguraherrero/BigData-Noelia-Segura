# DP-800 Lab 05: Implement data security and compliance with SQL

Este repositorio contiene la documentación, los scripts y las evidencias visuales correspondientes al **Laboratorio 5 de la certificación Microsoft DP-800**, enfocado en la implementación de medidas de seguridad, privacidad y cumplimiento normativo en bases de datos de Azure SQL.

---

## Resumen del Laboratorio

En este laboratorio se han abordado técnicas avanzadas de seguridad a nivel de base de datos para proteger información confidencial:

1. **Aprovisionamiento de Azure SQL Database:**
   * Creación de una base de datos en Azure (`SecurityLabDB`) con su respectivo servidor lógico.
   * Configuración de reglas de red y acceso seguro desde clientes autorizados.

2. **Creación de Tablas y Datos Sensibles:**
   * Generación de tablas de ejemplo (`Employees` y `Customers`).
   * Inserción de datos simulados que incluyen información confidencial (números de seguro social - SSN, salarios, correos electrónicos y números de tarjetas de crédito).

3. **Implementación de Enmascaramiento Dinámico de Datos (Dynamic Data Masking):**
   * Configuración de funciones de máscara (`partial`, `random`, `email`) para ocultar información sensible a los usuarios sin privilegios, permitiendo que los administradores sigan viendo los datos reales.

4. **Implementación de Seguridad a Nivel de Fila (Row-Level Security - RLS):**
   * Creación de esquemas de seguridad, funciones de predicado y políticas de seguridad para restringir el acceso a los registros de los clientes según la región de ventas asignada a cada usuario.

---

## 📁 Estructura del Repositorio

La organización de los archivos en el repositorio es la siguiente:

```text
├── images/                                                 # Carpeta que contiene las capturas de pantalla de los pasos del laboratorio
├── DP-800 Lab 05 - Implement data security and...md        # Documento principal en formato Markdown con el desarrollo paso a paso y evidencias
└── DP-800 Lab 05 - Implement data security and...pdf       # Versión en PDF exportada del laboratorio con el procedimiento detallado[cite: 1]
```

## Herramientas Utilizadas

* **Microsoft Azure Portal:** Para la creación y gestión de recursos en la nube.

* **Visual Studio Code:** Como entorno de desarrollo integrado junto con la extensión SQL Server para la ejecución de consultas T-SQL.