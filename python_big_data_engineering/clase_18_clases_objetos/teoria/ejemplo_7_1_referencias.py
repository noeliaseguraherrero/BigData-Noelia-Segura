# Ejemplo 7.1 · Referencias compartidas

class ClienteFidelidad:
    # Constructor: id obligatorio y puntos opcional (0 por defecto)
    def __init__(self, id_cliente, puntos=0):
        self.id_cliente = id_cliente
        self.puntos = puntos

    # Suma puntos al cliente
    def sumar_puntos(self, cantidad):
        self.puntos += cantidad

# Función fuera de la clase: suma 200 puntos al cliente que recibe
def aplicar_bono_bienvenida(cliente):
    cliente.sumar_puntos(200)

# Prueba 1: alias apunta al mismo objeto que original
original = ClienteFidelidad("C-88", 100)
alias = original
alias.sumar_puntos(50)
print(original.puntos)        # 150: el cambio se ve en original
print(alias is original)      # True: son el mismo objeto

# Prueba 2: otro objeto con los mismos datos
otro = ClienteFidelidad("C-88", 150)
print(otro is original)                 # False: son objetos distintos
print(otro.puntos == original.puntos)   # True: tienen los mismos puntos

# Prueba 3: la función modifica el objeto que recibe
aplicar_bono_bienvenida(otro)
print(otro.puntos)        # 350
print(original.puntos)    # 150: original no cambia
