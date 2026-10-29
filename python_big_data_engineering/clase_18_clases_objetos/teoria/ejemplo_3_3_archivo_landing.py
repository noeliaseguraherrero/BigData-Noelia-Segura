# Ejemplo 3.3 · Atributos calculados en el constructor

# Clase con 2 parámetros obligatorios y 4 atributos calculados
class ArchivoLanding:
    def __init__(self, ruta, tamano_bytes):
        # Atributos que vienen de los parámetros
        self.ruta = ruta
        self.tamano_bytes = tamano_bytes
        # Nombre: última parte de la ruta tras la última /
        self.nombre = ruta.split("/")[-1]
        # Extensión: se calcula desde nombre, por eso va después
        self.extension = self.nombre.split(".")[-1].lower()
        # Tamaño en MB redondeado a 2 decimales
        self.tamano_mb = round(tamano_bytes / (1024 * 1024), 2)
        # True si supera 100 MB (depende de tamano_mb, por eso va después)
        self.es_grande = self.tamano_mb > 100

# Creamos el archivo (los _ en el número solo ayudan a leerlo)
archivo = ArchivoLanding("/landing/ventas/2026/10/ventas_tienda_07.CSV", 157_286_400)

# Mostramos los atributos calculados
print(archivo.nombre)
print(archivo.extension)
print(archivo.tamano_mb)
print(archivo.es_grande)
