**Practica 05 - Roles y servicios de datos de Azure**

### **Ejercicio 1 --- Clasifica las fuentes.**

Clasifica cada fuente como estructurada, semiestructurada o no estructurada y justifica tu respuesta:

1. **Exportación diaria del ERP de compras en CSV.**
- Estructurada: ya que es un fichero CSV en el cual viene todo rodeando en columnas y filas (una tabla).

2. **Lecturas de temperatura de las cámaras frigoríficas enviadas cada 30 segundos en JSON.**
- Semiestructurada: ya que es un archivo JSON que puede tener campos distintos o anidados.

3. **Grabaciones MP3 del servicio de atención al cliente.**
- No estructurada: porque es un audio y no tiene un esquema interno que un sistema pueda interpretar directamente.

4. **Tabla Empleados de la base de datos de RR. HH.**
- Estructurada: ya que es una tabla con un esquema fijo.

5. **Logs de acceso de la tienda online.**
- Semiestructurada: No llega a ser una tabla, aunque se vayan guardando los datos con un orden.

6. **Fotografías de los lineales tomadas por los reponedores.**
- No estructurada: Al ser una imagen, sin esquema ni tabla, ni datos.

### **Ejercicio 2 --- Elige el formato**

Para cada escenario de Grupo Alimenta, elige el formato más adecuado y justifica la decisión:

1. **Un proveedor pequeño nos envía cada semana su tarifa de precios y solo sabe trabajar con Excel.**
- CSV: Es universal y lo podrá abrir directamente con Excel sin liarse.

2. **Almacenar 5 años de líneas de ticket para que los analistas estudien la estacionalidad de ventas por familia de producto.**
- Parquet: Al guardar por columnas, los analistas solo leen lo que necesitan y va rapidísimo sin cargar todo.

3. **Tabla de socios de fidelización que se actualiza a diario y sobre la que el delegado de protección de datos exige poder ver cómo estaba hace un mes.**
- Delta Lake: Guarda el historial de todo, así que podemos ver cómo estaba justo hace un mes.

4. **Flujo continuo de lecturas de temperatura de las cámaras frigoríficas.**
- Avro: Es el formato ideal para *streaming* porque es muy rápido escribiendo registro a registro según llegan.

5. **Recepción de pedidos de compra con un gran proveedor que usa EDI.**
- XML: Es el que se sigue usando siempre para conexiones EDI y sistemas antiguos de proveedores.

### **Ejercicio 3 --- OLTP u OLAP**

Indica si cada necesidad corresponde a un sistema transaccional o analítico:

1. **Aplicar un cupón de descuento en la caja.**
- Transaccional: Es una operación del día a día y una transacción rápida.

2. **Calcular la evolución de las ventas de productos ecológicos en los últimos 3 años.**
- Analítico: Toca leer datos históricos y hacer cálculos para entender cómo va el negocio.

3. **Consultar si queda aceite de oliva en la tienda de Valencia ahora mismo.**
- Transaccional: Es una consulta sobre datos actuales para funcionar en el momento.

4. **Detectar qué tiendas tienen más roturas de stock los lunes.**
- Analítico: Requiere leer mucha información y agruparla para analizarla y entender el negocio.

5. **Actualizar la dirección de entrega de un pedido online en curso.**
- Transaccional: Es una escritura pequeña y puntual sobre un dato actual para gestionar un pedido en marcha.

### **Ejercicio 4 --- ¿Qué rol es responsable?**

1. **El informe de ventas lleva dos días sin actualizarse porque ha fallado la carga nocturna.**
- Ingeniero de datos: Es el que vigila que los datos se copien bien por la noche y arregla las cosas si algo peta.

2. **Hay que restaurar la base de datos de la tienda online tras un borrado accidental.**
- Administrador de base de datos: Es el que hace las copias de seguridad y te salva si borras algo sin querer.

3. **Dirección quiere un nuevo gráfico de margen por familia de producto en el cuadro de mando.**
- Analista de datos: Es el encargado de pintar los gráficos y montar los informes visuales para los jefes.

4. **Atención al cliente quiere un asistente que responda "¿cuándo llega mi pedido?".**
- Ingeniero de IA: Es el que hace los chats automáticos y mete la inteligencia artificial en las aplicaciones.

5. **Hay que enmascarar los teléfonos de los socios antes de que lleguen a la capa analítica.**
- Ingeniero de datos: Es el que se encarga de limpiar los datos y ocultar cosas privadas por seguridad antes de guardarlos.

6. **Marketing quiere saber qué socios tienen mayor probabilidad de dejar de comprar en los próximos 3 meses.**
- Científico de datos: Es el que usa modelos para intentar predecir el futuro y ver qué van a hacer los clientes.

7. **Se debe decidir si la plataforma se construye en Fabric, en Databricks o combinando ambos.**
- Arquitecto de datos: Es como el jefe que elige qué tecnología o herramientas vamos a usar para montar todo.

8. **Dos departamentos presentan en el comité cifras distintas de "venta neta" para el mismo mes.**
- Analytics Engineer: Es el que pone una regla única para que todo el mundo calcule las cosas igual y los números siempre cuadren.

### **Ejercicio 5 : Investiga y arma un diagrama de arquitectura de capas (como el de la sección 8) con cada una de estas tecnologías:** 

- **Databricks (no Azure Databricks).**

![](./images/media/image5.png)

- **Microsoft Fabric. Es decir todo enteramente dentro de Fabric.**

![](./images/media/image1.png)

- **AWS.**

![](./images/media/image4.png)

- **GCP.**

![](./images/media/image6.png)

- **Herramientas Open Source ( el mas importante de todos ).**

![](./images/media/image10.png)

- **¿Y que pasa con Snowflake , dbt y DuckDB? ¿En que casos se utilizan? ¿En que capas se pueden incluir o con cuales otras tecnologías se puede combinar? Crear al menos 3 diagramas para este caso.**

![](./images/media/image3.png)

![](./images/media/image8.png)

![](./images/media/image9.png)

### **Sección 10: Caso práctico --- Plataforma de datos de Grupo Alimenta**

1. **Clasificación. Clasifica cada fuente (estructurada, semiestructurada, no estructurada) e indica si es OLTP, fichero o stream.**

- TPV y ERP (Azure SQL): Estructurada - Es nuestro sistema del día a día (OLTP).
- App de fidelización (Cosmos DB): Semiestructurada al ser JSON - También es un sistema para operar en tiempo real (OLTP).
- Sensores (IoT): Semiestructurada -Llega como un flujo continuo (*stream*).
- Tarifas (CSV): Estructurada - Nos llega en formato fichero.
- Facturas (PDF): No estructurada - Son ficheros puros y duros.
- Meteorología y festivos (API): Semiestructurada - Se suele extraer en bloque una vez al día.

2. **Arquitectura. Dibuja una arquitectura con capas Bronze, Silver y Gold. Indica qué servicio de Azure usarías en cada paso y justifica si optas por Fabric, Databricks u otro stack.**

![](./images/media/image7.png)

3. **Formatos. Indica el formato de almacenamiento de cada capa y por qué.**

- Capa Bronze: Guardo los datos tal cual me llegan (en PDF, texto, etc.) para que entren rápido y sin dar problemas.
- Capas Silver y Gold: Aquí uso un formato (Delta o Parquet) que funciona como un súper zip: ocupa poco espacio, hace que los informes carguen rápido y, lo mejor, guarda un historial por si necesitas volver a como estaban los datos ayer.

4. **Modelo Gold. Diseña el esquema en estrella de ventas: tabla de hechos, granularidad, medidas y al menos cuatro dimensiones.**

![](./images/media/image2.png)

5. **Roles. Asigna cada paso de la arquitectura a uno de los siete roles vistos, incluyendo arquitecto de datos, analytics engineer y científico de datos.**

- Arquitecto: Es el que decidió usar todo en Fabric y cómo encajar las piezas.
- DBA: Cuida que los sistemas de las cajas y la app no se cuelguen.
- Ingeniero de datos: Monta las tuberías para mover la información y quita la basura que sobra.
- Analytics Engineer: Define la regla exacta de las métricas para que a todo el mundo le cuadren los números, y deja la tabla lista.
- Analista: Pinta los gráficos y monta el cuadro de mando.
- Científico de datos: Crea el modelo matemático para adivinar cuánto vamos a vender.
- Ingeniero de IA: Monta el chat inteligente para responder a los clientes.

6. **Métricas. Como analytics engineer, redacta la definición oficial de "rotura de stock" y dos pruebas de calidad que aplicarías a la tabla Gold.**

- Rotura de stock: La regla oficial sería "cuando el sistema marca que nos quedan 0 unidades o menos en el almacén, pero el producto sigue dado de alta para venderse".
- Controles de calidad: Pondría una alerta si aparece alguna venta con cantidades en negativo (que no sea una devolución) y otra regla para que no nos entre una venta de un código de producto que no existe en nuestra lista.

7. **Ciencia de datos. Indica qué tablas y variables necesitaría el científico de datos para el modelo de previsión de demanda y cómo escribirías sus predicciones de vuelta en la plataforma.**

- Necesita el histórico de ventas, el calendario y la meteorología. Cuando el modelo calcule su predicción, la guardamos como una tabla nueva en la capa Gold para que el equipo de compras la pueda usar directamente.

8. **Gobierno. Los datos de socios incluyen nombre, teléfono y correo. Explica qué harías en cada capa y qué papel juega Purview.**

- En Bronze guardamos los datos personales bajo llave. Al pasarlos a Silver y Gold, borramos o enmascaramos los teléfonos y correos para que nadie cotillee. Purview nos sirve de radar para saber siempre en qué carpetas están escondidos esos datos sensibles.

9. **IA. Explica qué datos necesitaría el ingeniero de IA para construir el asistente en Foundry y qué requisitos de calidad le exigirías como ingeniero de datos.**

- El chat necesita leer las tablas de pedidos, clientes y productos. Como ingeniero, le exigiría que los datos estén actualizados y sin errores. Si hay retrasos en los datos, el chat dará información falsa al cliente y tendremos quejas.

### **Sección 12: Repaso de conceptos** 

1. **Un fichero donde cada evento puede tener campos distintos y anidados es un ejemplo de dato:**
a\) Estructurado **b) Semiestructurado** c) No estructurado d) Binario

2. **¿Qué formato almacena juntos los valores de cada columna y es el estándar de facto de los lakehouses?**
a\) Avro b) CSV **c) Parquet** d) XML

3. **¿Qué aporta Delta Lake sobre Parquet?**
a\) Legibilidad humana **b) Un registro de transacciones con ACID y versionado** c) Almacenamiento orientado a filas d) Soporte exclusivo para imágenes

4. **Si una transacción crea un pedido pero falla la reserva de stock y se deshace todo, se está garantizando la:**
a\) Durabilidad **b) Atomicidad** c) Consistencia d) Disponibilidad

5. **En el patrón ELT, las transformaciones se realizan:**
a\) Antes de extraer b) En un servidor intermedio **c) En el sistema de destino** d) En la aplicación de origen

6. **¿Qué capa de la arquitectura medallón contiene datos limpios, deduplicados y con tipos estandarizados?**
a\) Bronze **b) Silver** c) Gold d) Platinum

7. **¿Qué rol es el responsable de monitorizar que los pipelines de carga se ejecutan correctamente?**
a\) DBA b) Analista de datos **c) Ingeniero de datos** d) Ingeniero de IA

8. **¿Qué característica de Azure Storage permite usarlo como data lake?**
a\) File shares b) Tables **c) Espacio de nombres jerárquico sobre Blob** d) Colas

9. **¿Cuál es la opción recomendada de orquestación cuando todo el trabajo de datos se realiza dentro de Microsoft Fabric?**
a\) Azure Data Factory **b) Fabric Data Factory** c) Azure Stream Analytics d) Azure Data Explorer

10. **¿Qué servicio usarías para trazar el linaje de un dato desde el TPV hasta un informe de Power BI?**
a\) Microsoft Foundry b) Azure Cosmos DB **c) Microsoft Purview** d) Azure Databricks

11. **Microsoft Fabric se ofrece como:**
a\) IaaS b) PaaS **c) SaaS** d) On-premises

12. **Una empresa necesita detectar en tiempo real cámaras frigoríficas que superan un umbral de temperatura. ¿Qué servicio encaja mejor?**
a\) Power BI **b) Azure Stream Analytics** c) Azure SQL Managed Instance d) Microsoft Purview

13. **¿Qué rol es responsable de que la métrica "venta neta" tenga una única definición oficial, probada y documentada?**
a\) DBA **b) Analytics engineer** c) Ingeniero de IA d) Científico de datos

14. **¿Qué rol construiría un modelo para predecir qué clientes dejarán de comprar en los próximos meses?**
a\) Analista de datos b) Arquitecto de datos **c) Científico de datos** d) DBA

15. **¿Qué rol decide si la plataforma de la empresa se organiza por dominios y qué servicios se usan en cada capa?**
**a) Arquitecto de datos** b) Analytics engineer c) Analista de datos d) Ingeniero de IA