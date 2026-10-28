**DP-800 Laboratorio 10**

- **Provision an Azure SQL Database**

Se aprovisionó con éxito una base de datos Azure SQL Database con el nombre 'AdventureWorksLT' utilizando el nivel de servicio Hyperscale (Serverless) y redundancia de almacenamiento local. Se configuró el servidor lógico SQL asociando las reglas de firewall para permitir el acceso a servicios de Azure e IP de cliente actual, y se inicializó la base de datos importando el conjunto de datos de muestra Sample (AdventureWorksLT) para fines de laboratorio.

![](media/media/image13.png)

![](media/media/image32.png)

![](media/media/image2.png)

![](media/media/image33.png)

![](media/media/image9.png)

- **Create a Foundry project and deploy Azure OpenAI models**

Se creó el proyecto 'proj-sqlailab' en Microsoft Foundry dentro del mismo grupo de recursos y región que la base de datos SQL. En dicho proyecto se desplegaron exitosamente los modelos de Inteligencia Artificial 'gpt-5.4-mini' (para completado de texto/chat) y 'text-embedding-3-small' (para generación de embeddings vectoriales). Asimismo, se obtuvo el endpoint HTTPS del recurso con formato Azure OpenAI necesario para la integración y ejecución de procedimientos T-SQL.

![](media/media/image22.png)

![](media/media/image29.png)

![](media/media/image34.png)

![](media/media/image8.png)

- **Configure managed identity access**

Se configuró el control de acceso sin secretos (Secretless Authentication) habilitando la Identidad Administrada asignada por el sistema (System-Assigned Managed Identity) en el servidor lógico de Azure SQL Database. Posteriormente, en el recurso de Azure OpenAI, se asignó a dicha identidad el rol de RBAC 'Cognitive Services OpenAI User' a través de Access Control (IAM), garantizando la autenticación segura y directa entre la base de datos SQL y los modelos de Inteligencia Artificial.

![](media/media/image25.png)

![](media/media/image18.png)

![](media/media/image31.png)

- **Create the ProductReview table**

Se realizó la conexión a la base de datos 'AdventureWorksLT' y se ejecutó el script T-SQL para la creación del esquema y la inserción masiva en la tabla 'dbo.ProductReview'. Se verificó la correcta carga de datos mediante una consulta de agregación, confirmando la existencia de 140 registros de reseñas de productos que servirán como base de datos de texto plano para las pruebas de búsqueda de texto completo, vectorial e híbrida.

![](media/media/image28.png)

![](media/media/image30.png)

- **Create a database scoped credential and an external model for embeddings**

Se configuró la seguridad y la integración de IA a nivel de base de datos creando la Clave Maestra y una credencial de ámbito de base de datos (Database Scoped Credential) basada en la Identidad Administrada asignada por el sistema. Adicionalmente, se definió un modelo externo ('CREATE EXTERNAL MODEL my_embedding_model') apuntando al despliegue 'text-embedding-3-small' mediante la versión de API 2024-10-21 de Azure OpenAI, habilitando el uso directo de funciones nativas como AI_GENERATE_EMBEDDINGS desde consultas T-SQL sin exponer claves API.

![](media/media/image14.png)

![](media/media/image4.png)

- **Add a vector column and generate embeddings**

Se alteró la estructura de la tabla 'dbo.ProductReview' agregando la columna 'ReviewVector' con el tipo de datos 'VECTOR(1536)'. Se ejecutó un proceso iterativo en T-SQL para calcular y guardar los embeddings vectoriales de las 140 reseñas mediante la función nativa 'AI_GENERATE_EMBEDDINGS' y el modelo externo de Azure OpenAI. Finalmente, tras habilitar la configuración 'PREVIEW_FEATURES' y 'ALLOW_STALE_VECTOR_INDEX', se construyó con éxito un índice vectorial DiskANN ('IX_Review_ReviewVector') configurado con la métrica de similitud de coseno para optimizar las búsquedas por vecinos más cercanos (ANN).

![](media/media/image1.png)

![](media/media/image20.png)

![](media/media/image11.png)

![](media/media/image16.png)

![](media/media/image24.png)

- **Create a full-text index**

Se configuró la capacidad de búsqueda Léxica/Full-Text en la base de datos mediante la creación del catálogo 'ProductReviewCatalog' y la definición del índice 'CREATE FULLTEXT INDEX' sobre las columnas 'ReviewTitle' y 'ReviewText' de la tabla 'dbo.ProductReview'. El índice se asoció a la clave primaria 'PK_ProductReview' con seguimiento automático de cambios (CHANGE_TRACKING AUTO) e idioma inglés (LCID 1033), verificándose a través de la propiedad 'OBJECTPROPERTY' que el estado de población finalizó con éxito (PopulateStatus = 0 y HasActiveIndex = 1).

![](media/media/image21.png)

![](media/media/image5.png)

- **Search with full-text predicates**

Se validó la funcionalidad del índice de texto completo ejecutando consultas T-SQL con los predicados Léxicos/Full-Text nativos: 'CONTAINS' para términos exactos ('puncture'), 'FREETEXT' para expansión flexiva y léxica de frases en lenguaje natural, 'CONTAINSTABLE' para el cálculo y ordenación de puntuaciones de relevancia ([RANK]) mediante combinaciones inflexionales ('FORMSOF'), y búsquedas por prefijo/raíz con comodines ('comfort*').

![](media/media/image27.png)

![](media/media/image3.png)

![](media/media/image12.png)

![](media/media/image6.png)

- **Search with vector similarity**

Se evaluaron los mecanismos de búsqueda semántica mediante vectores en Azure SQL Database. Se ejecutó la función 'VECTOR_DISTANCE' utilizando la métrica de distancia de coseno para búsquedas exactas sobre embeddings generados dinámicamente con 'AI_GENERATE_EMBEDDINGS'. Asimismo, se probó la función 'VECTOR_SEARCH' aprovechando el índice DiskANN para búsquedas aproximadas de vecinos más cercanos (ANN). Por último, se verificaron los metadatos de la columna vectorial mediante 'VECTORPROPERTY', validando una dimensión fija de 1536 elementos.

![](media/media/image7.png)

![](media/media/image26.png)

![](media/media/image10.png)

- **Combine full-text and vector search with hybrid search**

Se implementó un patrón de Búsqueda Híbrida (Hybrid Search) combinando búsqueda Léxica ('FREETEXTTABLE') y Semántica ('VECTOR_SEARCH') mediante Common Table Expressions (CTEs). Los conjuntos de resultados se integraron utilizando un 'FULL OUTER JOIN' y se recalcularon mediante el algoritmo Reciprocal Rank Fusion (RRF) con una constante de suavizado k=60, permitiendo clasificar y priorizar de forma unificada las reseñas con mayor relevancia contextual y de palabras clave.

![](media/media/image19.png)

- **Compare the three search approaches**

Se realizó un análisis comparativo de rendimiento y relevancia evaluando una misma consulta ('comfortable bike for long weekend rides with the family') en los tres enfoques de búsqueda disponibles en Azure SQL Database: Búsqueda por Texto Completo (Full-Text), Búsqueda Vectorial Semántica (Vector Search con DiskANN) y Búsqueda Híbrida mediante RRF. Los resultados evidenciaron que la búsqueda híbrida ofrece la mejor combinación de relevancia contextual y coincidencias léxicas exactas al ponderar simultáneamente las métricas de 'FullTextRank' y 'Distance'.

![](media/media/image23.png)

![](media/media/image15.png)

![](media/media/image17.png)