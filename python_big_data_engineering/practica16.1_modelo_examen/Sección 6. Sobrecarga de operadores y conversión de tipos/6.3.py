# Un restaurante recibe los precios de su carta como texto, con coma decimal y el símbolo del euro, por ejemplo `"12,50 €"`.

# 1. Crea una clase `Precio` que guarde el valor en euros como número decimal.
# 2. Añade un **método estático** `desde_texto(texto)` que reciba un texto como `"7,25 €"` y devuelva un objeto `Precio`.
# 3. Haz que:
#     - `float(precio)` devuelva el valor en euros;
#     - `bool(precio)` devuelva `False` si el precio es 0 (plato gratuito) y `True` en caso contrario;
#     - `str(precio)` muestre el formato `7.25 €`, con 2 decimales.


class Precio:

    # Inicializamos el precio con su valor en euros
    def __init__(self, valor):
        self.valor = valor

    # Método estático para convertir un texto en un objeto Precio
    @staticmethod
    def desde_texto(texto):

        # Quitamos los espacios y el símbolo del euro
        texto = texto.replace("€", "").strip()

        # Cambiamos la coma decimal por un punto
        texto = texto.replace(",", ".")

        # Convertimos el texto a número decimal
        valor = float(texto)

        # Devolvemos un nuevo objeto Precio
        return Precio(valor)

    # Permitimos convertir el objeto a float
    def __float__(self):
        return float(self.valor)

    # Indicamos si el precio tiene un valor distinto de cero
    def __bool__(self):
        return self.valor != 0

    # Definimos cómo se muestra el precio como texto
    def __str__(self):
        return f"{self.valor:.2f} €"


# Creamos una lista con los precios originales como textos
carta = ["12,50 €", "0,00 €", "7,25 €", "18,00 €"]

# Convertimos cada texto en un objeto Precio
precios = [Precio.desde_texto(t) for t in carta]

# Mostramos los precios convertidos a números decimales
print([float(p) for p in precios])

# Sumamos todos los precios
print("Total carta:", sum(float(p) for p in precios))

# Contamos cuántos precios son cero
print("Platos gratuitos:", len([p for p in precios if not p]))

# Mostramos el tercer precio
print(precios[2])
