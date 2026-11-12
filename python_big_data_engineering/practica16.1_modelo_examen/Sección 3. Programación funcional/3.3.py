# Usa `filter()` con una lambda para obtener:

# 1. Las carreras pagadas **en efectivo**. Muestra solo el nombre del pasajero.
# 2. Las carreras pagadas **con tarjeta y de 10 km o más**. Muestra solo su `id`.

carreras = [
    {"id": 1, "pasajero": "Raúl",    "km": 12.0, "importe": 18.5, "tarjeta": True},
    {"id": 2, "pasajero": "Sofía",   "km": 3.5,  "importe": 7.0,  "tarjeta": False},
    {"id": 3, "pasajero": "Iván",    "km": 28.0, "importe": 42.0, "tarjeta": True},
    {"id": 4, "pasajero": "Claudia", "km": 8.0,  "importe": 13.5, "tarjeta": True},
    {"id": 5, "pasajero": "Hugo",    "km": 15.0, "importe": 24.0, "tarjeta": False},
]

pago_efectivo = list(filter(lambda carrera: carrera["tarjeta"] == False, carreras))

nombres = [carrera["pasajero"] for carrera in pago_efectivo]

pago_tarjeta_10km = list(filter(lambda carrera: carrera["tarjeta"] == True and carrera["km"] >= 10, carreras))

ids = [carrera["id"] for carrera in pago_tarjeta_10km]

print(nombres)
print(ids)