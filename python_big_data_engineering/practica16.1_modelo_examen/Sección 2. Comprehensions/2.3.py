# En un formulario de clientes, las ciudades se escribieron de forma poco cuidada:

# Con **una set comprehension**, obtén las ciudades distintas, sin espacios sobrantes y con solo la primera letra en mayúscula. Muestra el resultado ordenado alfabéticamente y el número de ciudades distintas.

ciudades = ["Madrid", " madrid", "SEVILLA", "Valencia ", "sevilla", "Bilbao", "MADRID"]

# strip(): Elimina los espacios sobrantes al principio y al final de una cadena.
# capitalize(): Convierte la primera letra en mayúscula y el resto en minúsculas.
# sorted(): Ordena los elementos y devuelve una lista nueva.
ciudades_limpias = {ciudad.strip().capitalize() for ciudad in ciudades}
resultado = sorted(ciudades_limpias)

print(resultado)
print("Ciudades distintas:", len(ciudades_limpias))