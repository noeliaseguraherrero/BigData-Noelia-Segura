**DP-800 Lab 05 - Implement data security and compliance with SQL**

- **Provision an Azure SQL Database**

1. Crear una base de datos SQL en el portal de Azure

2. Configurar los ajustes básicos de Azure SQL Database

![](./images/media/image4.png)

![](./images/media/image1.png)

3. Configurar el punto de conexión público y las reglas de firewall para Azure SQL Database

![](./images/media/image12.png)

4. Revisar y implementar Azure SQL Database

![](./images/media/image6.png)

- **Create sample tables**

1. Conectarse a Azure SQL Database usando Visual Studio Code

![](./images/media/image3.png)

2. Crear tablas de muestra e insertar datos con información confidencial

![](./images/media/image5.png)

![](./images/media/image11.png)

- **Implement Dynamic Data Masking**

1. Aplicar enmascaramiento dinámico de datos a columnas específicas en la tabla Employees

![](./images/media/image2.png)

2. Aplicar reglas de enmascaramiento de datos a la tabla Customers

![](./images/media/image10.png)

3. Crear un usuario de prueba sin permiso UNMASK y verificar el enmascaramiento dinámico

![](./images/media/image13.png)

- **Implement Row-Level Security**

1. Crear usuarios para diferentes regiones de ventas y otorgar permisos de lectura en la tabla Customers

![](./images/media/image14.png)

2. Crear un esquema de seguridad y una función de predicado para filtrar filas por región

![](./images/media/image7.png)

3. Crear una política de seguridad basada en filas para la tabla Customers

![](./images/media/image9.png)

4. Probar la seguridad a nivel de fila ejecutando consultas con diferentes perfiles de usuario

![](./images/media/image8.png)