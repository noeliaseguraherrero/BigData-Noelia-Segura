# Práctica 07: Caso de Estudio SonoraDB 

Repositorio con la resolución completa de la práctica de SQL Server sobre la base de datos **SonoraDB**, abarcando desde consultas básicas hasta la administración de esquemas, restricciones y transacciones.

---

## 📁 Estructura del Repositorio

```text
practica-07/
│
├── .sql/                             # Scripts SQL con las soluciones de los ejercicios
├── images/                           # Capturas de pantalla de SSMS (consultas y resultados)
├── diagrama-sonora BD                # Imagen del diagrama entidad-relación de SonoraDB
├── Practica 07 - Caso de Estudio SonoraDB.md   # Práctica detallada en Markdown paso a paso
└── Practica 07 - Caso de Estudio SonoraDB.pdf  # Documento PDF completo de la práctica
```

## Resumen de Contenidos
* **Consultas Básicas y Filtros:** Uso de SELECT, WHERE, ORDER BY, rangos de fechas, comodines con LIKE/ESCAPE, manejo de NULL y paginación con OFFSET/FETCH.
* **Funciones y Expresiones:** Clasificación condicional (CASE), concatenación, cálculos de fechas (DATEDIFF) y conversión de tipos (CAST).
* **Agregaciones:** Estadísticas con GROUP BY y filtrado de grupos usando HAVING.
* **Uniones de Tablas:** Cruces mediante INNER JOIN, LEFT JOIN (para evitar pérdida de registros), Self Join y uniones verticales (UNION/UNION ALL).
* **DDL y DML:** Creación y modificación de tablas (ALTER TABLE), restricciones de integridad (PK, FK, CHECK, UNIQUE), inserciones, actualizaciones, borrados y control de transacciones (BEGIN/ROLLBACK).