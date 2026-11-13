def leer_lineas(texto):

    # Separamos el texto en líneas.
    lineas = texto.strip().split("\n")

    # Eliminamos la primera línea, que contiene los nombres
    # de las columnas del CSV.
    return lineas[1:]