
from functools import reduce

# Datos iniciales
ejecuciones = [
    {"pipeline": "ventas", "duracion_min": 18, "registros": 12000, "estado": "ok"},
    {"pipeline": "clientes", "duracion_min": 32, "registros": 8000, "estado": "ok"},
    {"pipeline": "inventario", "duracion_min": 12, "registros": 0, "estado": "error"},
    {"pipeline": "facturas", "duracion_min": 45, "registros": 15000, "estado": "ok"},
    {"pipeline": "devoluciones", "duracion_min": 26, "registros": 4000, "estado": "ok"},
    {"pipeline": "proveedores", "duracion_min": 15, "registros": 0, "estado": "error"},
]

# 1. Filtrar las ejecuciones exitosas
ejecuciones_exitosas = list(
    filter(
        lambda ejecucion: ejecucion["estado"] == "ok",
        ejecuciones
    )
)

# 2. Filtrar las ejecuciones lentas
ejecuciones_lentas = list(
    filter(
        lambda ejecucion: ejecucion["duracion_min"] > 25,
        ejecuciones_exitosas
    )
)

# 3. Transformar los datos con map()
ejecuciones_transformadas = list(
    map(
        lambda ejecucion: {
            "pipeline": ejecucion["pipeline"],
            "duracion_min": ejecucion["duracion_min"],
            "duracion_seg": ejecucion["duracion_min"] * 60,
            "registros": ejecucion["registros"]
        },
        ejecuciones_exitosas
    )
)

# 4. Sumar todos los registros con reduce()
total_registros = reduce(
    lambda acumulador, ejecucion: acumulador + ejecucion["registros"],
    ejecuciones_exitosas,
    0
)

# 5. Sumar todas las duraciones con reduce()
tiempo_total = reduce(
    lambda acumulador, ejecucion: acumulador + ejecucion["duracion_min"],
    ejecuciones_exitosas,
    0
)

# 6. Ordenar las ejecuciones de mayor a menor duración
ejecuciones_ordenadas = sorted(
    ejecuciones_exitosas,
    key=lambda ejecucion: ejecucion["duracion_min"],
    reverse=True
)

# 7. Mostrar el informe final
print("===== INFORME DE EJECUCIONES =====")

print("Ejecuciones exitosas:", len(ejecuciones_exitosas))

print("\nPipelines lentos:")
for ejecucion in ejecuciones_lentas:
    print("-", ejecucion["pipeline"])

print("\nEjecuciones transformadas:")
for ejecucion in ejecuciones_transformadas:
    print(ejecucion)

print("\nTotal de registros procesados:", total_registros)
print("Tiempo total de procesamiento:", tiempo_total, "minutos")

print("\nPipelines ordenados por duración:")
for ejecucion in ejecuciones_ordenadas:
    print(ejecucion["pipeline"], "-", ejecucion["duracion_min"], "minutos")
