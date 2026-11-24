# Clase 23 · Sesión 2 · Ejercicio 3: Ingesta EL de archivos históricos desde Azure Blob Storage hacia ADLS Gen2

En esta práctica se hace una carga histórica puntual con **Azure Data Factory**. Tres CSV de ventas (`ventas_2020.csv`, `ventas_2021.csv` y `ventas_2022.csv`) están guardados como objetos en un **Azure Blob Storage** y se copian **en formato Binary**, byte a byte y sin transformarlos, a la zona `raw` de un **Azure Data Lake Storage Gen2**. Cada ejecución escribe en su propia carpeta de fecha y de ejecución.

**Alumna:** Noelia Segura Herrero · **Suscripción:** Azure for Students · **Región:** Germany West Central · **Fecha:** 24/11/2026

```
Azure Blob Storage (stblobpractica3ns, sin hierarchical namespace)
   └── historico/ventas/ventas_2020.csv · ventas_2021.csv · ventas_2022.csv
          │  Copy activity Binary (cp_ventas_historicas_to_raw) · wildcard ventas_*.csv
          ▼
Azure Data Factory (adf-practica3-ns) ── pipeline pl_blob_historico_to_adls_raw ── Trigger now
          │
          ▼
ADLS Gen2 (stadlspractica3ns) → datalake/raw/ventas/historico/fecha_carga=AAAA-MM-DD/ejecucion=AAAAMMDD_HHMMSS/ventas_20XX.csv
```

## Recursos creados

| Recurso | Nombre en la clase | Nombre usado |
| --- | --- | --- |
| Grupo de recursos | `rg-practica3` | `rg-practica3` |
| Storage de origen (Blob) | `stblobpractica3<identificador>` | `stblobpractica3ns` ¹ |
| Contenedor / carpeta de origen | `historico` / `ventas` | iguales |
| ADLS Gen2 de destino | `stadlspractica3<identificador>` | `stadlspractica3ns` ¹ |
| File system de destino | `datalake` | igual |
| Data Factory | `adf-practica3` | `adf-practica3-ns` ¹ |
| Linked services | `ls_blob_historico_practica3`, `ls_adls_practica3` | iguales |
| Datasets | `ds_blob_historico_ventas_bin`, `ds_adls_raw_ventas_bin` | iguales |
| Pipeline / actividad | `pl_blob_historico_to_adls_raw` / `cp_ventas_historicas_to_raw` | iguales |

¹ El identificador usado es `ns`, igual que en los Ejercicios 1 y 2, porque estos nombres tienen que ser únicos en todo Azure.

---

## Fase 1. Preparar los archivos

Los tres CSV se descargaron del repositorio de la clase sin modificarlos. Cada uno tiene la cabecera más **60 registros** con 25 columnas, y en total suman **43.444 bytes** (14.412 + 14.477 + 14.555).

## Fase 2. Crear el grupo de recursos

![Grupo de recursos](capturas/ej3_01_rg.png)
*`rg-practica3` en Germany West Central, la misma región para todos los recursos.*

![Review + create](capturas/ej3_02_rg_review.png)

## Fase 3. Crear Azure Blob Storage como origen

### Paso 1. Crear la cuenta

![Basics](capturas/ej3_03_blob_basics1.png)
*`stblobpractica3ns`, servicio principal Azure Blob Storage.*

![Standard + LRS](capturas/ej3_04_blob_basics2.png)

![Advanced](capturas/ej3_05_blob_advanced.png)
*En **Enable hierarchical namespace** se deja **desactivado**, así que la cuenta es almacenamiento de objetos estándar y no un Data Lake.*

![Networking](capturas/ej3_06_blob_network.png)
*Acceso público desde todas las redes, como pide el laboratorio.*

![Review + create](capturas/ej3_07_blob_review.png)

![Despliegue completado](capturas/ej3_08_blob_deploy_ok.png)

### Paso 2. Crear el contenedor

![Nuevo contenedor](capturas/ej3_09_container_historico.png)
*Contenedor `historico` con acceso privado.*

![Contenedor creado](capturas/ej3_10_container_creado.png)

### Paso 3. Subir los archivos

![Carpeta destino](capturas/ej3_11_upload_folder.png)
*En Upload blob, carpeta de destino `ventas`.*

![Archivos seleccionados](capturas/ej3_11b_upload_files.png)

![historico/ventas](capturas/ej3_12_historico_ventas.png)
*Estructura `historico/ventas/` con los tres CSV.*

## Fase 4. Crear ADLS Gen2 como destino

![Basics](capturas/ej3_13_adls_basics1.png)
*`stadlspractica3ns`.*

![Standard + LRS](capturas/ej3_14_adls_basics2.png)

![Advanced](capturas/ej3_15_adls_advanced.png)
*En **Enable hierarchical namespace** se deja **activado**: así la cuenta es ADLS Gen2 y tiene directorios de verdad.*

![Review + create](capturas/ej3_16_adls_review.png)

![Despliegue completado](capturas/ej3_17_adls_deploy_ok.png)

![Estructura inicial](capturas/ej3_18_datalake_raw_ventas_historico.png)
*File system `datalake` con la estructura inicial `raw/ventas/historico`. ADF crea después las subcarpetas de fecha y de ejecución.*

## Fase 5. Crear Azure Data Factory

![Basics](capturas/ej3_19_adf_basics.png)
*`adf-practica3-ns`, versión V2.*

![Review + create](capturas/ej3_20_adf_review.png)
*Git se deja para configurar más tarde.*

![Despliegue completado](capturas/ej3_21_adf_deploy_ok.png)

## Fase 6. Autorizar la identidad administrada de ADF

### Paso 1. Permiso de lectura en el origen

![Rol Reader](capturas/ej3_22_iam_reader_rol.png)
*IAM de `stblobpractica3ns`: rol **Storage Blob Data Reader**.*

![Miembro](capturas/ej3_23_iam_reader_miembro.png)
*Managed identity → Data factory (V2) → `adf-practica3-ns`.*

![Review + assign](capturas/ej3_24_iam_reader_review.png)

![Asignación lectura](capturas/ej3_25_iam_reader_ok.png)

### Paso 2. Permiso de escritura en el destino

![Rol Contributor](capturas/ej3_26_iam_contrib_rol.png)
*IAM de `stadlspractica3ns`: rol **Storage Blob Data Contributor**.*

![Review + assign](capturas/ej3_27_iam_contrib_review.png)

![Asignación escritura](capturas/ej3_28_iam_contrib_ok.png)

## Fase 7. Linked Service del Blob Storage de origen

![ls_blob_historico_practica3](capturas/ej3_29_ls_blob_test.png)
*Azure Blob Storage con **System-assigned managed identity**, cuenta elegida desde la suscripción (`stblobpractica3ns`). Resultado: **Connection successful**.*

## Fase 8. Linked Service de ADLS Gen2

![ls_adls_practica3](capturas/ej3_30_ls_adls_test.png)
*ADLS Gen2 con **System-assigned managed identity** sobre `stadlspractica3ns`. Resultado: **Connection successful**.*

![Linked services](capturas/ej3_31_ls_publicados.png)

## Fase 9. Dataset Binary de origen

![Azure Blob Storage](capturas/ej3_32_ds_origen_store.png)

![Binary](capturas/ej3_33_ds_origen_binary.png)
*Con el formato **Binary**, ADF copia los bytes sin leer columnas, así que no se importa esquema.*

![Propiedades](capturas/ej3_34_ds_origen_props.png)
*`ds_blob_historico_ventas_bin`: contenedor `historico`, directorio `ventas` y archivo vacío.*

![Browse](capturas/ej3_35_ds_origen_browse.png)
*Con **Browse** se llega a los tres CSV.*

![Validate all](capturas/ej3_36_ds_origen_validate.png)

![Publicado](capturas/ej3_37_ds_origen_publish.png)

## Fase 10. Dataset Binary de destino

![Propiedades](capturas/ej3_38_ds_destino_props.png)
*`ds_adls_raw_ventas_bin`: ADLS Gen2, Binary, file system `datalake`.*

![Parámetro](capturas/ej3_39_ds_destino_param.png)
*Parámetro `pDirectorio` de tipo String, con valor por defecto `raw/ventas/historico`.*

![Directorio dinámico](capturas/ej3_40_ds_destino_ruta.png)
*El directorio es `@dataset().pDirectorio` y el nombre de archivo se deja vacío, así que se conserva el nombre del origen.*

![Validate all](capturas/ej3_41_ds_destino_validate.png)

![Publicado](capturas/ej3_42_ds_destino_publish.png)

## Fase 11. Crear el pipeline

![Pipeline](capturas/ej3_43_pipeline_copy.png)
*Pipeline `pl_blob_historico_to_adls_raw` con la actividad Copy `cp_ventas_historicas_to_raw`.*

### Source

![Wildcard](capturas/ej3_44_source_wildcard.png)
*Tipo de ruta **Wildcard file path**. Esta versión de la interfaz pide también la carpeta dentro del wildcard, así que se pone `ventas`, como indica la clase para ese caso. El nombre de archivo es `ventas_*.csv`, y **Recursively** y **Delete files after completion** quedan desactivados.*

### Sink

![Expresión](capturas/ej3_45_sink_expr.png)
*Valor dinámico de `pDirectorio`:*

```text
@concat('raw/ventas/historico/fecha_carga=', formatDateTime(utcNow(),'yyyy-MM-dd'), '/ejecucion=', formatDateTime(utcNow(),'yyyyMMdd_HHmmss'))
```

![Preserve hierarchy](capturas/ej3_46_sink_preserve.png)
*Copy behavior: **Preserve hierarchy**.*

![Settings](capturas/ej3_47_settings_staging.png)
*El staging se deja desactivado.*

### Mapping

En una copia Binary la pestaña Mapping está deshabilitada porque no hay columnas que mapear. Eso confirma que no se transforma nada.

## Fase 12. Validar y ejecutar en modo Debug

![Validate all](capturas/ej3_48_validate.png)

![Debug Succeeded](capturas/ej3_49_debug_ok.png)
*Pipeline status: **Succeeded**.*

![Details](capturas/ej3_50_debug_details.png)
*Files read 3, Files written 3, y Data read igual a Data written: 43.444 bytes.*

![Output](capturas/ej3_51_debug_output.png)
*La salida JSON coincide con lo que da la clase: `dataRead` 43444, `dataWritten` 43444, `filesRead` 3 y `filesWritten` 3. Como es una copia Binary, no aparecen Rows read ni Rows copied.*

## Fase 13. Publicar

![Publish all](capturas/ej3_52_publish.png)

![Publicado](capturas/ej3_53_publish_ok.png)

## Fase 14. Verificar los archivos en ADLS Gen2

![Carpetas de ejecución](capturas/ej3_59_adls_ejecuciones.png)
*Dentro de `fecha_carga=2026-11-24` hay dos carpetas `ejecucion=…`, una de la ejecución Debug y otra de la ejecución con Trigger now. Cada carga queda separada y no se sobrescribe nada.*

![Archivos](capturas/ej3_60_adls_archivos.png)
*Están `ventas_2020.csv`, `ventas_2021.csv` y `ventas_2022.csv` con los mismos nombres y tamaños que en el origen.*

![Contenido](capturas/ej3_61_adls_contenido.png)
*En View/edit se ve que la cabecera se conserva (las mismas 25 columnas) y que las fechas son del año del archivo.*

| Comprobación | Resultado |
| --- | --- |
| Cabecera conservada | ✅ |
| 60 registros de datos por archivo | ✅ |
| Fechas del año del archivo | ✅ |
| Sin columnas añadidas ni eliminadas | ✅ |
| Nombres de archivo sin cambios | ✅ |
| Bytes leídos = bytes escritos (43.444) | ✅ |

## Fase 15. Ejecutar como carga histórica

![Trigger now](capturas/ej3_54_trigger_now_menu.png)
*Add trigger → **Trigger now**, que lanza la última versión publicada. Para tres archivos estáticos no hace falta un trigger diario.*

![Confirmación](capturas/ej3_55_trigger_now_confirm.png)

## Fase 16. Monitorización

![Triggered](capturas/ej3_56_monitor_triggered.png)
*Monitor → Pipeline runs → **Triggered**: `pl_blob_historico_to_adls_raw`, Manual trigger, **Succeeded** en 24 s. La ejecución Debug sale en la pestaña Debug.*

![Activity runs](capturas/ej3_57_monitor_activity.png)

![Details](capturas/ej3_58_monitor_details.png)
*Detalle de `cp_ventas_historicas_to_raw`: Files read 3, Files written 3, Data read y Data written 43.444 bytes, 4 DIU, 3 copias en paralelo.*

---

## Notas

- **Archivos de origen:** los CSV están en el repositorio privado del profesor. Se descargaron desde GitHub en el navegador de la alumna y se subieron al contenedor desde el panel Upload blob, y ella eligió los archivos en el selector.
- **Autenticación:** no se usan claves de acceso. Los dos linked services autentican con la identidad administrada de Data Factory, que tiene **lectura** en el origen y **escritura** en el destino.
- **Diferencia con los Ejercicios 1 y 2:** aquí el origen son archivos y no una base de datos, y la copia es Binary, sin esquema ni mapeo.
