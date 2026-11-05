**DP-750 Lab 04 - Secure Unity Catalog Objects**

- **Import the lab notebook**

Importación exitosa del cuaderno de laboratorio 05
(govern-unity-catalog-objects.ipynb) en el entorno de Azure Databricks
Workspace.

![](images/media/image6.png)

Creación del esquema governance_lab en el catálogo lab05_dp750 para la
preparación del entorno del laboratorio.

![](images/media/image13.png)

Despliegue y carga inicial de las tablas customer_registrations y
vehicle_telemetry con comentarios descriptivos.

![](images/media/image10.png)

Verificación de los objetos creados y exploración del linaje e historial
en Catalog Explorer dentro de lab05_dp750.governance_lab.

![](images/media/image15.png)

Asignación de etiquetas a nivel de tabla (domain y data_classification)
en customer_registrations para clasificación de confidencialidad.

![](images/media/image1.png)

Aplicación de etiquetas de información de identificación personal (PII)
en las columnas email y driver_license_no de customer_registrations.

![](images/media/image4.png)

Validación de etiquetas de tabla y columna mediante consultas a
system.information_schema.

![](images/media/image9.png)

![](images/media/image2.png)

Configuración de propiedades Delta de retención de historial y archivos
eliminados a 14 días en vehicle_telemetry.

![](images/media/image14.png)

Ejecución de borrado de registros del vehículo VH-003 en cumplimiento
del derecho al olvido según el RGPD.

![](images/media/image8.png)

Ejecución del comando VACUUM en vehicle_telemetry con un periodo de
retención de 168 horas para purgar físicamente los datos borrados.

![](images/media/image16.png)

Activación de la optimización predictiva en el esquema governance_lab
para automatizar tareas periódicas de mantenimiento.

![](images/media/image5.png)

Consulta alternativa a information_schema.tables para listar las tablas
activas del catálogo lab05_dp750 ante restricciones de permisos en el
esquema system.access.

![](images/media/image11.png)

Inspección del historial de versiones Delta en vehicle_telemetry para
auditar las operaciones de actualización y borrado.

![](images/media/image7.png)

Simulación de consulta de auditoría de accesos sobre
customer_registrations registrando el usuario actual ante restricciones
en system.access.audit.

![](images/media/image17.png)

Auditoría alternativa de eventos de permisos en objetos del catálogo
lab05_dp750 utilizando information_schema.

![](images/media/image12.png)

Resumen de la actividad de usuario en Unity Catalog mediante conteo de
objetos administrados en lab05_dp750.

![](images/media/image3.png)