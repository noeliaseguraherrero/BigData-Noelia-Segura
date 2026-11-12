# Una plataforma de series ofrece varios tipos de suscripción.

# 1. Crea una superclase `Suscripcion` con `usuario` y `cuota_base`, y los métodos:
#     - `precio_mensual()`, que devuelve la cuota base;
#     - `ficha()`, que devuelve `"<usuario> (<tipo>): <precio> €"`. `<tipo>` es el nombre de la clase y `<precio>` se muestra con 2 decimales. Pista: `type(self).__name__`.
# 2. Crea estas subclases:
#     - `Familiar`: recibe además `perfiles_extra` y cuesta la cuota base más 3 € por cada perfil extra;
#     - `Anual`: tiene un 15 % de descuento sobre la cuota base;
#     - `ConAnuncios`: cuesta el 60 % de la cuota base.
# 3. Recorre la lista de suscripciones mostrando la ficha de cada una y calcula los ingresos mensuales totales con `sum()` y una comprehension.


# CLASE PADRE
class Suscripcion:

    # Inicializamos el usuario y la cuota base
    def __init__(self, usuario, cuota_base):
        self.usuario = usuario
        self.cuota_base = cuota_base

    # Devolvemos la cuota base
    def precio_mensual(self):
        return self.cuota_base

    # Devolvemos la ficha de la suscripción
    def ficha(self):
        tipo = type(self).__name__
        precio = self.precio_mensual()
        return f"{self.usuario} ({tipo}): {precio:.2f} €"


# CLASE HIJA: FAMILIAR
class Familiar(Suscripcion):

    # Inicializamos los atributos
    def __init__(self, usuario, cuota_base, perfiles_extra):
        super().__init__(usuario, cuota_base)
        self.perfiles_extra = perfiles_extra

    # Añadimos 3 € por cada perfil extra
    def precio_mensual(self):
        return self.cuota_base + (self.perfiles_extra * 3)


# CLASE HIJA: ANUAL
class Anual(Suscripcion):

    # Aplicamos un descuento del 15 %
    def precio_mensual(self):
        return self.cuota_base * 0.85


# CLASE HIJA: CON ANUNCIOS
class ConAnuncios(Suscripcion):

    # Aplicamos un precio del 60 % de la cuota base
    def precio_mensual(self):
        return self.cuota_base * 0.60


# Creamos las suscripciones
suscripciones = [
    Suscripcion("Carlos", 12),
    Familiar("Lucía", 12, 2),
    Anual("Sergio", 12),
    ConAnuncios("Nerea", 12),
]

# Mostramos la ficha de cada suscripción
for suscripcion in suscripciones:
    print(suscripcion.ficha())

# Calculamos los ingresos mensuales
ingresos = sum(
    suscripcion.precio_mensual()
    for suscripcion in suscripciones
)

print(f"Ingresos mensuales: {ingresos:.2f} €")
