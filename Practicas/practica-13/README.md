# Práctica 13: Python para ingeniería de datos

Ejercicios de Python organizados en cuatro sprints, cada uno en su propio notebook. Todos los ejemplos y ejercicios trabajan con situaciones habituales en un equipo de datos: lotes de ingesta, logs, registros JSON, particiones de un data lake, jobs de Spark o aplicaciones con LLM.

## Sprints

### Sprint 01 · Estructuras de datos
Uso de **listas, tuplas, sets y diccionarios** para gestionar ficheros de un lote, calcular estadísticas, detectar *data skew*, simular MapReduce, reconciliar datos entre origen y destino, eliminar duplicados y agrupar o cruzar datos como en SQL.

### Sprint 02 · Comprehensions
Uso de **comprehensions de lista, set y diccionario** para transformar y filtrar colecciones en una sola expresión. Se practican sus equivalencias con las operaciones de Spark (`map`, `filter`, `flatMap`, `distinct`) y se simula un `explode()`.

### Sprint 03 · Funciones
Definición de **funciones** con valores por defecto, argumentos por nombre, `*args` y `**kwargs`. Con ellas se organizan pipelines de validación y agregación, se generan rutas de un data lake y comandos `spark-submit`, y se controla el gasto de una aplicación con LLM.

### Sprint 04 · Recursión
Uso de **funciones recursivas** para recorrer estructuras anidadas: JSON, carpetas de un data lake, grafos de dependencias, trazas de agentes de IA y resúmenes jerárquicos. También se practican el *tree reduce* y la detección de ciclos.

Cada notebook incluye los ejemplos resueltos y los ejercicios propuestos con su solución.

## Estructura de la carpeta

```
practica-13/
├── sprint_01_estructuras_datos/
│   └── sprint_01_estructuras_datos.ipynb
├── sprint_02_comprehensions/
│   └── sprint_02_comprehensions.ipynb
├── sprint_03_funciones/
│   └── sprint_03_funciones.ipynb
├── sprint_04_recursion/
│   └── sprint_04_recursion.ipynb
└── README.md
```
