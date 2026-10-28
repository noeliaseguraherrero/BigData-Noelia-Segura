**DP-800 Lab 06 - Optimize database performance**

- **Provision an Azure SQL Database**

<!-- -->

- Se configura la base de datos AdventureWorksLT en entorno de
  desarrollo con nivel de nivel de servicio Hyperscale Serverless y
  redundancia local.

![](./images/media/image8.png)

![](./images/media/image4.png)

- Se establece la conectividad mediante endpoint público habilitando el
  acceso a servicios de Azure y agregando la IP cliente al firewall.

![](./images/media/image30.png)

- Se selecciona el origen de datos de muestra Sample para aprovisionar
  el esquema y tablas de AdventureWorksLT.

![](./images/media/image10.png)

- Se valida la configuración, se efectúa el despliegue del recurso y se
  accede a la base de datos Azure SQL aprovisionada.

<!-- -->

- **Create the test workload**

<!-- -->

- Se establece la conexión a la base de datos AdventureWorksLT en Azure
  SQL Database mediante SSMS.

![](./images/media/image29.png)

- Se ejecuta el script T-SQL para crear la tabla dbo.OrderHistory con
  datos simulados de 80,000 pedidos.

![](./images/media/image32.png)

- Se verifica mediante COUNT(*) la correcta creación de la tabla
  dbo.OrderHistory con un total de 80,000 registros.

![](./images/media/image26.png)

- **Enable and configure Query Store**

<!-- -->

- Se habilita Query Store en modo READ_WRITE con captura automática y se
  limpian los datos anteriores.

![](./images/media/image16.png)

- Se consulta sys.database_query_store_options confirmando que el estado
  actual de Query Store es READ_WRITE.

![](./images/media/image12.png)

- **Analyze execution plans and add a missing index**

<!-- -->

- Se activa el plan de ejecución real y se ejecuta la consulta de
  pedidos con STATISTICS IO habilitado para analizar el rendimiento.

![](./images/media/image2.png)

- Se identifica un Clustered Index Scan en la tabla OrderHistory y se
  registra el número inicial de lecturas lógicas desde la pestaña
  Messages.

![](./images/media/image28.png)

![](./images/media/image11.png)

- Se crea el índice IX_OrderHistory_CustomerDate compuesto por
  (CustomerID, OrderDate DESC) e incluyendo las columnas requeridas para
  evitar Key Lookups.

![](./images/media/image19.png)

- Se confirma en el plan de ejecución la transición a Index Seek y una
  reducción drástica de las lecturas lógicas.

![](./images/media/image18.png)

![](./images/media/image22.png)

- **Use DMVs to find the most expensive queries**

<!-- -->

- Se consultan las vistas DM_EXEC_QUERY_STATS y DM_EXEC_SQL_TEXT para
  identificar las 5 consultas con mayor tiempo promedio de CPU y
  lecturas lógicas.

![](./images/media/image23.png)

- Se ejecuta 5 veces la consulta del reporte de almacén sobre
  dbo.OrderHistory para registrar estadísticas de índices faltantes en
  el optimizador.

![](./images/media/image27.png)

![](./images/media/image17.png)

- *Se analizan las DMVs sys.dm_db_missing_index_ obteniendo la
  sugerencia de índice óptimo para las columnas Status y OrderDate
  basada en la métrica improvement_measure.*

![](./images/media/image34.png)

- **Simulate and detect a plan regression with Query Store**

<!-- -->

- Se configura Query Store en modo ALL, se sustituye el índice por uno
  no cubriente, se sesgan datos para CustomerID 1 y se crea
  dbo.GetCustomerOrders.

![](./images/media/image1.png)

![](./images/media/image13.png)

![](./images/media/image35.png)

![](./images/media/image9.png)

- Se fuerza el Parameter Sniffing compilando un plan de Clustered Index
  Scan y reutilizándolo para consultas de baja cardinalidad.

![](./images/media/image14.png)

- Se analiza la consulta en Top Resource Consuming Queries y se aplica
  Force Plan sobre el plan de ejecución con Index Seek.

![](./images/media/image31.png)

- Se confirma is_forced_plan = 1 mediante sys.query_store_plan y se
  restablece el índice IX_OrderHistory_CustomerDate con columnas
  incluídas.

![](./images/media/image24.png)

- **Apply a Query Store hint**

<!-- -->

- Se ejecuta la consulta compleja de agregación y se identifica un plan
  de ejecución en paralelo con operadores Gather Streams y flechas de
  paralelismo.

![](./images/media/image5.png)

- Se consulta sys.query_store_query_text para obtener el query_id
  correspondiente a la consulta de agregación.

![](./images/media/image25.png)

- Se aplica el Query Store hint OPTION (MAXDOP 1) para forzar la
  ejecución mono-hilo de la consulta sin modificar el código de la
  aplicación.

![](./images/media/image3.png)

- Se verifica en el plan de ejecución la eliminación del operador Gather
  Streams y se remueve el Query Store hint mediante
  sp_query_store_clear_hints.

![](./images/media/image21.png)

![](./images/media/image20.png)

- **Identify and resolve blocking**

<!-- -->

- Se inicia una transacción en la Ventana 1 actualizando la fila OrderID
  = 1 en dbo.OrderHistory sin ejecutar COMMIT para simular un bloqueo.

![](./images/media/image7.png)

- Se intenta actualizar el mismo OrderID = 1 desde la Ventana 2 quedando
  la sesión bloqueada a la espera de la liberación del recurso.

![](./images/media/image6.png)

- Se consultan sys.dm_exec_requests y sys.dm_exec_sql_text identificando
  el wait_type LCK_M_X y el id de la sesión bloqueante principal.

![](./images/media/image15.png)

- Se analiza la sesión bloquante mediante sys.dm_exec_sessions
  detectando un estado sleeping con una transacción pendiente.

![](./images/media/image33.png)

- Se ejecuta ROLLBACK TRANSACTION en la Ventana 1 liberando el bloqueo y
  permitiendo la ejecución inmediata del UPDATE en la Ventana 2.