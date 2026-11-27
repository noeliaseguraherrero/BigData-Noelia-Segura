# Práctica 25 – ETL en Azure Databricks con arquitectura Medallion y dashboard en Power BI

**Caso:** TechVentas S.L. · **Autora:** Noelia Segura Herrero

## Descripción

En esta práctica se construye un pipeline ETL en **Azure Databricks** siguiendo la arquitectura **Medallion** (Bronze → Silver → Gold) sobre **Delta Lake**, y se conectan las tablas finales a **Power BI** para crear un dashboard de ventas.

Qué se ha hecho:

1. **Generación de datos sintéticos** de la empresa ficticia TechVentas S.L.: 100 clientes, 20 productos (4 categorías) y 2.000 ventas. Las ventas incluyen datos sucios a propósito (fechas en otro formato, clientes nulos, cantidades y precios negativos, ventas duplicadas) para poder practicar la limpieza.
2. **Capa Bronze:** ingesta de los CSV tal cual llegan, añadiendo columnas de auditoría (fecha de ingesta, fuente, pipeline).
3. **Capa Silver:** limpieza y tipado de los datos. Se eliminan los registros inválidos y los duplicados, se normalizan las fechas y se calculan importes, descuentos y campos de fecha. Pasa de 2.000 a 1.848 ventas válidas.
4. **Capa Gold:** tablas agregadas listas para análisis: ventas mensuales por categoría, KPI por segmento y ciudad, ranking de productos y ventas por canal.
5. **Delta Lake avanzado:** historial de versiones (`DESCRIBE HISTORY`), viaje en el tiempo, `MERGE` para actualizar estados de ventas, `OPTIMIZE` e inventario de las 10 tablas.
6. **Dashboard en Power BI** conectado a las 4 tablas Gold mediante un SQL Warehouse de Databricks.

**Adaptaciones respecto al enunciado original:** no fue posible usar la cuenta Trial de Databricks (la suscripción es Azure for Students), por lo que la práctica se ha hecho en **Python (PySpark) en lugar de Scala** y sobre **computación serverless**, sin levantar un clúster clásico.

## Resultados

| Capa | Tabla | Registros |
|---|---|---|
| Bronze | ventas / clientes / productos | 2000 / 100 / 20 |
| Silver | ventas / clientes / productos | 1848 / 100 / 20 |
| Gold | ventas_mensual_categoria | 48 |
| Gold | kpi_segmento | 29 |
| Gold | ranking_productos | 20 |
| Gold | ventas_canal | 48 |

Facturación total: 1.953.741,60 EUR · Categoría top: Deportes · Canal principal: Teléfono.

## Estructura de la carpeta

```
practica-25/
├── README.md
├── Dashboard_TechVentas.pbix
├── notebooks/
│   ├── 01_generar_datos.py
│   ├── 02_etl_bronze.py
│   ├── 03_etl_silver.py
│   ├── 04_etl_gold.py
│   └── 05_delta_avanzado.py
├── datos/
│   ├── clientes.csv
│   ├── productos.csv
│   └── ventas.csv
└── capturas/
    ├── captura-1-inventario-delta-lake.png
    ├── captura-2-resumen-ejecutivo-gold.png
    ├── captura-3-dashboard-powerbi.jpg
    └── captura-4-modelo-powerbi-tablas-gold.jpg
```

### Notebooks (`notebooks/`)

Notebooks de Databricks en formato fuente `.py` (PySpark), para ejecutar en orden:

| Archivo | Qué hace |
|---|---|
| `01_generar_datos.py` | Crea el esquema y el Volume en Unity Catalog y genera los CSV de clientes, productos y ventas (con semilla fija, reproducibles). |
| `02_etl_bronze.py` | Lee los CSV en bruto, añade columnas de auditoría y guarda las tablas Delta de la capa Bronze. |
| `03_etl_silver.py` | Limpia, tipa y deduplica los datos y calcula campos derivados. Guarda las tablas Silver e informa de la calidad de datos. |
| `04_etl_gold.py` | Une las tablas Silver y genera las 4 tablas Gold de negocio, con un resumen ejecutivo. |
| `05_delta_avanzado.py` | Historial, time travel, `MERGE`, `OPTIMIZE`, `DESCRIBE DETAIL` e inventario final de tablas. |

Estos archivos contienen el código, no las salidas de ejecución; las salidas se pueden ver en las capturas.

### Datos (`datos/`)

CSV de origen del pipeline:

- `clientes.csv`: 100 clientes (nombre, ciudad, segmento, edad, fecha de registro, activo).
- `productos.csv`: 20 productos en 4 categorías (Electrónica, Hogar, Deportes, Moda).
- `ventas.csv`: 2.000 ventas con datos sucios intencionados.

Se han regenerado en local con el mismo código y semilla que el notebook 01, por lo que su contenido es el mismo que el del Volume de Databricks.

### Dashboard (`Dashboard_TechVentas.pbix`)

Informe de Power BI conectado a las 4 tablas Gold (esquema `gold` del catálogo `databricks_techventas_noelia`). Incluye:

- Tarjetas: transacciones, facturación neta y pedido medio.
- Gráfico de líneas: facturación neta mensual.
- Barras: revenue por segmento de cliente.
- Áreas: facturación por canal y mes.
- Treemap: revenue por producto.
- Segmentadores por categoría y trimestre.

### Capturas (`capturas/`)

- `captura-1`: inventario de las 10 tablas del Delta Lake con su número de registros (notebook 05).
- `captura-2`: resumen ejecutivo de la capa Gold (notebook 04).
- `captura-3`: dashboard terminado en Power BI Desktop.
- `captura-4`: vista de modelo de Power BI con las 4 tablas Gold importadas.
