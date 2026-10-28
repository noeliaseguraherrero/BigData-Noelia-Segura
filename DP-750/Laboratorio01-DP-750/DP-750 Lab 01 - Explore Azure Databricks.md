**DP-750 Lab 01 - Explore Azure Databricks**

- **Paso 1 - Exploración de la interfaz:** Se exploraron las secciones
  principales de la barra lateral del workspace de Azure Databricks
  (Workspace, Recents, Catalog, Jobs & Pipelines, Compute y
  Marketplace), se revisaron los tipos de objetos que se pueden crear
  desde "+ New" y se probó la barra de búsqueda.

![](images/media/image1.png){width="3.5052088801399823in"
height="4.745989720034996in"}

![](images/media/image10.png){width="5.932292213473316in"
height="2.6508081802274717in"}

- **Paso 2 - Uso de Genie Code:** Se abrió Genie Code, el asistente de
  IA integrado en Azure Databricks, y se le preguntó qué puede hacer un
  ingeniero de datos con la plataforma, comprobando que ofrece
  respuestas contextualizadas sobre el workspace.

![](images/media/image3.png){width="6.267716535433071in"
height="3.6805555555555554in"}

- **Paso 3 - Creación del volumen:** Desde Catalog Explorer se creó un
  volumen gestionado de Unity Catalog llamado lab_data dentro del
  esquema default del catálogo adb-dp750, que servirá para almacenar los
  archivos de datos del laboratorio.

![](images/media/image9.png){width="6.267716535433071in"
height="2.5833333333333335in"}

- **Paso 4 - Subida del dataset:** Se subió el archivo routes.csv de
  CityMoves Transit al volumen lab_data mediante la interfaz de carga de
  datos de Databricks y se comprobó desde Catalog Explorer que el
  archivo está disponible en adb-dp750 \> default \> lab_data.

![](images/media/image4.png){width="6.267716535433071in"
height="4.083333333333333in"}

![](images/media/image7.png){width="6.267716535433071in"
height="2.0833333333333335in"}

- **Paso 5 - Importación del notebook:** Se creó una carpeta en el
  Workspace para organizar los laboratorios, se importó desde URL el
  notebook 01-explore-azure-databricks.ipynb y se conectó a cómputo
  Serverless para poder ejecutar sus celdas.

![](images/media/image2.png){width="6.267716535433071in"
height="1.3888888888888888in"}

![](images/media/image8.png){width="5.479166666666667in"
height="1.8333333333333333in"}

- **Ejercicio 1 - Python:** Se definieron en una celda de Python las
  variables route_name, origin y destination con los datos de una ruta
  de CityMoves Transit y se imprimió un mensaje formateado que resume la
  ruta.

![](images/media/image6.png){width="6.267716535433071in"
height="3.013888888888889in"}

- **Ejercicio 2 - SQL:** Se utilizó el comando mágico %sql para ejecutar
  SQL en el mismo notebook de Python, devolviendo una tabla con la fecha
  y hora actual y una columna system_name con el valor "CityMoves
  Transit".

![](images/media/image5.png){width="6.267716535433071in"
height="3.7916666666666665in"}

- **Ejercicio 3 - Markdown:** Se editó una celda Markdown para añadir
  una introducción al notebook con un título principal, un párrafo que
  explica su propósito dentro de CityMoves Transit y una lista con los
  contenidos que se pueden encontrar.

![](images/media/image11.png){width="6.267716535433071in"
height="3.7916666666666665in"}
