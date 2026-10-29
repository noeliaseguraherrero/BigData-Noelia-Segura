# Ejemplo 2.2 · Atributos añadidos a mano y el problema que generan

# Clase vacía
class Pedido:
    pass

# pedido_a con dos atributos añadidos a mano
pedido_a = Pedido()
pedido_a.codigo = "PED-1001"
pedido_a.importe = 149.90

# pedido_b solo con el código (le falta el importe)
pedido_b = Pedido()
pedido_b.codigo = "PED-1002"

# Mostramos los atributos de cada pedido
print(pedido_a.codigo, pedido_a.importe)
print(pedido_b.codigo)

# ¿Tiene cada pedido el atributo importe?
print(hasattr(pedido_a, "importe"))
print(hasattr(pedido_b, "importe"))

# Todos los atributos de cada objeto
print(vars(pedido_a))
print(vars(pedido_b))

# pedido_b.importe daría error (AttributeError) porque no existe
