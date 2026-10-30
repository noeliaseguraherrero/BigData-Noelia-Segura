# Ejemplo 2.2 · Llamar a una función de la clase desde un objeto

class Notificador:
    # Constructor: guarda el canal
    def __init__(self, canal):
        self.canal = canal

    # Función de la clase sin self
    def version():
        return "Notificador v2.4"

n = Notificador("email")

# Correcto: desde la clase no se pasa ningún argumento
print(Notificador.version())

# ERROR: n.version() equivale a Notificador.version(n)
# Se pasa n como argumento, pero version no tiene parámetro para recibirlo (TypeError)
print(n.version())
