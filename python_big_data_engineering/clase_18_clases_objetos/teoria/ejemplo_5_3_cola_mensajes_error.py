# Ejemplo 5.3 · La trampa de las listas como atributo de clase (versión con error)

class ColaMensajes:
    # ERROR: lista como atributo de clase, compartida por todas las colas
    mensajes = []

    # Constructor: guarda el topic
    def __init__(self, topic):
        self.topic = topic

    # append modifica la lista de la clase, no crea una nueva
    def publicar(self, mensaje):
        self.mensajes.append(mensaje)

# Creamos dos colas
pedidos = ColaMensajes("pedidos")
pagos = ColaMensajes("pagos")

# Publicamos un mensaje en cada una
pedidos.publicar("pedido 501 creado")
pagos.publicar("pago 77 confirmado")

# Las dos colas muestran los dos mensajes
print(pedidos.topic, pedidos.mensajes)
print(pagos.topic, pagos.mensajes)

# True: es la misma lista
print(pedidos.mensajes is pagos.mensajes)
