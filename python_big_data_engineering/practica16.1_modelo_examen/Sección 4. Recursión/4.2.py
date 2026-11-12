# Escribe una función recursiva total_gastos(gastos) que sume todos los valores de una lista. Usa la idea: el total es el primer elemento más el total del resto de la lista. El caso base es la lista vacía.

def total_gastos(gastos):
    
    # Caso base
    if len(gastos) == 0:
        return 0

    # Caso recursivo
    return gastos[0] + total_gastos(gastos[1:])# Esto devuelve una nueva lista que contiene todos los elementos excepto el primero.



print(total_gastos([12.5, 30, 7.5, 50]))
print(total_gastos([]))