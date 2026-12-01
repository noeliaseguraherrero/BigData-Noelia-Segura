# Certificación DP-800: Implementar Objetos de Programabilidad con SQL

En este repositorio guardo la práctica del laboratorio 2 de la certificación DP-800, donde implementamos y probamos distintos objetos de programabilidad en SQL Server dentro de la base de datos AdventureWorksLT.

---

## Resumen de lo realizado

En este ejercicio aplicamos las siguientes técnicas de programabilidad para centralizar la lógica de negocio y mejorar la mantenibilidad del sistema:

* **Vistas (VIEW):** Simplificación de consultas complejas mediante la vista vCustomerOrders para ocultar la lógica de cruces (JOIN).
* **Procedimientos Almacenados (STORED PROCEDURE):** Encapsulamiento de la operación AddOrderLineItem con control transaccional (BEGIN TRANSACTION, COMMIT, ROLLBACK) y gestión de errores (THROW).
* **Funciones Escalares (SCALAR FUNCTION):** Creación de fnOrderTotal para reutilizar el cálculo del importe total de un pedido.
* **Funciones con Valor de Tabla (INLINE TVF):** Implementación de GetCustomerOrders para devolver conjuntos de datos parametrizados y combinarlos mediante CROSS APPLY.
* **Desencadenadores (TRIGGER):** Creación del trigger trg_LogOrderTotalChange para capturar e insertar de forma automática auditorías en la tabla OrderAudit ante cambios en los detalles del pedido.

---

## Estructura del Repositorio

```text
├── Laboratorio 02 - Implement programmability objects with SQL.pdf
├── .sql/
│   ├── connect-AdventureWorksLT.sql
│   ├── create-auditable.sql
│   ├── ...
└── images/
    └── [Capturas de pantalla del resultado de cada consulta]
```

### Detalle de archivos:

* **`Laboratorio 02 - Implement programmability objects with SQL.pdf`**: Documento completo con las instrucciones del laboratorio y las capturas del paso a paso.
* **`.sql/`**: Carpeta con todos los scripts T-SQL ejecutados de forma ordenada.
* **`images/`**: Capturas de pantalla con la salida de las consultas en SSMS.

---

**Tecnologías utilizadas:** SQL Server 2025, SQL Server Management Studio (SSMS), Git & GitHub.
