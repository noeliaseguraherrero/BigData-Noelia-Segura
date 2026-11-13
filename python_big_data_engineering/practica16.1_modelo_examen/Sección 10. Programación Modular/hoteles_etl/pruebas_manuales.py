# Importamos las funciones que queremos probar.
from etl.transformacion import parsear, es_valida, a_reserva


# Caso 1: reserva con datos correctos.
print(
    es_valida(
        parsear("R010,Eva Lara,costa azul,general,2,95.00,confirmada")
    )
)


# Caso 2: precio con coma decimal.
print(
    es_valida(
        parsear("R011,Eva Lara,costa azul,general,2,95,50,confirmada")
    )
)


# Caso 3: número de noches vacío.
print(
    es_valida(
        parsear("R012,Eva Lara,costa azul,general,,95.00,confirmada")
    )
)


# Caso 4: conversión de los campos en un objeto Reserva.
reserva = a_reserva(
    parsear("R013, Eva Lara ,COSTA AZUL,Socio,2,100.00,confirmada")
)

# Mostramos el importe total de la reserva.
print(reserva.importe_total)


# R011:
# En el notebook original, los campos se separaban por comas
# sin comprobar que hubiera exactamente siete columnas.
# Por eso, "95,50" se interpretaba como dos campos:
# precio_noche = 95 y estado = 50.
# El último campo "confirmada" quedaba desplazado.
# Como el notebook solo convertía los campos 4 y 5,
# la reserva podía pasar la validación y sumarse con un
# precio equivocado de 95 € en vez de 95,50 €.