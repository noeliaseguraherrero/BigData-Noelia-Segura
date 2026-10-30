# Ejemplo 4.3 · Los atributos de los objetos nativos

# Función que comprueba si una ruta es un CSV
def validar_fichero(ruta):
    return ruta.endswith(".csv")

# dir() lista los atributos y métodos; con in comprobamos si existe uno
print("__add__" in dir(55))
print("__abs__" in dir(-5.67))
print("__call__" in dir(validar_fichero))
print("upper" in dir("texto"))

# Llamadas explícitas a los métodos especiales
print((55).__add__(45))                             # igual que 55 + 45
print((-5.67).__abs__())                            # igual que abs(-5.67)
print("ventas".__len__())                           # igual que len("ventas")
print(validar_fichero.__call__("ventas_07.csv"))    # igual que validar_fichero(...)
print(validar_fichero.__name__)                     # nombre de la función

# globals() es un diccionario con los nombres globales del programa
funcion = globals()["validar_fichero"]
print(funcion("clientes.json"))
