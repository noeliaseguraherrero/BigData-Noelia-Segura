
# PARTE A. CLASES Y HERENCIA

# Clase padre

class Envio:

    def __init__(self, envio_id, destino, peso):
        self.envio_id = envio_id
        self.destino = destino
        self.peso = peso

    # Devuelve el coste base
    def calcular_coste(self):
        return self.peso * 2

    # Devuelve la información del envío como texto
    def mostrar_informacion(self):
        return f"Envío {self.envio_id} - Destino: {self.destino} - Peso: {self.peso} kg"


# Clase hija: envío nacional

class EnvioNacional(Envio):

    def calcular_coste(self):
        coste_base = super().calcular_coste()
        return coste_base + 3


# Clase hija: envío internacional

class EnvioInternacional(Envio):

    def calcular_coste(self):
        coste_base = super().calcular_coste()
        return coste_base + 15


# Clase hija: envío urgente

class EnvioUrgente(Envio):

    def calcular_coste(self):
        coste_base = super().calcular_coste()
        return coste_base * 1.5


# PARTE B. CREAR OBJETOS Y POLIMORFISMO

envios = [
    EnvioNacional("E01", "Madrid", 2),
    EnvioInternacional("E02", "París", 3),
    EnvioUrgente("E03", "Sevilla", 4),
    EnvioNacional("E04", "Valencia", 5),
    EnvioInternacional("E05", "Roma", 1),
    EnvioUrgente("E06", "Bilbao", 2),
    EnvioNacional("E07", "Málaga", 1)
]

# Recorremos los envíos y calculamos su coste
for envio in envios:
    print(f"{envio.envio_id}: {envio.calcular_coste()} €")


# PARTE C. COMPREHENSIONS

# C.1. List comprehension: envíos con coste >= 12 €

envios_caros = [
    envio.envio_id
    for envio in envios
    if envio.calcular_coste() >= 12
]


# C.2. Set comprehension: tipos de envío

tipos_envio = {
    type(envio).__name__
    for envio in envios
}


# C.3. Dictionary comprehension: costes por envío

costes_por_envio = {
    envio.envio_id: envio.calcular_coste()
    for envio in envios
}


# PARTE D. PROGRAMACIÓN FUNCIONAL

# D.1. Recibe una función y un valor, y ejecuta la función

def aplicar_operacion(funcion, valor):
    return funcion(valor)


# Redondea un importe a dos decimales

def redondear_euros(importe):
    return round(importe, 2)


# D.2. Función que devuelve otra función (closure)

def crear_descuento(porcentaje):

    def aplicar_descuento(importe):
        return importe * (1 - porcentaje / 100)

    return aplicar_descuento


# Creamos una función que aplica un descuento del 10 %
descontar_10 = crear_descuento(10)


# D.3. Dictionary comprehension con descuento

costes_con_descuento = {
    envio.envio_id: aplicar_operacion(
        redondear_euros,
        aplicar_operacion(descontar_10, envio.calcular_coste())
    )
    for envio in envios
    if envio.calcular_coste() >= 12
}


# PARTE E. INFORME FINAL

print("\n--- COSTES DE LOS ENVÍOS ---")

for envio in envios:
    print(f"{envio.envio_id}: {envio.calcular_coste()} €")


print("\n--- ENVÍOS CAROS ---")
print(envios_caros)


print("\n--- TIPOS DE ENVÍO ---")
print(sorted(tipos_envio))


print("\n--- COSTES POR ENVÍO ---")
print(costes_por_envio)


print("\n--- COSTES CON DESCUENTO ---")
print(costes_con_descuento)
