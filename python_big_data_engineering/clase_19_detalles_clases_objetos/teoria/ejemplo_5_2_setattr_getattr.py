# Ejemplo 5.2 · Convertir una línea de CSV en un objeto

# Clase vacía: los atributos se crean a partir del CSV
class Registro:
    pass

# Cabecera y línea del CSV
cabecera = "id_pedido,cliente,importe,canal"
linea = "PED-9001,C-188,149.90,web"

# Separamos por comas en dos listas
columnas = cabecera.split(",")
valores = linea.split(",")

# Creamos un atributo por cada columna con setattr
r = Registro()
for i in range(len(columnas)):
    setattr(r, columnas[i], valores[i])

print(vars(r))

# Leer atributos con getattr
print(getattr(r, "cliente"))
print(getattr(r, "descuento", "sin descuento"))   # no existe: devuelve el valor por defecto

# Modificar: importe de texto a float
setattr(r, "importe", float(r.importe))

# Eliminar el atributo canal
delattr(r, "canal")

# Estado final
print(vars(r))
print(hasattr(r, "canal"))
