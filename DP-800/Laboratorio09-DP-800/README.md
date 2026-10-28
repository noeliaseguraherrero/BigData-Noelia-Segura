# DP-800 Lab 09 - Generate and update embeddings in Azure SQL Database

## 📝 Descripción del Laboratorio
En este laboratorio exploramos las capacidades de inteligencia artificial y bases de datos vectoriales en **Azure SQL Database** integradas con **Microsoft Foundry** y **Azure OpenAI**. 

Las principales actividades realizadas fueron:
- Aprovisionamiento de una base de datos **Azure SQL** con arquitectura Serverless e inserción de datos de muestra (`AdventureWorksLT` y una tabla personalizada de reseñas `ProductReview`).
- Creación de un proyecto en **Microsoft Foundry** y despliegue de modelos de lenguaje e incrustaciones (`gpt-5.4-mini` y `text-embedding-3-small`).
- Configuración de seguridad segura mediante **identidades administradas** (*System-assigned managed identity*) conectando el servidor SQL con Azure OpenAI vía roles de control de acceso (IAM).
- Generación de **embeddings vectoriales** de 1536 dimensiones a partir de texto utilizando T-SQL (`AI_GENERATE_EMBEDDINGS`).
- Ejecución de búsquedas de similitud semántica con la función `VECTOR_DISTANCE` y gestión del mantenimiento/actualización de vectores obsoletos.

---

## 📂 Estructura del Repositorio

El repositorio se encuentra organizado de la siguiente manera:

```text
Laboratorio09-DP-800/
│
├── imagenes/
│   └── (Carpeta que contiene todas las capturas de pantalla de evidencia del laboratorio)
│
├── DP-800 Lab 09 - Generate and update embeddings in Azure SQL Database.md
└── DP-800 Lab 09 - Generate and update embeddings in Azure SQL Database.pdf
```

### 📄 Descripción de Archivos:
* **`imagenes/`**: Directorio que almacena las capturas de pantalla obtenidas durante la ejecución de cada paso en el Portal de Azure y SSMS.
* **`DP-800 Lab 09 - Generate and update embeddings in Azure SQL Database.md`**: Documento detallado en Markdown que recopila la guía paso a paso junto con las frases de documentación y evidencias visuales.
* **`DP-800 Lab 09 - Generate and update embeddings in Azure SQL Database.pdf`**: Versión exportada en formato PDF del informe completo del laboratorio, lista para su entrega o revisión académica/profesional.