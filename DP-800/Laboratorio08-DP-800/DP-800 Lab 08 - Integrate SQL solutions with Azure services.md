**DP-800 Lab 08 - Integrate SQL solutions with Azure services**

- **Set up the sample database**

1.  Se estableció la conexión con el servidor SQL y se seleccionó la
    base de datos maestra (master) como contexto inicial.

2.  Se creó una nueva base de datos llamada ProductCatalog y se
    configuró el contexto de trabajo activo en la misma.

![](./imagenes/media/image14.png)

3.  Se definieron las tablas relacionales Categories y Products, y se
    implementó la vista ProductCatalogView para consolidar la
    información del inventario.

![](./imagenes/media/image7.png)

4.  Se cargaron los datos de prueba iniciales en las tablas Categories y
    Products para simular un entorno de catálogo operativo.

![](./imagenes/media/image4.png)

- **Install Data API Builder CLI**

1.  Se abrió una consola de comandos en el sistema operativo para
    proceder con la instalación de herramientas de desarrollo.

2.  Se instaló globalmente la herramienta de línea de comandos Data API
    Builder (DAB CLI) utilizando el gestor de herramientas de .NET.

![](./imagenes/media/image9.png)

3.  Se verificó exitosamente la instalación de la CLI ejecutando el
    comando de validación de versión.

![](./imagenes/media/image12.png)

- **Create the initial configuration**

1.  Se creó y accedió a un nuevo directorio denominado
    product-catalog-api para alojar los archivos de configuración del
    proyecto.

![](./imagenes/media/image8.png)

2.  Se inicializó la configuración del proyecto mediante el comando dab
    init, especificando una base de datos MSSQL, el uso de variables de
    entorno para la cadena de conexión y el modo de desarrollo.

![](./imagenes/media/image11.png)

3.  Se verificó la estructura del archivo dab-config.json, el cual
    define los parámetros de conexión, las rutas de acceso para REST y
    GraphQL, y el objeto de entidades del servicio.

![](./imagenes/media/image3.png)

- **Add entities for tables**

1.  Se registró la tabla dbo.Categories como una entidad de la API bajo
    el nombre Category, configurando permisos de lectura pública
    (anónima).

![](./imagenes/media/image10.png)

2.  Se agregó la entidad Product basada en la tabla dbo.Products con
    permisos iniciales de lectura anónima.

![](./imagenes/media/image5.png)

3.  Se actualizaron los permisos de la entidad Product para conceder
    acceso total de operaciones (CRUD) a los usuarios autenticados.

![](./imagenes/media/image13.png)

4.  Se verificó la correcta integración de las entidades Category y
    Product dentro del archivo de configuración dab-config.json,
    validando las reglas de seguridad y origen de datos.

- **Configure field mappings and relationships**

1.  Se actualizaron los metadatos de la entidad Product implementando el
    mapeo de campos a identificadores orientados a API y estableciendo
    la relación de cardinalidad con las categorías.

![](./imagenes/media/image1.png)

2.  Se configuró la relación inversa de tipo uno a muchos (many) en la
    entidad Category para permitir la navegación hacia los productos
    asociados.

![](./imagenes/media/image2.png)

3.  Se guardaron y consolidaron las modificaciones estructurales en el
    archivo de configuración del servicio.

- **Add the view as a read-only entity**

1.  Se agregó la vista dbo.ProductCatalogView como una entidad de solo
    lectura llamada ProductCatalog, declarando explícitamente sus campos
    clave y permisos de lectura anónima.

![](./imagenes/media/image6.png)

2.  Se verificó la correcta incorporación de la entidad ProductCatalog
    en el archivo de configuración, comprobando los metadatos de tipo
    vista requeridos al no existir una clave primaria nativa.
