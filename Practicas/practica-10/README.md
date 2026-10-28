# Práctica 10: CTAS, Tablas Temporales, Procedimientos Almacenados y Triggers

## Descripción de la Práctica
Este repositorio contiene la resolución completa de la **Práctica 10**, enfocada en el aprendizaje y aplicación de conceptos avanzados de SQL Server utilizando la base de datos **SonoraDB**. 

A lo largo de los ejercicios se han implementado y trabajado las siguientes tecnologías y metodologías:
* **CTAS (Create Table As Select):** Clonación rápida de estructuras y volcado de resultados en nuevas tablas.
* **Tablas Temporales y Variables de Tabla:** Manejo de ámbitos locales (`#`), globales (`##`) y en memoria (`@`), así como cargas y filtros en tablas de ensayo (*staging*).
* **Procedimientos Almacenados (*Stored Procedures*):** Modularización de consultas, uso de parámetros de entrada y salida (`OUTPUT`), manejo de transacciones seguras (`BEGIN TRAN`, `COMMIT`, `ROLLBACK`), control de errores con `TRY...CATCH` y registros de auditoría en bitácoras.
* **Triggers (Disparadores):** Automatización de reglas de negocio, control de tablas de auditoría mediante las tablas virtuales `inserted` y `deleted`, triggers de tipo `INSTEAD OF` y triggers DDL a nivel de base de datos.

---

## 📁 Estructura del Repositorio

El repositorio se encuentra organizado de la siguiente manera:

```text
practica-10/
├── Practica 10 - ctas_TempTable_sp_trg.md    # Documento principal en formato Markdown con los enunciados, explicaciones paso a paso y código fuente de la solución.
├── Practica 10 - ctas_TempTable_sp_trg.pdf   # Versión en PDF que recopila toda la práctica de forma visual, incluyendo los enunciados y las capturas de pantalla de la ejecución y salida de las consultas.
└── media/
    └── media/                                # Subcarpeta que almacena todas las capturas de pantalla utilizadas en los documentos para evidenciar el correcto funcionamiento de las consultas.