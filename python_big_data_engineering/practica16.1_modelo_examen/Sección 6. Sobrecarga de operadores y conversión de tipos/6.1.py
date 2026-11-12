# Crea una clase `Importe` que guarde una `cantidad` en euros. Haz que funcionen estas operaciones:

# - `+` entre dos importes, que devuelve un **nuevo** `Importe`;
# - `==` y `<`, que comparan las cantidades;
# - `str()`, que muestra el importe con 2 decimales y el símbolo `€`;
# - `float()`, que devuelve la cantidad como número decimal.

# Operación	Método especial
# a + b	__add__()
# a == b	__eq__()
# a < b	__lt__()
# str(a)	__str__()
# float(a)	__float__()
# len(a)	__len__()
# "texto" in a	__contains__()
# a += b	__iadd__()


class Importe:

    # Inicializamos el importe con una cantidad en euros
    def __init__(self, cantidad):
        self.cantidad = cantidad

    # Sobrecargamos el operador +
    def __add__(self, otro):
        # Creamos y devolvemos un nuevo objeto Importe
        return Importe(self.cantidad + otro.cantidad)

    # Sobrecargamos el operador ==
    def __eq__(self, otro):
        # Comparamos las cantidades de los dos importes
        return self.cantidad == otro.cantidad

    # Sobrecargamos el operador <
    def __lt__(self, otro):
        # Comprobamos si este importe es menor que el otro
        return self.cantidad < otro.cantidad

    # Definimos cómo se muestra el importe como texto
    def __str__(self):
        return f"{self.cantidad:.2f} €"

    # Permitimos convertir el objeto a float
    def __float__(self):
        return float(self.cantidad)


# Creamos tres importes
a = Importe(19.99)
b = Importe(5.01)
c = Importe(25)

# Sumamos dos importes
total = a + b

# Mostramos el resultado de las operaciones
print(total)
print(total == c)
print(a < b)
print(float(a) * 2)
