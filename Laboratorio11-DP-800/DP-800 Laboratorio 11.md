**DP-800 Laboratorio 11**

-   **Provision an Azure SQL Database**

Se omitió el aprovisionamiento de la base de datos ya que se reutilizó
la base de datos \'AdventureWorksLT\' previamente configurada en el
laboratorio 10.

-   **Create a Foundry project and deploy Azure OpenAI models**

Se omitió este paso ya que los modelos gpt-5.4-mini y
text-embedding-3-small creados en el laboratorio anterior siguen activos
y listos para usarse.

-   **Configure managed identity access**

-   **Create the ProductReview table**

-   **Create a database scoped credential and an external model for
    > embeddings**

Se omitieron los pasos de configuración de identidad administrada,
creación de la tabla ProductReview y credenciales de base de datos, ya
que todos estos componentes fueron configurados y validados durante el
laboratorio anterior.

-   **Add a vector column and generate embeddings**

Se omitió este paso ya que la columna ReviewVector, los embeddings
generados y el índice DiskANN previamente creados en el laboratorio 10
permanecen guardados en la base de datos.

-   **Retrieve data using vector search and format it as JSON context
    > AND Build an augmented prompt with database context**

Se implementó el flujo de recuperación de información (RAG) en T-SQL.
Primero se usó la función VECTOR_SEARCH para encontrar las reseñas más
relevantes a la pregunta del usuario y darles formato JSON. Después, se
combinó este contexto con las instrucciones del sistema usando funciones
nativas JSON, generando la estructura completa (Augmented Prompt) lista
para enviar al modelo de IA.

![](media\media\image4.png){width="5.109375546806649in"
height="3.6118000874890637in"}

![](media\media\image5.png){width="7.093287401574803in"
height="2.741576990376203in"}

-   **Call the Azure OpenAI endpoint and generate a response**

Se completó el flujo RAG llamando al modelo GPT mediante el
procedimiento \'sp_invoke_external_rest_endpoint\'. El sistema buscó las
reseñas más parecidas a la pregunta del usuario, armó el prompt con esa
información y devolvió la respuesta generada por la IA directamente en
SQL.

![](media\media\image3.png){width="6.267716535433071in"
height="2.611111111111111in"}

-   **Create a RAG stored procedure**

Se creó el procedimiento almacenado \'dbo.AskProductQuestion\' para
empaquetar todo el proceso de RAG de forma reutilizable. Al ejecutarlo
con distintas preguntas sobre luces, mantenimiento y quejas, el
procedimiento convierte la consulta a vector, busca las reseñas
correspondientes, consulta al modelo de IA y devuelve la respuesta
formateada con opiniones de clientes y calificaciones.

![](media\media\image7.png){width="5.109375546806649in"
height="5.304564741907262in"}

![](media\media\image2.png){width="6.267716535433071in"
height="2.138888888888889in"}

![](media\media\image1.png){width="6.267716535433071in"
height="2.4166666666666665in"}

![](media\media\image6.png){width="6.267716535433071in"
height="1.9583333333333333in"}
