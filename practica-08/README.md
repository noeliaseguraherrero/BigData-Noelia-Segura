# Práctica 08 - Subqueries, CTEs y Vistas en SQL Server

Este repositorio contiene la resolución práctica y documentada de la **Práctica 08: Subqueries, Common Table Expressions (CTEs) y Vistas en SQL Server (SonoraDB)**. El objetivo principal es dominar el desarrollo de consultas complejas, la modularización de lógica analítica, el control de integridad en pipelines de datos y el diseño de la capa de acceso a datos para Power BI mediante vistas[cite: 4, 5, 50, 51].

---

## 📝 Descripción Resumida de la Práctica

A lo largo de los ejercicios de la práctica se han abordado tres bloques fundamentales[cite: 4]:

1. **Subconsultas (Subqueries) & Integridad:**
   * Uso de subconsultas escalares en cláusulas `WHERE` y `SELECT`[cite: 5].
   * Filtrado dinámico con `IN` y subconsultas anidadas[cite: 6].
   * Construcción de tablas derivadas en la cláusula `FROM`[cite: 6].
   * Subconsultas correlacionadas, operadores `EXISTS` / `NOT EXISTS` para anti-joins, detección de registros huérfanos y control de cargas incrementales sin duplicados (idempotencia).

2. **Expresiones de Tabla Comunes (CTEs):**
   * Creación de CTEs simples para simplificar lecturas.
   * Encadenamiento de CTEs (`limpiar` -> `enriquecer` -> `agregar`) como canalización/pipeline de datos.
   * **CTEs Recursivas:** Modelado de jerarquías organizativas (organigrama empresarial), recorridos de árboles jerárquicos (categorización de géneros y subgéneros a cualquier profundidad) y generación dinámica de secuencias temporales.

3. **Vistas en SQL Server & Capa de BI:**
   * Abstracción de lógica de negocio (definición unificada de "reproducción válida").
   * Seguridad mediante vistas de directorio (ocultación de datos sensibles como el `email`).
   * Control de actualizaciones y restricciones mediante `WITH CHECK OPTION`.
   * Blindaje de esquema mediante `WITH SCHEMABINDING` e impacto en modificaciones DDL de tablas base.
   * Creación de **Vistas Indizadas (Materializadas)** con `COUNT_BIG(*)` y `NOEXPAND` para optimización de rendimiento.
   * **Caso de Estudio SonoraDB:** Diseño e implementación de una capa completa de vistas analíticas (`vw_bi_*`) para alimentar un cuadro de mando en Power BI sin acceso directo a las tablas operativas.

---

## 📁 Estructura del Repositorio

A continuación se detalla la estructura física de la carpeta `practica-08`:

```text
practica-08/
├── images/
│   └── (Capturas de pantalla de la ejecución de consultas, vistas y resultados en SSMS)
├── Practica 08 - Subqueries, CTEs y vistas.md
├── Practica 08 - Subqueries, CTEs y vistas.pdf
└── README.md
```

### Contenido de Archivos y Carpetas
* **images/:** Carpeta que contiene todas las imágenes y capturas de pantalla de la ejecución en SQL Server Management Studio (SSMS).  
 * **Practica 08 - Subqueries, CTEs y vistas.md:** Documento fuente en formato Markdown con el desarrollo paso a paso de cada ejercicio, incluyendo los enunciados de negocio, explicaciones técnicas, fragmentos de código SQL y las evidencias en capturas de pantalla de los resultados y mensajes de salida.   
* **Practica 08 - Subqueries, CTEs y vistas.pdf:** Versión compilada y maquetada en PDF del documento de la práctica, ideal para lectura y entrega formal.   
