# Un almacén prepara envíos en los que unas cajas pueden ir **dentro de otras cajas**. Cada caja se representa con una lista y cada artículo con un número que indica su peso en kilos:

# En este envío hay una caja exterior con un artículo de 2 kg, una caja con dos artículos, una caja que contiene otra caja, una caja vacía y un artículo de 6 kg.

# 1. Escribe una función recursiva `peso_total(caja)` que devuelva los kilos que pesa todo el contenido.
# 2. Escribe una función recursiva `contar_articulos(caja)` que devuelva cuántos artículos hay en total. Las cajas no cuentan como artículos.

# Pista: usa `isinstance(elemento, list)` para saber si un elemento es una caja. En este ejercicio **sí puedes usar un `for`** para recorrer el contenido de cada caja, porque las cajas interiores se tratan con la llamada recursiva.

envio = [2, [3, 1], [[4, 5], 2], [], 6]


def peso_total(caja):

    # Caso base
    if not caja:
        return 0

    total = 0

    # Recorrer los elementos de la caja
    for elemento in caja:

        # Si encontramos una caja interior, volvemos a llamar a peso_total() para calcular todo su contenido.
        if isinstance(elemento, list):
            total += peso_total(elemento)

        # Si encontramos un artículo; Como es un número, simplemente sumamos su peso.
        else:
            total += elemento

    return total

print(f"Peso total: {peso_total(envio)} kg")


def contar_articulos(caja):

    # Caso base; Si la caja está vacía, no contiene artículos.
    if not caja:
        return 0

    contador = 0

    # Recorrer los elementos de la caja
    for elemento in caja:

        # Si encontramos otra caja; Volvemos a llamar a la función para contar los artículos de esa caja interior.
        if isinstance(elemento, list):
            contador += contar_articulos(elemento)

        # Si encontramos un artículo: Sumamos 1 porque hemos encontrado un artículo.
        else:
            contador += 1

    return contador

print("Número de artículos:", contar_articulos(envio))