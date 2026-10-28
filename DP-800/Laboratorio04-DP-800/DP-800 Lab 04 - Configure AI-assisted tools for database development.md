**DP-800 Lab 04 - Configure AI-assisted tools for database development**

- **Provision an Azure SQL Database**

1. Inicia sesión en el Portal de Azure y comienza el proceso de creación de una nueva base de datos SQL.

![](./images/media/image4.png)

2. Configura los parámetros básicos de la base de datos, incluyendo la suscripción, el grupo de recursos, el nombre de la base de datos AdventureWorksLT y los datos del nuevo servidor SQL.

![](./images/media/image22.png)

![](./images/media/image14.png)

3. Establece el método de conectividad como punto de conexión público y habilita el acceso para los servicios de Azure junto con tu dirección IP actual.

![](./images/media/image12.png)

4. Configura los ajustes adicionales seleccionando los datos de ejemplo (Sample) para precargar la base de datos con información de prueba de AdventureWorksLT.

![](./images/media/image3.png)

5. Revisa la configuración final, crea la base de datos y espera a que el despliegue se complete correctamente.

![](./images/media/image17.png)

- **Set up Visual Studio Code with GitHub Copilot**

1. Abre el panel de extensiones en Visual Studio Code utilizando el acceso directo del teclado o el menú lateral.

2. Busca e instala las extensiones de GitHub Copilot Chat y SQL Server (mssql) para habilitar el desarrollo asistido por IA.

![](./images/media/image16.png)

![](./images/media/image25.png)

3. Inicia sesión con tu cuenta de GitHub en Visual Studio Code para autenticar el acceso a GitHub Copilot.

![](./images/media/image2.png)

4. Verifica en la barra de estado que el icono de Copilot se muestre correctamente para confirmar que el asistente está activo.

- **Connect to the Azure SQL Database**

1. Selecciona el icono de SQL Server en la barra de actividad de Visual Studio Code para gestionar las conexiones a bases de datos.

2. Configura los parámetros de conexión introduciendo el nombre del servidor, la base de datos AdventureWorksLT, las credenciales de acceso y estableciendo la confianza en el certificado del servidor.

![](./images/media/image26.png)

3. Establece la conexión y verifica en el panel lateral que se muestren correctamente los objetos y tablas de la base de datos.

- **Create a custom instruction file for Copilot**

1. Abre o crea una carpeta en Visual Studio Code que servirá como directorio raíz para tu proyecto de base de datos.

2. Crea una carpeta llamada .github en el directorio raíz y añade dentro un archivo de texto denominado copilot-instructions.md.

3. Introduce las reglas de desarrollo, convenciones de nomenclatura, pautas de estilo T-SQL y requisitos de seguridad dentro del archivo de instrucciones para guiar a Copilot.

![](./images/media/image9.png)

- **Use Copilot to generate a stored procedure**

1. Crea un nuevo archivo SQL en tu proyecto con el nombre del procedimiento almacenado que vas a desarrollar.

![](./images/media/image13.png)

2. Abre el panel de chat de Copilot y verifica que el modo de interacción se encuentre configurado en "Ask".

![](./images/media/image15.png)

3. Envía una instrucción detallada a Copilot solicitando la creación del procedimiento almacenado basado en las tablas de la base de datos y las pautas de estilo.

![](./images/media/image24.png)

4. Revisa el código propuesto por la IA y realiza ajustes adicionales a través del chat si se requiere refinar la estructura o añadir comentarios.

5. Copia el código final validado del procedimiento almacenado y guárdalo en tu archivo SQL del proyecto.

![](./images/media/image1.png)

- **Use Copilot to generate a view**

1. Crea un nuevo archivo SQL en el proyecto denominado vw_ProductSalesAnalysis.sql para alojar la definición de la vista.

![](./images/media/image18.png)

2. Utiliza el panel de chat de Copilot para solicitar la generación de la vista aplicando las directrices de estilo y nomenclatura del proyecto.

![](./images/media/image5.png)

3. Revisa el código propuesto por la inteligencia artificial, verifica las normas de nomenclatura y copia el resultado final en el archivo SQL correspondiente.

![](./images/media/image21.png)

- **Use Copilot to explain existing code**

1. Genera el script de creación de la vista existente SalesLT.vGetAllCategories desde el explorador de conexiones de SQL Server.

2. Selecciona todo el código fuente de la vista en el editor para que sirva de contexto a la herramienta de asistencia.

3. Utiliza el panel de chat de Copilot para solicitar una explicación detallada de la lógica y el funcionamiento de la expresión de tabla común (CTE) recursiva en el código.

![](./images/media/image10.png)

![](./images/media/image7.png)

![](./images/media/image23.png)

4. Revisa la descripción generada por Copilot para entender con claridad la lógica de negocio y la estructura del código analizado.

- **Use Copilot for query optimization suggestions**

1. Crea un nuevo archivo SQL en el proyecto denominado query_optimization.sql para analizar y optimizar una consulta.

![](./images/media/image6.png)

2. Introduce una consulta de ejemplo que utilice uniones implícitas y comodines para someterla a revisión.

![](./images/media/image8.png)

3. Selecciona el código de la consulta en el editor y solicita a Copilot sugerencias de optimización basadas en buenas prácticas a través del chat.

4. Analiza las recomendaciones proporcionadas por la inteligencia artificial, que incluyen la mejora de la sintaxis, la especificación de columnas y la optimización del rendimiento.

![](./images/media/image11.png)

![](./images/media/image20.png)

![](./images/media/image19.png)