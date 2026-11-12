# Una persona ahorra dinero en una cuenta que da un **2 % de interés al año**. Escribe dos funciones que calculen el dinero que tendrá tras `n` años, partiendo de un capital inicial:

# - `ahorro_iterativo(capital, anios)`, con un bucle;
# - `ahorro_recursivo(capital, anios)`, sin bucles.

# Redondea el resultado a 2 decimales al mostrarlo.

# Para calcular el 2 % de una cantidad, multiplicamos por 1.02(al aumentar).

def ahorro_iterativo(capital, anios):

    for i in range(anios): # Necesitamos repetir el cálculo tantas veces como años hayan pasado.
        capital = capital * 1.02 # Cada iteración actualiza el capital.

    return capital


def ahorro_recursivo(capital, anios):

    # Caso base: ¿Cuándo debemos dejar de aplicar intereses? Cuando ya no quedan años.
    if anios == 0:
        return capital

    # Caso recursivo:
        # Si todavía quedan años, debemos:
            # 1. Aplicar el interés al capital.
            # 2. Restar un año.
            # 3. Volver a llamar a la función.
    return ahorro_recursivo(capital * 1.02, anios - 1) 
        # necesitamos actualizar el capital aplicándole el interés del 2 %.
        # «Ya he calculado el dinero correspondiente a un año. Ahora quiero que la función vuelva a calcular el ahorro con el nuevo capital y con un año menos por delante».


print(round(ahorro_iterativo(1000, 5), 2))
print(round(ahorro_recursivo(1000, 5), 2))