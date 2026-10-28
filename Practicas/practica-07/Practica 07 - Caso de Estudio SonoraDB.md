**Practica 07 - Caso de Estudio SonoraDB**

- **Ejercicio 1**

Comprueba que trabajas con SQL Server 2025 y que SonoraDB tiene el nivel de compatibilidad correcto. En una sola consulta, muestra la versión principal del motor (SERVERPROPERTY) y el nivel de compatibilidad de SonoraDB (sys.databases).

![](./images/media/image8.png)

- **Ejercicio 2**

Lista los nombres de las tablas de usuario de SonoraDB usando la vista de catálogo sys.tables, ordenados alfabéticamente.

![](./images/media/image1.png)

- **Ejercicio 3**

Usando INFORMATION_SCHEMA.COLUMNS, muestra las columnas de la tabla reproducciones con su tipo de dato, su longitud máxima y si admiten nulos, en el orden en que están definidas.

![](./images/media/image28.png)

- **Ejercicio 4**

Muestra el nombre de usuario, el plan y la fecha de alta de los usuarios de España (ES), del más antiguo al más reciente.

![](./images/media/image37.png)

- **Ejercicio 5**

El equipo editorial busca canciones lanzadas en 2026 que duren entre 170 y 200 segundos (ambos incluidos) para una playlist de radio. Muestra título, duración y fecha de lanzamiento, ordenadas por fecha. Filtra el año con un rango de fechas, sin aplicar funciones sobre la columna.

![](./images/media/image7.png)

- **Ejercicio 6**

Obtén los usuarios cuyo nombre de usuario contiene un guion bajo (\_), ordenados alfabéticamente. Antes de escribir la solución correcta, prueba LIKE \'%\_%\' y explica por qué devuelve los 8 usuarios.

![](./images/media/image17.png)

- En SQL, dentro de un patrón LIKE, el guion bajo (\_) es un comodín que significa "cualquier carácter individual". Por lo tanto, \'%\_%\' le está diciendo a SQL: "búscame cualquier texto que tenga al menos un carácter", lo cual cumple prácticamente todo el mundo.

<!-- -->

- **Ejercicio 7**

¿Desde qué dispositivos se han hecho reproducciones? Muestra cada dispositivo una sola vez, ordenado alfabéticamente.

![](./images/media/image36.png)

- **Ejercicio 8**

Lista las reproducciones que corresponden a anuncios filtrando por la columna cancion_id. Muestra el id de reproducción, el usuario y la fecha y hora. Comprueba también qué devuelve la condición cancion_id = NULL y explica el resultado.

![](./images/media/image20.png)

- **Ejercicio 9**

Obtén las 2 reproducciones con más segundos escuchados, pero incluyendo cualquier otra que empate con la última. Muestra id de reproducción, usuario, canción y segundos escuchados.

![](./images/media/image23.png)

- **Ejercicio 10**

La app muestra el catálogo en páginas de 5 canciones ordenadas por título. Obtén los títulos de la página 2 con OFFSET ... FETCH.

![](./images/media/image26.png)

- **Ejercicio 11**

Clasifica las canciones de Nébula (artista 5) por duración: Corta si dura menos de 180 segundos, Media si dura entre 180 y 240 (ambos incluidos) y Larga si dura más de 240. Ordena por título.

![](./images/media/image13.png)

- **Ejercicio 12**

Para la ficha de artista de la app, genera una etiqueta con el formato Nombre (PAÍS) y la longitud del nombre en caracteres. Resuélvelo con CONCAT y después con el operador \|\|, novedad de SQL Server 2025. Ordena por nombre.

![](./images/media/image24.png)

- **Ejercicio 13**

Calcula la antigüedad en días de cada usuario a fecha de 24/09/2026, ordenados de más a menos antiguo.

![](./images/media/image15.png)

- **Ejercicio 14**

Para las reproducciones del usuario 3, separa fecha_hora en dos columnas: la fecha (date) y la hora sin fracciones de segundo (time(0)). Muestra también los segundos escuchados. Ordena por fecha y hora.

![](./images/media/image32.png)

- **Ejercicio 15**

Obtén un resumen del catálogo: número de canciones, duración mínima, duración máxima y duración media. Calcula la media dos veces, sobre la columna tal cual y forzando decimales, y explica la diferencia.

![](./images/media/image31.png)

- **Ejercicio 16**

Sobre la tabla reproducciones, calcula en una sola consulta: COUNT(\*), COUNT(cancion_id), el número de canciones distintas reproducidas y el número de usuarios distintos. Explica por qué las dos primeras cifras no coinciden.

![](./images/media/image10.png)

- **Ejercicio 17**

Para cada dispositivo, obtén el número de reproducciones (de cualquier tipo), el total de segundos y el total de minutos con un decimal. Ordena por número de reproducciones de mayor a menor.

![](./images/media/image11.png)

- **Ejercicio 18**

Usando la clasificación del Ejercicio 11 (Corta, Media, Larga) sobre todo el catálogo, obtén cuántas canciones hay en cada categoría y su duración media. Ordena por número de canciones descendente y por categoría.

![](./images/media/image22.png)

- **Ejercicio 19**

Marketing busca "superoyentes": usuarios con más de 3 reproducciones de tipo Canción y más de 800 segundos escuchados en total. Muestra el nombre de usuario, el número de reproducciones y los segundos. Ordena por segundos de mayor a menor.

![](./images/media/image25.png)

- **Ejercicio 20**

Obtén el número de reproducciones por plan de suscripción y tipo de contenido. Ordena por plan y tipo.

![](./images/media/image34.png)

- **Ejercicio 21**

Lista las canciones de artistas españoles con el nombre del artista y el nombre del género de la canción. Ordena por artista y título.

![](./images/media/image38.png)

- **Ejercicio 22**

Muestra la actividad del 16/09/2026 con INNER JOIN: hora, usuario, título y artista, ordenada por fecha y hora. Filtra el día con un rango de fechas.

![](./images/media/image30.png)

- **Ejercicio 23**

Ese día hubo 7 reproducciones, pero el Ejercicio 22 solo devuelve 6. Explica qué fila falta y por qué. Reescribe la consulta para que aparezcan todas, mostrando (Anuncio) en el título y - en el artista cuando no haya canción.

![](./images/media/image19.png)

- **Ejercicio 24**

Con LEFT JOIN e IS NULL, obtén los usuarios que no tienen ninguna reproducción. Muestra el nombre de usuario, el plan y la fecha de alta.

![](./images/media/image29.png)

- **Ejercicio 25**

Obtén el número de reproducciones de cada artista, incluidos los que no tienen ninguna. Ordena por reproducciones descendente y por nombre. Después cambia el conteo a COUNT(\*) y explica por qué Sara Cometa pasa a tener 1.

![](./images/media/image33.png)

- **Ejercicio 26**

Con un self join sobre empleados, muestra cada empleado con su puesto y el nombre de su jefe directo. Para quien no tiene jefe, muestra (sin jefe). Ordena por id de empleado.

![](./images/media/image5.png)

- **Ejercicio 27**

Obtén los géneros (de la canción) con más de 3 reproducciones válidas, con el número de reproducciones y los minutos escuchados con un decimal. Ordena por reproducciones descendente.

![](./images/media/image35.png)

- **Ejercicio 28**

Sonora quiere saber en qué países tiene presencia, ya sea por artistas o por usuarios. Obtén la lista de países sin repetir, ordenada. Después cambia a UNION ALL, cuenta las filas y explica la diferencia.

![](./images/media/image18.png)

- **Ejercicio 29**

Crea la tabla dbo.playlists con estas columnas y restricciones. Da nombre explícito a cada restricción.

| **Columna** | **Tipo** | **Reglas** |
| :--- | :--- | :--- |
| playlist_id | int | Clave primaria, autonumérica empezando en 1 |
| usuario_id | int | Obligatoria. Clave foránea a usuarios |
| nombre | nvarchar(100) | Obligatoria |
| es_publica | bit | Obligatoria. Por defecto 0 |
| fecha_creacion | datetime2(0) | Obligatoria. Por defecto, la fecha y hora actuales |

Además, un mismo usuario no puede tener dos playlists con el mismo nombre.

![](./images/media/image9.png)

- **Ejercicio 30**

Crea la tabla dbo.playlist_canciones, que relaciona cada playlist con sus canciones:

| **Columna** | **Tipo** | **Reglas** |
| :--- | :--- | :--- |
| playlist_id | int | Obligatoria. Clave foránea a playlists |
| cancion_id | int | Obligatoria. Clave foránea a canciones |
| fecha_agregada | datetime2(0) | Obligatoria. Por defecto, la fecha y hora actuales |

La clave primaria es compuesta (playlist_id, cancion_id): una canción no puede estar dos veces en la misma playlist.

![](./images/media/image14.png)

- **Ejercicio 31**

Tras una reunión con Producto, hay dos cambios en playlists. Aplícalos con ALTER TABLE:

- Añadir la columna opcional descripcion de tipo nvarchar(200).
- Añadir una restricción que obligue a que el nombre tenga al menos 3 caracteres.

Comprueba el resultado consultando INFORMATION_SCHEMA.COLUMNS para la tabla playlists.

Salida esperada:

| COLUMN_NAME | DATA_TYPE | IS_NULLABLE |
| :--- | :--- | :--- |
| playlist_id | int | NO |
| usuario_id | int | NO |
| nombre | nvarchar | NO |
| es_publica | bit | NO |
| fecha_creacion | datetime2 | NO |
| descripcion | nvarchar | YES |

![](./images/media/image6.png)

- **Ejercicio 32**

Inserta en una sola instrucción estas tres playlists, sin indicar playlist_id, es_publica ni fecha_creacion. Después consulta la tabla.

| **usuario** | **nombre** |
| :--- | :--- |
| alexbeats (1) | Perreo, Mañanero |
| marta_rock (2) | Rock para currar |
| juanpi (3) | Code & Techno |

Salida esperada (la columna fecha_creacion mostrará la fecha y hora de tu ejecución):

| playlist_id | usuario_id | nombre | es_publica | descripcion |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | Perreo, Mañanero | 0 | NULL |
| 2 | 2 | Rock para currar | 0 | NULL |
| 3 | 3 | Code & Techno | 0 | NULL |

![](./images/media/image4.png)

- **Ejercicio 33**

Añade canciones a las playlists:

- A la playlist 1, las canciones 103, 104 y 113, con un INSERT de varias filas.
- A la playlist 2, las canciones 106, 107 y 110, con un INSERT de varias filas.
- A la playlist 3, todas las canciones de los géneros House y Techno, con un INSERT ... SELECT que use un JOIN con generos (sin escribir los ids de las canciones a mano).

Salida esperada: (3 rows affected) en cada una de las tres instrucciones. La tabla playlist_canciones queda con 9 filas; la playlist 3 contiene las canciones 105, 111 y 115.

![](./images/media/image21.png)

- **Ejercicio 34**

Comprueba que las restricciones protegen los datos. Ejecuta cada intento por separado, anota el número de error y qué restricción lo provoca:

1. Añadir otra vez la canción 103 a la playlist 1.
2. Añadir la canción 999 a la playlist 1.
3. Crear una playlist para alexbeats llamada AB.
4. Crear otra playlist para alexbeats llamada Perreo Mañanero.

Salida esperada:

| Intento | Error | Motivo |
| :--- | :--- | :--- |
| 1 | Msg 2627 | Violación de la clave primaria de playlist_canciones |
| 2 | Msg 547 | Conflicto con la clave foránea hacia canciones |
| 3 | Msg 547 | Conflicto con la restricción CHECK del nombre |
| 4 | Msg 2627 | Violación de la restricción UNIQUE (usuario, nombre) |

- **Ejercicio 35**

Aplica dos actualizaciones:

- Añade a la playlist 2 la descripción Guitarras para la oficina.
- Con un UPDATE que haga JOIN con usuarios, haz públicas todas las playlists cuyo dueño tenga plan Premium.

Salida esperada: (1 row affected) en la primera actualización y (2 rows affected) en la segunda (playlists 1 y 3).

![](./images/media/image12.png)

- **Ejercicio 36**

Obtén un resumen de las playlists: id, dueño, nombre, si es pública y número de canciones. Ordena por id.

Salida esperada:

| playlist_id | nombre_usuario | nombre | es_publica | num_canciones |
| :--- | :--- | :--- | :--- | :--- |
| 1 | alexbeats | Perreo, Mañanero | 1 | 3 |
| 2 | marta_rock | Rock para currar | 0 | 3 |
| 3 | juanpi | Code & Techno | 1 | 3 |

- El resultado es distinto ya que sin querer aplique la consulta 37 de borrado antes que esta.

![](./images/media/image2.png)

- **Ejercicio 37**

Aplica estos borrados:

1. Quita la canción Forja (110) de la playlist 2.
2. Intenta borrar la playlist 3 directamente. Anota el error.
3. Borra la playlist 3 correctamente, en el orden necesario.

Salida esperada:

| Paso | Resultado |
| :--- | :--- |
| 1 | (1 row affected) |
| 2 | Msg 547: la sentencia DELETE entra en conflicto con la restricción REFERENCE de playlist_canciones |
| 3 | (3 rows affected) al borrar sus canciones y (1 row affected) al borrar la playlist |

![](./images/media/image3.png)

- **Ejercicio 38**

Soporte quiere probar qué pasaría si marta_rock (usuario 2) pasara a Premium, sin que el cambio quede guardado. Dentro de una transacción explícita, actualiza su plan, consulta el valor, deshaz el cambio y vuelve a consultarlo.

Salida esperada:

| Momento | plan_suscripcion |
| :--- | :--- |
| Dentro de la transacción, tras el UPDATE | Premium |
| Después del ROLLBACK | Free |

![](./images/media/image27.png)

- **Ejercicio 39**

Deja SonoraDB como estaba: elimina las tablas playlist_canciones y playlists en el orden correcto y de forma que el script no falle si ya no existen. Comprueba con sys.tables que vuelven a quedar las 8 tablas del Ejercicio 2.

![](./images/media/image16.png)