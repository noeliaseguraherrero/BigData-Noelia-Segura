# Escribe una función recursiva `suma_digitos(n)` que reciba un número entero positivo y devuelva la suma de sus cifras.
# Pista: `n % 10` da la última cifra y `n // 10` quita la última cifra.

def suma_digitos(n):

    # Caso base
    if n == 0:
        return 0

    # Caso recursivo
    return (n % 10) + suma_digitos(n // 10)

print(suma_digitos(4528))
print(suma_digitos(7))