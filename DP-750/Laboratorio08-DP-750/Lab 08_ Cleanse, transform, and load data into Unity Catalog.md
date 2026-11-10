**Lab 08: Cleanse, transform, and load data into Unity Catalog**

* Se configuró la estructura de Unity Catalog creando los esquemas

  > Bronze y Silver junto con el volumen raw_files para la zona de
  > ingesta cruda.

![](media/media/image5.png)

* Se cargaron los 4 archivos CSV en la capa Bronze como tablas Delta

  > administradas con inferencia automática de esquema.

![](media/media/image4.png)

![](media/media/image1.png)

* Se ejecutó ANALYZE TABLE para recolectar las estadísticas de todas

  > las columnas en la tabla listings y se inspeccionó su metadato
  > extendido.

![](media/media/image3.png)

* Se generó el resumen estadístico de la tabla listings mediante el

  > método .describe() de PySpark para evaluar la distribución de
  > valores.

![](media/media/image18.png)

* Se creó la tabla listings_typed aplicando el tipo estricto

  > DECIMAL(12,2) a los precios de listado para evitar imprecisiones
  > por redondeo de coma flotante.

![](media/media/image6.png)

![](media/media/image7.png)

* Se evaluó la diferencia de comportamiento entre TIMESTAMP y

  > TIMESTAMP_NTZ ajustando la zona horaria de la sesión.

![](media/media/image2.png)

* Se estructuraron atributos complejos mediante los tipos ARRAY, MAP y

  > STRUCT, consultando sus elementos anidados directamente en SQL.

![](media/media/image14.png)

* Se identificaron los IDs de propiedades duplicados agrupando por

  > property_id con la cláusula HAVING COUNT(\*) > 1.

![](media/media/image9.png)

* Se deduplicó la tabla utilizando ROW_NUMBER() con QUALIFY para

  > conservar únicamente la última actualización de cada propiedad.

![](media/media/image11.png)

* Se aplicó la deduplicación en PySpark ordenando por last_updated

  > DESC y ejecutando dropDuplicates(
  >
  > $$
  > \'property_id\'
  > $$
  >
  > ).

![](media/media/image8.png)

* Se eliminaron los registros con precios nulos mediante dropna y se

  > imputaron los valores faltantes en bedrooms, bathrooms y status
  > usando fillna.

![](media/media/image12.png)

* Se realizó un inner join entre las tablas de publicaciones y agentes

  > para consolidar los datos del agente responsable de cada
  > propiedad.

![](media/media/image13.png)

* Se identificaron los agentes sin propiedades asociadas realizando un

  > left join y filtrando por listing_id IS NULL.

![](media/media/image10.png)

* Se filtraron las propiedades que no han sido vendidas ejecutando un

  > left join entre listings y sales identificando los nulos en
  > sale_id.

![](media/media/image15.png)

* Se aplicó la función PIVOT para transformar los tipos de propiedades

  > en columnas y contar las publicaciones activas por ciudad.

![](media/media/image16.png)

* Se utilizó UNPIVOT para desnormalizar las 12 columnas mensuales de

  > precios a una estructura vertical compuesta por city, month y
  > avg_price.

![](media/media/image17.png)