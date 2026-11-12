# Un supermercado online guarda los productos de cada cesta en una lista independiente:

# 1. Con una list comprehension **con dos `for`**, crea una única lista con todos los productos de todas las cestas.
# 2. Con una dictionary comprehension, crea un diccionario que indique cuántas veces aparece cada producto. Pista: puedes usar el método `count()` de las listas.

cestas = [["pan", "leche"], ["huevos"], [], ["leche", "café", "pan"]]

# 1. Unir todos los productos
productos = [producto for cesta in cestas for producto in cesta]

# 2. Contar las apariciones de cada producto
productos_unicos = set(productos)

conteo = {
    producto: productos.count(producto)
    for producto in productos_unicos
}

print(productos)
print(conteo)