# Ejemplo 4.1 · El tipo de cada cosa

# Los módulos también son objetos
import math

# Clase vacía
class Proveedor:
    pass

# Función que comprueba si una ruta es un CSV
def validar_fichero(ruta):
    return ruta.endswith(".csv")

# Una lista puede guardar cualquier cosa porque todo es un objeto
valores = [
    250,                    # int
    19.99,                  # float
    3 + 2j,                 # complex
    "Logística Sur",        # str
    True,                   # bool
    [10, 20, 30],           # list
    (40.41, -3.70),         # tuple
    {"csv", "json"},        # set
    {"tienda": "T-07"},     # dict
    None,                   # NoneType
    validar_fichero,        # función (sin paréntesis: el objeto función)
    Proveedor,              # la clase
    Proveedor(),            # un objeto de la clase
    math,                   # módulo
]

# Mostramos la clase de cada elemento
for v in valores:
    print(type(v))
