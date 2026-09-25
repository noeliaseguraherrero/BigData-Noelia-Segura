**Practica 04 - Desplegar un recurso real y medir su coste en Azure**

- **Sección 1 --- Escenario**

Revisé las especificaciones del escenario y los requisitos para desplegar la máquina virtual.

- **Sección 2 --- El servicio elegido: una máquina virtual Linux**

Analicé las opciones de optimización de costes como el escalado de recursos y el apagado automático.

- **Sección 3 --- Estimar el coste antes de desplegar**

Calculé las estimaciones de costes en euros para los escenarios de 72 h, 36 h y 8 h en la Calculadora de Azure.

- **Añadir los tres componentes con coste.**

![](./images/media/image26.png)

- **Configurar la máquina virtual.**

![](./images/media/image16.png)

![](./images/media/image15.png)

- **Configurar el disco.**

![](./images/media/image1.png)

- **Configurar la IP pública.**

![](./images/media/image6.png)

- **Calcular tres escenarios.**

| **Escenario** | **Horas de cómputo** | **Coste cómputo (€)** | **Coste disco (72 h) (€)** | **Coste IP (72 h) (€)** | **Total estimado (€)** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **A. VM encendida todo el laboratorio** | 72 | 2,97 € | 0,20 € | 0,31 € | 3,48 € |
| **B. VM con apagado automático nocturno (≈ 12 h/día)** | 36 | 1,48 € | 0,20 € | 0,31 € | 1,99 € |
| **C. VM encendida solo 8 h en total** | 8 | 0,33 € | 0,20 € | 0,31 € | 0,84 € |

### 

- **Exportamos el presupuesto.**

<!-- -->

- **Sección 4 --- Crear el Resource Group etiquetado**

Creé el grupo de recursos *rg-practica04-vm-alumno24* asignándole las 5 etiquetas obligatorias del proyecto.

- **Crear el Resource Group.**

![](./images/media/image27.png)

- **Añadir Tags.**

![](./images/media/image23.png)

- **Sección 5 --- Crear un Budget específico para el laboratorio**

Configuré un presupuesto (*Budget*) limitado al grupo de recursos con varias alertas.

- **Abrir Budgets con el ámbito correcto.**

![](./images/media/image17.png)

- **Definir el importe a partir de tu estimación.**

![](./images/media/image19.png)

- **Configurar las alertas.**

![](./images/media/image3.png)

- **Sección 6 --- Desplegar la máquina virtual**

Configuré y desplegué la máquina virtual con su clave SSH tras ajustar la región permitida.

- **Pestaña Basics.**

![](./images/media/image28.png)

- **Pestaña Disks.**

![](./images/media/image25.png)

- **Pestaña Networking.**

![](./images/media/image4.png)

- **Pestaña Management --- Apagado automático.**

![](./images/media/image7.png)

- **Pestaña Tags.**

![](./images/media/image21.png)

- **Revisar y crear.**

![](./images/media/image13.png)

| **Dato** | **Valor** |
| :--- | :--- |
| **Precio por hora mostrado por el portal** | No disponible (*Price unavailable* por suscripción *Azure for Students*) |
| **Precio por hora según tu estimación** | 0,04125 €/hora |
| **Fecha y hora de creación** | 23/09/2026 -- 10:08 CEST |

- **Sección 7 --- Verificar el etiquetado de todos los recursos**

Comprobé el listado de recursos creados en el grupo y verifiqué cuáles generan coste y su etiquetado.

![](./images/media/image14.png)

| **Recurso** | **Tipo** | **¿Tiene los 5 Tags?** | **¿Genera coste?** |
| :--- | :--- | :--- | :--- |
| **vm-practica04-noelia24** | Máquina virtual | Sí | Sí |
| **vm-practica04-noelia24_OsDisk_1\_\...** | Disco | Sí | Sí |
| **vm-practica04-noelia24-ip** | Dirección IP pública | Sí | Sí |
| **vm-practica04-noelia2424433** | Interfaz de red | Sí | No |
| **vm-practica04-noelia24-nsg** | Grupo de seguridad de red | Sí | No |
| **vnet-denmarkeast-1** | Red virtual | Sí | No |
| **vm-practica04-noelia24_key** | Clave SSH | Sí | No |

- **Sección 8 --- Primera revisión en Cost Analysis**

Entré a Cost Analysis para revisar el gasto acumulado (0,12 €) y comprobar que el etiquetado y el presupuesto iban al día sin alertas.

- **Abrir Cost Analysis con el ámbito del Resource Group.**

![](./images/media/image24.png)

- **Ver el coste por recurso.**

![](./images/media/image29.png)

| **Recurso** | **Coste acumulado (€)** |
| :--- | :--- |
| **IP pública (vm-practica04-noelia24-ip)** | 0,07 € |
| **Disco (vm-practica04-noelia24_OsDisk\...)** | 0,05 € |
| **Máquina virtual (vm-practica04-noelia24)** | \<0,01 € |
| **Otros (NIC, NSG, VNet)** | 0,00 € |
| **Total (Actual Cost)** | 0,12 € |

- **Ver el coste por medidor.**

![](./images/media/image8.png)

- **Ver el coste diario.**

![](./images/media/image11.png)

- **Ver el coste por Tag.**

![](./images/media/image22.png)

- **Consultar la previsión.**

![](./images/media/image2.png)

| **Dato** | **Valor** |
| :--- | :--- |
| **Actual Cost (Coste actual)** | 0,12 € |
| **Forecasted Cost (Fin de mes)** | No disponible (Forecast unavailable) |
| **Budget del laboratorio** | 4,00 €/mes |
| **¿Actual supera el Budget?** | No (0,12 € \< 4,00 €) |
| **¿Forecast supera el Budget?** | No |

- **Revisar las alertas.**

![](./images/media/image20.png)

| **Alerta** | **¿Se ha activado?** | **Fecha y hora** |
| :--- | :--- | :--- |
| **Actual 50 %** | No (Gasto actual 0,12 € \< 50%) | \- |
| **Actual 80 %** | No (Gasto actual 0,12 € \< 80%) | \- |
| **Actual 100 %** | No (Gasto actual 0,12 € \< 100%) | \- |
| **Forecasted 100 %** | No | \- |

Sí, bastante bien. Aunque no pude poner el apagado automático al principio, el gasto va controlado (llevo solo 0,12 €). De momento no ha saltado ninguna alerta.

- **Sección 9 --- Experimento: apagar no es lo mismo que desasignar**

Comprobé la diferencia entre apagar la máquina desde el sistema operativo y desasignarla directamente en Azure para detener el cobro.

- **Encender la VM.**

![](./images/media/image18.png)

- **Desasignarla.**

![](./images/media/image5.png)

- **Observar el efecto al día siguiente.**

| **Medidor** | **Coste Día 1** | **Coste Día 2** | **Coste Día 3** |
| :--- | :--- | :--- | :--- |
| **Cómputo B2s** | 0,00 € | \<0,01 € | 0,00 € |
| **Disco Standard SSD** | 0,05 € | 0,05 € | 0,05 € |
| **IP pública** | 0,07 € | 0,07 € | 0,07 € |

**Responde:**

1. **¿Qué medidor baja cuando la VM está desasignada?**
- El medidor de Cómputo B2s baja a 0,00 €/hora.

2. **¿Qué medidores siguen generando coste?**
- El Disco Standard SSD y la IP pública.

3. **Si un compañero deja 20 VMs apagadas desde el sistema operativo durante un fin de semana, ¿qué está pagando DataNova?**
- Pagará el 100% del cómputo, más los discos y las IP públicas.

4. **¿Qué acción garantizaría que ningún medidor siga cobrando?**
- Eliminar todos los recursos, o eliminar la VM, sus discos e IP pública.

<!-- -->

- **Sección 10 --- Comparar estimación y coste real**

Comparé los datos estimados iniciales con el coste real observado durante el uso de la máquina.

#### 

| **Concepto** | **Estimado (Sección 3)** | **Real (Cost Analysis)** | **Diferencia** |
| :--- | :--- | :--- | :--- |
| **Cómputo** | 0,33 € | \<0,01 € | -0,32 € |
| **Disco** | 0,20 € | 0,05 € | -0,15 € |
| **IP pública** | 0,31 € | 0,07 € | -0,24 € |
| **Total** | 0,84 € | 0,12 € | -0,72 € |

**Responde:**

1. **¿Qué escenario de la Sección 3 se parece más a lo que realmente ocurrió?**
- El de VM con apagado automático nocturno. Como la máquina solo estuvo encendida 1 día entero, se queda muy cerca de las 36 horas que calcule para esa opción.

2. **¿Qué componente se desvió más de lo estimado? ¿Por qué?**
- El cómputo ya que calcule el precio pensando en tener la máquina encendida 3 días seguidos (72 horas), pero al usarla solo 24 horas, el gasto de procesador bajó muchísimo.

3. **¿Algún coste no estaba en tu estimación?**
- No, todos los cobros registrados eran los tres esperados: cómputo, disco e IP pública.

4. **Si DataNova tuviera que mantener este servidor para 10 analistas durante un mes, 8 horas al día y 22 días, ¿qué coste estimarías con los datos reales que has obtenido?**
- Cada máquina nos saldría por unos 11,62 € al mes y las 10 máquinas juntas costarían unos 116,20 € al mes.

<!-- -->

- **Sección 11 --- Limpieza**

Eliminé el grupo de recursos y el presupuesto para dejar el entorno limpio.

- **Eliminar el Resource Group.**

![](./images/media/image12.png)

- **Comprobar que no queda nada.**

![](./images/media/image10.png)

- **Revisar el Budget del laboratorio.**

![](./images/media/image9.png)

- **Sección 12 --- Informe final**

Rellené el informe final con el resumen completo de los costes, los recursos y los resultados de la práctica.

| **Elemento** | **Resultado** |
| :--- | :--- |
| **Nombre de práctica** | Practica 04 - Desplegar un recurso real y medir su coste en Azure |
| **Resource Group** | rg-practica04-vm-alumno24 |
| **Servicios utilizados** | Virtual Machine, OsDisk, Public IP Address, Virtual Network |
| **Coste estimado antes de desplegar** | 1,99 € |
| **Budget disponible** | 4,00 €/mes |
| **Alertas configuradas** | Actual 50 %, Actual 80 %, Actual 100 % y Forecasted 100 % |
| **Alertas activadas** | Ninguna |
| **Coste observado** | 0,12 € |
| **Recurso con mayor coste** | Dirección IP pública (0,07 €) y Disco SSD (0,05 €) |
| **Recursos eliminados** | rg-practica04-vm-alumno24 (VM, disco, IP, Virtual Network) y el presupuesto budget-practica04-VM-Noelia24 |
| **Observaciones** | El uso de etiquetas asignó todo el gasto a Practica04 y no saltó ninguna alerta porque gastamos mucho menos del límite de 4,00 €. |

- **Sección 13 --- Ejercicio final**

Resolví el caso práctico de DataNova.

*Budget del proyecto = 50 €*

*Actual Cost (día 10 del mes) = 22 €*

*Forecasted Cost = 68 €*

*Apagado automático = No configurado*

*Estado de 3 VMs = Stopped (no deallocated)*

### **¿Qué alertas se habrán activado con umbrales Actual 50 %, 80 %, 100 % y Forecasted 100 %?.**
- Solo se activará la alerta de Forecasted, porque ninguna de las de gasto real (actual) ha saltado porque llevará 22 € gastado. Pero la alerta de Forecasted sí saltará porque Azure prevé que gastaremos 68 €, superando los 50 € del presupuesto.

### **¿Por qué el Forecasted Cost es tan superior al Actual Cost?.**
- Porque Azure hace una regla de tres y ve que en solo 10 días ya se hubieran gastado 22 € y calcula que, si siguieran al mismo ritmo durante los 20 días que quedan de mes, llegarían a casi 70 €.

### **¿Qué parte del gasto de las 3 VMs detenidas se podría eliminar sin borrarlas?.**
- El coste del procesador y el cómputo, como las apagaron desde dentro del sistema operativo en lugar de desasignarlas desde Azure, el servidor sigue cobrando.

### **Ordena estas acciones de mayor a menor impacto en el ahorro inmediato:**
- [ 1 ] Desasignar las 3 VMs detenidas.
- [ 2 ] Configurar apagado automático en las 5 VMs.
- [ 3 ] Cambiar los discos de Premium SSD a Standard SSD.
- [ 4 ] Eliminar las IP públicas que no se usan.
- [ 5 ] Añadir Tags a todos los recursos.

5. **¿Cuál de las acciones anteriores no ahorra dinero pero es imprescindible para analizarlo?**
- Añadir Tags a todos los recursos, poner etiquetas no te descuenta un solo euro, pero es importante para saber exactamente en qué proyecto o equipo se está gastando cada céntimo.