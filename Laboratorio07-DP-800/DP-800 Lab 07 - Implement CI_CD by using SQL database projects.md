**DP-800 Lab 07 - Implement CI/CD by using SQL database projects**

- **Provision an Azure SQL Database**

1. Se creó y configuró una base de datos Azure SQL llamada AdventureWorksLT en la suscripción de Azure.

![](media/image14.png)

![](media/image3.png)

2. Se configuró el servidor con el nivel de servicio Hyperscale Serverless optimizado para desarrollo.

3. Se establecieron las reglas de red y firewall permitiendo el acceso público y de los servicios de Azure.

![](media/image2.png)

4. Se desplegó la base de datos utilizando los datos de ejemplo AdventureWorksLT y se completó la implementación exitosamente.

- **Configure your development environment**

1. Se verificó la disponibilidad de Git, GitHub CLI y .NET SDK en el entorno de desarrollo local.

![](media/image12.png)

2. Se configuraron correctamente la identidad y el correo del usuario en Git.

![](media/image5.png)

3. Se autenticó exitosamente la CLI de GitHub mediante el navegador utilizando el protocolo HTTPS.

![](media/image19.png)

4. Se instalaron las plantillas de proyectos de bases de datos SQL (sqlproj) utilizando la CLI de .NET.

![](media/image10.png)

- **Create a SQL database project**

1. Se creó y configuró un nuevo proyecto de base de datos SQL (sqlproj) utilizando como plataforma de destino Azure SQL Database.

![](media/image17.png)

2. Se añadió la definición de la tabla InventoryLog dentro del proyecto de base de datos SQL.

![](media/image20.png)

3. Se creó el procedimiento almacenado uspLogInventoryChange para registrar los cambios de inventario en la base de datos.

![](media/image6.png)

- **Build the project locally**

1. Se compiló exitosamente el proyecto de base de datos SQL de manera local, generando el archivo de artefacto .dacpac correspondiente.

![](media/image9.png)

- **Initialize Git and create a GitHub repository**

1. Se inicializó el repositorio Git local con la rama predeterminada en main.

![](media/image7.png)

2. Se configuró el archivo .gitignore para excluir las carpetas de salida bin/ y obj/ del control de versiones.

![](media/image4.png)

3. Se creó y vinculó exitosamente el repositorio privado AdventureWorksDB en GitHub utilizando la CLI de GitHub.

![](media/image23.png)

- **Configure the GitHub secrets for deployment**

1. Se configuró el secreto SQL_CONNECTION_STRING en el repositorio de GitHub utilizando la autenticación SQL.

![](media/image11.png)

![](media/image21.png)

- **Create the GitHub Actions workflow**

1. Se creó el directorio de configuración .github/workflows necesario para albergar los flujos de trabajo automatizados del repositorio.

![](media/image25.png)

2. Se inicializó el archivo de definición de canalización build-deploy.yml en la ruta correspondiente.

![](media/image8.png)

3. Se configuró la canalización de CI/CD para compilar el proyecto SQL mediante .NET e implementar automáticamente el artefacto .dacpac en Azure SQL Database mediante GitHub Actions.

![](media/image22.png)

![](media/image16.png)

![](media/image26.png)

- **Push and verify the first deployment**

1. Se verificó el estado exitoso de la canalización de despliegue automatizado directamente desde la interfaz de GitHub.

![](media/image27.png)

2. Se validó mediante una consulta a INFORMATION_SCHEMA.TABLES la creación exitosa de la tabla InventoryLog en la base de datos de Azure.

![](media/image28.png)

3. Se confirmó la existencia del procedimiento almacenado uspLogInventoryChange mediante la verificación de las rutinas de la base de datos.

![](media/image24.png)

- **Push a schema change**

1. Se actualizó la definición declarativa de la tabla InventoryLog en el archivo de esquema incorporando la columna Notes.

![](media/image15.png)

2. Se compiló localmente el proyecto SQL para verificar la integridad sintáctica de la modificación del esquema.

![](media/image1.png)

3. Se subieron los cambios al repositorio remoto, activando de forma automatizada la canalización de CI/CD para su despliegue.

![](media/image18.png)

4. Se comprobó mediante consulta en Azure SQL que la canalización aplicó exitosamente la instrucción ALTER TABLE para añadir la columna Notes.

![](media/image13.png)