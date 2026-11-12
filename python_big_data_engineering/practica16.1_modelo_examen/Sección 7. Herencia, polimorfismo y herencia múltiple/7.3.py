# 1. Crea una clase `EquipoOficina` con un atributo `modelo` y un método `encender()` que muestre `"<modelo>: encendido"`.
# 2. Crea dos clases que hereden de `EquipoOficina`:
#     - `Impresora`, con un método `imprimir(documento)` que muestre `"Imprimiendo <documento>"`;
#     - `Escaner`, con un método `escanear(documento)` que muestre `"Escaneando <documento>"`.
# 3. Crea una clase `Multifuncion` que herede de `Impresora` **y** de `Escaner`, con un método `fotocopiar(documento)` que reutilice los dos anteriores.
# 4. Además, cada clase debe sobrescribir un método `descripcion()` que use `super()`, para que en un objeto `Multifuncion` se obtenga la descripción completa.


# CLASE BASE
class EquipoOficina:

    # Inicializamos el modelo
    def __init__(self, modelo):
        self.modelo = modelo

    # Encendemos el equipo
    def encender(self):
        print(f"{self.modelo}: encendido")

    # Devolvemos la descripción básica
    def descripcion(self):
        return "Equipo de oficina"


# CLASE HIJA: IMPRESORA
class Impresora(EquipoOficina):

    # Imprimimos un documento
    def imprimir(self, documento):
        print(f"Imprimiendo {documento}")

    # Ampliamos la descripción
    def descripcion(self):
        return super().descripcion() + " + Impresora"


# CLASE HIJA: ESCANER
class Escaner(EquipoOficina):

    # Escaneamos un documento
    def escanear(self, documento):
        print(f"Escaneando {documento}")

    # Ampliamos la descripción
    def descripcion(self):
        return super().descripcion() + " + Escáner"


# CLASE CON HERENCIA MÚLTIPLE
class Multifuncion(Impresora, Escaner):

    # Utilizamos los métodos de imprimir y escanear
    def fotocopiar(self, documento):
        self.escanear(documento)
        self.imprimir(documento)

    # Ampliamos la descripción
    def descripcion(self):
        return super().descripcion() + " + Multifunción"


# Creamos una impresora multifunción
equipo = Multifuncion("OfiPro 300")

# Encendemos el equipo
equipo.encender()

# Fotocopiamos un documento
equipo.fotocopiar("contrato.pdf")

# Mostramos la descripción completa
print(equipo.descripcion())

# Mostramos el orden de resolución de métodos
print([clase.__name__ for clase in Multifuncion.__mro__])
