# Ejemplo 4.2 · Referencias con objetos inmutables y mutables

class Umbral:
    # Constructor: guarda el valor del umbral
    def __init__(self, valor):
        self.valor = valor

# Prueba 1. Inmutable (int): reasignar crea otra referencia
limite = 500
alias = limite
print(alias is limite)      # True: apuntan al mismo 500
alias = 800                 # alias apunta a otro objeto
print(limite, alias)        # limite sigue en 500
print(alias is limite)      # False

# Prueba 2. Mutable (list): modificar afecta a las dos variables
columnas = ["id", "fecha"]
mismas = columnas
mismas.append("importe")    # modifica la lista compartida
print(columnas)
print(mismas is columnas)   # True

# Prueba 3. Objetos de nuestra clase
u1 = Umbral(0.05)
u2 = Umbral(0.05)
print(u1 is u2, id(u1) == id(u2))   # mismos datos, objetos distintos
u3 = u1                             # u3 apunta al mismo objeto que u1
u3.valor = 0.10                     # cambia también u1
print(u1.valor, u2.valor)           # u2 no cambia
print(id(u3) == id(u1))             # misma identidad
