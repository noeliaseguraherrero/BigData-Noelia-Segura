# Ejemplo 6.1 · Conversiones entre tipos nativos

# Números y textos
print(int("250"))           # texto a entero
print(float("19.99"))       # texto a decimal
print(int(9.99))            # int trunca: quita los decimales
print(round(9.99))          # round redondea
print(str(2026))            # número a texto

# Booleanos: lo vacío es False; "0" es un texto no vacío, así que es True
print(bool(0), bool(""), bool("0"), bool([]))

# Colecciones
print(list("CSV"))                                             # texto a lista de caracteres
print(tuple(["id", "fecha"]))                                  # lista a tupla
print(set(["madrid", "sevilla", "madrid"]) == {"madrid", "sevilla"})   # set quita duplicados
print(dict([("csv", 12), ("json", 3)]))                        # lista de pares a diccionario
print(list({"csv": 12, "json": 3}))                            # diccionario a lista de claves

# Texto hexadecimal (base 16) a entero
print(int("0x1F", 16))
