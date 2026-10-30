# Ejemplo 3.2 · Comparar versiones de un esquema de datos

class VersionEsquema:
    # Constructor: los tres números de la versión
    def __init__(self, mayor, menor, parche):
        self.mayor = mayor
        self.menor = menor
        self.parche = parche

    # ==: compara las tuplas (mayor, menor, parche)
    def __eq__(self, otra):
        return (self.mayor, self.menor, self.parche) == (otra.mayor, otra.menor, otra.parche)

    # <: las tuplas se comparan elemento a elemento
    def __lt__(self, otra):
        return (self.mayor, self.menor, self.parche) < (otra.mayor, otra.menor, otra.parche)

    # >
    def __gt__(self, otra):
        return (self.mayor, self.menor, self.parche) > (otra.mayor, otra.menor, otra.parche)

    # Representación con formato v2.10.0
    def __repr__(self):
        return f"v{self.mayor}.{self.menor}.{self.parche}"

# Versiones a comparar
productor = VersionEsquema(2, 10, 0)
consumidor = VersionEsquema(2, 9, 3)
copia = VersionEsquema(2, 10, 0)

print(productor == copia)        # True: mismos números (__eq__)
print(productor is copia)        # False: son objetos distintos
print(productor != consumidor)   # True: Python niega __eq__
print(consumidor < productor)    # True (__lt__)
print(productor > consumidor)    # True (__gt__)

# sorted usa < y max elige la mayor
historico = [VersionEsquema(1, 4, 2), VersionEsquema(2, 10, 0), VersionEsquema(2, 9, 3), VersionEsquema(1, 12, 0)]
print(sorted(historico))
print(max(historico))
