**Clase 16 - SQL: Proyectos Habituales**

- **Preparar SQL Server**

![](./imagenes/media/image9.png)

- **Stage: recibir los datos originales**

![](./imagenes/media/image13.png)

- **Raw Vault: crear los Hubs**

![](./imagenes/media/image10.png)

![](./imagenes/media/image12.png)

- **Raw Vault: crear los Satellites descriptivos**

![](./imagenes/media/image5.png)

![](./imagenes/media/image3.png)

- **Raw Vault: crear el Link y el Satellite de ventas**

![](./imagenes/media/image14.png)

- **Simular un cambio y conservar el histórico**

![](./imagenes/media/image16.png)

- **Business Vault: obtener el nombre vigente**

![](./imagenes/media/image17.png)

- **Data Mart: una vista sencilla para analizar ventas**

![](./imagenes/media/image2.png)

![](./imagenes/media/image6.png)

- **Comprobación final**

![](./imagenes/media/image11.png)

- **Responde a las siguientes preguntas**

### **¿Qué información almacena un Hub y qué información almacena un Satellite?**

- El Hub guarda los elementos principales y únicos que identifican a
  algo (las llamadas \"claves de negocio\"), como por ejemplo el número
  de DNI de un cliente o el código de un producto. No cambia casi nunca.

- El Satellite guarda todos los detalles o características descriptivas
  que pueden cambiar con el tiempo (como el nombre, la dirección, el
  correo o el precio). Si algo cambia, se añade un registro nuevo sin
  tocar el Hub.

### **¿Por qué Link_Venta necesita referencias a los Hubs de cliente y producto?**

Porque la función del Link es conectar elementos. Para poder registrar
una venta, necesitamos saber quién la compró y qué producto se llevó;
por eso el Link hace de puente \"apuntando\" tanto al Hub del cliente
como al Hub del producto.

### **¿Qué ocurre con el valor antiguo del nombre de Ana después de insertar la nueva versión?**

¡No se borra nada! Una de las ventajas principales es que guarda todo el
histórico. El nombre anterior se queda guardado indicando hasta qué
fecha estuvo vigente, y se añade una fila nueva con el nombre
actualizado. Así podemos consultar cómo se llamaba en el pasado.

### **¿Por qué el Business Vault puede usar una vista sin copiar físicamente los datos?**

Porque una vista funciona como una \"ventana\" o una consulta guardada.
En lugar de duplicar y gastar espacio almacenando los datos otra vez en
una tabla nueva, la vista simplemente lee la información del sitio
original (el Raw Vault) y la calcula o transforma al momento cuando
alguien la necesita.

### **¿Qué diferencia existe entre una vista de Data Mart y un Data Mart dimensional con tablas de hechos y dimensiones?**

- Una vista de Data Mart es simplemente una forma de mostrar los datos
  ya unidos mediante una consulta, sin duplicar almacenamiento físico.

- Un Data Mart dimensional copia y organiza los datos de forma física en
  estructuras de tablas de hechos (números y métricas, como el total de
  la venta) y dimensiones (contexto, como fecha, tienda o cliente), lo
  cual está optimizado para que los informes de la empresa carguen muy
  rápido.

### **¿Por qué FechaCarga es importante para la trazabilidad?**

Porque nos dice exactamente en qué momento exacto entró un dato en
nuestro sistema. Esto es fundamental para la auditoría y la
trazabilidad, ya que nos permite saber el orden cronológico de los
eventos y reconstruir la historia de la información paso a paso.

- **Ejercicio**

1.  **Añadir la nueva venta en la tabla Stage_Ventas**

![](./imagenes/media/image4.png)

2.  **Carga incremental en los Hubs (Hub_Cliente y Hub_Producto)**

![](./imagenes/media/image8.png)

3.  **Carga incremental en los Satellites (Sat_Cliente y Sat_Producto)**

![](./imagenes/media/image18.png)

4.  **Carga incremental del Link y su Satellite de ventas (Link_Venta y
    Sat_Venta)**

![](./imagenes/media/image1.png)

5.  **Comprobación final**

![](./imagenes/media/image7.png)

![](./imagenes/media/image15.png)
