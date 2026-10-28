# Práctica 04: Desplegar un recurso real y medir su coste en Azure

## Resumen del trabajo realizado
En esta práctica se ha llevado a cabo el despliegue de una máquina virtual en la plataforma **Microsoft Azure**. A lo largo del proceso se han configurado los parámetros necesarios para la creación del recurso, la gestión de claves de acceso seguro (SSH) y la estimación/medición de los costes asociados a la infraestructura desplegada. Todos los pasos realizados, las evidencias mediante capturas de pantalla y la documentación técnica se encuentran recogidos en los archivos de este directorio.

---

## Entornos y Tecnologías Utilizados
* **Proveedor Cloud:** Microsoft Azure.
* **Recurso Desplegado:** Máquina Virtual (Linux/Ubuntu).
* **Autenticación:** Clave privada SSH (`.pem`).
* **Herramientas adicionales:** Calculadora de costes de Azure (exportación a Excel) y cliente SSH.

---

## Estructura del Directorio

```text
practica-04/
├── images/
├── ExportedEstimate.xlsx
├── README.md
├── Practica 04 - Desplegar un recurso real y medir su coste en Azure.pdf
├── Practica 04 - Desplegar un recurso real y medir su coste en Azure.md
└── vm-practica04-noelia24_key.pem
```
## Contenido de los archivos
* **images/:** Carpeta con las fotos/capturas de pantalla de todos los pasos que fuimos haciendo.

* **ExportedEstimate.xlsx:** Excel descargado de Azure con la estimación de los precios y costes.

* **Practica 04 - Desplegar un recurso real y medir su coste en Azure.pdf y Practica 04 - Desplegar un recurso real y medir su coste en Azure.md:** Los documentos principales con la explicación paso a paso de la práctica y los resultados.

* **vm-practica04-noelia24_key.pem:** El archivo de clave privada necesario para poder entrar a la máquina virtual desde nuestro equipo.
