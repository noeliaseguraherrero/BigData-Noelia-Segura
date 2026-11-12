pedidos_a = [101, 102, 103]
pedidos_b = pedidos_a
pedidos_c = pedidos_a[:]

pedidos_b.append(104)
pedidos_c.append(999)

print(pedidos_a)
print(pedidos_b)
print(pedidos_c)
print(pedidos_a is pedidos_b, pedidos_a is pedidos_c, pedidos_a == pedidos_b)

# True, True, False
# Fallé: pedidos_a is pedidos_c -> False; ya que pedidos_a[:] crea una copia con los mismos elementos
# pedidos_a == pedidos_b -> True; ya que pedidos_b.append(104) como pedidos_b y pedidos_a apuntan al mismo objeto, al modificar una también vemos el cambio desde la otra.

# Operación	Qué hace
# b = a	Ambas variables apuntan a la misma lista.
# c = a[:]	Crea una copia superficial de la lista.
# a is b	Comprueba si ambas variables apuntan al mismo objeto.
# a == b	Comprueba si tienen el mismo contenido.