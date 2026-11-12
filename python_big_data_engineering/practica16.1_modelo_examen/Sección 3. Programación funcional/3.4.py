# Importa `reduce` desde el módulo `functools` y úsalo para calcular:

# 1. La **recaudación total** del día.
# 2. La **carrera más larga**. Muestra el nombre del pasajero.
# 3. Los **kilómetros recorridos en carreras pagadas con tarjeta**. Combina `filter()` y `reduce()`.

carreras = [
    {"id": 1, "pasajero": "Raúl",    "km": 12.0, "importe": 18.5, "tarjeta": True},
    {"id": 2, "pasajero": "Sofía",   "km": 3.5,  "importe": 7.0,  "tarjeta": False},
    {"id": 3, "pasajero": "Iván",    "km": 28.0, "importe": 42.0, "tarjeta": True},
    {"id": 4, "pasajero": "Claudia", "km": 8.0,  "importe": 13.5, "tarjeta": True},
    {"id": 5, "pasajero": "Hugo",    "km": 15.0, "importe": 24.0, "tarjeta": False},
]

from functools import reduce

# 1. Recaudación total
total = reduce(
    lambda acumulador, carrera: acumulador + carrera["importe"],
    carreras,
    0
)

# 2. Carrera más larga
mas_larga = reduce(
    lambda carrera1, carrera2: carrera1 if carrera1["km"] > carrera2["km"] else carrera2,
    carreras
)

# 3. Kilómetros pagados con tarjeta
con_tarjeta = list(filter(
    lambda carrera: carrera["tarjeta"] == True,
    carreras
))

km_tarjeta = reduce(
    lambda acumulador, carrera: acumulador + carrera["km"],
    con_tarjeta,
    0
)

print(f"Recaudación total: {total} €")
print(f"Carrera más larga: {mas_larga['pasajero']}")
print(f"Km pagados con tarjeta: {km_tarjeta}")