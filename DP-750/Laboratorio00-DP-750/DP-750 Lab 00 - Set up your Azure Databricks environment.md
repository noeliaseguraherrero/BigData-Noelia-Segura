**DP-750 Lab 00 - Set up your Azure Databricks environment**

- **Paso 1 - Acceso a Cloud Shell:** Se accedió al portal de Azure y se
  abrió Azure Cloud Shell para trabajar con la CLI de Azure sin instalar
  herramientas locales.

- **Paso 2 - Revisión de políticas:** Se consultaron las políticas
  asignadas a la suscripción y se comprobó que solo se permite desplegar
  recursos en las regiones italynorth, norwayeast, germanywestcentral,
  switzerlandnorth y denmarkeast.

![](images/media/image4.png){width="6.267716535433071in"
height="2.013888888888889in"}

- **Paso 3 - Cambio a Bash:** Se cambió la terminal de Cloud Shell de
  PowerShell a Bash para poder ejecutar el script de aprovisionamiento.

- **Paso 4 - Creación del workspace:** Se ejecutó un script que registra
  el proveedor de Databricks y prueba las regiones permitidas una a una
  hasta crear el grupo de recursos rg-dp750 y el workspace Premium
  adb-dp750, que se desplegó correctamente en norwayeast (Italy North no
  admite Azure Databricks).

![](images/media/image2.png){width="5.37155949256343in"
height="4.171875546806649in"}

![](images/media/image3.png){width="5.018102580927384in"
height="5.932292213473316in"}

- **Paso 5 - Acceso al workspace:** Desde el portal de Azure se localizó
  el workspace adb-dp750 y se abrió con "Launch workspace", comprobando
  que la página de inicio de Azure Databricks carga correctamente y que
  el entorno está listo para los laboratorios.

![](images/media/image1.png){width="5.703125546806649in"
height="2.2357764654418197in"}
