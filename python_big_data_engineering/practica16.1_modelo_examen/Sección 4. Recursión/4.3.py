# Un palíndromo es una palabra que se lee igual al derecho y al revés. Escribe una función recursiva `es_palindromo(texto)` que devuelva `True` o `False`.
# Pista: compara el primer y el último carácter y, si coinciden, vuelve a llamar a la función con el texto sin esos dos caracteres.


def es_palindromo(texto):

    # Caso base
    if len(texto) <= 1:
        return True

    # Si el primer y último carácter son diferentes
    if texto[0] != texto[-1]:
        return False # Si son diferentes, sabemos que la palabra no es un palíndromo.

    # Caso recursivo
    return es_palindromo(texto[1:-1]) # Pero si coinciden, eliminamos ambos extremos y volvemos a llamar a la función.


print(es_palindromo("reconocer"))
print(es_palindromo("radar"))
print(es_palindromo("python"))
