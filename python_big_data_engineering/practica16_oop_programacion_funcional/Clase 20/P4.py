
# CLASE PADRE

class ArchivoDatos:

    def __init__(self, nombre, tamano):
        self.nombre = nombre
        self.tamano = tamano

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Tamaño: {self.tamano} MB")

    def procesar(self):
        print("Procesando archivo de datos...")


# CLASE HIJA: CSV

class ArchivoCSV(ArchivoDatos):

    def procesar(self):
        print(f"Procesando archivo CSV: {self.nombre}")
        print("Leyendo filas y columnas del archivo...")


# CLASE HIJA: JSON

class ArchivoJSON(ArchivoDatos):

    def procesar(self):
        print(f"Procesando archivo JSON: {self.nombre}")
        print("Interpretando la estructura de datos JSON...")


# CLASE HIJA: TXT

class ArchivoTXT(ArchivoDatos):

    def procesar(self):
        print(f"Procesando archivo TXT: {self.nombre}")
        print("Leyendo el contenido de texto...")


# CREAR LOS OBJETOS

archivo1 = ArchivoCSV("ventas.csv", 15)
archivo2 = ArchivoJSON("sensores.json", 8)
archivo3 = ArchivoTXT("logs.txt", 25)


# FUNCIÓN DE PROCESAMIENTO CON DUCK TYPING

def ejecutar_procesamiento(archivo):

    archivo.mostrar_informacion()
    archivo.procesar()

    print("--------------------------")


# CREAR UNA LISTA CON LOS ARCHIVOS

archivos = [archivo1, archivo2, archivo3]


# RECORRER LA LISTA Y PROCESAR LOS ARCHIVOS

for archivo in archivos:
    ejecutar_procesamiento(archivo)


# AÑADIR UN NUEVO FORMATO: XML

class ArchivoXML(ArchivoDatos):

    def procesar(self):
        print(f"Procesando archivo XML: {self.nombre}")
        print("Analizando etiquetas y atributos XML...")


# CREAR UN OBJETO XML

archivo4 = ArchivoXML("productos.xml", 3.2)


# AÑADIR XML A LA LISTA SIN MODIFICAR LA FUNCIÓN

archivos = [archivo1, archivo2, archivo3, archivo4]

for archivo in archivos:
    ejecutar_procesamiento(archivo)
