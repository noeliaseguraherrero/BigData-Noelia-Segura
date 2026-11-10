**DP-750 Lab 07 - Ingest Data into Unity Catalog**

-   Se configuró la jerarquía de Unity Catalog creando los esquemas
    > bronze y silver junto con el volumen administrado raw_files para
    > actuar como zona de aterrizaje (landing zone) de archivos crudos.

![](media/media/image14.png)

-   Se generaron los archivos de prueba solar_readings.csv y
    > turbine_events.csv en el volumen de ingesta.

![](media/media/image10.png)

-   Se leyó el archivo CSV de lecturas solares desde el volumen
    > administrado utilizando PySpark con inferencia de esquema y
    > encabezado activados.

![](media/media/image11.png)

-   Se inspeccionó la estructura del DataFrame validando que las
    > columnas numéricas como power_kw e irradiance_w\_m2 fueron
    > correctamente tipadas.

![](media/media/image15.png)

-   Se persistieron las lecturas solares en la capa Bronze como una
    > tabla Delta administrada utilizando el modo overwrite para la
    > carga inicial.

![](media/media/image12.png)

-   Se verificó la ingesta en la tabla solar_readings confirmando la
    > presencia total de registros y filtrando las lecturas marcadas con
    > estado de falla.

![](media/media/image13.png)

-   Se creó la tabla Delta de destino turbine_events en la capa Bronze
    > definiendo explícitamente el esquema de datos requeridos.

![](media/media/image5.png)

-   Se utilizó el comando COPY INTO para cargar incrementalmente el
    > archivo de eventos de turbinas en la tabla Delta de Bronze.

![](media/media/image4.png)

-   Se comprobó la propiedad de idempotencia de COPY INTO re-ejecutando
    > la ingesta y verificando que no se generaron registros duplicados
    > en la tabla.

![](media/media/image9.png)

![](media/media/image3.png)

-   Se construyó la tabla resumida de capa Silver daily_solar_production
    > utilizando CREATE TABLE AS SELECT (CTAS) agregando la producción
    > por fecha y sitio.

![](media/media/image1.png)

![](media/media/image6.png)

-   Se configuró el flujo de lectura continuo con Auto Loader
    > (cloudFiles) especificando la ruta del esquema dinámico y la
    > inferencia automática de tipos para archivos CSV.

![](media/media/image2.png)

-   Se escribió el stream de Auto Loader en la tabla
    > solar_readings_stream usando trigger(availableNow=True) y
    > configurando un punto de control (checkpoint) para garantizar
    > procesamiento exacto una vez (exactly-once).

![](media/media/image8.png)

-   Se validó la ingesta de los 15 registros provenientes de las tres
    > oleadas de archivos en la tabla de streaming y se verificó la
    > preservación de la garantía exactly-once.

![](media/media/image7.png)