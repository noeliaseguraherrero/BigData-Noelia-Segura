# Crea una clase `Articulo` con:

# - **Atributos de instancia:** `nombre`, `precio` y `stock`. El `stock` tiene valor por defecto 0.
# - **Método `valor_inventario()`:** devuelve el precio multiplicado por el stock.
# - **Método `vender(cantidad)`:**
#     - si hay stock suficiente, lo resta y devuelve `True`;
#     - si no lo hay, no cambia nada y devuelve `False`.
# - **Método `reponer(cantidad)`:** suma unidades al stock.
# - **Método `__str__`:** devuelve un texto como `Balón de fútbol | 25.0 € | 10 uds.`


class Articulo:

    # Inicializamos los atributos del artículo
    def __init__(self, nombre, precio, stock=0):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    # Calculamos el valor total del inventario
    def valor_inventario(self):
        return self.precio * self.stock

    # Vendemos unidades si hay stock suficiente
    def vender(self, cantidad):

        # Comprobamos si tenemos suficientes unidades
        if self.stock >= cantidad:

            # Restamos las unidades vendidas
            self.stock -= cantidad

            # Indicamos que la venta se ha realizado
            return True

        # Si no hay stock suficiente, no modificamos nada
        return False

    # Añadimos unidades al stock
    def reponer(self, cantidad):
        self.stock += cantidad

    # Definimos cómo se muestra el artículo con print()
    def __str__(self):
        return f"{self.nombre} | {self.precio} € | {self.stock} uds."


# Creamos dos artículos
a1 = Articulo("Balón de fútbol", 25.0, 10)
a2 = Articulo("Cinta de pádel", 9.5)

# Mostramos los artículos
print(a1)
print(a2)

# Intentamos vender unidades
print(a1.vender(3))
print(a2.vender(1))

# Reponemos 20 unidades del segundo artículo
a2.reponer(20)

# Volvemos a mostrar los artículos
print(a1)
print(a2)

# Calculamos el valor de los inventarios
print(a1.valor_inventario(), a2.valor_inventario())
