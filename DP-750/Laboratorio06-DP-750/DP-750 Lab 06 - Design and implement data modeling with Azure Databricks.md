**DP-750 Lab 04 - Secure Unity Catalog Objects**

* Se detectó el catálogo activo del entorno labs_databricks y se creó

  > con éxito el esquema labs_databricks.silver para albergar la
  > arquitectura Medallion de dimensiones de clientes y hechos de
  > transacciones.

![](media/media/image11.png)

* Se diseñó y creó la tabla administrada dim_customer en el esquema

  > labs_databricks.silver con soporte para SCD Tipo 2, clave
  > sustituta autogenerada (IDENTITY), optimización por agrupamiento
  > líquido (CLUSTER BY customer_id) y trazabilidad habilitada
  > mediante Change Data Feed.

![](media/media/image5.png)

* Se creó la tabla de hechos fact_transactions en

  > labs_databricks.silver activando los valores predeterminados de
  > columna (DEFAULT 'GBP'), agrupamiento líquido multisubclave
  > (CLUSTER BY customer_id, transaction_date) y trazabilidad mediante
  > Change Data Feed.

![](media/media/image8.png)

* Se insertó la carga inicial de 8 clientes en

  > labs_databricks.silver.dim_customer asignando el rango de validez
  > predeterminado (2020-01-01 a 9999-12-31) y marcando los registros
  > como activos (is_current = true).

![](media/media/image10.png)

![](media/media/image7.png)

* Se cargó el conjunto de datos de cambios en la vista temporal

  > staging_customers con actualizaciones de residencia, segmento,
  > correo electrónico y un nuevo cliente.

![](media/media/image9.png)

* Se implementó el patrón SCD Tipo 2 en dos pasos: primero cerrando

  > las versiones anteriores con MERGE INTO actualizando valid_to e
  > is_current, e insertando a continuación las nuevas versiones y
  > clientes adicionales con INSERT INTO.

![](media/media/image6.png)

![](media/media/image13.png)

* Se consultó el historial completo de versiones del cliente C-1001,

  > confirmando la existencia de la versión histórica expirada
  > (London/Retail) y la versión actual activa (Oxford/Premium).

![](media/media/image14.png)

* Se realizó una consulta puntual (point-in-time lookup) filtrando por

  > el rango de fechas valid_from y valid_to para obtener el perfil
  > exacto de los clientes a fecha de 15 de junio de 2020.

![](media/media/image12.png)

* Se cargó el lote inicial de 10 transacciones bancarias en la tabla

  > labs_databricks.silver.fact_transactions.

![](media/media/image1.png)

* Se simularon correcciones de datos actualizando los montos y

  > descripciones de las transacciones TXN-003 y TXN-007 mediante
  > sentencias UPDATE.

![](media/media/image2.png)

* Se consultó la función table_changes() sobre fact_transactions desde

  > la versión 0 para auditar el historial completo de inserciones y
  > modificaciones con sus metadatos de commit.

![](media/media/image16.png)

* Se filtraron los resultados del Change Data Feed aislando los

  > registros de tipo update_postimage para generar la traza de
  > auditoría de cumplimiento regulatorio FCA.

![](media/media/image4.png)

* Se inspeccionó el registro de operaciones de la tabla mediante

  > DESCRIBE HISTORY para identificar las versiones, marcas de tiempo
  > y tipos de operación registrados en Delta Lake.

![](media/media/image3.png)

* Se utilizó el mecanismo de Time Travel con la cláusula VERSION AS OF

  > 1 para consultar el estado original de las transacciones previo a
  > la aplicación de las modificaciones.

![](media/media/image17.png)

* Se revirtieron las modificaciones ejecutando RESTORE TABLE a la

  > versión 1, restableciendo exitosamente los montos originales de
  > las transacciones sin necesidad de recurrir a respaldos externos.

![](media/media/image15.png)