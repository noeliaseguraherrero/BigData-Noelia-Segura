# Crea una clase `ListaReproduccion` con un atributo `nombre` y una lista interna de canciones. Haz que funcionen estas operaciones:

# - `len(lista)`, que devuelve el número de canciones;
# - `"titulo" in lista`, que indica si una canción está en la lista;
# - `lista += "titulo"`, que añade una canción y devuelve la propia lista;
# - `str(lista)`, que muestra un texto como `Viaje (3 canciones)`.


class ListaReproduccion:

    # Inicializamos la lista con su nombre y una lista vacía de canciones
    def __init__(self, nombre):
        self.nombre = nombre
        self.canciones = []

    # Indicamos cuántas canciones tiene la lista
    def __len__(self):
        return len(self.canciones)

    # Comprobamos si una canción está dentro de la lista
    def __contains__(self, titulo):
        return titulo in self.canciones

    # Permitimos añadir canciones utilizando el operador +=
    def __iadd__(self, titulo):
        self.canciones.append(titulo)

        # Devolvemos la propia lista de reproducción
        return self

    # Definimos cómo se muestra la lista como texto
    def __str__(self):
        return f"{self.nombre} ({len(self)} canciones)"


# Creamos una lista de reproducción
viaje = ListaReproduccion("Viaje")

# Añadimos canciones utilizando el operador +=
viaje += "Canción A"
viaje += "Canción B"
viaje += "Canción C"

# Mostramos la lista de reproducción
print(viaje)

# Consultamos el número de canciones
print(len(viaje))

# Comprobamos si existen determinadas canciones
print("Canción B" in viaje)
print("Canción Z" in viaje)
