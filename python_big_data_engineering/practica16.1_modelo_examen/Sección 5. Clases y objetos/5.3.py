# Usando la clase `Articulo` del ejercicio 5.1, crea una clase `Carrito` que **contenga** una lista de líneas de compra. Cada línea es una tupla `(articulo, cantidad)`.

# - **Método `agregar(articulo, cantidad)`:** añade una línea al carrito.
# - **Método `total()`:** devuelve el importe total del carrito.
# - **Método `resumen()`:** muestra cada línea con el formato `3 x Balón de fútbol = 75.0 €` y, al final, el total.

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


class Carrito:

    # Inicializamos una lista vacía para guardar los artículos
    def __init__(self):
        self.lineas = [] # Cada línea es una tupla (articulo, cantidad).

    # Añadimos un artículo y su cantidad al carrito
    def agregar(self, articulo, cantidad):
        self.lineas.append((articulo, cantidad))

    # Calculamos el precio total de todos los artículos
    def total(self):
        total = 0

        # Recorremos las líneas del carrito
        for articulo, cantidad in self.lineas:

            # Multiplicamos el precio por la cantidad
            total += articulo.precio * cantidad

        return total

    # Mostramos el resumen de la compra
    def resumen(self):

        # Recorremos todos los artículos del carrito
        for articulo, cantidad in self.lineas:

            # Calculamos el subtotal de esta línea
            subtotal = articulo.precio * cantidad

            # Mostramos la cantidad, el nombre y el subtotal
            print(f"{cantidad} x {articulo.nombre} = {subtotal} €")

        # Mostramos el precio total de la compra
        print(f"TOTAL: {self.total()} €")


# Creamos un carrito vacío
carrito = Carrito()

# Añadimos artículos y sus cantidades
carrito.agregar(Articulo("Balón de fútbol", 25.0, 10), 3)
carrito.agregar(Articulo("Cinta de pádel", 9.5, 20), 2)
carrito.agregar(Articulo("Botella deportiva", 15.0, 5), 1)

# Mostramos el resumen de la compra
carrito.resumen()
