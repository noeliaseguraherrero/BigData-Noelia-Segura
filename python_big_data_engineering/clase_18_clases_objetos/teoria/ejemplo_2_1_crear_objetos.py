# Ejemplo 2.1 · Crear objetos de una clase vacía

# Clase vacía: pass indica que no tiene contenido
class Pedido:
    pass

# Creamos dos objetos distintos de la clase Pedido
pedido_a = Pedido()
pedido_b = Pedido()

# Tipo del objeto
print(type(pedido_a))

# Solo el nombre de la clase
print(type(pedido_a).__name__)

# ¿pedido_a es un Pedido?
print(isinstance(pedido_a, Pedido))

# ¿Un texto es un Pedido?
print(isinstance("PED-1001", Pedido))

# ¿Son el mismo objeto?
print(pedido_a is pedido_b)
