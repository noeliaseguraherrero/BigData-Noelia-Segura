# Escribe una función `transformar_importes(carreras, operacion)` que reciba la lista de carreras y **una función**, y devuelva una lista con el resultado de aplicar esa función al importe de cada carrera. No uses `map()`: resuélvelo con una list comprehension.

# Pruébala con:

# - una función normal `a_dolares(x)`, que convierta euros a dólares con un cambio de 1.08 y redondee a 2 decimales;
# - una lambda que añada un 10 % de propina, también redondeada a 2 decimales.

carreras = [
    {"id": 1, "pasajero": "Raúl",    "km": 12.0, "importe": 18.5, "tarjeta": True},
    {"id": 2, "pasajero": "Sofía",   "km": 3.5,  "importe": 7.0,  "tarjeta": False},
    {"id": 3, "pasajero": "Iván",    "km": 28.0, "importe": 42.0, "tarjeta": True},
    {"id": 4, "pasajero": "Claudia", "km": 8.0,  "importe": 13.5, "tarjeta": True},
    {"id": 5, "pasajero": "Hugo",    "km": 15.0, "importe": 24.0, "tarjeta": False},
]

def transformar_importes(carreras, operacion):
    return [operacion(carrera["importe"]) for carrera in carreras] # Aplicar la función recibida al importe de cada carrera.

def a_dolares(x):
    return round(x * 1.08, 2)

dolares = transformar_importes(carreras, a_dolares)
print(dolares)

propinas = transformar_importes(
    carreras,
    lambda x: round(x * 1.10, 2)
)

print(propinas)