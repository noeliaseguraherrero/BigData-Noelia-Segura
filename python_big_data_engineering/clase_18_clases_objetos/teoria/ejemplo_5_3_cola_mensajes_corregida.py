# Ejemplo 5.3 · La trampa de las listas como atributo de clase (versión corregida)

class ColaMensajes:
    # Constructor: la lista se crea aquí, una para cada cola
    def __init__(self, topic):
        self.topic = topic
        self.mensajes = []

    # Añade el mensaje a la lista propia de la cola
    def publicar(self, mensaje):
        self.mensajes.append(mensaje)

# Creamos dos colas
pedidos = ColaMensajes("pedidos")
pagos = ColaMensajes("pagos")

# Publicamos un mensaje en cada una
pedidos.publicar("pedido 501 creado")
pagos.publicar("pago 77 confirmado")

# Cada cola muestra solo sus mensajes
print(pedidos.topic, pedidos.mensajes)
print(pagos.topic, pagos.mensajes)

# False: son listas distintas
print(pedidos.mensajes is pagos.mensajes)
