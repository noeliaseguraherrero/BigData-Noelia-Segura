# Ejemplo 3.4 · Operadores ya sobrecargados en los tipos nativos

# + hace cosas distintas según el tipo
print(10 + 20)                    # int: suma
print("data" + "_" + "lake")      # str: concatena
print([1, 2] + [3, 4])            # list: une
print((2026, 10) + (29,))         # tuple: une

# * repite textos y listas
print("-" * 20)
print([0] * 5)

# Llamadas explícitas a los métodos especiales que hay detrás
print(int.__add__(10, 20))
print(str.__add__("data", "_lake"))
print(list.__mul__([0], 5))

# ERROR: str no tiene __sub__, no se pueden restar textos (TypeError)
print("ventas" - "s")
