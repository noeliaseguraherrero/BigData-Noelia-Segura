**CTAS, Temp Tables, Triggers, Stored Procedures**

-   **CTAS**


-   **Ejercicio 1**

El equipo de catálogo va a corregir a mano varios nombres de artistas.
Antes de que empiece, crea una copia completa de artistas en la tabla
artistas_copia y comprueba cuántas filas tiene.

![](media/media/image43.png)

-   **Ejercicio 2**

Laura Gil quiere una tabla solo con los usuarios de los mercados de
Latinoamérica (México MX, Argentina AR, Colombia CO y Puerto Rico PR)
para su equipo. Crea la tabla usuarios_latam con el identificador, el
nombre de usuario, el país y el plan. No incluyas el email ni la fecha
de alta. Consulta el resultado ordenado por país y nombre de usuario.

![](media/media/image37.png)

-   **Ejercicio 3**

Mañana llega un lote de altas de usuarios. Crea la tabla
stg_usuarios_2309, vacía y con las mismas columnas que usuarios. Después
comprueba que no tiene filas y lista los nombres de sus columnas con
INFORMATION_SCHEMA.COLUMNS.

Responde además, sin ejecutar nada: ¿podrías insertar dos veces una fila
con usuario_id = 1 en stg_usuarios_2309? ¿Y una fila con el email a
NULL?

![](media/media/image15.png)

-   **Ejercicio 4**

El equipo comercial quiere analizar por separado los anuncios emitidos.
Crea la tabla anuncios_emitidos con el identificador de la reproducción,
el usuario, la fecha y hora y el dispositivo de cada reproducción de
tipo Anuncio. Escribe el script de forma que pueda ejecutarse dos veces
seguidas sin error y compruébalo. Consulta el resultado ordenado por
identificador.

![](media/media/image48.png)

-   **Ejercicio 5**

Marketing quiere saber de qué países son los artistas que escucha cada
mercado. Un compañero ha escrito este CTAS para cruzar el país del
usuario con el país del artista en las reproducciones válidas, pero no
funciona:

SELECT u.pais, a.pais, COUNT(\*)

INTO dbo.cruce_paises

FROM dbo.reproducciones AS r

JOIN dbo.usuarios AS u ON u.usuario_id = r.usuario_id

JOIN dbo.canciones AS c ON c.cancion_id = r.cancion_id

JOIN dbo.artistas AS a ON a.artista_id = c.artista_id

WHERE r.tipo_contenido = N\'Canción\'

AND r.segundos_escuchados \>= 30

GROUP BY u.pais, a.pais;

Explica los dos problemas que tiene y corrígelo. La tabla debe tener las
columnas pais_usuario, pais_artista y reproducciones. Muestra las 5
combinaciones con más reproducciones, desempatando por país del usuario
y país del artista.

![](media/media/image16.png)

-   **Ejercicio 6**

El equipo editorial quiere una ficha de cada canción para preparar
playlists por duración. Crea la tabla canciones_ficha con:

-   cancion_id y titulo, tal cual.

-   duracion_min: la duración en minutos con un decimal, de tipo
    > decimal(4,1).

-   categoria: Larga si dura 300 segundos o más, Media si dura entre 180
    > y 299, y Corta en el resto de casos. Tipo nvarchar(10).

Comprueba los tipos creados con INFORMATION_SCHEMA.COLUMNS y cuenta las
canciones de cada categoría.

![](media/media/image24.png)

![](media/media/image19.png)

![](media/media/image23.png)

-   **Ejercicio 7**

Carmen Lozano va a revisar los lanzamientos recientes antes de
proponerlos para portada. Crea la tabla seguimiento_lanzamientos con las
canciones lanzadas desde el 01/08/2026 (identificador, título y fecha de
lanzamiento) y tres columnas de seguimiento:

-   estado: empieza con el valor Sin revisar. Debe admitir textos de
    > hasta 30 caracteres.

-   revisado_por: empieza vacía. Guardará nombres de hasta 100
    > caracteres.

-   fecha_revision: empieza vacía. Guardará fechas.

Después registra la primera revisión: Galaxia Dembow pasa a estado
Revisado: apta para portada, revisada por Carmen Lozano el 23/09/2026.
Consulta la tabla ordenada por fecha de lanzamiento.

![](media/media/image20.png)

-   **Ejercicio 8**

Una distribuidora digital necesita el catálogo de Sonora en una sola
tabla, sin identificadores internos de artista ni de género. Crea la
tabla catalogo_completo con una fila por canción y las columnas
cancion_id, titulo, artista, pais_artista, genero y genero_padre (el
nombre del género del que cuelga el género de la canción). Después,
usando solo la tabla nueva, cuenta las canciones por genero_padre, de
mayor a menor y, en caso de empate, por nombre.

![](media/media/image40.png)

-   **Ejercicio 9**

El equipo de producto quiere una tabla con la actividad de cada usuario
para segmentar mensajes dentro de la app. Crea la tabla
actividad_usuarios con una fila por usuario (deben aparecer los 10) y
las columnas usuario_id, nombre_usuario, plan_suscripcion, validas
(reproducciones válidas), saltos (canciones con menos de 30 segundos
escuchados) y anuncios. Calcula los tres recuentos en una CTE y crea la
tabla a partir de ella. Consulta el resultado ordenado por
identificador.

![](media/media/image38.png)

![](media/media/image27.png)

-   **Ejercicio 10**

Recursos Humanos consulta el organigrama a menudo y no quiere depender
de una consulta recursiva. Con una CTE recursiva sobre empleados, crea
la tabla organigrama_plano con empleado_id, nombre, puesto, nivel (el
CEO es nivel 0) y ruta (con el formato Irene Salas \> Tomás Vidal \>
\...). Después, usando solo la tabla nueva y sin recursión:

a\) Cuenta los empleados de cada nivel.\
b) Lista, con LIKE sobre la ruta, a Raúl Benet y a todas las personas
que dependen de él, ordenadas por nivel y nombre.

![](media/media/image12.png)

-   **Ejercicio 11**

Dirección quiere ver en qué países tiene Sonora presencia, ya sea por
usuarios o por artistas. Crea la tabla personas_por_pais uniendo con
UNION ALL los usuarios y los artistas, con tres columnas: pais, tipo
(Usuario o Artista, de tipo nvarchar(10)) y nombre. Después, usando solo
la tabla nueva, obtén por cada país cuántos usuarios y cuántos artistas
hay, ordenando por número de usuarios de mayor a menor y por país.

![](media/media/image31.png)

-   ### **Ejercicio 12**

Finanzas cierra hoy el recuento de usuarios por plan y necesita que esa
cifra no cambie aunque después haya altas o cambios de plan.

a\) Crea la tabla foto_usuarios_plan con el plan y el número de usuarios
de cada uno.\
b) Dentro de una transacción que termine en ROLLBACK, pasa a nachox al
plan Premium y, antes de deshacer, escribe una consulta que compare la
foto con el recuento actual y muestre solo los planes cuya cifra ha
cambiado.

![](media/media/image47.png)

-   ### **Ejercicio 13**

La app va a mostrar también un ranking de artistas, en la tabla
ranking_artistas, que se recalculará entero en cada carga. Escribe un
script re-ejecutable que:

1.  Construya ranking_artistas_nueva con artista_id, artista,
    > reproducciones_validas y oyentes (usuarios distintos con alguna
    > reproducción válida del artista).

2.  Valide que la tabla nueva tiene filas y que no hay ningún artista_id
    > repetido.

3.  Sustituya ranking_artistas por la tabla nueva dentro de una
    > transacción y le añada la clave primaria PK_ranking_artistas.

Ejecuta el script completo dos veces y consulta el ranking ordenado por
reproducciones de mayor a menor y por nombre de artista.

![](media/media/image46.png)

![](media/media/image45.png)

-   **Temp Tables**

-   ### **Ejercicio 1**

El equipo de relación con sellos va a hacer varias consultas sobre los
lanzamientos de este año. Guarda en la tabla temporal
\#lanzamientos_2026 las canciones lanzadas en 2026, con su
identificador, su título, el nombre del artista y la fecha de
lanzamiento. Después, consulta sobre ella cuántos lanzamientos tiene
cada artista, ordenados de más a menos y, en caso de empate, por nombre.

![](media/media/image18.png)

-   ### **Ejercicio 2**

Finanzas necesita trabajar durante la mañana con la lista de usuarios de
pago (planes Premium y Familiar). Crea con CREATE TABLE la tabla
temporal \#usuarios_pago, con el identificador como clave primaria, el
nombre de usuario, el país y el plan, y llénala con un INSERT \...
SELECT. Consulta cuántos usuarios de pago hay por país, de más a menos y
por país en caso de empate. Por último, ejecuta de nuevo solo el INSERT
y explica qué ocurre.

![](media/media/image30.png)

-   ### **Ejercicio 3**

Hugo Marín ha escrito este script para revisar las canciones de más de
cinco minutos. La primera vez funciona y devuelve 4. Cuando lo ejecuta
por segunda vez en la misma ventana, falla.

SELECT cancion_id, titulo, duracion_seg

INTO \#largas

FROM dbo.canciones

WHERE duracion_seg \> 300;

SELECT COUNT(\*) AS canciones_largas FROM \#largas;

Explica qué error aparece y por qué, y corrige el script para que se
pueda ejecutar todas las veces que haga falta. Responde también: si Hugo
abre una ventana nueva y ejecuta allí el script original, sin corregir,
¿falla la primera vez?

![](media/media/image41.png)

-   ### **Ejercicio 4**

Sin ejecutarlo, indica qué devuelve cada uno de los tres lotes de este
script. Después ejecútalo para comprobarlo.

-   Las tablas temporales (\#paises) persisten durante toda la sesión
    > (incluso tras GO), mientras que las variables de tabla (\@paises)
    > mueren al finalizar el lote (GO).

```{=html}
<!-- -->
```
-   ### **Ejercicio 5**

Carmen va a responder tres preguntas sobre **todas** las reproducciones
válidas del histórico, no solo las de la semana. Guarda esas
reproducciones en \#validas (identificador, usuario, canción, segundos y
dispositivo) y responde, usando siempre esa tabla:

a\) Reproducciones válidas y minutos (con un decimal) por país del
usuario, ordenado por reproducciones de mayor a menor.

b\) Títulos de las canciones del catálogo que no tienen ninguna
reproducción válida, por orden alfabético.

c\) Usuarios que no tienen ninguna reproducción válida, con su plan.

![](media/media/image50.png)

-   ### **Ejercicio 6**

Finanzas quiere estimar los royalties de la semana de análisis por plan.
La tarifa no está en ninguna tabla de Sonora: se pagan **0,08 €** por
cada minuto válido escuchado por un usuario Premium o Familiar y **0,02
€** por cada minuto válido de un usuario Free. Guarda las tarifas en una
variable de tabla \@tarifas y calcula, a partir de \#validas_semana (la
tabla del Ejemplo 1; si ya no existe en tu sesión, vuelve a crearla),
los minutos con un decimal, la tarifa y el importe con dos decimales por
plan. Ordena por importe de mayor a menor.

![](media/media/image6.png)

-   ### **Ejercicio 7**

El equipo editorial quiere clasificar el catálogo por duración para
montar playlists, sin modificar la tabla canciones. Copia en \#catalogo
el identificador, el título y la duración de todas las canciones. Añade
una columna formato y rellénala: Corta si dura menos de 180 segundos,
Estándar si dura entre 180 y 300 (ambos incluidos) y Larga si dura más
de 300. Muestra cuántas canciones hay de cada formato, de más a menos y
por formato en caso de empate. Después borra de \#catalogo las canciones
cortas y comprueba cuántas filas quedan en \#catalogo y cuántas en
canciones.

![](media/media/image35.png)

-   ### **Ejercicio 8**

Nuria Campos quiere revisar desde su equipo las cifras por artista de la
semana de análisis antes de la reunión con los sellos. Publica en una
tabla temporal global \#\#artistas_semana el nombre de cada artista, sus
reproducciones válidas de la semana y sus minutos con un decimal.
Después abre una segunda ventana de consulta y, desde ella, muestra solo
los artistas con más de una reproducción, ordenados por reproducciones
de mayor a menor.

Responde además:

a\) ¿Qué le ocurre a la consulta de Nuria si cierras la primera ventana?

b\) ¿Por qué no sería buena idea incluir en esta tabla el email de los
oyentes de cada artista?

![](media/media/image49.png)

-   ### **Ejercicio 9**

Finanzas está simulando una subida de precio del plan Premium. Sin
ejecutarlo, indica qué devuelven las dos consultas finales de este
script. Después ejecútalo completo, de una vez, para comprobarlo.

![](media/media/image17.png)

-   ### **Ejercicio 10**

Varias consultas del equipo necesitan saber a qué **género principal**
pertenece cada género (los géneros principales son los hijos directos de
Música, y cada subgénero, a cualquier profundidad, cuenta para su género
principal). Recorrer el árbol con una CTE recursiva en cada consulta es
repetir código. Calcula el árbol una sola vez y guárdalo en
\#arbol_generos, con el identificador de cada género y el nombre de su
género principal. Después, usando esa tabla, responde:

a\) ¿Cuántas canciones del catálogo hay en cada género principal? Ordena
de más a menos y por nombre en caso de empate.

b\) ¿Cuántas reproducciones válidas (de todo el histórico) y cuántos
minutos, con un decimal, tiene cada género principal? Ordena por
reproducciones de mayor a menor.

![](media/media/image32.png)

-   ### **Ejercicio 11**

Los sellos han enviado el lote de novedades que se publican el viernes
25/09. Está en dbo.stg_canciones_2509 y hay que prepararlo antes de
cargarlo en canciones. Aterriza el lote en la tabla temporal \#novedades
sin duplicados exactos, comprueba que no queda ningún cancion_id
repetido y descarta las canciones que ya existen en el catálogo. Muestra
lo que queda, ordenado por identificador.

![](media/media/image39.png)

-   ### **Ejercicio 12**

Continúa con \#novedades. El equipo de catálogo ha fijado dos reglas,
que se aplican en este orden:

1.  El artista debe existir en artistas. Motivo de rechazo: Artista
    > inexistente.

2.  La duración debe ser mayor que cero. Motivo de rechazo: Duración no
    > válida.

Aparta en \#novedades_rechazadas las canciones que incumplen cada regla,
con su identificador, su título y el motivo, y quítalas de \#novedades.
Después carga las canciones limpias en canciones dentro de una
transacción, comprueba cuántas canciones hay en el catálogo y deshaz la
transacción para conservar el punto de partida.

![](media/media/image52.png)

-   **Stored Procedures**

-   ### **Ejercicio 1**

Finanzas pregunta cada pocos días cuántos usuarios hay en cada plan.
Crea el procedimiento dbo.usp_usuarios_por_plan, sin parámetros, que
devuelva el plan y el número de usuarios, ordenado de más a menos.
Ejecútalo.

![](media/media/image51.png)

-   ### **Ejercicio 2**

El equipo de relación con sellos consulta a menudo el catálogo de un
artista concreto. Crea dbo.usp_canciones_de_artista, que reciba el
nombre del artista y devuelva el título, la duración en segundos y la
fecha de lanzamiento de sus canciones, ordenadas por fecha de
lanzamiento. Ejecútalo para MC Brisa.

Después ejecútalo para Los Planetas, que no está en el catálogo. ¿Qué
devuelve? ¿Es fácil distinguir, desde fuera, entre \"el artista no
existe\" y \"el artista existe y no tiene canciones\"?

![](media/media/image28.png)

-   ### **Ejercicio 3**

Sin ejecutarlas, indica qué ocurre con cada una de estas cinco llamadas
al procedimiento dbo.usp_top_canciones tal como quedó en el Ejemplo 4
(parámetros \@desde, \@hasta, \@top = 3 y \@plan = NULL, en ese orden).
Después ejecútalas de una en una para comprobarlo.

![](media/media/image8.png)

-   ### **Ejercicio 4**

Marketing prepara campañas de bienvenida. Crea dbo.usp_altas_desde, con
un parámetro obligatorio \@desde (fecha) y un parámetro opcional \@pais
que, si no se indica, no filtra. Devuelve el nombre de usuario, el país,
el plan y la fecha de alta de los usuarios dados de alta desde esa
fecha, ordenados por fecha de alta y nombre de usuario.

Ejecútalo para las altas desde el 01/01/2026, primero sin país y después
solo para España.

![](media/media/image33.png)

-   ### **Ejercicio 5**

El equipo de atención al cliente necesita, dentro de sus propios
scripts, las cifras de actividad de un usuario. Crea
dbo.usp_actividad_usuario, que reciba el nombre de usuario y devuelva,
en dos parámetros de salida, sus reproducciones válidas de todo el
histórico y sus minutos con un decimal. El procedimiento no debe
devolver ninguna tabla.

Llámalo para alexbeats y muestra las dos variables. Después llámalo para
vale_indie y para un usuario que no existe, fantasma. ¿Se puede
distinguir un caso del otro?

![](media/media/image25.png)

-   ### **Ejercicio 6**

Marketing quiere saber en qué segmento cae un usuario en un periodo.
Crea dbo.usp_segmento_usuario, con los parámetros \@nombre_usuario,
\@desde y \@hasta, que haga lo siguiente:

-   Si el usuario no existe, escribe en Messages Usuario no encontrado:
    > seguido del nombre, y termina con código de retorno 1.

-   Si existe, calcula sus minutos válidos del periodo (con un decimal)
    > y le asigna un segmento: Intensivo si son 10 o más, Habitual si
    > son 6 o más, Ocasional si son más de 0 y Sin actividad si son 0.

-   Devuelve una fila con el nombre, los minutos y el segmento, y
    > termina con código de retorno 0.

Pruébalo con la semana de análisis para lucia.m, marta_rock, sofi.trap,
vale_indie y fantasma, recogiendo el código de retorno.

> Después de un ELSE se puede escribir otro IF. Así se encadenan más de
> dos casos.
>
> ![](media/media/image13.png)

-   ### **Ejercicio 7**

Producto quiere una tabla con las cifras de cada día de un periodo,
**incluidos los días sin actividad**. Ya existe un procedimiento que
calcula las cifras de un periodo cualquiera: dbo.usp_cifras_periodo, del
Ejemplo 5.

Crea dbo.usp_cifras_por_dia, con los parámetros \@desde y \@hasta, que
recorra el periodo día a día con un WHILE. En cada vuelta debe llamar a
dbo.usp_cifras_periodo para ese día, recoger sus dos parámetros de
salida y guardarlos en una variable de tabla. Al terminar, devuelve la
variable de tabla ordenada por día.

Ejecútalo del 20/09/2026 al 25/09/2026 (este último, sin incluir).

![](media/media/image29.png)

-   **Ejercicio 8**

Sin ejecutarlo, indica qué filas devuelve el SELECT final de este
script. Después ejecútalo para comprobarlo. Responde además: ¿qué cambia
si se añade una línea con THROW; justo antes de END CATCH;?

-   Añadir THROW dentro del CATCH propaga el error original hacia afuera
    > interrumpiendo el flujo posterior.

```{=html}
<!-- -->
```
-   ### **Ejercicio 9**

El equipo de catálogo da de alta artistas nuevos varias veces por semana
y a veces se equivoca con el género. Crea dbo.usp_alta_artista, con los
parámetros de entrada \@nombre, \@pais y \@genero (el **nombre** del
género, no su identificador) y un parámetro de salida \@artista_id. El
procedimiento debe:

-   Lanzar el error 50010 (El género indicado no existe.) si el género
    > no está en generos.

-   Lanzar el error 50011 (Ya existe un artista con ese nombre.) si el
    > nombre ya está en artistas.

-   Calcular el identificador nuevo como el mayor artista_id existente
    > más 1, insertar el artista y devolver el identificador.

Pruébalo con estas tres llamadas, en este orden: Aurora Boreal (ES) con
el género Synthwave; Aurora Boreal (ES) con el género House; y otra vez
la segunda llamada. Al terminar, borra el artista creado para conservar
el punto de partida.

![](media/media/image10.png)

-   ### **Ejercicio 10**

Cuando un usuario se da de baja, Sonora debe borrar sus reproducciones,
dejar constancia de la baja y borrar al usuario. Las tres cosas, o
ninguna. Hugo Marín ha escrito esta versión. Ejecuta el script completo:

a\) Un agente de soporte tramita la baja de pau.synth con el motivo Se
ha cansado. Ejecuta la llamada y comprueba cuántas filas hay en
reproducciones, en usuarios y en bajas_usuarios. Explica qué ha
ocurrido.

b\) Ejecuta el script del punto de partida para recuperar al usuario y
sus reproducciones.

c\) Reescribe el procedimiento con la plantilla de la sección 5. Añade
una validación que lance el error 50020 (El usuario no existe.) antes de
abrir la transacción. Repite la llamada del apartado a) y vuelve a
contar.

d\) Tramita la baja de pau.synth con el motivo Solicitud del usuario y
cuenta por última vez. Después ejecuta otra vez el script del punto de
partida.

![](media/media/image34.png)

-   ### **Ejercicio 11**

El procedimiento dbo.usp_refrescar_resumen_diario del Ejemplo 10 tiene
dos carencias para ir a producción: su DELETE y su INSERT no van en una
transacción, y no deja rastro en el log. Reescríbelo para que:

-   Anote cada ejecución en dbo.log_cargas (la tabla del Ejemplo 13),
    > con el proceso, el inicio, el fin, las filas insertadas, el estado
    > y, si falla, el mensaje de error.

-   Mantenga la validación del periodo con el error 50001. Una llamada
    > con un periodo no válido también debe quedar anotada, con estado
    > Error.

-   Ejecute el DELETE y el INSERT como una sola operación.

-   Vuelva a lanzar cualquier error.

Pruébalo con la semana de análisis y después con las fechas al revés.
Consulta las dos últimas filas del log.

Responde además: sin la transacción, ¿qué verían los cuadros de mando si
el INSERT fallara justo después del DELETE?

![](media/media/image3.png)

-   ### **Ejercicio 12**

Raúl revisa cinco fragmentos de código que van a ejecutarse dentro de
procedimientos de carga. Sin ejecutarlos, indica para cada uno si es
**idempotente** (ejecutarlo dos veces deja los datos igual que
ejecutarlo una) y, si no lo es, qué ocurre en la segunda ejecución y
cómo lo arreglarías.

-   **Fragmento A:** **No es idempotente y hay que arreglarlo.** Si se
    > ejecuta dos veces seguidas, volverá a insertar los mismos datos en
    > resumen_diario, duplicando los registros. *Solución:* Añadir un
    > DELETE previo para borrar los datos de ese rango de fechas antes
    > de hacer el INSERT.

-   **Fragmento B:** **No es idempotente y hay que arreglarlo.** Como
    > usa un incremento (duracion_seg = duracion_seg + 5), si se ejecuta
    > dos veces les sumará 10 segundos en lugar de 5 a las canciones de
    > Los Voltios. *Solución:* Cambiarlo por una asignación fija o
    > controlar que no se aplique dos veces.

-   **Fragmento C:** **Es idempotente.** Actualiza el país de la usuaria
    > a \'PR\'. Si se vuelve a ejecutar, el país ya es \'PR\' y los
    > datos de la tabla se quedan exactamente igual, sin efectos
    > secundarios.

-   **Fragmento D:** **No es idempotente (a nivel estricto), pero no
    > necesita arreglo.** Borra de la tabla de ensayo las reproducciones
    > anteriores a una fecha. Aunque la primera vez borra filas y la
    > segunda vez borra cero, el estado final de la tabla es el mismo
    > (las filas ya no están), lo cual es el comportamiento esperado en
    > una zona de *staging*.

-   **Fragmento E:** **No es idempotente y NO debe arreglarse.** Inserta
    > una línea nueva en la tabla de logs cada vez que se ejecuta (En
    > curso). Es totalmente normal que no sea idempotente porque la
    > bitácora de auditoría **debe** registrar cada intento de ejecución
    > por separado.

```{=html}
<!-- -->
```
-   ### **Ejercicio 13**

Convierte en un procedimiento completo la carga de altas de usuarios que
hicimos a mano en la clase de tablas temporales. El lote está en
dbo.stg_usuarios_2309. Crea la tabla de rechazos con este script:

Crea dbo.usp_cargar_usuarios, sin parámetros, con las cuatro etapas del
Ejemplo 16:

1.  Anota el inicio en dbo.log_cargas.

2.  Lleva el lote a una tabla temporal sin duplicados exactos y sin
    > usuarios ya existentes. El plan Family se corrige a Familiar. Cada
    > fila se valida, en este orden: sin email, motivo Email vacío; con
    > un plan que no sea Free, Premium o Familiar, motivo Plan no
    > reconocido.

3.  En una transacción, guarda los rechazos en dbo.rechazos_altas y
    > carga las altas correctas en usuarios.

4.  Anota el final en el log, con las filas leídas, insertadas y
    > rechazadas. Si algo falla, anota el error y vuelve a lanzarlo.

Ejecútalo dos veces y consulta las dos últimas filas del log, los
rechazos y el número de usuarios. Al terminar, borra los usuarios
cargados (usuario_id \> 10).

![](media/media/image44.png)

![](media/media/image14.png)

-   **Triggers**

```{=html}
<!-- -->
```
-   ### **Ejercicio 1**

El equipo de catálogo quiere saber en qué momento se da de alta cada
artista. Crea la tabla con este script:

Crea el trigger dbo.trg_artistas_alta, que anote en esa tabla cada
artista nuevo. Después, da de alta **en una sola instrucción** a Aurora
Boreal (identificador 10, ES, género 11) y a Trío Magnético
(identificador 11, MX, género 9) y consulta altas_artistas.

Para terminar, borra a los dos artistas. ¿Cambia algo en altas_artistas?
¿Por qué? Después borra el trigger.

![](media/media/image21.png)

-   ### **Ejercicio 2**

Crea este trigger de prueba:

Sin ejecutarlas, indica cuáles de estas seis instrucciones hacen
aparecer el aviso. Después ejecútalas de una en una, en este orden, para
comprobarlo.

a\) Sí hace saltar el aviso, porque es un UPDATE sobre la tabla
canciones.

b\) No hace saltar el aviso y además da error, ya que el cancion_id =
500 no existe y no modifica ninguna fila.

c\) No hace saltar el aviso porque el trigger solo está programado para
AFTER UPDATE y AFTER DELETE, no para inserciones (INSERT).

d\) Sí hace saltar el aviso, ya que es un DELETE en la tabla canciones.

e\) No hace saltar el aviso porque el cancion_id = 116 no existe en la
tabla y no borra nada.

f\) No hace saltar el aviso porque este UPDATE se ejecuta sobre la tabla
artistas, y el trigger pertenece exclusivamente a la tabla canciones.

-   ### **Ejercicio 3**

Un trigger AFTER INSERT, UPDATE, DELETE sobre dbo.usuarios se dispara
con cada una de estas cinco instrucciones. Sin ejecutarlas, indica
cuántas filas hay en inserted y cuántas en deleted en cada caso.
Considera cada instrucción por separado, sobre el punto de partida.

Para comprobarlo, crea la tabla dbo.conteo_trigger con este script y un
trigger dbo.trg_usuarios_conteo que guarde en ella, cada vez que se
dispare, el número de filas de inserted y de deleted. Ejecuta cada
instrucción dentro de una transacción que termine en ROLLBACK,
consultando la tabla antes de deshacer. Al terminar, borra el trigger y
la tabla.

**a)** inserted: 4, deleted: 4. Al actualizar 4 usuarios de España a
España, entran 4 versiones nuevas y se borran las 4 anteriores.

**b)** inserted: 0, deleted: 0. Como no hay ningún usuario con
usuario_id \> 10 en el punto de partida, no se borra nada y las tablas
virtuales están vacías.

**c)** inserted: 2, deleted: 0. Al ser una inserción de dos registros,
solo hay filas en inserted.

**d)** inserted: 1, deleted: 1. Solo hay un usuario Free en México, por
lo que se actualiza una única fila.

**e)** inserted: 10, deleted: 10. Actualiza los emails de los 10
usuarios de la tabla, afectando a todas las filas.

-   ### **Ejercicio 4**

Dirección quiere un registro de los cambios de puesto de la plantilla.
Crea la tabla con este script:

Crea el trigger dbo.trg_empleados_historial_puestos, que anote una fila
por cada empleado cuyo puesto cambie **de verdad**. Pruébalo con estas
tres instrucciones y consulta el historial ordenado por empleado_id:

![](media/media/image7.png)

-   ### **Ejercicio 5**

La pantalla \"Lo más escuchado\" de la app lee una tabla con el total de
reproducciones de cada canción. Pablo Ortega ha escrito un trigger para
mantenerla al día. Ejecuta su script:

a\) Inserta esta reproducción y consulta el total de *Perreo Lunar*
(canción 103), que partía de 7:

b\) Inserta este lote y explica qué ocurre. ¿Cuántas filas tiene
reproducciones?

c\) Reescribe el trigger para que funcione con cualquier número de
filas. Repite el lote del apartado b) y consulta los totales de las
canciones 103 y 108.

d\) Borra las reproducciones de prueba (reproduccion_id \> 43). ¿Qué
total marca ahora el contador para *Perreo Lunar*? ¿Cuántas
reproducciones tiene de verdad? Explica la diferencia y qué dice este
resultado sobre mantener totales con triggers.

Al terminar, borra el trigger y la tabla dbo.contador_canciones.

![](media/media/image22.png)

-   ### **Ejercicio 6**

Catálogo quiere auditar artistas: altas, cambios y bajas en una misma
tabla. Créala con este script:

Crea **un único** trigger, dbo.trg_artistas_auditoria, que atienda a las
tres operaciones y anote una fila por artista afectado: I con el nombre
nuevo en las altas, U con el nombre nuevo en los cambios y D con el
nombre que tenía en las bajas.

Pruébalo con estas cuatro instrucciones, en este orden, y consulta la
auditoría ordenada por operacion y artista_id:

![](media/media/image4.png)

![](media/media/image11.png)

-   ### **Ejercicio 7**

Hugo Marín avisa de que algunos móviles con el reloj mal configurado
envían reproducciones con fechas imposibles: **anteriores a la fecha de
alta del usuario**. Crea el trigger dbo.trg_reproducciones_fecha_alta,
sobre las inserciones en reproducciones, que las rechace con el error
50130 y el texto Hay reproducciones anteriores a la fecha de alta de su
usuario.

Pruébalo con estas tres inserciones, de una en una, y cuenta las filas
de reproducciones después de cada una:

![](media/media/image9.png)

-   ### **Ejercicio 8**

Raúl Benet reparte ocho reglas entre el equipo. Para cada una, indica
sin escribir código si se resuelve con una **restricción** (y cuál) o si
hace falta un **trigger**, y por qué.

**a) Negativos en segundos:** Restricción (CHECK), porque comprueba una
regla estricta sobre una única columna numérica.

**b) Unicidad de email:** Restricción (UNIQUE o PRIMARY KEY), diseñada
nativamente para evitar duplicados exactos.

**c) Artista existente:** Restricción de clave ajena (FOREIGN KEY), la
forma estándar de asegurar integridad referencial.

**d) Reproducción posterior al alta:** Trigger (AFTER INSERT), ya que
requiere cruzar datos con otra tabla (usuarios) y evaluar condiciones de
fecha complejas que una constraint simple no permite.

**e) Planes permitidos:** Restricción (CHECK con lista de valores),
ideal para dominios cerrados.

**f) Cambio de país auditado:** Trigger (AFTER UPDATE), porque implica
registrar eventos de auditoría y bitácoras externas ante cambios de
valor.

**g) Límite de reducción de duración:** Trigger (AFTER UPDATE), puesto
que requiere comparar el valor anterior (deleted) con el nuevo
(inserted) mediante lógica matemática avanzada.

**h) Título obligatorio:** Restricción (NOT NULL), para impedir valores
vacíos en la columna.

-   ### **Ejercicio 9**

Con el trigger del Ejercicio 7 activo, responde **sin ejecutar** a los
apartados a) y b). Después ejecútalos para comprobarlo.

a\) Como todo va dentro de una única transacción (BEGIN TRAN) y la
segunda inserción (la reproducción 47) viola la regla del trigger, el
ROLLBACK interno del trigger cancela y revierte toda la transacción por
completo. Por tanto, al hacer el COMMIT final ya no queda ninguna
transacción abierta (0 transacciones abiertas) y los artistas de prueba
no se guardan (9 artistas en total).

b\) Sin transacción explícita, cada instrucción es independiente. La
primera inserción del artista 10 se guarda con éxito. La inserción de la
reproducción falla y se rechaza. Pero la tercera inserción del artista
11 se ejecuta y se guarda perfectamente. Por tanto, al final quedan
ambos artistas guardados (10 artistas).

![](media/media/image26.png)

-   ### **Ejercicio 10**

El formulario de registro de la web envía los datos tal como llegan y
deja cada lote en dbo.altas_web. Crea las tablas con este script:

b\) Crea el trigger dbo.trg_altas_web_entrada, de tipo INSTEAD OF
INSERT, para que **ninguna fila tumbe a las demás**. Debe:

-   Corregir el plan Family a Familiar y el plan Gratis a Free.

-   Apartar en altas_web_rechazadas las filas cuyo plan siga sin ser
    > válido, con el motivo Plan no reconocido.

-   Apartar las filas cuyo email ya esté en altas_web, con el motivo
    > Email ya registrado.

-   Insertar el resto en altas_web.

Puedes dar por hecho que un mismo lote no trae el mismo email dos veces.

c\) Repite el primer lote. Después inserta este segundo lote y consulta
las dos tablas, ordenadas por email:

![](media/media/image1.png)

![](media/media/image2.png)

-   ### **Ejercicio 11**

Carmen Lozano (Data Analyst) está cansada de enterarse por los usuarios
de que alguien ha retocado una vista de la capa de consumo. Crea la
tabla con este script:

a\) Crea el trigger de base de datos trg_ddl_vistas, que anote en ella
cada creación, modificación y borrado de una vista. Pruébalo con este
script y consulta la tabla:

b\) Sin ejecutar nada: si alguien borrara la tabla dbo.log_vistas y
dejara el trigger, ¿qué pasaría la próxima vez que alguien intentara
crear una vista en SonoraDB?

c\) Borra el trigger. Recuerda que un trigger de base de datos se borra
indicando ON DATABASE.

![](media/media/image36.png)

![](media/media/image42.png)

-   ### **Ejercicio 12**

Sonora ha comprado una pequeña plataforma de streaming y hay que cargar
reproducciones **históricas** de usuarios que ya eran clientes de
aquella plataforma antes de darse de alta en Sonora. El trigger del
Ejercicio 7 las rechaza todas. Raúl autoriza una carga con el trigger
desactivado.

a\) Consulta en el inventario los triggers de reproducciones y su
estado.

b\) Desactiva trg_reproducciones_fecha_alta y comprueba su estado.

c\) Carga las dos reproducciones históricas:

d\) Vuelve a activar el trigger y comprueba su estado. ¿Ha protestado al
activarse?

e\) Escribe una consulta que liste las reproducciones que hoy incumplen
la regla del trigger, con el nombre del usuario y su fecha de alta.

f\) Explica qué diferencia hay entre lo que garantiza este trigger y lo
que garantizaría una restricción, y qué debería quedar anotado después
de un mantenimiento como este.

Al terminar, borra las reproducciones de prueba (reproduccion_id \> 43)
y el trigger.

![](media/media/image5.png)
