# Practica 20: Ingestas EL hacia un ADLS Gen 2

Práctica de ingesta *Extract–Load* hacia un **Azure Data Lake Storage Gen2** con **Azure Data Factory**, a partir de tres orígenes distintos:

1. **Ejercicio 1:** las ventas de una vista de **Azure SQL Database** se copian como CSV a la zona `raw`.
2. **Ejercicio 2:** los eventos JSON de **Azure Cosmos DB for NoSQL** se copian como JSON a la zona `raw`.
3. **Ejercicio 3:** los archivos CSV históricos de **Azure Blob Storage** se copian en formato Binary a la zona `raw`.

Cada ejercicio tiene su propio README con los pasos y las capturas de evidencia.

## Estructura del repositorio

```
practica-20/
├── README.md
├── Ejercicio 1/
│   ├── README.md
│   └── capturas/
├── Ejercicio 2/
│   ├── README.md
│   └── capturas/
└── Ejercicio 3/
    ├── README.md
    └── capturas/
```
