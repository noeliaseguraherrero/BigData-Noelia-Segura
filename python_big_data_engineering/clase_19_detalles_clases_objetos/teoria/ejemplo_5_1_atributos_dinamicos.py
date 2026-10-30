# Ejemplo 5.1 · Evento de clic en una tienda online

# Clase vacía: los atributos se añaden después
class EventoClic:
    pass

e = EventoClic()

# Crear atributos sobre la marcha
e.usuario = "u_4471"
e.pagina = "/checkout"
e.dispositivo = "movil"
e.campania = "black_friday"
print(vars(e))

# Modificar atributos que ya existen
e.pagina = "/checkout/pago"
e.dispositivo = "tablet"

# Eliminar un atributo
del e.campania

# Estado final
print(vars(e))
print(hasattr(e, "campania"))   # False: ya no existe
print(e.pagina)
