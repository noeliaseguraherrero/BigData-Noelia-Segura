# Clase 23 · Sesión 2 · Ejercicio 2: Ingesta EL de Azure Cosmos DB for NoSQL hacia ADLS Gen2

En esta práctica se hace una ingesta *Extract–Load* con **Azure Data Factory**. Los eventos web, que son documentos JSON con esquema flexible, se leen de un contenedor de **Azure Cosmos DB for NoSQL** y se copian **sin transformar** a la zona `raw` de un **Azure Data Lake Storage Gen2**. La ruta y el nombre del archivo son dinámicos y hay un trigger de carga diaria.

**Alumna:** Noelia Segura Herrero · **Suscripción:** Azure for Students · **Región:** Germany West Central · **Fecha:** 23/11/2026

```
Azure Cosmos DB for NoSQL (cosmos-practica2-ns)
   └── db-eventos / eventos  (clave de partición /usuario_id, 30 documentos)
          │  Copy activity (cp_eventos_to_raw)
          ▼
Azure Data Factory (adf-practica2-ns) ── pipeline pl_cosmos_eventos_to_adls_raw ── trigger trg_diario_eventos (02:00)
          │
          ▼
ADLS Gen2 (storagepractica2ns) → datalake/raw/eventos/fecha_carga=AAAA-MM-DD/eventos_AAAAMMDD_HHMMSS.json
```

## Recursos creados

| Recurso | Nombre en la clase | Nombre usado |
| --- | --- | --- |
| Grupo de recursos | `rg-practica2` | `rg-practica2` |
| Cuenta de Azure Cosmos DB for NoSQL | `cosmos-practica2` | `cosmos-practica2-ns` ¹ |
| Base de datos / contenedor | `db-eventos` / `eventos` | iguales |
| Cuenta de almacenamiento ADLS Gen2 | `storagepractica2` | `storagepractica2ns` ¹ |
| Data Factory | `adf-practica2` | `adf-practica2-ns` ¹ |
| Linked services | `ls_cosmos_eventos`, `ls_adls_practica2` | iguales |
| Datasets | `ds_cosmos_eventos`, `ds_adls_raw_eventos_json` | iguales |
| Pipeline / actividad | `pl_cosmos_eventos_to_adls_raw` / `cp_eventos_to_raw` | iguales |
| Trigger | `trg_diario_eventos` | igual |

¹ Los nombres de Cosmos DB, de la cuenta de almacenamiento y de Data Factory tienen que ser únicos en todo Azure. Los de la clase ya estaban ocupados, así que se añadió el sufijo `ns`, igual que en el Ejercicio 1.

---

## Fase 1. Crear Azure Cosmos DB for NoSQL

![Grupo de recursos](capturas/ej2_01_rg.png)
*Grupo de recursos `rg-practica2` en Germany West Central.*

![Grupo de recursos creado](capturas/ej2_02_rg_creado.png)

![Selección de API](capturas/ej2_03_cosmos_api.png)
*Se elige la API **Azure Cosmos DB for NoSQL**.*

![Basics 1](capturas/ej2_04_cosmos_basics1.png)
*Cuenta `cosmos-practica2-ns`, tipo de carga de trabajo *Learning*, sin Availability Zones.*

![Basics 2](capturas/ej2_05_cosmos_basics2.png)
*Throughput aprovisionado, Free Tier aplicado y límite total de throughput activado.*

![Global distribution](capturas/ej2_06_cosmos_global.png)
*Geo-redundancy y Multi-region Writes desactivados.*

![Networking](capturas/ej2_07_cosmos_network.png)
*Acceso desde todas las redes y TLS 1.2.*

![Review + create](capturas/ej2_08_cosmos_review.png)

![Despliegue completado](capturas/ej2_09_cosmos_deploy_ok.png)

![Overview de la cuenta](capturas/ej2_10_cosmos_overview.png)
*Cuenta Online, Free Tier activo y límite de 1000 RU/s.*

## Fase 2. Crear el modelo documental

### Base de datos y contenedor

![New Container](capturas/ej2_11_container_ids.png)
*Base de datos `db-eventos`, contenedor `eventos` y clave de partición `/usuario_id`.*

![Throughput](capturas/ej2_12_container_ru.png)
*Throughput manual de 400 RU/s.*

### Carga de los 30 eventos

![Upload items](capturas/ej2_13_upload_select.png)
*Se sube el archivo `eventos_web.json` con los 30 documentos de la clase.*

![Carga completada](capturas/ej2_14_upload_ok.png)
*Resultado: 30 documentos creados.*

### Comprobaciones con consultas

![COUNT](capturas/ej2_15_query_count.png)
*1. `SELECT VALUE COUNT(1) FROM c` → **30**.*

![SELECT *](capturas/ej2_16_query_select_all.png)
*2. `SELECT * FROM c` devuelve los documentos JSON.*

![Usuario u001](capturas/ej2_17_query_u001.png)
*3. El usuario `u001` tiene 4 eventos.*

![Clicks](capturas/ej2_18_query_clicks.png)
*4. Eventos de tipo `click`.*

![GROUP BY](capturas/ej2_19_query_groupby.png)
*5. Recuento por tipo de evento.*

![Campos opcionales](capturas/ej2_19b_query_opcionales.png)
*6. Documentos con campos opcionales: se ve que el esquema es flexible.*

![Fechas](capturas/ej2_19c_query_fechas.png)
*7. Fechas en formato ISO 8601, ordenadas.*

## Fase 3. Crear Azure Data Lake Storage Gen2

![Basics](capturas/ej2_20_storage_basics1.png)
*Cuenta `storagepractica2ns` en `rg-practica2`.*

![Rendimiento y redundancia](capturas/ej2_21_storage_basics2.png)
*Standard + LRS.*

![Advanced](capturas/ej2_22_storage_advanced.png)
*Con **Hierarchical namespace** activado, la cuenta es ADLS Gen2.*

![Review + create](capturas/ej2_23_storage_review.png)

![Contenedor datalake](capturas/ej2_24_container_datalake.png)
*Contenedor privado `datalake`.*

![Directorios](capturas/ej2_25_dirs_raw_eventos.png)
*Estructura inicial `datalake/raw/eventos`.*

## Fase 4. Crear Azure Data Factory

![Basics](capturas/ej2_26_adf_basics.png)
*`adf-practica2-ns` (V2) en Germany West Central.*

![Review + create](capturas/ej2_27_adf_review.png)

![Despliegue completado](capturas/ej2_28_adf_deploy_ok.png)

## Fase 5. Autorizar a Data Factory sobre ADLS Gen2

![Rol](capturas/ej2_29_iam_rol.png)
*IAM de la cuenta de almacenamiento: rol **Storage Blob Data Contributor**.*

![Miembro](capturas/ej2_30_iam_miembro.png)
*El rol se asigna a la identidad administrada del sistema `adf-practica2-ns`.*

![Review + assign](capturas/ej2_31_iam_review.png)

![Role assignments](capturas/ej2_32_iam_ok.png)
*La asignación aparece en *Role assignments*.*

## Fase 6. Linked Service de Azure Cosmos DB

![ls_cosmos_eventos](capturas/ej2_33_ls_cosmos_test.png)
*`ls_cosmos_eventos`: AutoResolveIntegrationRuntime, Account key, cuenta `cosmos-practica2-ns` elegida desde la suscripción y base de datos `db-eventos`. Resultado: **Connection successful**.*

## Fase 7. Linked Service de ADLS Gen2

![ls_adls_practica2](capturas/ej2_34_ls_adls_test.png)
*`ls_adls_practica2` con **System-assigned managed identity** sobre `storagepractica2ns`. Resultado: **Connection successful**.*

![Publicados](capturas/ej2_35_ls_publicados.png)
*Los dos linked services publicados con Publish all.*

## Fase 8. Dataset de origen

![Propiedades](capturas/ej2_36_ds_cosmos_props.png)
*`ds_cosmos_eventos` sobre el contenedor `eventos`.*

![Esquema vacío](capturas/ej2_37_ds_cosmos_schema_none.png)
*Sin esquema importado (*Import schema: None*). Así se respeta la naturaleza documental de Cosmos DB y no se fija un mapeo cerrado.* ²

![Preview data](capturas/ej2_38_ds_cosmos_preview.png)
*En *Preview data* aparecen los documentos. `_rid`, `_self`, `_etag`, `_attachments` y `_ts` son metadatos del sistema de Cosmos DB, no campos del evento.*

![Validate all](capturas/ej2_39_ds_cosmos_validate.png)
*Validate all no encuentra errores.*

![Publicado](capturas/ej2_40_ds_cosmos_publish.png)

## Fase 9. Dataset de destino

![Formato JSON](capturas/ej2_41_ds_json_formato.png)
*Azure Data Lake Storage Gen2 con formato **JSON**.*

![Propiedades](capturas/ej2_42_ds_json_props.png)
*`ds_adls_raw_eventos_json`: `ls_adls_practica2`, file system `datalake`, directorio y archivo vacíos, Import schema None.*

![Parámetros](capturas/ej2_43_ds_json_params.png)
*Parámetros `pDirectorio` y `pArchivo`, los dos de tipo String.*

![Ruta parametrizada](capturas/ej2_44_ds_json_ruta.png)
*Ruta dinámica: `datalake` / `@dataset().pDirectorio` / `@dataset().pArchivo`.*

![Publicado](capturas/ej2_45_ds_json_publish.png)
*Validate all sin errores y Publish all.*

## Fase 10. Pipeline

### Pipeline y actividad Copy

![Pipeline](capturas/ej2_46_pipeline_copy.png)
*Pipeline `pl_cosmos_eventos_to_adls_raw` con la actividad Copy `cp_eventos_to_raw`.*

### Origen

![Source](capturas/ej2_47_source.png)
*Source: `ds_cosmos_eventos`, *Use query: Container*, que lee el contenedor completo. **Detect datetime** está desactivado para que valores como `"2024-01-10T10:00:00Z"` se copien como cadenas JSON, tal como explica la clase.*

![Preview](capturas/ej2_48_source_preview.png)

### Destino

![Expresión pArchivo](capturas/ej2_49_sink_expr.png)
*Contenido dinámico de los parámetros del sink:*

```text
pDirectorio = @concat('raw/eventos/fecha_carga=', formatDateTime(utcNow(),'yyyy-MM-dd'))
pArchivo    = @concat('eventos_', formatDateTime(utcNow(),'yyyyMMdd_HHmmss'), '.json')
```

![Sink](capturas/ej2_50_sink.png)
*Sink `ds_adls_raw_eventos_json` con los dos parámetros dinámicos y **File pattern: Set of objects**, que escribe un documento por línea.*

### Mapeo

![Mapping](capturas/ej2_51_mapping.png)
*Mapping vacío: no se seleccionan columnas, no se renombra nada y no se convierten tipos. Es una copia de documentos con esquema flexible.*

### Validación, Debug y publicación

![Validate](capturas/ej2_52_validate.png)
*Validate: sin errores.*

![Debug Succeeded](capturas/ej2_53_debug_ok.png)
*Debug: estado del pipeline **Succeeded**.*

![Métricas Copy](capturas/ej2_54_debug_metricas.png)
*Detalle de la Copy: **Rows read 30 · Rows written 30 · Files written 1** (19,311 KB leídos y 12,537 KB escritos).*

![Publish all](capturas/ej2_55_publish_pipeline.png)

![Publicado](capturas/ej2_56_publish_ok.png)

## Fase 11. Verificar el archivo en ADLS Gen2

![Archivo en el datalake](capturas/ej2_57_adls_archivo.png)
*Storage browser → `datalake/raw/eventos/fecha_carga=2026-11-23/`: aparece un archivo `eventos_20261123_222702.json` de 12,24 KiB.*

![Contenido](capturas/ej2_58_adls_contenido.png)
*En View/edit se ve un documento JSON por línea (Set of objects), con los campos originales de cada evento.*

> La hora del nombre del archivo (22:27:02) va en UTC porque se usa `utcNow()`. En hora de Madrid es 23:27.

### Validación entre origen y destino

| Comprobación | Origen (Cosmos DB) | Destino (ADF / ADLS) | Resultado |
| --- | --- | --- | --- |
| Número de documentos | `SELECT VALUE COUNT(1) FROM c` = 30 | Rows read 30 / Rows written 30 | ✅ |
| Estado de la copia | — | Succeeded | ✅ |
| Archivos escritos | — | 1 archivo JSON en `fecha_carga=2026-11-23` | ✅ |
| Formato | Documentos JSON | Un objeto JSON por línea | ✅ |

## Trigger programado

![Configuración del trigger](capturas/ej2_59_trigger_config.png)
*`trg_diario_eventos`: tipo Schedule, cada 1 día a las **02:00**, zona horaria Brussels, Copenhagen, Madrid, Paris.*

![Publish all](capturas/ej2_60_trigger_publish.png)

![Trigger Started](capturas/ej2_61_trigger_started.png)
*Manage → Triggers: `trg_diario_eventos` en estado **Started** y asociado a 1 pipeline.*

Como la ruta es dinámica, cada ejecución escribirá un archivo nuevo en su propia carpeta `fecha_carga=AAAA-MM-DD/`.

## Monitorización

![Triggered](capturas/ej2_62_monitor_triggered.png)
*Monitor → Pipeline runs → **Triggered**: todavía está vacío. La primera ejecución automática será a las 02:00 del 24/11/2026.*

![Debug](capturas/ej2_63_monitor_debug.png)
*Monitor → Pipeline runs → **Debug**: la ejecución de prueba de `pl_cosmos_eventos_to_adls_raw` terminó en **Succeeded** en 26 s.*

---

## Notas

- ² Al elegir el contenedor, Data Factory marcó por su cuenta *Import schema: From connection/store* en `ds_cosmos_eventos` y el dataset se creó con el esquema importado. Después se pulsó **Clear** en la pestaña *Schema* para dejarlo vacío, que equivale a lo que pide la clase. En el dataset de destino sí se marcó **None** antes de pulsar OK.
- Las claves de Cosmos DB no aparecen en ninguna captura. El linked service las toma de la suscripción (*From Azure subscription*).
- Diferencias con el Ejercicio 1: el origen es documental (no relacional), no se importa esquema ni se define mapeo, y el destino es JSON en lugar de CSV.
