**Clase 17 - Ejemplo de un modelo estrella**

-   **Crear la base de datos y los esquemas**

![](media\media\image42.png)

-   **Crear las tablas bronze**

![](media\media\image44.png)

-   **Primera carga manual con BULK INSERT**

![](media\media\image31.png)

-   **Validar la carga**

![](media\media\image17.png)

-   **Automatizar con el procedimiento bronze.load_bronze**

![](media\media\image15.png)

![](media\media\image14.png)

-   **Crear las tablas Silver**

![](media\media\image39.png)

-   **crm_cust_info: clientes del CRM**

![](media\media\image18.png)

![](media\media\image20.png)

![](media\media\image1.png)

![](media\media\image3.png)

![](media\media\image21.png)

-   **crm_prd_info: productos del CRM**

![](media\media\image35.png)

![](media\media\image6.png)

![](media\media\image2.png)

-   **crm_sales_details: ventas**

![](media\media\image22.png)

![](media\media\image24.png)

![](media\media\image10.png)

![](media\media\image9.png)

-   **erp_cust_az12: datos demográficos del ERP**

![](media\media\image23.png)

![](media\media\image19.png)

![](media\media\image32.png)

-   **erp_loc_a101: país del cliente**

![](media\media\image26.png)

![](media\media\image5.png)

-   **erp_px_cat_g1v2: categorías de producto**

![](media\media\image40.png)

![](media\media\image8.png)

![](media\media\image34.png)

-   **Automatizar con el procedimiento silver.load_silver**

![](media\media\image37.png)

-   **Validar la capa Silver con quality_checks_silver.sql**

![](media\media\image12.png)

-   **gold.dim_customers: integrar tres tablas en un cliente**

![](media\media\image25.png)

![](media\media\image28.png)

-   **gold.dim_products: solo la versión vigente**

![](media\media\image27.png)

-   **gold.fact_sales: la tabla de hechos**

![](media\media\image45.png)

-   **Validar el modelo con quality_checks_gold.sql**

![](media\media\image43.png)

-   **Sección 10: Orquestar la carga completa**

![](media\media\image13.png)

-   **Crear el trabajo con T-SQL**

![](media\media\image41.png)

![](media\media\image4.png)

-   **Probar y supervisar el trabajo**

![](media\media\image38.png)

![](media\media\image7.png)

-   **Explotar la capa Gold**

-   **Indicadores principales**

![](media\media\image46.png)

-   **Rendimiento de productos: ventas por categoría**

![](media\media\image30.png)

-   **Comportamiento de clientes: ventas por país**

![](media\media\image16.png)

-   **Tendencias: ventas por año**

![](media\media\image29.png)

-   **Top 5 productos**

![](media\media\image11.png)

-   **Perfil de clientes**

![](media\media\image36.png)

-   **La pregunta de Finanzas: ¿son coherentes los importes?**

![](media\media\image33.png)