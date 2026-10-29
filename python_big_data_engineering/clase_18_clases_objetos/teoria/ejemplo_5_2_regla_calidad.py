# Ejemplo 5.2 · Un objeto puede «tapar» el atributo de clase

class ReglaCalidad:
    # Atributo de clase: umbral por defecto para todas las reglas
    umbral_nulos = 0.05

    # Constructor: guarda la columna
    def __init__(self, columna):
        self.columna = columna

    # Calcula el porcentaje de nulos y lo compara con el umbral
    def evaluar(self, nulos, total):
        ratio = nulos / total
        resultado = "OK" if ratio <= self.umbral_nulos else "FALLO"
        # :.1% muestra como porcentaje con 1 decimal, :.0% sin decimales
        return f"{self.columna}: {ratio:.1%} nulos (umbral {self.umbral_nulos:.0%}) -> {resultado}"

# Creamos las dos reglas
r_email = ReglaCalidad("email")
r_telefono = ReglaCalidad("telefono")

# Umbral propio solo para r_telefono (tapa el de la clase)
r_telefono.umbral_nulos = 0.20

# Evaluamos las dos reglas
print(r_email.evaluar(80, 1000))
print(r_telefono.evaluar(150, 1000))

# Atributos propios de cada objeto
print(vars(r_email))
print(vars(r_telefono))

# Cambiamos el umbral en la clase
ReglaCalidad.umbral_nulos = 0.10

# Volvemos a evaluar: solo cambia r_email
print(r_email.evaluar(80, 1000))
print(r_telefono.evaluar(150, 1000))
