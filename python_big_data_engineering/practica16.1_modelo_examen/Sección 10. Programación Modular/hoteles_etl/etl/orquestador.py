# Importamos las funciones necesarias de cada módulo.
from .extraccion import leer_lineas
from .transformacion import transformar
from .carga import InformeHoteles


# Ejecuta el proceso ETL completo.
def ejecutar_pipeline(texto):

    # E: extraemos las líneas del texto CSV.
    lineas = leer_lineas(texto)

    # Guardamos el número de reservas leídas.
    leidas = len(lineas)

    # T: limpiamos, validamos y transformamos las reservas.
    reservas, errores, anuladas = transformar(lineas)

    # L: creamos el informe y cargamos las reservas válidas.
    informe = InformeHoteles()
    informe.cargar(reservas)

    # Devolvemos todos los resultados en un diccionario.
    return {
        "leidas": leidas,
        "errores": errores,
        "anuladas": anuladas,
        "informe": informe
    }