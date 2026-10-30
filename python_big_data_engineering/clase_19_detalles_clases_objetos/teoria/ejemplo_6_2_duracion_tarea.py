# Ejemplo 6.2 · Duración de una tarea: de texto a objeto y de objeto a número

class DuracionTarea:
    # Texto "hh:mm:ss" a objeto: guarda el total en segundos (privado)
    def __init__(self, texto="00:00:00"):
        horas, minutos, segundos = texto.split(":")
        self.__segundos = int(horas) * 3600 + int(minutos) * 60 + int(segundos)

    # int(obj): segundos totales
    def __int__(self):
        return self.__segundos

    # float(obj): horas con 2 decimales
    def __float__(self):
        return round(self.__segundos / 3600, 2)

    # bool(obj) y if obj: True si dura más de 0 segundos
    def __bool__(self):
        return self.__segundos > 0

    # str(obj): minutos y segundos
    def __str__(self):
        return f"{self.__segundos // 60} min {self.__segundos % 60} s"

# Creamos las tres duraciones (la última usa el valor por defecto)
extraccion = DuracionTarea("00:12:40")
transformacion = DuracionTarea("01:05:00")
sin_ejecutar = DuracionTarea()

# Conversiones a tipos nativos
print(int(extraccion))
print(float(transformacion))
print(str(extraccion))
print(bool(transformacion), bool(sin_ejecutar))

# Total: convertimos cada duración a int y sumamos
total_segundos = sum([int(d) for d in [extraccion, transformacion, sin_ejecutar]])
print(total_segundos)

# El if usa __bool__
if not sin_ejecutar:
    print("Hay tareas que no han llegado a ejecutarse")
