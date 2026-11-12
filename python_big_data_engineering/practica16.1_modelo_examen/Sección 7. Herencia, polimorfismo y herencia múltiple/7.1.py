# Una autopista cobra peajes distintos según el tipo de vehículo.

# 1. Crea una superclase `Vehiculo` con los atributos `matricula` y `kilometros`, y un método `peaje()` que devuelva 0.10 € por kilómetro.
# 2. Crea estas subclases, que **sobrescriben** `peaje()`:
#     - `Moto`: paga la mitad que un vehículo normal;
#     - `Camion`: tiene un atributo adicional `ejes` y paga lo mismo que un vehículo normal **más 2 € por cada eje**. Usa `super()` tanto en el constructor como en `peaje()`.
# 3. Crea una lista con un `Vehiculo`, una `Moto` y un `Camion` y recórrela con **un único bucle**, mostrando la matrícula y el peaje redondeado a 2 decimales.
# 4. Muestra el total recaudado.


# CLASE PADRE
class Vehiculo:

    # Inicializamos la matrícula y los kilómetros
    def __init__(self, matricula, kilometros):
        self.matricula = matricula
        self.kilometros = kilometros

    # Calculamos el peaje normal
    def peaje(self):
        return self.kilometros * 0.10


# CLASE HIJA: MOTO
class Moto(Vehiculo):

    # La moto paga la mitad del peaje normal
    def peaje(self):
        return super().peaje() / 2


# CLASE HIJA: CAMION
class Camion(Vehiculo):

    # Inicializamos los atributos del camión
    def __init__(self, matricula, kilometros, ejes):
        super().__init__(matricula, kilometros)
        self.ejes = ejes

    # El camión paga el peaje normal más 2 € por eje
    def peaje(self):
        return super().peaje() + (self.ejes * 2)


# Creamos una lista con distintos tipos de vehículos
vehiculos = [
    Vehiculo("1234-ABC", 100),
    Moto("5678-DEF", 100),
    Camion("9012-GHI", 100, 4),
]

# Calculamos el total recaudado
total = 0

# Recorremos todos los vehículos
for vehiculo in vehiculos:
    importe = vehiculo.peaje()

    # Mostramos la matrícula y el importe
    print(f"{vehiculo.matricula} → {importe:.2f} €")

    # Acumulamos el dinero
    total += importe

# Mostramos el total
print(f"Total recaudado: {total:.2f} €")
