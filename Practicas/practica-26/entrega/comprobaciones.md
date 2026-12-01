# Comprobaciones finales

Para comprobar que todo se había guardado bien, hice un notebook nuevo (`07_comprobacion_catalogo.ipynb`) con los demás notebooks cerrados. Lo único que hace es abrir Spark y contar las tablas que hay en cada base de datos del catálogo.

Me ha salido esto:

| Base de datos | Tablas | Cuáles son |
| --- | --- | --- |
| `nebula_bronze` | 6 | clientes, contenidos, pagos, tickets, tipos_cambio, visualizaciones |
| `nebula_silver` | 7 | las 6 de bronze + informe_calidad |
| `nebula_gold` | 7 | bajas_detalle, cohortes_retencion, engagement, kpi_mensual, kpi_pais_plan, ranking_contenidos, soporte |
| `nebula_ml` | 4 | dataset_churn, dataset_scoring, metricas_modelos, scoring_churn |

Coincide justo con lo que decía el enunciado, así que las tablas de las cuatro capas están creadas y no falta ninguna.

También revisé que:

- Los 6 notebooks se han ejecutado enteros, sin errores, y se ven sus salidas.
- Los números van saliendo como decía el enunciado, por ejemplo en Bronze (15.075 clientes, 147.700 pagos, 788.444 visualizaciones) y en Silver (el informe de calidad descarta 75, 738, 14.796 y 119 filas).
- Están los 8 gráficos en la carpeta `figuras` y el archivo `metricas.json`.
- El dashboard `Dashboard_NebulaPlay.pbix` abre bien y tiene sus 3 páginas, con una captura de cada una.
