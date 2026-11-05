**DP-750 Lab 04 - Secure Unity Catalog Objects**

- **Import the lab notebook**

Se importó con éxito el cuaderno de trabajo
04-secure-unity-catalog-objects.ipynb en Azure Databricks y se conectó
al entorno Serverless Compute.

![](images/media/image6.png)

![](images/media/image1.png)

Se creó el grupo de usuarios retail-analysts en Azure Databricks y se
asignó el usuario actual como miembro del grupo.

![](images/media/image12.png)

Se confirmó la disponibilidad del grupo de nivel de cuenta
retail-analysts en Unity Catalog para la asignación de permisos SQL.

Se creó el esquema retail_catalog.security_lab y la tabla Delta
customers con seis registros de prueba.

![](images/media/image5.png)

Se asignaron exitosamente los privilegios USE CATALOG, USE SCHEMA y
SELECT al grupo retail-analysts mediante comandos GRANT en SQL.

![](images/media/image19.png)

Se comprobó la correcta asignación de privilegios ejecutando SHOW GRANTS
sobre la tabla retail_catalog.security_lab.customers.

![](images/media/image7.png)

Se creó la función de filtrado SQL region_filter para evaluar los
permisos de lectura por región según el usuario activo current_user().

![](images/media/image14.png)

Se aplicó la función region_filter como ROW FILTER sobre la columna
region de la tabla customers.

![](images/media/image4.png)

Se ejecutó una consulta sobre la tabla customers confirmando el acceso a
la totalidad de las filas bajo la identidad del usuario autorizado.

![](images/media/image10.png)

Se eliminó la directiva ROW FILTER de la tabla customers mediante la
sentencia ALTER TABLE DROP ROW FILTER.

![](images/media/image24.png)

Se creó la función SQL mask_email para aplicar una máscara de
confidencialidad a los correos electrónicos según el usuario en sesión.

![](images/media/image11.png)

Se asoció la función de enmascaramiento mask_email a la columna email de
la tabla customers mediante la cláusula ALTER COLUMN SET MASK.

![](images/media/image18.png)

Se validó mediante una consulta a la tabla customers la visibilidad de
los datos de correo electrónico según la regla definida en el
enmascaramiento.

![](images/media/image8.png)

Se removió el enmascaramiento sobre la columna email utilizando la
sentencia ALTER COLUMN DROP MASK.

![](images/media/image22.png)

- **Before Exercise 4: Create an Azure Key Vault**

Se desplegó un recurso Azure Key Vault bajo el modelo de permisos Vault
access policy en la misma región que el workspace de Databricks.

![](images/media/image21.png)

![](images/media/image26.png)

Se configuró una política de acceso en el Key Vault otorgando los
permisos de secretos Get y List a la cuenta de usuario del laboratorio.

![](images/media/image15.png)

![](images/media/image20.png)

Se generó el secreto loyalty-api-key dentro del Key Vault para almacenar
la clave de integración de la plataforma de fidelización.

![](images/media/image13.png)

Se copió el Vault URI y el Resource ID desde las propiedades del Key
Vault para su posterior vinculación en Databricks.

![](images/media/image9.png)

Se creó el Secret Scope retail-kv-scope en Databricks vinculándolo al
Azure Key Vault mediante la interfaz de administración de secretos.

![](images/media/image2.png)

Se ejecutó dbutils.secrets.list("retail-kv-scope") confirmando la
disponibilidad del secreto loyalty-api-key en el scope.

![](images/media/image23.png)

Se recuperó el valor del secreto loyalty-api-key mediante
dbutils.secrets.get comprobando que Databricks enmascara el resultado
como [REDACTED].

![](images/media/image3.png)

Se construyó una cadena de conexión dinámicamente usando f-strings en
Python, validando el enmascaramiento automático de la clave incrustada.

![](images/media/image25.png)

Se utilizó la función SQL secret() para acceder al secreto desde
consultas relacionales manteniendo la protección del valor.

![](images/media/image16.png)

Se ejecutó la celda de limpieza eliminando las tablas, funciones,
esquemas y catálogos creados a lo largo del laboratorio 04.

![](images/media/image17.png)