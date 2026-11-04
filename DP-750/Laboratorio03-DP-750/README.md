# DP-750: Laboratorio 03 - Create and Organize Objects in Unity Catalog

## 📌 Descripción del Proyecto
Este repositorio contiene la resolución paso a paso del **Laboratorio 03** correspondiente a la preparación de la certificación **DP-750 (Azure Databricks Data Engineer Associate)**. 

En este laboratorio se ha diseñado e implementado un espacio de nombres completo en **Unity Catalog** para la institución académica ficticia *Lakeside University*. Se aplicaron principios de gobernanza de datos y la arquitectura Medallion (**Bronze, Silver y Gold**), abarcando desde la ingesta de archivos planos hasta la creación de vistas analíticas y funciones personalizadas.

### 🎯 Objetivos Implementados:
- **Gobernanza y Jerarquía:** Creación de catálogo y esquemas Medallion (`bronze`, `silver`, `gold`).
- **Modelado Relacional con Restricciones:** Tablas administradas Delta con claves primarias (`PRIMARY KEY`) y claves foráneas (`FOREIGN KEY`).
- **Capa Analítica:** Vistas estándar (`vw_student_enrollments`) y vistas agregadas de alto rendimiento (`vw_department_enrollment_stats`).
- **Almacenamiento no Estructurado / Semi-estructurado:** Configuración de Managed Volume (`raw_files`) y procesamiento mediante PySpark DataFrames.
- **Lógica Reutilizable (SQL UDF):** Función escalar `get_grade_classification` para categorización de notas.
- **Evolución de Esquemas y Metadatos:** Alteración DDL de tablas y asignación de etiquetas (`TAGS`) de gobernanza a nivel de catálogo.

---

## 📁 Estructura del Repositorio

```text
Laboratorio03-DP-750/
│
├── images/
│   └── media/                                          # Capturas de pantalla con las evidencias del laboratorio
│       ├── image1.png
│       ├── image2.png
│       └── ...
│
├── DP-750 Lab 03 - Create and Organize Objects in Unity Catalog.md   # Documentación detallada paso a paso (Markdown)
├── DP-750 Lab 03 - Create and Organize Objects in Unity Catalog.pdf  # Documentación exportada en PDF
└── README.md                                           # Archivo de descripción del proyecto
```

---

## 🛠️ Tecnologías Utilizadas
- **Plataforma:** Azure Databricks (Serverless / Unity Catalog Metastore)
- **Lenguajes:** SQL, PySpark, Python
- **Formatos:** Delta Lake, CSV
- **Gobernanza:** Unity Catalog (Catalogs, Schemas, Tables, Views, Volumes, UDFs, Tags)