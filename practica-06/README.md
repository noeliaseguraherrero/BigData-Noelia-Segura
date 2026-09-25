# Practica 06 - Servicios de Azure para DB SQL y NoSQL

En estos ejercicios he estado explorando y desplegando servicios clave de bases de datos y almacenamiento en la nube de Microsoft Azure. He aprendido a aprovisionar y gestionar bases de datos relacionales con **Azure SQL Database**, a configurar cuentas de almacenamiento para manejar datos no estructurados con **Azure Blob Storage**, a habilitar directorios avanzados con **Azure Data Lake Storage Gen2**, a crear recursos compartidos con **Azure Files**, y a trabajar con bases de datos NoSQL orientadas a documentos usando **Azure Cosmos DB**.

## Estructura de la carpeta

📁 practica-06
 ├── 📁 images
 ├── Practica 06 - Servicios de Azure para DB SQL y NoSQL.pdf
 ├── Practica 06 - Servicios de Azure para DB SQL y NoSQL.md
 ├── product1.json
 ├── product2.json
 └── README.md

## ¿Qué incluye el documento?

Dentro del .pdf y .md está la entrega con todos los ejercicios prácticos resueltos paso a paso y documentados con capturas:

* **Azure SQL Database:** Creación de una base de datos relacional (`Dealership`), configuración de reglas de firewall, creación de tablas (`Manufacturer` e `inserción de datos de vehículos), y consultas avanzadas con filtros (`WHERE`), ordenación (`ORDER BY`) y uniones (`INNER JOIN`).
* **Azure Storage (Blob Storage y Data Lake Gen2):** Aprovisionamiento de una cuenta de almacenamiento, creación de contenedores privados (`data`), subida de archivos JSON (`product1.json` y `product2.json`), comparación entre espacios de nombres planos y jerárquicos, y gestión de permisos y directorios avanzados.
* **Azure Files:** Creación y configuración de recursos compartidos de archivos clásicos (`files`), desactivación de respaldos para optimizar costes y revisión de scripts de montaje nativos para diferentes sistemas operativos.
* **Azure Cosmos DB:** Creación de una cuenta orientada a NoSQL, despliegue de una base de datos de ejemplo (`SampleDB`) mediante Data Explorer, inserción y modificación de elementos JSON personalizados (`SKU`, `price`, etc.), y ejecución de consultas NoSQL con filtros de texto (`CONTAINS`).