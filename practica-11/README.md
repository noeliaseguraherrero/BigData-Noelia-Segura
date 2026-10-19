# Practica 11 - Kimball y Data Vault

Este repositorio contiene la resolución de la práctica orientada a la implementación de un modelo **Data Vault** en SQL Server, abriendo desde la capa de recepción de datos (Stage) hasta el almacenamiento estructurado (Raw Vault y Business Vault) y el consumo analítico (Data Mart).

## Descripción de lo Realizado

En esta práctica hemos puesto en marcha un flujo completo de almacenamiento de datos:
1. **Creación de la base de datos** de práctica en SQL Server.
2. **Capa Stage:** Simulación de la recepción de datos originales de ventas.
3. **Raw Vault:** Creación de Hubs (claves de negocio únicas como clientes y productos), Satellites (atributos descriptivos y su evolución histórica) y Links (relaciones entre entidades).
4. **Business Vault:** Implementación de vistas lógicas para consultar los datos vigentes sin duplicar información.
5. **Data Mart:** Vistas analíticas para responder a preguntas de negocio y calcular métricas agregadas (como unidades vendidas por producto).
6. **Carga Incremental:** Inserción controlada de nuevas ventas mediante validaciones para evitar duplicidades.

## Estructura del Repositorio

La organización de los archivos y carpetas del proyecto es la siguiente:

```text
practica-11/
│
├── README.md                               # Documentación principal del repositorio (este archivo).
├── Clase 16 - SQL_Proyectos Habituales.pdf   # Documento PDF con los enunciados de los ejercicios y capturas de solución/salidas de consulta.
│
├── imagenes/                               # Carpeta contenedora de recursos visuales y capturas de pantalla.
│   └── (Capturas de pantalla de la práctica y ejecución en SSMS)
│
└── scripts/                                # Carpeta que almacena los scripts SQL ejecutados.
    └── (Archivos con código .sql de la práctica y las cargas incrementales)
```