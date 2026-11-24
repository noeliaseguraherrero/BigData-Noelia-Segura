# Clase 23 · Sesión 2 · Ejercicio 1 — Ingesta EL de Azure SQL Database hacia ADLS Gen2

Práctica de ingesta *Extract–Load* con **Azure Data Factory**: se extraen las ventas de una vista de **Azure SQL Database** y se escriben como CSV en la zona `raw` de un **Azure Data Lake Storage Gen2**, con ruta y nombre de archivo dinámicos y un trigger de carga diaria.

**Alumna:** Noelia Segura Herrero · **Suscripción:** Azure for Students · **Región:** Germany West Central · **Fecha:** 23/11/2026

```
Azure SQL Database (sqldb-ventas)
   └── etl.vw_ventas_extraccion
          │  Copy activity (cp_vw_ventas_to_raw)
          ▼
Azure Data Factory (adf-practica1-ns) ── pipeline pl_sql_ventas_to_adls_raw ── trigger trg_diario_ventas (02:00)
          │
          ▼
ADLS Gen2 (storageaccpractica1ns) → datalake/raw/ventas/fecha_carga=AAAA-MM-DD/ventas_AAAAMMDD_HHMMSS.csv
```

## Recursos creados

| Recurso | Nombre en la clase | Nombre usado |
| --- | --- | --- |
| Grupo de recursos | `rg-practica1` | `rg-practica1` |
| Servidor lógico SQL | `server-practica1` | `server-practica1-ns` ¹ |
| Base de datos | `sqldb-ventas` (Free offer) | `sqldb-ventas` |
| Cuenta de almacenamiento ADLS Gen2 | `storageaccountpractica1` | `storageaccpractica1ns` ¹ |
| Data Factory | `adf-practica1` | `adf-practica1-ns` ¹ |
| Linked services | `ls_azure_sql_ventas`, `ls_adls_gen2` | iguales |
| Datasets | `ds_sql_vw_ventas_extraccion`, `ds_adls_raw_ventas_csv` | iguales |
| Pipeline / actividad | `pl_sql_ventas_to_adls_raw` / `cp_vw_ventas_to_raw` | iguales |
| Trigger | `trg_diario_ventas` | igual |

¹ Los nombres de servidor SQL, cuenta de almacenamiento y Data Factory son únicos a nivel global en Azure y los de la clase ya estaban ocupados, así que se añadió el sufijo `ns`. La región elegida (Germany West Central) está entre las permitidas por la política *Allowed resource deployment regions* de la suscripción.

---

## Fase 1. Crear Azure SQL Database

### Paso 1. Grupo de recursos

![Creación del grupo de recursos](capturas/ej1_01_rg_basics.png)
*Grupo de recursos `rg-practica1` en Germany West Central.*

![Grupo de recursos creado](capturas/ej1_02_rg_creado.png)

### Paso 2. Base de datos (Free offer) y servidor

![Servidor nuevo](capturas/ej1_03_server_details.png)
*Servidor lógico `server-practica1-ns` en la misma región.*

![Autenticación SQL](capturas/ej1_04_server_auth.png)
*Autenticación SQL con el usuario administrador `practica` (contraseña oculta).*

![Base de datos](capturas/ej1_05_sqldb_basics.png)
*`sqldb-ventas` con la oferta gratuita aplicada.*

![Review + create](capturas/ej1_06_sqldb_review.png)

![Despliegue completado](capturas/ej1_07_sql_deploy_ok.png)
*Deployment details: servidor, base de datos y regla de firewall creados.*

### Paso 3. Conectividad

![Networking](capturas/ej1_08_firewall.png)
*Public access en *Selected networks*, regla con la IP del cliente y *Allow Azure services and resources to access this server* activado. Cambios guardados.*

---

## Fase 2. Modelo relacional (script SQL)

![Login Query editor](capturas/ej1_09_queryeditor_login.png)

![Prueba de conexión](capturas/ej1_14_query_test.png)
*`BaseDeDatos = sqldb-ventas`, `UsuarioConectado = practica`.*

![Script ejecutado](capturas/ej1_15_script_ok.png)
*Script completo de la clase: tablas `dbo.Clientes`, `dbo.Productos`, `dbo.Tiendas`, `dbo.Ventas`, esquema `etl`, vista `etl.vw_ventas_extraccion`, índices y datos.*

### Resultado de la validación

| Entidad | Registros |
| --- | --- |
| Clientes | 10 |
| Productos | 12 |
| Tiendas | 4 |
| Ventas | 30 |
| Filas de la vista | 30 |

![Clientes](capturas/ej1_16_count_clientes.png)
![Productos](capturas/ej1_17_count_productos.png)
![Tiendas](capturas/ej1_18_count_tiendas.png)
![Ventas](capturas/ej1_19_count_ventas.png)
![TOP 10 de la vista](capturas/ej1_20_vista_top10.png)
![Filas de la vista](capturas/ej1_21_filas_vista.png)

### Comprobar relaciones e importes

![Ventas por categoría](capturas/ej1_22_ventas_categoria.png)
![Ventas por tienda](capturas/ej1_23_ventas_tienda.png)
![Ventas por cliente](capturas/ej1_24_ventas_cliente.png)

---

## Fase 3. Azure Data Lake Storage Gen2

![Basics 1](capturas/ej1_10_storage_basics1.png)
![Basics 2](capturas/ej1_11_storage_basics2.png)
*Standard + LRS, servicio principal Azure Blob Storage / Data Lake Storage.*

![Advanced](capturas/ej1_12_storage_advanced.png)
*Hierarchical namespace activado; SFTP, NFS v3 y cross-tenant replication desactivados; tier Hot.*

![Review](capturas/ej1_13_storage_review.png)

![Nuevo contenedor](capturas/ej1_25_container_new.png)
![Contenedor creado](capturas/ej1_26_container_ok.png)
![Estructura raw/ventas](capturas/ej1_27_dirs_raw_ventas.png)
*Estructura inicial `datalake/raw/ventas/`.*

---

## Fase 4. Azure Data Factory

![ADF basics](capturas/ej1_28_adf_basics.png)
![Despliegue ADF](capturas/ej1_29_adf_deploy_ok.png)
![Recursos del grupo](capturas/ej1_30_rg_recursos.png)
![ADF Studio](capturas/ej1_31_adf_studio.png)

---

## Fase 5. Autorizar a Data Factory sobre ADLS Gen2

![Rol](capturas/ej1_32_iam_rol.png)
![Identidad administrada](capturas/ej1_33_iam_miembro.png)
![Review + assign](capturas/ej1_34_iam_review.png)
![Rol asignado](capturas/ej1_35_iam_ok.png)
*Rol **Storage Blob Data Contributor** para la identidad administrada de `adf-practica1-ns`.*

---

## Fases 6 y 7. Linked Services

![Linked service SQL](capturas/ej1_36_ls_sql_test.png)
*`ls_azure_sql_ventas` (versión 2.0, SQL authentication, Encrypt Mandatory): Connection successful.*

![Linked service ADLS](capturas/ej1_37_ls_adls_test.png)
*`ls_adls_gen2` con System-assigned managed identity: Connection successful.*

![Publicados](capturas/ej1_38_ls_publicados.png)

---

## Fase 8. Dataset de origen

![Propiedades](capturas/ej1_39_ds_sql_props.png)
![Preview data](capturas/ej1_40_ds_sql_preview.png)
![Esquema](capturas/ej1_41_ds_sql_schema.png)
![Publicado](capturas/ej1_42_ds_sql_publish.png)

---

## Fase 9. Dataset de destino (CSV parametrizado)

![Parámetros](capturas/ej1_43_ds_csv_params.png)
*Parámetros `pDirectorio` y `pArchivo` (String).*

![Conexión](capturas/ej1_44_ds_csv_connection.png)
*File path `datalake / @dataset().pDirectorio / @dataset().pArchivo`, DelimitedText con *First row as header*. El esquema queda vacío porque el archivo aún no existe.*

![Publicado](capturas/ej1_45_ds_csv_publish.png)

---

## Fase 10. Pipeline

![Source](capturas/ej1_46_pipeline_source.png)
*Origen `ds_sql_vw_ventas_extraccion` con Query:*

```sql
SELECT
    *,
    SYSUTCDATETIME() AS FechaExtraccionUtc
FROM etl.vw_ventas_extraccion;
```

![pDirectorio](capturas/ej1_47_sink_pdirectorio.png)
![pArchivo](capturas/ej1_48_sink_parchivo.png)

```text
pDirectorio = @concat('raw/ventas/fecha_carga=', formatDateTime(utcNow(),'yyyy-MM-dd'))
pArchivo    = @concat('ventas_', formatDateTime(utcNow(),'yyyyMMdd_HHmmss'), '.csv')
```

![Mapping](capturas/ej1_49_mapping.png)
*Import schemas: aparecen todas las columnas, incluida `FechaExtraccionUtc`.*

![Validate](capturas/ej1_50_validate.png)
![Debug](capturas/ej1_51_debug_ok.png)
![Detalle Copy](capturas/ej1_52_debug_detalle.png)
*Debug **Succeeded**: Rows read 30 · Rows written 30 · Files written 1.*

![Publish all](capturas/ej1_53_pipeline_publish.png)

---

## Fase 11. Verificar el archivo en ADLS Gen2

![Archivo generado](capturas/ej1_54_csv_en_adls.png)
*`datalake/raw/ventas/fecha_carga=2026-11-23/ventas_20261123_175249.csv`*

![Cabecera](capturas/ej1_55_csv_cabecera.png)
![30 filas](capturas/ej1_56_csv_30filas.png)
![FechaExtraccionUtc](capturas/ej1_57_csv_fechaextraccion.png)

### Validación entre origen y destino

| Comprobación | Resultado |
| --- | --- |
| `SELECT COUNT(*) FROM etl.vw_ventas_extraccion` | 30 |
| Copy activity (Rows read / Rows written) | 30 / 30 |
| CSV | 1 fila de encabezados + 30 filas de datos, con `FechaExtraccionUtc` |

---

## Trigger programado

![Configuración](capturas/ej1_58_trigger_config.png)
*`trg_diario_ventas`: Schedule, cada 1 día a las 02:00, zona horaria Madrid (UTC+1/+2).*

![Started](capturas/ej1_59_trigger_started.png)
*Publicado y en estado **Started** (Manage → Triggers).*

La primera ejecución automática será a las 02:00. Después se podrá revisar en **Monitor → Pipeline runs → Triggered** y **Monitor → Trigger runs**, donde debería aparecer un nuevo `ventas_AAAAMMDD_020000.csv` en su carpeta `fecha_carga=`.

---

## Notas

- La contraseña del servidor SQL la introdujo la alumna manualmente; no aparece en ninguna captura.
- Para el laboratorio se habilitó el acceso de los servicios de Azure al servidor SQL; en producción convendría usar endpoints privados, identidades administradas y Key Vault.
