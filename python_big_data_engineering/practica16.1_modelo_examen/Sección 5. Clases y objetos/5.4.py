# Con la clase `Articulo` del ejercicio 5.1 y esta lista:

# Resuelve cada apartado en **una sola línea**, usando comprehensions o `sorted()`:

# 1. Los nombres de los artículos sin stock.
# 2. Un diccionario `nombre → valor_inventario()`.
# 3. El catálogo ordenado por precio de menor a mayor. Muestra cada artículo con `print()`.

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

catalogo = [
    Articulo("Esterilla", 30.0, 12),
    Articulo("Comba", 12.0, 0),
    Articulo("Bicicleta estática", 180.0, 3),
    Articulo("Mancuernas", 45.0, 0),
]

articulos_sin_stock = [articulo.nombre for articulo in catalogo if articulo.stock == 0]
print(articulos_sin_stock)

diccionario = {articulo.nombre: articulo.valor_inventario() for articulo in catalogo}
print(diccionario)


# Ordenamos los artículos de menor a mayor precio
catalogo_ordenado = sorted(catalogo, key=lambda articulo: articulo.precio)

# Mostramos los artículos ordenados
for articulo in catalogo_ordenado:
    print(articulo)
