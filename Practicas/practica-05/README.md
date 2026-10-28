# Practica 05 - Roles y servicios de datos de Azure

En estos ejercicios he estado repasando cómo se clasifican las fuentes, los formatos que más se usan para guardar cosas (como CSV, Parquet o Delta), y para qué sirve cada sistema (OLTP vs OLAP). También he detallado qué hace exactamente cada persona dentro de un equipo de datos, desde el que monta la base de datos hasta el que hace la inteligencia artificial.

Además, he incluido una investigación con diagramas de arquitectura para distintas nubes y un caso práctico enorme montando toda la plataforma de datos para una empresa llamada "Grupo Alimenta".

## Estructura de la carpeta

Todo el trabajo está metido en mi carpeta principal de la asignatura `BigData-Noelia-Segura`, dentro de la subcarpeta de esta práctica en concreto. Es súper simple:

```text
📁 practica-05
 ├── 📁 images
 ├── 📄 Practica 05 - Roles y servicios de datos de Azure.pdf
 ├── 📄 Practica 05 - Roles y servicios de datos de Azure.md
 └── 📄 README
 ```

## ¿Qué incluye el documento?

Dentro del PDF está la entrega con todos los ejercicios resueltos paso a paso:

* **Clasificación y formatos:** Ejercicios 1 y 2 donde decido si los datos son estructurados o no, y qué formato le viene mejor a cada caso (y por qué).

* **OLTP vs OLAP:** Ejercicio 3 para saber si una acción es para que el negocio funcione al momento o para analizar datos antiguos.

* **Roles:** Ejercicio 4 donde reparto funciones de la empresa al rol que le toca (Arquitecto, Data Engineer, Analytics Engineer, etc.).

* **Arquitecturas:** Ejercicio 5 con los esquemas de capas para AWS, GCP, Fabric, Databricks y un stack Open Source.

* **Caso práctico (Grupo Alimenta):** Todo el diseño de la plataforma del supermercado. Incluye el esquema en estrella de las ventas, cómo limpiar los datos, reglas de privacidad para no filtrar números de teléfono y los requisitos para montar un chat con IA.

* **Test final:** Las respuestas del test de la Sección 12 para repasar los conceptos.