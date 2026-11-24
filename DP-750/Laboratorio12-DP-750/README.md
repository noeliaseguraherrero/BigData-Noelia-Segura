# Laboratorio 12: Implement Development Lifecycle Processes in Azure Databricks

## Descripción

En este laboratorio trabajamos con procesos del ciclo de vida de
desarrollo en Azure Databricks.

Primero, instalamos y utilizamos **pytest** para crear y ejecutar
pruebas unitarias de una función de transformación, comprobando que las
pruebas se ejecutaban correctamente.

Después, configuramos un **Declarative Automation Bundle**. Instalamos y
configuramos Databricks CLI, creamos el archivo `databricks.yml` y
preparamos dos notebooks de ejemplo: `validate.py` y `transform.py`.

Por último, validamos la configuración, previsualizamos el despliegue y
desplegamos el Bundle en el entorno de desarrollo (`dev`). Comprobamos
en el workspace de Databricks que el Job se había creado correctamente y
que contenía las dos tareas con su dependencia.

## Resultado

Se completaron las pruebas con pytest y se desplegó correctamente el Job
`development-order-pipeline` en Databricks.
