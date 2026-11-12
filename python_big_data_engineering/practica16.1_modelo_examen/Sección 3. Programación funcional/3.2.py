# Usa `map()` con una lambda para obtener:

# 1. La lista de kilómetros de todas las carreras.
# 2. Una lista de textos con el formato `"Carrera 1: 18.5 €"`

carreras = [
    {"id": 1, "pasajero": "Raúl",    "km": 12.0, "importe": 18.5, "tarjeta": True},
    {"id": 2, "pasajero": "Sofía",   "km": 3.5,  "importe": 7.0,  "tarjeta": False},
    {"id": 3, "pasajero": "Iván",    "km": 28.0, "importe": 42.0, "tarjeta": True},
    {"id": 4, "pasajero": "Claudia", "km": 8.0,  "importe": 13.5, "tarjeta": True},
    {"id": 5, "pasajero": "Hugo",    "km": 15.0, "importe": 24.0, "tarjeta": False},
]

kilometros = list(map(lambda carrera: carrera["km"], carreras))
lista = list(map(lambda carrera: f"Carrera {carrera["id"]}: {carrera["importe"]} €", carreras))

print(kilometros)
print(lista)