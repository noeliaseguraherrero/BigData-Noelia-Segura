# **DP-750 Lab 03 - Create and Organize Objects in Unity Catalog**

- **Import the lab notebook**

Importación e inicialización del notebook del Laboratorio 03 en el entorno de Serverless Compute de Azure Databricks.

![](images/media/image2.png)

![](images/media/image13.png)

- **Work through the notebook**

Creación del catálogo de desarrollo edu_dev en Unity Catalog con un comentario descriptivo del entorno.

![](images/media/image8.png)

Creación y validación de los esquemas Medallion (bronze, silver, gold) sobre el catálogo activo en el entorno de desarrollo.

![](images/media/image18.png)

Creación de la tabla administrada Delta students en el esquema silver con restricción de clave primaria (students_pk).

![](images/media/image15.png)

Creación de la tabla courses en el esquema silver con definición de clave primaria informativa sobre la columna course_id.

![](images/media/image7.png)

Creación de la tabla relacional enrollments definiendo su clave primaria y restricciones de clave foránea hacia las tablas students y courses.

![](images/media/image19.png)

Inserción exitosa de datos de prueba en las tablas students, courses y enrollments del esquema silver.

![](images/media/image5.png)

Creación de la vista estándar vw_student_enrollments unificando datos de estudiantes, cursos y matrícuas en el esquema silver.

![](images/media/image4.png)

Creación de la vista analítica vw_department_enrollment_stats en el esquema gold con agregaciones por departamento académico.

![](images/media/image11.png)

Creación del volumen administrado raw_files en el esquema bronze como zona de aterrizaje de archivos planos.

![](images/media/image6.png)

Generación y escritura del archivo plano students.csv directamente en la ruta del volumen de Unity Catalog.

![](images/media/image16.png)

Lectura del archivo CSV desde el volumen administrado hacia un DataFrame de Spark infiriendo su esquema.

![](images/media/image9.png)

Creación de la función escalar reutilizable get_grade_classification en Unity Catalog para la lógica de negocio de clasificación de calificaciones.

![](images/media/image3.png)

Ejecución de consulta sobre la tabla enrollments invocando la función get_grade_classification para calcular dinámicamente la calificación en letra.

![](images/media/image14.png)

Modificación de la estructura de la tabla students mediante ALTER TABLE para incorporar el nuevo campo phone_number.

![](images/media/image1.png)

Asignación de etiquetas de gobernanza y metadatos (environment, university, data_classification) sobre el catálogo mediante ALTER CATALOG.

![](images/media/image17.png)

Verificación y auditoría de la estructura final, metadatos, objetos creados y etiquetas aplicadas en Unity Catalog.

![](images/media/image10.png)

![](images/media/image12.png)