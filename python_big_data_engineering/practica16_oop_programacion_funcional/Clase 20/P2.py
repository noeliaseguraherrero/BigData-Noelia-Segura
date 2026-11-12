# PARTE A - SUPERCLASE

class DispositivoIoT:

    # Constructor de la clase principal
    def __init__(self, device_id, nombre, ubicacion, valor, unidad):

        # Atributos comunes a todos los dispositivos
        self.device_id = device_id
        self.nombre = nombre
        self.ubicacion = ubicacion
        self.valor = valor
        self.unidad = unidad

    # Método para mostrar la información común
    def mostrar_informacion(self):

        print("ID:", self.device_id)
        print("Nombre:", self.nombre)
        print("Ubicación:", self.ubicacion)
        print("Valor:", self.valor, self.unidad)


# PARTE B - SUBCLASE SENSOR DE HUMEDAD

class SensorHumedad(DispositivoIoT):

    def __init__(self, device_id, nombre, ubicacion, valor, unidad,
                 profundidad, calibracion):

        # Inicializamos los atributos heredados
        super().__init__(device_id, nombre, ubicacion, valor, unidad)

        # Atributos específicos del sensor de humedad
        self.profundidad = profundidad
        self.calibracion = calibracion

    # Sobrescribimos el método de la clase padre
    def mostrar_informacion(self):

        # Mostramos los atributos comunes
        super().mostrar_informacion()

        # Mostramos los atributos propios
        print("Profundidad:", self.profundidad, "cm")
        print("Calibración:", self.calibracion)


# SUBCLASE SENSOR DE TEMPERATURA

class SensorTemperatura(DispositivoIoT):

    def __init__(self, device_id, nombre, ubicacion, valor, unidad,
                 altitud, precision):

        # Inicializamos los atributos heredados
        super().__init__(device_id, nombre, ubicacion, valor, unidad)

        # Atributos específicos del sensor de temperatura
        self.altitud = altitud
        self.precision = precision

    # Sobrescribimos el método de la clase padre
    def mostrar_informacion(self):

        # Mostramos los atributos comunes
        super().mostrar_informacion()

        # Mostramos los atributos propios
        print("Altitud:", self.altitud, "m")
        print("Precisión:", self.precision, "°C")


# SUBCLASE SENSOR DE VIENTO

class SensorViento(DispositivoIoT):

    def __init__(self, device_id, nombre, ubicacion, valor, unidad,
                 orientacion, velocidad_maxima):

        # Inicializamos los atributos heredados
        super().__init__(device_id, nombre, ubicacion, valor, unidad)

        # Atributos específicos del sensor de viento
        self.orientacion = orientacion
        self.velocidad_maxima = velocidad_maxima

    # Sobrescribimos el método de la clase padre
    def mostrar_informacion(self):

        # Mostramos los atributos comunes
        super().mostrar_informacion()

        # Mostramos los atributos propios
        print("Orientación:", self.orientacion)
        print("Velocidad máxima:", self.velocidad_maxima, "km/h")


# SUBCLASE SENSOR DE TANQUE

class SensorTanque(DispositivoIoT):

    def __init__(self, device_id, nombre, ubicacion, valor, unidad,
                 capacidad, nivel_bateria):

        # Inicializamos los atributos heredados
        super().__init__(device_id, nombre, ubicacion, valor, unidad)

        # Atributos específicos del sensor de tanque
        self.capacidad = capacidad
        self.nivel_bateria = nivel_bateria

    # Sobrescribimos el método de la clase padre
    def mostrar_informacion(self):

        # Mostramos los atributos comunes
        super().mostrar_informacion()

        # Mostramos los atributos propios
        print("Capacidad:", self.capacidad, "litros")
        print("Nivel de batería:", self.nivel_bateria, "%")


# PARTE D.1 - CREACIÓN DE LOS OCHO OBJETOS

# Dos sensores de humedad
sensor1 = SensorHumedad(
    "DEV001", "Sensor de suelo", "Parcela A",
    45, "%", 30, "Automática"
)

sensor2 = SensorHumedad(
    "DEV005", "Sensor de humedad 2", "Parcela D",
    60, "%", 50, "Manual"
)


# Dos sensores de temperatura
sensor3 = SensorTemperatura(
    "DEV002", "Sensor ambiental", "Parcela B",
    26, "°C", 650, 0.5
)

sensor4 = SensorTemperatura(
    "DEV006", "Sensor térmico", "Parcela E",
    30, "°C", 800, 0.3
)


# Dos sensores de viento
sensor5 = SensorViento(
    "DEV003", "Anemómetro", "Parcela C",
    18, "km/h", "Norte", 80
)

sensor6 = SensorViento(
    "DEV007", "Anemómetro 2", "Parcela F",
    25, "km/h", "Sur", 100
)


# Dos sensores de tanque
sensor7 = SensorTanque(
    "DEV004", "Tanque principal", "Parcela A",
    75, "%", 5000, 90
)

sensor8 = SensorTanque(
    "DEV008", "Tanque secundario", "Parcela G",
    50, "%", 3000, 75
)


# PARTE D.2 - LISTA DE DISPOSITIVOS

# Guardamos los ocho objetos en una misma lista
dispositivos = [
    sensor1,
    sensor2,
    sensor3,
    sensor4,
    sensor5,
    sensor6,
    sensor7,
    sensor8
]


# PARTE D.3 Y D.4 - MOSTRAR E IDENTIFICAR

# Recorremos todos los dispositivos
for dispositivo in dispositivos:

    # Mostramos la información del dispositivo
    dispositivo.mostrar_informacion()

    # Identificamos el tipo de dispositivo mediante isinstance()
    if isinstance(dispositivo, SensorHumedad):
        print("Categoría: Sensor de humedad")

    elif isinstance(dispositivo, SensorTemperatura):
        print("Categoría: Sensor de temperatura")

    elif isinstance(dispositivo, SensorViento):
        print("Categoría: Sensor de viento")

    elif isinstance(dispositivo, SensorTanque):
        print("Categoría: Sensor de tanque")

    print("-" * 40)


# PARTE D.5 - COMPROBAR LOS ATRIBUTOS CON vars()

# Recorremos todos los dispositivos
for dispositivo in dispositivos:

    # Mostramos el tipo de dispositivo
    print("Tipo de dispositivo:", type(dispositivo).__name__)

    # Mostramos los atributos que tiene cada objeto
    print("Atributos:", vars(dispositivo))

    print("-" * 40)
