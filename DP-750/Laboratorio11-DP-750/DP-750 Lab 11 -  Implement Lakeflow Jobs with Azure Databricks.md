**DP-750 Lab 11 - Implement Lakeflow Jobs with Azure Databricks**

-   Se importó y configuró exitosamente el cuaderno de la canalización
    > utilizando cómputo serverless.

![](media\media\image9.png)

-   Se configuró la estructura en Unity Catalog creando el catálogo
    > personalizado y los esquemas correspondientes a la arquitectura de
    > medallón (bronze, silver y gold).

![](media\media\image19.png)

-   Se creó el volumen de aterrizaje en Unity Catalog, se descargaron
    > los registros de llamadas crudos (telecom_cdrs.csv) y se
    > persistieron en la tabla Delta de la capa Bronze.

![](media\media\image11.png)

![](media\media\image14.png)

![](media\media\image13.png)

-   Se aplicaron reglas de validación y limpieza de datos sobre la capa
    > Bronze (eliminando registros con duraciones negativas, nulos y
    > tipos inválidos) para estructurar y almacenar la información
    > limpia en la tabla Delta Silver.

![](media\media\image3.png)

![](media\media\image16.png)

-   Se procesaron las métricas operativas de red agrupadas por región y
    > tipo de red a partir de la capa Silver para generar el resumen
    > analítico consolidado en la tabla Delta Gold.

![](media\media\image17.png)

![](media\media\image10.png)

-   Se preparó el cuaderno para su integración en canalizaciones
    > compartiendo métricas mediante variables de tarea (taskValues) y
    > finalizando con un estado estructurado de éxito en formato JSON.

![](media\media\image5.png)

-   Se creó e implementó el trabajo de Lakeflow Jobs configurando la
    > tarea principal del cuaderno con cómputo serverless, parámetros
    > dinámicos de fecha y una ejecución de prueba exitosa.

![](media\media\image15.png)

![](media\media\image18.png)

-   Se incorporó una tarea SQL descendente en el DAG del trabajo para
    > consultar y resumir de forma automatizada las métricas analíticas
    > de la capa Gold tras finalizar el procesamiento principal.

![](media\media\image20.png)

![](media\media\image6.png)

-   Se configuró un activador basado en eventos de llegada de archivos
    > en el volumen de Unity Catalog con un intervalo de retardo para
    > agrupar lotes sucesivos de datos.

![](media\media\image2.png)

-   Se sustituyó el activador de archivos por una programación cron
    > diaria orientada a la actualización nocturna a las 02:00 hora de
    > Ámsterdam.

![](media\media\image1.png)

-   Se establecieron notificaciones de correo a nivel de trabajo y de
    > tarea ante fallos, silenciando las alertas intermedias para
    > optimizar la gestión operativa de incidencias.

![](media\media\image7.png)

-   Se configuraron políticas de reintentos automáticos ante errores
    > transitorios de almacenamiento y un umbral de tiempo límite para
    > asegurar la resiliencia y evitar bloqueos prolongados.

![](media\media\image8.png)

![](media\media\image4.png)

-   Se ejecutó y validó con éxito el flujo completo del trabajo
    > automatizado en la plataforma de Azure Databricks, confirmando la
    > correcta ejecución secuencial de todas las tareas.

![](media\media\image12.png)
