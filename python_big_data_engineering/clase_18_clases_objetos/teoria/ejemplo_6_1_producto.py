# Ejemplo 6.1 · Producto de un catálogo

class Producto:
    # Constructor: guarda sku, nombre y precio
    def __init__(self, sku, nombre, precio):
        self.sku = sku
        self.nombre = nombre
        self.precio = precio

    # Texto para el usuario (lo usan print, str y las f-strings)
    def __str__(self):
        return f"{self.nombre} ({self.sku}) - {self.precio:.2f} €"

    # Texto para el desarrollador (lo usan repr y las listas)
    def __repr__(self):
        return f"Producto(sku='{self.sku}', nombre='{self.nombre}', precio={self.precio})"

# Creamos el producto
p = Producto("SKU-4471", "Auriculares BT", 59.9)

# Cuatro formas de mostrarlo
print(p)                            # usa __str__
print(str(p))                       # usa __str__
print(repr(p))                      # usa __repr__
print(f"Producto destacado: {p}")   # usa __str__

# Lista con dos productos
catalogo = [p, Producto("SKU-1020", "Cargador USB-C", 19.95)]

# Al imprimir una lista, cada elemento se muestra con __repr__
print(catalogo)
