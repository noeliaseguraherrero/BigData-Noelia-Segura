# P2. PROCESAMIENTO DE PEDIDOS

# Importamos reduce desde functools
from functools import reduce


# 1. DATOS INICIALES

pedidos = [
    {"pedido_id": "P001", "cliente": "Ana", "importe": 120.0, "estado": "completado"},
    {"pedido_id": "P002", "cliente": "Luis", "importe": 80.0, "estado": "pendiente"},
    {"pedido_id": "P003", "cliente": "Marta", "importe": 250.0, "estado": "completado"},
    {"pedido_id": "P004", "cliente": "Pedro", "importe": 60.0, "estado": "cancelado"},
    {"pedido_id": "P005", "cliente": "Lucía", "importe": 150.0, "estado": "completado"},
]


# 2. FILTRAR PEDIDOS COMPLETADOS

# Nos quedamos únicamente con los pedidos completados
pedidos_completados = list(
    filter(
        lambda pedido: pedido["estado"] == "completado",
        pedidos
    )
)


# 3. CALCULAR IMPORTE CON IVA

# Creamos nuevos diccionarios con el importe final
pedidos_con_iva = list(
    map(
        lambda pedido: {
            "pedido_id": pedido["pedido_id"],
            "cliente": pedido["cliente"],
            "importe_final": round(pedido["importe"] * 1.21, 2)
        },
        pedidos_completados
    )
)


# 4. CALCULAR FACTURACIÓN TOTAL

# Sumamos todos los importes finales
facturacion_total = reduce(
    lambda acumulador, pedido: acumulador + pedido["importe_final"],
    pedidos_con_iva,
    0
)


# 5. CLASIFICAR LOS IMPORTES

# Devuelve Alto si el importe es >= 200 y Normal en caso contrario
clasificar_importe = lambda importe: "Alto" if importe >= 200 else "Normal"

# Aplicamos la clasificación a cada pedido
clasificaciones = list(
    map(
        lambda pedido: clasificar_importe(pedido["importe_final"]),
        pedidos_con_iva
    )
)


# 6. MOSTRAR LOS RESULTADOS

print("--- PEDIDOS COMPLETADOS ---")
print(pedidos_completados)

print("\n--- PEDIDOS CON IVA ---")
print(pedidos_con_iva)

print("\n--- CLASIFICACIONES ---")
print(clasificaciones)

print("\n--- FACTURACIÓN TOTAL ---")
print(f"{facturacion_total:.2f} €")
