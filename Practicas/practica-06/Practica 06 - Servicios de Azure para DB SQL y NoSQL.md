# **Practica 06 - Servicios de Azure para DB SQL y NoSQL**

## **Ejercicio 1: Exploración de servicios de base de datos relacionales de Azure.**

- **Provision an Azure SQL Database resource.**

1. Accedimos al Portal de Azure y buscamos la opción de Azure SQL Database para iniciar la creación.

2. Creamos el grupo de recursos, nombramos la base de datos como "Dealership" y configuramos las credenciales del nuevo servidor SQL.

![](./images/media/image1.png)

> ![](./images/media/image34.png)

3. Habilitamos el punto de acceso público y autorizamos nuestra dirección IP actual para poder conectarnos.

![](./images/media/image32.png)

4. Desactivamos Defender y dejamos la base de datos completamente vacía ("None").

![](./images/media/image5.png)

![](./images/media/image5.png)

5. Revisamos la configuración, lanzamos el despliegue y entramos a la base de datos tras finalizar.

![](./images/media/image11.png)

- **Create the database tables and add sample data.**

1. Abrimos el editor de consultas en Azure y nos conectamos usando la autenticación de SQL.

![](./images/media/image26.png)

2. Ejecutamos el script SQL para crear las tablas relacionales Manufacturer y Vehicle

![](./images/media/image28.png)

3. Insertamos los datos de prueba con los fabricantes y vehículos en las respectivas tablas.

![](./images/media/image33.png)

- **Query the data.**

1. Consultamos todos los registros y columnas de la tabla Vehicle usando SELECT.

![](./images/media/image20.png)

2. Filtramos la consulta para mostrar únicamente las columnas de modelo, tipo de carrocería y precio.

![](./images/media/image18.png)

3. Filtramos los vehículos que cuestan menos de 30,000 y los ordenamos del más barato al más caro.

![](./images/media/image24.png)

4. Realizamos una consulta multitabla con INNER JOIN para mostrar los vehículos junto con el nombre y país de su fabricante.

![](./images/media/image21.png)

5. Cerramos el editor de consultas en el portal de Azure tras finalizar las comprobaciones.

## **Ejercicio 2: Exploración de Azure Storage.**

- **Provision an Azure Storage account.**

1. Accedimos al portal de Azure y buscamos la opción de Storage account para iniciar su creación.

![](./images/media/image27.png)

2. Configuramos los parámetros básicos de la cuenta de almacenamiento, incluyendo el grupo de recursos, nombre único y redundancia LRS.

![](./images/media/image13.png)

3. Revisamos la configuración avanzada y desactivamos las opciones de eliminación temporal (soft delete) en protección de datos.

![](./images/media/image29.png)

![](./images/media/image16.png)

4. Validamos la configuración, creamos la cuenta de almacenamiento y accedimos al recurso desplegado.

![](./images/media/image31.png)

- **Explore blob storage.**

1. Descargamos el archivo de prueba product1.json en nuestro equipo local.

2. Creamos un contenedor llamado data dentro de la cuenta de almacenamiento con acceso privado.

![](./images/media/image8.png)

3. Verificamos mediante el explorador de almacenamiento que el contenedor data ha sido creado y se encuentra vacío.

![](./images/media/image3.png)

4. Comprobamos el comportamiento de las carpetas virtuales, las cuales no se conservan si están completamente vacías.

![](./images/media/image9.png)

5. Subimos el archivo product1.json indicando la ruta product_data para generar automáticamente la carpeta virtual.

![](./images/media/image7.png)

6. Verificamos las limitaciones de los directorios virtuales en un espacio de nombres plano frente a operaciones directas.

![](./images/media/image30.png)

- **Explore Azure Data Lake Storage Gen2.**

1. Descargamos el archivo adicional product2.json en nuestro equipo local.

2. Actualizamos la cuenta de almacenamiento a Data Lake Gen2 habilitando el espacio de nombres jerárquico.

![](./images/media/image35.png)

3. Comprobamos mediante el explorador de almacenamiento que los datos anteriores se mantienen intactos tras la actualización.

![](./images/media/image19.png)

4. Subimos el nuevo archivo product2.json a la carpeta existente tras habilitar las mejoras de Data Lake Gen2.

![](./images/media/image2.png)

5. Verificamos que el uso de directorios reales permite realizar operaciones avanzadas de gestión y control de accesos (ACL).

6. Cerramos la pestaña de datos para regresar a la vista general de contenedores.

- **Explore Azure Files.**

1. Accedimos a la sección de archivos clásicos en la cuenta de almacenamiento y creamos un nuevo recurso compartido llamado files.

![](./images/media/image23.png)

2. Desactivamos temporalmente las copias de seguridad del recurso compartido para optimizar costes y finalizamos su creación.

![](./images/media/image25.png)

3. Exploramos las opciones de conexión del recurso compartido de archivos para ver los scripts nativos de montaje en distintos sistemas operativos.

![](./images/media/image17.png)

4. Cerramos los paneles de conexión y regresamos a la vista principal de recursos compartidos de archivos.

## **Ejercicio 3: Exploración de Azure Cosmos DB.**

- **Create a Cosmos DB account.**

1. Accedimos al portal de Azure, buscamos Cosmos DB y seleccionamos la opción para crear una cuenta orientada a NoSQL.

![](./images/media/image12.png)

![](./images/media/image38.png)

2. Configuramos los parámetros básicos de la cuenta seleccionando el tipo de carga de trabajo de aprendizaje, el modo aprovisionado y el nivel gratuito.

![](./images/media/image6.png)

3. Validamos la configuración de la cuenta, lanzamos el despliegue y accedimos al recurso de Cosmos DB una vez finalizado.

![](./images/media/image37.png)

- **Create a sample database.**

1. Accedimos a Data Explorer en nuestra cuenta de Cosmos DB y abrimos la herramienta de inicio rápido.

2. Revisamos los valores predeterminados para la base de datos y el contenedor de muestra con su respectiva clave de partición.

![](./images/media/image36.png)

3. Esperamos a que finalizase el despliegue y verificamos la correcta creación de la base de datos y su contenedor en Cosmos DB.

- **View and create items.**

1. Exploramos los elementos existentes en el contenedor y visualizamos su estructura en formato JSON.

![](./images/media/image14.png)

2. Seleccionamos la opción para crear un nuevo elemento en el contenedor.

3. Introducimos la estructura JSON personalizada para el nuevo producto y guardamos los cambios.

![](./images/media/image22.png)

4. Comprobamos que el sistema añade de forma automática propiedades internas y metadatos tras el guardado.

- **Query the database.**

1. Abrimos el editor de consultas SQL en Data Explorer para buscar información en la base de datos.

2. Ejecutamos la consulta por defecto para recuperar la representación JSON de todos los elementos almacenados.

![](./images/media/image4.png)

3. Modificamos la consulta utilizando la cláusula WHERE y la función CONTAINS para filtrar elementos por texto.

![](./images/media/image10.png)

4. Cerramos el editor de consultas tras finalizar la exploración de los datos.
