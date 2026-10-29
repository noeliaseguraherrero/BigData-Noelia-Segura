# Ejemplo 3.1 · Fuentes de datos de una plataforma

# Clase con constructor que recibe 3 parámetros obligatorios
class FuenteDatos:
    def __init__(self, nombre, tipo, ubicacion):
        # Guardamos cada parámetro como atributo del objeto
        self.nombre = nombre
        self.tipo = tipo
        self.ubicacion = ubicacion

# Creamos las dos fuentes pasando los valores al constructor
crm = FuenteDatos("crm_clientes", "api", "https://api.crm.empresa.com/v2")
erp = FuenteDatos("erp_facturas", "fichero", "/landing/erp/facturas/")

# Mostramos los atributos de cada fuente separados por |
print(crm.nombre, "|", crm.tipo, "|", crm.ubicacion)
print(erp.nombre, "|", erp.tipo, "|", erp.ubicacion)

# Todos los atributos de erp en forma de diccionario
print(vars(erp))
