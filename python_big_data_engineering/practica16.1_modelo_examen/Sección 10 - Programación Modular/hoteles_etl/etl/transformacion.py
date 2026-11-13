# Importamos la clase Reserva.
from .modelos import Reserva

# Importamos la constante que identifica las reservas anuladas.
from .config import ESTADO_ANULADA


# Convierte una línea de texto CSV en una lista de campos.
def parsear(linea):

    # Separamos por comas y eliminamos espacios.
    campos = [campo.strip() for campo in linea.split(",")]

    return campos


# Comprueba si los campos de una reserva son válidos.
def es_valida(campos):

    # Una reserva debe tener exactamente 7 campos.
    if len(campos) != 7:
        return False

    try:
        # Comprobamos que las noches se puedan convertir a entero.
        int(campos[4])

        # Comprobamos que el precio se pueda convertir a decimal.
        float(campos[5])

        # Comprobamos que los campos obligatorios no estén vacíos.
        if not all(campos):
            return False

        return True

    # Si alguna conversión falla, los datos no son válidos.
    except ValueError:
        return False


# Convierte una lista de campos válidos en un objeto Reserva.
def a_reserva(campos):

    return Reserva(
        id_reserva=campos[0],
        cliente=campos[1].title(),
        hotel=campos[2].title(),
        tipo=campos[3].lower(),
        noches=int(campos[4]),
        precio_noche=float(campos[5]),
        estado=campos[6].lower()
    )


# Ejecuta todo el proceso de transformación.
def transformar(lineas):

    # Utilizamos map() para convertir las líneas en listas de campos.
    campos_parseados = list(map(parsear, lineas))

    # Utilizamos filter() y lambda para quedarnos con los campos válidos.
    campos_validos = list(
        filter(lambda campos: es_valida(campos), campos_parseados)
    )

    # Guardamos los identificadores de las reservas con errores.
    errores = [
        campos[0] if campos else "SIN_ID"
        for campos in campos_parseados
        if not es_valida(campos)
    ]

    # Convertimos los campos válidos en objetos Reserva.
    reservas = list(map(a_reserva, campos_validos))

    # Obtenemos los identificadores de las reservas anuladas.
    anuladas = [
        reserva.id_reserva
        for reserva in reservas
        if reserva.estado == ESTADO_ANULADA
    ]

    # Filtramos las reservas para quedarnos únicamente con las activas.
    reservas_activas = list(
        filter(
            lambda reserva: reserva.estado != ESTADO_ANULADA,
            reservas
        )
    )

    # Devolvemos las tres listas necesarias.
    return reservas_activas, errores, anuladas