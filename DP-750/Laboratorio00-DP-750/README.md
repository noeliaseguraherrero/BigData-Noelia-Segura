# DP-750 Lab 00 - Set up your Azure Databricks environment

## Descripción

Preparación del entorno de Azure Databricks que se usará en el resto de laboratorios del curso DP-750. Desde Azure Cloud Shell se revisaron las políticas de la suscripción (solo se permiten las regiones italynorth, norwayeast, germanywestcentral, switzerlandnorth y denmarkeast) y se ejecutó un script en Bash que registra el proveedor de Databricks y prueba esas regiones una a una. Como Italy North no admite Azure Databricks, el grupo de recursos `rg-dp750` y el workspace Premium `adb-dp750` se desplegaron en **norwayeast**. Por último, se abrió el workspace con "Launch workspace" para comprobar que el entorno estaba listo.

## Estructura de la carpeta

```
Laboratorio00-DP-750/
├── images/                                                        # Capturas de pantalla del laboratorio
├── DP-750 Lab 00 - Set up your Azure Databricks environment.md    # Memoria del laboratorio en Markdown
├── DP-750 Lab 00 - Set up your Azure Databricks environment.pdf   # Memoria del laboratorio en PDF
└── README.md                                                      # Este archivo
```
