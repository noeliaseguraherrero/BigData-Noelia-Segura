**Practica 08 - Subqueries, CTEs y vistas**

- **Subqueries**

<!-- -->

- **Investiga los casos de uso habituales de las subconsultas en
  Ingeniería de Datos.**

1.  **Resolución del último estado por entidad en arquitecturas de
    eventos o CDC Contexto y Problemática:**

En los sistemas basados en la captura de datos modificados (Change Data
Capture o CDC) o en entornos de telemetría e IoT, es frecuente la
recepción de flujos constantes de actualizaciones vinculadas a una misma
entidad de negocio (por ejemplo, los cambios sucesivos en el ciclo de
vida de un pedido o las posiciones periódicas de una flota de
vehículos). Para los modelos analíticos, resulta indispensable aislar el
estado más reciente de cada objeto de manera unívoca.

**Aplicación Técnica y Propósito en el Data Warehouse:** Para solventar
este requerimiento, se emplea una subconsulta correlacionada que
contrasta la marca temporal de cada registro con el valor máximo
histórico asociado a su respectivo identificador.

*SELECT p.pedido_id, p.estado, p.ultima_actualizacion*

*FROM pedidos_log p*

*WHERE p.ultima_actualizacion = (*

*SELECT MAX(p2.ultima_actualizacion)*

*FROM pedidos_log p2*

*WHERE p2.pedido_id = p.pedido_id*

*);*

**Impacto en el pipeline:** Esta lógica garantiza la construcción de una
instantánea (snapshot) limpia y sin duplicidades que alimenta de forma
coherente las tablas de dimensiones del almacenamiento analítico.

2.  **Control de integridad referencial y gestión de registros huérfanos
    (Data Quality) Contexto y Problemática:**

Durante las fases de validación previa en las tuberías de datos, los
ingenieros deben asegurar la integridad referencial de la información
proveniente de orígenes desacoplados (como microservicios distribuidos)
antes de ejecutar operaciones de carga masiva (INSERT o MERGE) en el
almacenamiento principal.

**Aplicación Técnica y Propósito en el Data Warehouse:** Se implementa
una subconsulta mediante el operador NOT EXISTS sobre el área de ensayo
(staging) para identificar aquellos registros transaccionales carentes
de una correspondencia válida en las tablas maestras o principales.

*SELECT v.venta_id, v.cliente_id, v.monto*

*FROM ventas_staging v*

*WHERE NOT EXISTS (*

*SELECT 1*

*FROM clientes c*

*WHERE c.cliente_id = v.cliente_id*

*);*

**Impacto en el pipeline:** Permite derivar los registros anómalos hacia
una tabla de rechazos o cola de errores (Dead Letter Queue), previniendo
fallos críticos por restricciones de integridad en producción y
facilitando la trazabilidad de las incidencias operativas.

- **Ejemplo 1. Subconsulta escalar en WHERE**

Pregunta de negocio: ¿Qué canciones del catálogo duran más que la media?

![](./images/media/image22.png)

- **Ejemplo 2. Subconsulta escalar en SELECT**

Pregunta de negocio: para las canciones de Luna Roja (artista 1),
¿Cuánto se desvía su duración de la media del catálogo?

![](./images/media/image47.png)

- **Ejemplo 3. Subconsulta de lista con `IN` (y subconsultas
  anidadas)**

Pregunta de negocio: Marketing quiere enviar una notificación a los
usuarios que han escuchado alguna canción de Nébula.

![](./images/media/image60.png)

- **Ejemplo 4. Tabla derivada en FROM**

Pregunta de negocio: ¿qué usuarios han reproducido 5 o más canciones?

![](./images/media/image88.png)

- **Ejemplo 5. Subconsulta correlacionada**

Pregunta de negocio: Para cada usuario, ¿cuál fue su última
reproducción?

![](./images/media/image71.png)

- **Ejemplo 6. EXISTS**

Pregunta de negocio: ¿qué artistas han publicado al menos una canción en
2026?

![](./images/media/image91.png)

- **Ejemplo 7. La trampa de NOT IN con valores NULL**

Pregunta de negocio: ¿Qué canciones del catálogo no se han reproducido
nunca?

![](./images/media/image85.png)

- **Ejemplo 8. NOT EXISTS como anti-join para la carga incremental**

Contexto de ingeniería de datos: el lote del 21/09 está en
stg_reproducciones. La app reenvía a veces filas que ya se cargaron (las
32 y 33). Hay que cargar solo las nuevas y que la carga pueda repetirse
sin duplicar.

![](./images/media/image7.png)

- **CTEs**

<!-- -->

- **Ejercicio: Desarrolla el siguiente ejemplo en SQL server 2025.**

1.  Ejecutar todas las querys de ejemplo del script compartido en clase,
    muestra las salidas.

![](./images/media/image32.png)

2.  Las siguientes imágenes muestran el paso paso de una CTE recursiva.
    Ejecuta el código y muestra la salida. Es el último ejercicio del
    script: `01_CTE.sql`

![](./images/media/image64.png)

3.  Una vez finalizado el apartado 2 crear un ejemplo propio de CTE
    recursiva.

![](./images/media/image34.png)

- **Ejemplo 9. CTE simple**

Pregunta de negocio: ¿Cuáles son las 3 canciones con más reproducciones
válidas?

![](./images/media/image6.png)

![](./images/media/image75.png)

- **Ejemplo 10. CTE encadenadas como pipeline**

Pregunta de negocio: ¿Cuántos minutos válidos se han escuchado por
género?

![](./images/media/image80.png)

![](./images/media/image52.png)

- **Ejemplo 11. CTE recursiva: árbol de géneros**

Pregunta de negocio: mostrar el árbol completo de géneros con su nivel
de profundidad y su ruta.

![](./images/media/image59.png)

- **Ejemplo 12. CTE recursiva combinada con agregación**

Pregunta de negocio: ¿cuántas reproducciones válidas tiene cada género
principal, contando todos sus subgéneros? Por ejemplo, Urbano debe sumar
Reguetón, Trap, Hip Hop y también Dembow, que cuelga de Reguetón.

![](./images/media/image16.png)

- **Ejemplo 13. CTE recursiva para generar fechas y MAXRECURSION**

Pregunta de negocio: reproducciones de canciones por día entre el 14/09
y el 22/09, incluidos los días sin actividad.

![](./images/media/image54.png)

- **Ejemplo 14. CTE frente a subconsulta: reutilizar un resultado**

Pregunta de negocio: ¿Qué usuarios han escuchado más segundos de música
que la media de los usuarios?

![](./images/media/image81.png)

![](./images/media/image20.png)

- **Ejercicio 1**

El sello de Luna Roja quiere saber qué canciones del catálogo duran más
que la canción más larga de Luna Roja. Resuélvelo con una subconsulta
escalar que obtenga esa duración máxima a partir del nombre del artista.
Ordena de mayor a menor duración.

![](./images/media/image41.png)

- **Ejercicio 2**

El equipo de producto está diseñando una nueva interfaz para
televisores. Obtén, con una subconsulta de lista (IN), los títulos de
las canciones que se han reproducido alguna vez desde un dispositivo
Smart TV. Ordena alfabéticamente.

![](./images/media/image87.png)

- **Ejercicio 3**

El equipo de catálogo necesita detectar artistas fichados que todavía no
tienen ninguna canción publicada. Resuélvelo con NOT EXISTS.

![](./images/media/image36.png)

- **Ejercicio 4**

El equipo comercial quiere ofrecer un descuento en Premium a los
usuarios que han escuchado al menos un anuncio. Obtén su nombre de
usuario y su plan con EXISTS. Ordena por nombre de usuario.

![](./images/media/image15.png)

- **Ejercicio 5**

Obtén los usuarios con 4 o más reproducciones válidas, mostrando cuántas
tienen. Resuélvelo dos veces: primero con una tabla derivada en FROM y
después reescríbelo con una CTE. Ordena por número de reproducciones
descendente y, en caso de empate, por nombre de usuario.

![](./images/media/image27.png)

![](./images/media/image19.png)

- **Ejercicio 6**

Para las canciones de Nébula y DJ Coral, muestra el título y el número
total de reproducciones (válidas o no) de cada una, incluidas las que no
tienen ninguna. Usa una subconsulta correlacionada en el SELECT para el
conteo y una subconsulta de lista para filtrar los artistas por nombre.
Ordena por número de reproducciones descendente y por título.

![](./images/media/image51.png)

- **Ejercicio 7**

Un compañero ha escrito esta consulta para encontrar las canciones que
ningún usuario Free ha escuchado nunca, pero devuelve 0 filas:

![](./images/media/image49.png)

Como un AND con un valor Desconocido hace que toda la condición general
pase a ser falsa o nula, el motor de base de datos descarta toda la
tabla y por eso la consulta devuelve 0 filas.

- **Ejercicio 8**

La tabla stg_usuarios contiene el último lote de altas. Algunos usuarios
ya existen en usuarios. Primero, escribe la consulta que identifica los
usuarios del staging que aún no están cargados. Después, conviértela en
un INSERT ... SELECT idempotente y comprueba que una segunda ejecución
no inserta nada.

![](./images/media/image37.png)

![](./images/media/image13.png)

- **Ejercicio 9**

El equipo de finanzas quiere saber cuánta música válida se consume según
el país del usuario y su plan. Escribe un pipeline de tres CTE
encadenadas (limpiar → enriquecer → agregar) que devuelva el país, el
plan, el número de reproducciones válidas y los minutos escuchados con
un decimal. Ordena por minutos de mayor a menor.

![](./images/media/image45.png)

- **Ejercicio 10**

Recursos Humanos necesita el organigrama completo de Sonora. Con una CTE
recursiva sobre empleados, muestra el nombre, el puesto, el nivel (el
CEO es nivel 0) y la ruta desde el CEO con el formato Irene Salas >
Tomás Vidal > .... Ordena por la ruta.

![](./images/media/image62.png)

- **Ejercicio 11**

El equipo editorial prepara una playlist "Todo Urbano". Obtén todas las
canciones del género Urbano y de cualquiera de sus subgéneros, a
cualquier profundidad, con su género concreto y su artista. La CTE
recursiva debe partir del nombre del género, no de su id. Ordena por
género y título.

![](./images/media/image28.png)

- **Ejercicio 12**

El CTO, Tomás Vidal, quiere saber quién forma parte de su área, directa
o indirectamente. Con una CTE recursiva que parta de Tomás Vidal,
muestra el nombre, el puesto y el nivel relativo (sus subordinados
directos son nivel 1). No incluyas al propio CTO. Ordena por nivel y
nombre.

![](./images/media/image46.png)

- **Vistas**

<!-- -->

- **Ejemplo 1**

Pregunta de negocio: en la clase anterior escribimos tipo_contenido =
N'Canción' AND segundos_escuchados >= 30 en casi todas las consultas.
Si mañana Producto decide que el umbral es de 35 segundos, habría que
buscar y cambiar todas las copias. Queremos escribir la regla una sola
vez.

![](./images/media/image38.png)

![](./images/media/image44.png)

- Filtrar y ordenar desde fuera, como en cualquier tabla. Reproducciones
  válidas de sofi.trap (usuario 4):

![](./images/media/image30.png)

- **Ejemplo 2**

Pregunta de negocio: el equipo de Atención al cliente necesita consultar
usuarios, pero no debe ver el email (dato personal).

![](./images/media/image18.png)

- **Ejemplo 3**

Pregunta de negocio: casi todos los informes necesitan la reproducción
válida junto con el usuario, la canción, el artista y el género. Son
cuatro JOIN que todo el mundo repite.

![](./images/media/image92.png)

![](./images/media/image5.png)

- **Ejemplo 4**

Pregunta de negocio: el equipo de catálogo consulta a diario los
indicadores de cada canción. Deben aparecer todas las canciones, también
las que no tienen ninguna reproducción válida.

![](./images/media/image63.png)

- Canciones sin ninguna reproducción válida:

![](./images/media/image68.png)

- Las 3 canciones con más minutos escuchados:

![](./images/media/image89.png)

- **Ejemplo 5**

Pregunta de negocio: queremos que el catálogo salga "siempre ordenado"
por duración.

- La forma correcta: la vista no ordena; ordena quien la consulta.

![](./images/media/image53.png)

- **Ejemplo 6**

Pregunta de negocio: cada subgénero, a cualquier profundidad, cuenta
para su género principal (hijo directo de Música). La CTE recursiva que
lo resuelve la hemos escrito varias veces. La guardamos como vista para
no volver a escribirla.

![](./images/media/image10.png)

- **Ejemplo 7**

Contexto de ingeniería de datos: antes de modificar una tabla hay que
saber qué objetos dependen de ella. Es el análisis de impacto, y SQL
Server guarda la información necesaria en sus vistas de catálogo.

- Listar las vistas de la base de datos:

![](./images/media/image26.png)

- Ver la definición de una vista:

![](./images/media/image42.png)

- ¿Qué objetos dependen de la tabla reproducciones?

![](./images/media/image3.png)

- Solo aparecen las dependencias directas. Para seguir la cadena hay que
  preguntar por la vista:

![](./images/media/image83.png)

- **Ejemplo 8**

Contexto: SQL Server guarda la lista de columnas de la vista en el
momento de crearla. Si después cambia la tabla, la vista no se entera.

- Preparar una copia de artistas para no tocar las tablas del caso y
  crear sobre ella una vista con SELECT *:

![](./images/media/image79.png)

- Añadir una columna a la tabla y volver a consultar la vista:

![](./images/media/image72.png)

- Refrescar los metadatos de la vista:

![](./images/media/image43.png)

- **Ejemplo 9**

Pregunta de negocio: el equipo de conversión trabaja solo con usuarios
Free.

- Crear la vista sin CHECK OPTION y consultarla:

![](./images/media/image35.png)

- Cambiar el plan de nachox a través de la vista, dentro de una
  transacción:

![](./images/media/image17.png)

- Añadir WITH CHECK OPTION y repetir el mismo UPDATE:

![](./images/media/image2.png)

- Los cambios que mantienen la fila dentro de la vista sí se permiten:

![](./images/media/image33.png)

- **Ejemplo 10**

Cuándo una vista no es actualizable.

![](./images/media/image21.png)

![](./images/media/image73.png)

- **Ejemplo 11**

Pregunta de negocio: el catálogo que consume la app de los sellos no
puede romperse porque alguien cambie una tabla sin avisar.

- Primer intento, con SELECT *:

![](./images/media/image1.png)

- Segundo intento, con columnas explícitas pero el nombre de la tabla
  sin esquema:

![](./images/media/image48.png)

- La versión correcta:

![](./images/media/image61.png)

- Un compañero intenta ampliar la columna titulo:

![](./images/media/image23.png)

- **Ejemplo 12**

Pregunta de negocio: el contador de reproducciones válidas por canción
aparece en la app, en la web y en los informes de los sellos. Se
consulta miles de veces al día y hoy se recalcula en cada consulta.

- Crear la vista con los requisitos de una vista indexada (tabla base,
  nombres de dos partes, COUNT_BIG(*) y SUM sobre una columna NOT
  NULL):

![](./images/media/image40.png)

- Crear el índice clustered único. En este momento el resultado se
  calcula y se guarda:

![](./images/media/image70.png)

- Consultarla con NOEXPAND:

![](./images/media/image77.png)

- Comprobar que el resultado guardado se mantiene solo. Latido no tiene
  reproducciones válidas; insertamos una dentro de una transacción:

![](./images/media/image58.png)

- **Ejercicio 1**

El equipo comercial vende los huecos publicitarios y quiere una vista
dbo.vw_anuncios con las reproducciones de tipo Anuncio: identificador de
reproducción, usuario, fecha y hora, y dispositivo. Después, consulta la
vista para obtener cuántos anuncios se han emitido por dispositivo y a
cuántos usuarios distintos. Ordena por número de anuncios descendente y
por dispositivo.

![](./images/media/image9.png)

- **Ejercicio 2**

Crea la vista dbo.vw_usuarios_pago con los usuarios de los planes
Premium y Familiar, sin la columna email. Consulta la vista ordenando
por fecha de alta.

![](./images/media/image69.png)

- **Ejercicio 3**

Producto estudia por qué los usuarios saltan canciones. Crea la vista
dbo.vw_saltos con las reproducciones de tipo Canción de menos de 30
segundos: identificador, usuario, canción, fecha y hora, y segundos
escuchados. Después, consulta la vista uniéndola con usuarios y
canciones para mostrar el nombre de usuario, el título, los segundos
escuchados y la fecha y hora, ordenado por fecha y hora.

![](./images/media/image39.png)

- **Ejercicio 4**

El equipo editorial necesita una ficha de catálogo. Crea la vista
dbo.vw_catalogo_detalle con el identificador y el título de la canción,
el nombre del artista (artista), el país del artista (pais_artista), el
nombre del género (genero), la duración en segundos (duracion_seg) y la
duración en minutos con un decimal (duracion_min). Consulta las
canciones de artistas españoles ordenadas por título. ¿Por qué no
aparece Sara Cometa, que es española?

![](./images/media/image84.png)

- **Ejercicio 5**

Un compañero ha intentado crear esta vista para el equipo de producto y
no consigue que funcione:

CREATE VIEW dbo.vw_canciones_por_dispositivo

AS

SELECT dispositivo, COUNT(*)

FROM dbo.reproducciones

WHERE tipo_contenido = N'Canción'

GROUP BY dispositivo

ORDER BY COUNT(*) DESC;

Explica los dos problemas, corrige la vista (la columna del conteo debe
llamarse reproducciones) y escribe la consulta que la usa ordenada de
más a menos reproducciones.

![](./images/media/image29.png)

- **Ejercicio 6**

Crea la vista dbo.vw_kpi_usuario con una fila por usuario, incluidos los
que no tienen actividad: identificador, nombre de usuario, plan, país,
número de reproducciones válidas (reproducciones_validas), minutos
escuchados con un decimal (minutos) y fecha y hora de su última
reproducción válida (ultima_reproduccion_valida). Reutiliza
dbo.vw_reproducciones_validas. Después, con dos consultas sobre la
vista:

![](./images/media/image11.png)

- **Ejercicio 7**

Recursos Humanos consulta el organigrama varias veces por semana. Guarda
la CTE recursiva del organigrama en la vista dbo.vw_organigrama con el
identificador, el nombre, el puesto, el nivel (el CEO es nivel 0) y la
ruta desde el CEO (Irene Salas > Tomás Vidal > ...). Con la vista:

![](./images/media/image66.png)

- **Ejercicio 8**

El equipo de lanzamientos solo debe gestionar canciones publicadas en
2026. Crea la vista dbo.vw_canciones_2026 con todas las columnas de
canciones (escritas de forma explícita), filtrada por fecha_lanzamiento
>= '2026-01-01' y con WITH CHECK OPTION. Antes de ejecutar las
siguientes sentencias, predice el resultado de cada una. Después,
ejecútalas una a una dentro de una transacción y deshaz los cambios al
final.

![](./images/media/image86.png)

![](./images/media/image57.png)

![](./images/media/image31.png)

![](./images/media/image67.png)

![](./images/media/image4.png)

- **Ejercicio 9**

Usando la vista dbo.vw_catalogo_detalle del Ejercicio 4, que une
canciones, artistas y generos, predice qué ocurre con cada sentencia.
Después ejecútalas una a una dentro de una transacción (separadas por
GO) y, antes del ROLLBACK, consulta las canciones cuyo artista empiece
por Luna Roja.

![](./images/media/image90.png)

![](./images/media/image82.png)

![](./images/media/image25.png)

![](./images/media/image14.png)

- **Ejercicio 10**

Un compañero quiere proteger la ficha de artistas con SCHEMABINDING,
pero su vista no se crea:

CREATE OR ALTER VIEW dbo.vw_artistas_ficha

WITH SCHEMABINDING

AS

SELECT *

FROM artistas AS a

JOIN dbo.generos AS g ON g.genero_id = a.genero_id;

![](./images/media/image65.png)

- **Ejercicio 11**

El panel de dispositivos de Producto se refresca cada minuto. Un
compañero ha preparado esta vista para materializarla, pero al crear el
índice SQL Server la rechaza:

DROP VIEW IF EXISTS dbo.vw_ix_consumo_dispositivo;

GO

CREATE VIEW dbo.vw_ix_consumo_dispositivo

WITH SCHEMABINDING

AS

SELECT dispositivo,

AVG(segundos_escuchados) AS media_segundos

FROM dbo.reproducciones

WHERE tipo_contenido = N'Canción'

AND segundos_escuchados >= 30

GROUP BY dispositivo;

GO

CREATE UNIQUE CLUSTERED INDEX IX_vw_ix_consumo_dispositivo

ON dbo.vw_ix_consumo_dispositivo (dispositivo);

![](./images/media/image55.png)

![](./images/media/image76.png)

- **Caso de estudio Sonora: las vistas para el cuadro de mando**

## **Contexto**

El informe del martes funcionó. El comité de dirección de Sonora vio las
cifras de la semana y tomó una decisión: a partir de ahora quiere un
cuadro de mando en Power BI que se actualice solo, en lugar de pedir
cifras por mensaje cada semana.

Carmen Lozano (Data Analyst) se encargará del cuadro de mando. Antes de
que conecte Power BI, Raúl Benet (Head of Data) te envía este mensaje:

> "Carmen va a conectar Power BI esta semana y no quiero que el cuadro
> de mando lea las tablas directamente. Prepárale un conjunto de vistas,
> todas con el prefijo vw_bi_, que sean lo único que use. Las reglas de
> negocio tienen que estar dentro de las vistas, no en Power BI, para
> que no haya dos versiones de 'reproducción válida'. Aprovecha
> también para resolver dos peticiones que tengo pendientes: Laura
> quiere que su equipo de LATAM pueda corregir datos de sus usuarios sin
> tocar los de España, y Hugo quiere ampliar un campo de usuarios. Todo
> en un script que se pueda ejecutar varias veces."

Todo el trabajo se hace sobre SonoraDB.

Reglas de negocio de Sonora:

- Una reproducción es válida cuando es de tipo Canción y se han
  escuchado al menos 30 segundos. Por debajo es un salto.

- Los géneros principales son los hijos directos del género raíz Música.
  Cada subgénero, a cualquier profundidad, cuenta para su género
  principal.

- Los mercados LATAM son México (MX), Argentina (AR), Colombia (CO) y
  Puerto Rico (PR).

- La semana de análisis del cuadro de mando va del 16/09/2026 al
  22/09/2026, ambos incluidos.

## **Requerimientos**

### **Requerimiento 1. Tabla de hechos de reproducciones válidas**

Solicitado por: Carmen Lozano (Data Analyst)

Crea la vista dbo.vw_bi_hechos_reproduccion: una fila por reproducción
válida con todo lo que el cuadro de mando necesita para filtrar y
agrupar sin hacer ningún JOIN en Power BI: identificador de la
reproducción, fecha (solo el día, sin hora), fecha y hora, identificador
y nombre del usuario, país del usuario, plan, título de la canción,
artista, género, género principal, dispositivo y segundos escuchados.

La vista debe ser independiente de las vistas creadas en clase (solo lee
tablas) y debe resolver el género principal internamente. Comprueba que
tiene exactamente una fila por reproducción válida y entrega el resumen
por país del usuario: reproducciones, oyentes distintos y minutos con un
decimal.

![](./images/media/image24.png)

### **Requerimiento 2. Evolución diaria**

Solicitado por: Carmen Lozano (Data Analyst)

Crea la vista dbo.vw_bi_kpi_diario con una fila por día: reproducciones
válidas, oyentes distintos y minutos escuchados con un decimal. Debe
construirse sobre la vista del Requerimiento 1. Entrega la consulta que
usará Power BI para mostrar la semana de análisis, ordenada por fecha.

![](./images/media/image8.png)

### **Requerimiento 3. Indicadores por género principal**

Solicitado por: Nuria Campos (CMO)

Crea la vista dbo.vw_bi_kpi_genero_principal con el acumulado histórico
de cada género principal: reproducciones válidas, oyentes distintos y
minutos con un decimal. Deben aparecer los cuatro géneros principales
aunque alguno no tenga actividad. Entrega la consulta ordenada por
reproducciones de mayor a menor.

![](./images/media/image78.png)

### **Requerimiento 4. Rendimiento de canciones**

Solicitado por: equipo de relación con sellos

Los sellos quieren saber qué canciones "enganchan" y cuáles se saltan.
Crea la vista dbo.vw_bi_rendimiento_canciones con todas las canciones
del catálogo: título, artista, fecha de lanzamiento, reproducciones
totales de la canción (válidas o no), reproducciones válidas, saltos y
tasa de salto (porcentaje de saltos sobre el total, con un decimal). Una
canción sin reproducciones debe aparecer con tasa NULL, no con un error
de división entre cero. Entrega la consulta de las canciones con algún
salto, ordenadas por tasa de salto descendente.

![](./images/media/image50.png)

### **Requerimiento 5. Mantenimiento de usuarios LATAM**

Solicitado por: Laura Gil (Marketing)

El equipo de Marketing LATAM tiene que poder corregir el plan y el país
de sus usuarios, pero nunca ver emails ni tocar usuarios de otros
mercados, ni siquiera por error. Crea la vista dbo.vw_usuarios_latam (no
lleva el prefijo vw_bi_ porque no es para el cuadro de mando, sino para
mantenimiento) con identificador, nombre de usuario, país, plan y fecha
de alta de los usuarios LATAM, y garantiza que ninguna modificación
hecha a través de ella pueda sacar a un usuario del ámbito LATAM.

Entrega el listado de la vista ordenado por país y nombre, y demuestra
dentro de una transacción que se deshace al final:

- a) Que se puede cambiar el plan de nachox a Premium.

- b) Que no se puede cambiar el país de juanpi a ES.

- c) Que un intento de modificar a marta_rock (España) a través de la
  vista no afecta a ninguna fila.

![](./images/media/image74.png)

### **Requerimiento 6. La página principal, blindada**

Solicitado por: Carmen Lozano (Data Analyst) y Hugo Marín (Backend Lead)

La página principal del cuadro de mando muestra el consumo por país y
plan, y Carmen no quiere que deje de funcionar porque alguien cambie una
tabla sin avisar. Crea la vista dbo.vw_bi_consumo_pais_plan enlazada al
esquema con el país del usuario, el plan, las reproducciones válidas y
los minutos con un decimal. Entrega la consulta ordenada por minutos de
mayor a menor.

Después, responde a Hugo: Backend quiere lanzar el plan Premium
Estudiante Anual (24 caracteres) y necesita ampliar
usuarios.plan_suscripcion de nvarchar(20) a nvarchar(30). Ejecuta el
ALTER TABLE, explica qué ocurre y describe los pasos para hacer el
cambio sin dejar el cuadro de mando roto.

![](./images/media/image56.png)

- SQL Server arrojará un error de dependencias porque la vista utiliza
  SCHEMABINDING, lo cual blinda la estructura de la tabla subyacente
  para evitar cambios que rompan la vista.

### **Requerimiento 7. Mapa de dependencias**

Solicitado por: Raúl Benet (Data)

Raúl quiere saber qué habría que tocar si un día cambia la regla de
reproducción válida. Con sys.dm_sql_referencing_entities, obtén:

- a) Las vistas vw_bi_ que leen directamente la tabla
  dbo.reproducciones.

- b) Las vistas que leen directamente dbo.vw_bi_hechos_reproduccion.

![](./images/media/image12.png)