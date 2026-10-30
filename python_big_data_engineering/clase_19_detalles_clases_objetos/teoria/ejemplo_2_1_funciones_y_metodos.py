# Ejemplo 2.1 · Sistema de alertas de un pipeline

# Función global: fuera de cualquier clase
def cabecera():
    print("=== Sistema de alertas ===")

class Notificador:
    # Constructor: guarda el canal
    def __init__(self, canal):
        self.canal = canal

    # Método de instancia: recibe self para usar el canal
    def enviar(self, mensaje):
        cabecera()      # un método puede llamar a una función global por su nombre
        print(f"[{self.canal}] {mensaje}")

    # Función de la clase: sin self, se llama con Notificador.version()
    def version():
        cabecera()
        print("Notificador v2.4")

# Función global que usa la clase y el objeto
def procesar_alertas(notificador, alertas):
    Notificador.version()           # función de la clase: a través de la clase
    for alerta in alertas:
        notificador.enviar(alerta)  # método de instancia: a través del objeto

# Creamos el notificador y procesamos las dos alertas
slack = Notificador("slack#datos")
procesar_alertas(slack, ["Carga de ventas retrasada", "Disco al 91 %"])
