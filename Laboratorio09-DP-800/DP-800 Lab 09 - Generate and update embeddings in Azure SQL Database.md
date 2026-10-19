**DP-800 Lab 09 - Generate and update embeddings in Azure SQL Database**

- **Provision an Azure SQL Database**

<!-- -->

- Se aprovisionó exitosamente una instancia de Azure SQL Database
  utilizando la capa Hyperscale Serverless con datos de muestra de
  AdventureWorksLT, configurando un endpoint público y las reglas de
  firewall necesarias para permitir el acceso administrativo y de
  desarrollo.

![](./imagenes/media/image22.png)

![](./imagenes/media/image24.png)

![](./imagenes/media/image29.png)

![](./imagenes/media/image27.png)

- **Create a Foundry project and deploy Azure OpenAI models**

<!-- -->

- Se creó un proyecto en Microsoft Foundry dentro del mismo grupo de
  recursos y se desplegaron los modelos gpt-5.4-mini y
  text-embedding-3-small, obteniendo correctamente el endpoint de OpenAI
  requerido para la integración posterior.

![](./imagenes/media/image13.png)

![](./imagenes/media/image19.png)

![](./imagenes/media/image7.png)

![](./imagenes/media/image14.png)

- **Configure managed identity access**

<!-- -->

- Se habilitó la identidad administrada asignada por el sistema en el
  servidor SQL lógico y se le otorgó el rol de seguridad \'Cognitive
  Services OpenAI User\' sobre el recurso de Azure OpenAI, estableciendo
  un mecanismo de autenticación seguro basado en identidades en lugar de
  claves estáticas.

![](./imagenes/media/image17.png)

![](./imagenes/media/image26.png)

![](./imagenes/media/image3.png)

- **Create the ProductReview table**

<!-- -->

- Se conectó a la base de datos Azure SQL y se ejecutó el script de
  inserción para crear y poblar la tabla dbo.ProductReview con 140
  reseñas realistas de productos, estableciendo la base de datos de
  texto necesaria para la vectorización posterior.

![](./imagenes/media/image2.png)

![](./imagenes/media/image15.png)

- **Create a database scoped credential and an external model for
  embeddings**

<!-- -->

- Se creó una clave maestra de base de datos y una credencial con ámbito
  de base de datos utilizando la identidad administrada del servidor,
  configurando además un modelo externo de embeddings conectado al
  despliegue de Azure OpenAI.

![](./imagenes/media/image1.png)

![](./imagenes/media/image10.png)

- **Add a vector column and generate embeddings**

<!-- -->

- Se agregó una columna de tipo vectorial (VECTOR(1536)) a la tabla de
  reseñas y se ejecutó un proceso por lotes utilizando la función
  AI_GENERATE_EMBEDDINGS y el modelo externo configurado, transformando
  el texto de las reseñas en representaciones vectoriales semánticas con
  lógica de reintentos.

![](./imagenes/media/image23.png)

![](./imagenes/media/image11.png)

![](./imagenes/media/image21.png)

- **Verify and inspect the generated embeddings**

<!-- -->

- Se verificó e inspeccionó la integridad de los embeddings generados
  mediante consultas de recuento y metadatos con VECTORPROPERTY,
  confirmando que las 140 reseñas cuentan con vectores de 1536
  dimensiones del tipo float.

![](./imagenes/media/image25.png)

![](./imagenes/media/image12.png)

![](./imagenes/media/image20.png)

- **Validate embeddings with a basic vector search**

<!-- -->

- Se validó la efectividad de los embeddings mediante una búsqueda de
  similitud semántica usando VECTOR_DISTANCE y una consulta de lenguaje
  natural, demostrando la superioridad de la búsqueda vectorial frente a
  los filtros de palabras clave tradicionales al recuperar conceptos
  relacionados.

![](./imagenes/media/image16.png)

![](./imagenes/media/image6.png)

- **Explore embedding maintenance**

<!-- -->

- Se analizó el impacto de los embeddings obsoletos (*stale*) tras
  modificar el texto de origen y se ejecutó la actualización y
  regeneración del vector mediante IA, comprobando la importancia de
  mantener sincronizados los datos textuales y sus representaciones
  vectoriales en producción.

![](./imagenes/media/image9.png)

![](./imagenes/media/image28.png)

![](./imagenes/media/image5.png)

![](./imagenes/media/image18.png)

![](./imagenes/media/image8.png)

![](./imagenes/media/image4.png)
