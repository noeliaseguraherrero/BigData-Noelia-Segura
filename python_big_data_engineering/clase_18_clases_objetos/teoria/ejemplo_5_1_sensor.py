# Ejemplo 5.1 · Constante compartida y contador de objetos

class Sensor:
    # Atributos de clase: compartidos por todos los sensores
    unidad = "°C"
    total_sensores = 0

    # Constructor: atributos de instancia y suma 1 al contador de la clase
    def __init__(self, codigo, ubicacion):
        self.codigo = codigo
        self.ubicacion = ubicacion
        Sensor.total_sensores += 1

    # Devuelve un texto con la lectura del sensor
    def describir(self, valor):
        return f"{self.codigo} ({self.ubicacion}): {valor} {self.unidad}"

# Creamos tres sensores (el contador sube a 3)
s1 = Sensor("TMP-01", "Cámara frigorífica A")
s2 = Sensor("TMP-02", "Cámara frigorífica B")
s3 = Sensor("TMP-03", "Muelle de carga")

# Descripciones con una lectura
print(s1.describir(-18.4))
print(s3.describir(12.1))

# Contador accedido desde la clase
print("Sensores registrados:", Sensor.total_sensores)

# Contador accedido desde un objeto (lo busca en la clase)
print(s2.total_sensores)
