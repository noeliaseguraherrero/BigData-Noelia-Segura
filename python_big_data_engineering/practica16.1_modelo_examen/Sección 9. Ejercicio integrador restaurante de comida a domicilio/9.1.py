
# ==========================================
# SECCIÓN 9: RESTAURANTE DE COMIDA A DOMICILIO
# ==========================================


# ==========================================
# PARTE A: JERARQUÍA DE CLASES
# ==========================================

# 1. Crea una superclase `Plato` con `nombre` y `precio`, un método `precio_final()` que devuelva el precio y un método `__str__` con el formato `Nombre - 12.50 €`, usando `precio_final()`.
# 2. Crea estas subclases:
#     - `PlatoVegano`: tiene un 10 % de descuento sobre su precio;
#     - `PlatoGourmet`: tiene un recargo fijo de 3 €.

class Plato:

    def __init__(self, nombre, precio):
        # Guardamos el nombre y el precio original del plato
        self.nombre = nombre
        self.precio = precio

    def precio_final(self):
        # Devolvemos el precio original sin descuentos ni recargos
        return self.precio

    def __str__(self):
        # Mostramos el nombre y el precio final con dos decimales
        return f"{self.nombre} - {self.precio_final():.2f} €"


class PlatoVegano(Plato):

    def precio_final(self):
        # Aplicamos un descuento del 10 % al precio original
        return self.precio * 0.9


class PlatoGourmet(Plato):

    def precio_final(self):
        # Añadimos un recargo fijo de 3 € al precio original
        return self.precio + 3


# ==========================================
# PARTE B: DATOS DEL DÍA
# ==========================================

# Creamos una lista de diccionarios con los pedidos del restaurante
# Cada pedido contiene el cliente, un objeto Plato y las unidades solicitadas

pedidos = [
    {
        "cliente": "Ana",
        "plato": PlatoVegano("Ensalada quinoa", 11.0),
        "unidades": 2
    },
    {
        "cliente": "Luis",
        "plato": Plato("Hamburguesa", 9.5),
        "unidades": 1
    },
    {
        "cliente": "Marta",
        "plato": PlatoGourmet("Risotto trufa", 18.0),
        "unidades": 1
    },
    {
        "cliente": "Ana",
        "plato": Plato("Pizza margarita", 10.0),
        "unidades": 3
    },
    {
        "cliente": "Pablo",
        "plato": PlatoVegano("Curry garbanzos", 12.0),
        "unidades": 1
    },
]


# ==========================================
# PARTE C: COMPREHENSIONS
# ==========================================

# 1. Una **lista** con el importe de cada pedido (`precio_final() × unidades`), redondeado a 2 decimales.
# 2. Un **set** con los clientes distintos, ordenado alfabéticamente al mostrarlo.
# 3. Un **diccionario** `nombre del plato → precio final` de todos los platos.


# C.1. LIST COMPREHENSION
# Creamos una lista con el importe de cada pedido
# Multiplicamos el precio final del plato por las unidades
# Redondeamos cada resultado a dos decimales

importes = [
    round(pedido["plato"].precio_final() * pedido["unidades"], 2)
    for pedido in pedidos
]

# C.2. SET COMPREHENSION
# Creamos un conjunto con los nombres de los clientes
# El set elimina automáticamente los nombres repetidos

clientes = {
    pedido["cliente"]
    for pedido in pedidos
}


# C.3. DICTIONARY COMPREHENSION
# Creamos un diccionario donde:
# La clave es el nombre del plato
# El valor es el precio final del plato

precios = {
    pedido["plato"].nombre: pedido["plato"].precio_final()
    for pedido in pedidos
}


# ==========================================
# PARTE D: PROGRAMACIÓN FUNCIONAL
# ==========================================

# 1. Con `filter()`, obtén los pedidos de **platos veganos**. Muestra el nombre del plato. Pista: `isinstance()`.
# 2. Con `map()` y `reduce()`, calcula la **facturación total** del día.
# 3. Crea una función `crear_filtro_minimo(minimo)` que devuelva otra función. Úsala para obtener los pedidos cuyo importe sea **igual o superior a 20 €** y muestra el nombre del cliente.


# Importamos reduce desde el módulo functools
from functools import reduce


# D.1. FILTER: OBTENER LOS PLATOS VEGANOS

# Filtramos los pedidos cuyo objeto plato sea de tipo PlatoVegano
# isinstance() comprueba si un objeto pertenece a una clase

veganos = filter(
    lambda pedido: isinstance(pedido["plato"], PlatoVegano),
    pedidos
)

# Creamos una lista con los nombres de los platos veganos
nombres_veganos = [
    pedido["plato"].nombre
    for pedido in veganos
]


# D.2. MAP Y REDUCE: CALCULAR LA FACTURACIÓN TOTAL

# Utilizamos map() para calcular el importe de cada pedido
# Multiplicamos el precio final del plato por las unidades

importes_map = map(
    lambda pedido: pedido["plato"].precio_final() * pedido["unidades"],
    pedidos
)

# Utilizamos reduce() para sumar todos los importes
# El acumulador comienza en 0 y va sumando cada importe

facturacion = reduce(
    lambda acumulado, importe: acumulado + importe,
    importes_map,
    0
)


# D.3. FUNCIÓN QUE DEVUELVE OTRA FUNCIÓN

# def crear_filtro_minimo(minimo):
def crear_filtro_minimo(minimo):

    # Función interna que recibe un pedido
    def filtro(pedido):

        # Calculamos el importe total del pedido
        importe = pedido["plato"].precio_final() * pedido["unidades"]

        # Comprobamos si el importe es igual o superior al mínimo
        return importe >= minimo

    # Devolvemos la función interna para poder utilizarla después
    return filtro


# Creamos un filtro que comprueba si un pedido cuesta 20 € o más
filtro_20 = crear_filtro_minimo(20)

# Utilizamos filter() para quedarnos con los pedidos que cumplen el filtro
pedidos_caros = filter(filtro_20, pedidos)

# Creamos una lista con los nombres de los clientes de esos pedidos
clientes_caros = [
    pedido["cliente"]
    for pedido in pedidos_caros
]


# ==========================================
# PARTE E: RECURSIÓN
# ==========================================

# Escribe una función recursiva contar_unidades(pedidos) que devuelva el total de unidades vendidas, sin usar bucles.

def contar_unidades(pedidos):

    # CASO BASE:
    # Si la lista está vacía, no quedan unidades que contar
    # Devolvemos 0 para terminar la recursión
    if len(pedidos) == 0:
        return 0

    # CASO RECURSIVO:
    # Sumamos las unidades del primer pedido
    # Llamamos de nuevo a la función con el resto de pedidos
    return pedidos[0]["unidades"] + contar_unidades(pedidos[1:])


# ==========================================
# PARTE F: INFORME FINAL
# ==========================================

# Mostramos el título del informe
print("=== CARTA DEL DÍA ===")

# Recorremos los pedidos y mostramos cada plato
# __str__() se encarga de mostrar su nombre y precio final
for pedido in pedidos:
    print(pedido["plato"])


# Mostramos la lista con los importes de cada pedido
print("\nImportes por pedido:", importes)

# Mostramos los clientes sin repetir y ordenados alfabéticamente
print("Clientes distintos:", sorted(clientes))

# Mostramos el diccionario con los precios finales de los platos
print("Precios finales:", precios)

# Mostramos los nombres de los platos veganos
print("Platos veganos pedidos:", nombres_veganos)

# Mostramos la facturación total del restaurante
print("Facturación total:", round(facturacion, 2), "€")

# Mostramos los clientes cuyos pedidos son de 20 € o más
print("Pedidos de 20 € o más:", clientes_caros)

# Mostramos el total de unidades vendidas utilizando recursión
print("Unidades vendidas:", contar_unidades(pedidos))
