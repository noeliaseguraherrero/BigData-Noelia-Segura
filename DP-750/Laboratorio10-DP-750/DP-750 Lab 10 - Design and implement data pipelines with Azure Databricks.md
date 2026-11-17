**DP-750 Lab 10 - Design and implement data pipelines with Azure
Databricks**

-   Se importó exitosamente el notebook del laboratorio 10 desde el
    > repositorio oficial y se configuró el entorno de ejecución
    > utilizando computación Serverless en Azure Databricks.

![](media\media\image13.png)

-   Se creó el catálogo y esquemas en Unity Catalog, y se realizó la
    > ingesta del conjunto de datos en bruto guardándolos en la tabla
    > Delta bookings_bronze bajo el esquema Bronze.

![](media\media\image12.png)

-   Se desarrolló la limpieza y validación de los datos aplicando
    > filtros para remover duplicados por ID, valores nulos en el tipo
    > de habitación, inconsistencias en las fechas de estancia y tarifas
    > menores o iguales a cero, almacenando el resultado en la tabla
    > bookings_silver.

![](media\media\image3.png)

-   Se construyeron las tablas analíticas agregadas en la capa Gold
    > (property_performance y channel_performance) mediante consultas
    > SQL para calcular métricas clave como el total de pernoctaciones,
    > ingresos por propiedad y rendimiento por canal de venta.

![](media\media\image15.png)

![](media\media\image8.png)

-   Se implementaron rutinas de manejo de excepciones utilizando la
    > clase PySparkException para la lectura segura de tablas y
    > estructuras orientadas a reportar de forma controlada el éxito o
    > fallo de la ejecución.

![](media\media\image1.png)

![](media\media\image16.png)

-   Se configuraron widgets de texto dinámicos en el notebook para
    > filtrar la información en tiempo de ejecución y se integraron
    > mecanismos de transferencia de variables mediante
    > dbutils.jobs.taskValues para la comunicación entre tareas del
    > pipeline.

![](media\media\image10.png)

![](media\media\image7.png)

-   Se creó un nuevo pipeline automatizado en Lakeflow Jobs titulado
    > \'GlobStay Booking Pipeline\' para gestionar la orquestación
    > secuencial de las capas del modelo de datos.

![](media\media\image2.png)

-   Se configuró la primera tarea del pipeline (ingest_bronze) apuntando
    > al notebook del laboratorio sobre un entorno de computación
    > Serverless.

![](media\media\image9.png)

-   Se añadió la tarea dependiente clean_silver, configurando parámetros
    > de ejecución en tiempo real (layer=silver) y una política de
    > tolerancia a fallos transitorios basada en reintentos automáticos.

![](media\media\image14.png)

-   Se incorporó la tarea aggregate_gold cerrando el ciclo de la
    > arquitectura Medallón, validando en el diagrama DAG la correcta
    > secuencia de dependencias lógicas entre las tres fases.

![](media\media\image11.png)

![](media\media\image6.png)

-   Se configuraron alertas automáticas por correo electrónico ante
    > incidencias de fallo (On failure) y se ejecutó con éxito el
    > pipeline de extremo a extremo, verificando el correcto
    > procesamiento y tiempos de duración en el historial de
    > ejecuciones.

![](media\media\image4.png)

![](media\media\image5.png)
