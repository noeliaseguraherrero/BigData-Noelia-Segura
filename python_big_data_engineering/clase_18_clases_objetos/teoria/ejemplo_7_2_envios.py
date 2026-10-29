# Ejemplo 7.2 · Procesar una lista de objetos

class Envio:
    # Constructor: guarda los cuatro datos del envío
    def __init__(self, id_envio, destino, peso_kg, entregado):
        self.id_envio = id_envio
        self.destino = destino
        self.peso_kg = peso_kg
        self.entregado = entregado

    # Representación del envío (se usa al imprimir listas)
    def __repr__(self):
        return f"Envio({self.id_envio}, {self.destino}, {self.peso_kg} kg)"

# Función fuera de la clase: devuelve el peso de un envío
def obtener_peso(envio):
    return envio.peso_kg

# Lista con los cinco envíos
envios = [
    Envio("E-01", "Madrid", 2.5, True),
    Envio("E-02", "Sevilla", 14.0, False),
    Envio("E-03", "Madrid", 0.8, True),
    Envio("E-04", "Bilbao", 7.2, False),
    Envio("E-05", "Sevilla", 3.1, True),
]

# 1. Suma de todos los pesos
peso_total = sum([e.peso_kg for e in envios])

# 2. Ids de los envíos no entregados
pendientes = [e.id_envio for e in envios if not e.entregado]

# 3. Cuántos envíos hay por destino
# get(destino, 0) devuelve el contador actual, o 0 si aún no existe
envios_por_destino = {}
for e in envios:
    envios_por_destino[e.destino] = envios_por_destino.get(e.destino, 0) + 1

# 4. Ordenamos por peso de mayor a menor y cogemos los 2 primeros
mas_pesados = sorted(envios, key=obtener_peso, reverse=True)[:2]

# Mostramos los indicadores
print("Peso total:", round(peso_total, 2), "kg")
print("Pendientes:", pendientes)
print("Envíos por destino:", envios_por_destino)
print("Los 2 más pesados:", mas_pesados)
