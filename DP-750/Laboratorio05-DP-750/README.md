# DP-750 Lab 05 - Govern Unity Catalog Objects

## Descripción
Este repositorio contiene la documentación completa y las evidencias de ejecución del **Laboratorio 05: Govern Unity Catalog Objects** correspondiente a la certificación **DP-750 (Implement Data Engineering Solutions using Azure Databricks)**.

En este laboratorio se abordan e implementan soluciones de gobernanza de datos sobre la plataforma **AutoSphere AG** en Azure Databricks utilizando **Unity Catalog**:
- **Clasificación y Etiquetado:** Aplicación de comentarios y etiquetas (*tags*) a nivel de tabla y columna (incluyendo PII).
- **Políticas de Retención:** Configuración del historial en tablas Delta Lake y purga mediante comandos `VACUUM`.
- **Mantenimiento Automatizado:** Activación de la optimización predictiva (*Predictive Optimization*) en esquemas.
- **Linaje e Historial de Datos:** Inspección del gráfico de linaje en Catalog Explorer e historial de versiones transaccionales.
- **Auditoría de Acceso:** Consultas de eventos de acceso, cambios de permisos y actividad de usuarios sobre el catálogo asignado (`lab05_dp750`).

---

## Estructura del Repositorio

La estructura de carpetas y archivos del repositorio es la siguiente:

```text
Laboratorio05-DP-750/
│
├── images/                                     # Carpeta con las capturas de pantalla de los resultados
│   ├── media/
│   │   ├── image1.png
│   │   ├── image2.png
│   │   └── ...
│
├── DP-750 Lab 05 - Govern Unity Catalog Objects.md    # Documentación completa en formato Markdown
├── DP-750 Lab 05 - Govern Unity Catalog Objects.pdf   # Documentación exportada a formato PDF
└── README.md                                   # Archivo con la descripción e información del repositorio
```

---

## Requisitos del Entorno
* **Plataforma:** Azure Databricks Workspace (Premium tier).
* **Catálogo Usado:** `lab05_dp750`
* **Esquema:** `governance_lab`
* **Cómputo:** Serverless Compute / Single User Cluster.