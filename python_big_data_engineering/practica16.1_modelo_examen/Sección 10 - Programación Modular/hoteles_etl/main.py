# Importamos las funciones y constantes desde el paquete etl.
from etl import ejecutar_pipeline, exportar_csv, FICHERO_SALIDA


# Datos originales recibidos en formato CSV.
datos = """id,cliente,hotel,tipo,noches,precio_noche,estado
R001, Carmen Vidal ,costa azul,socio,3,95.00,confirmada
R002,Andrés Molina,SIERRA NEVADA,general,2,120.00,anulada
R003,Lucía Ferrer,Costa Azul,general,5,95.00,confirmada
R004,Raúl Ortega,centro histórico,socio,,80.00,confirmada
R005,Nuria Campos,Sierra Nevada,general,4,120.00,check-out
R006,Tomás Reyes,centro histórico,general,1,8O.00,confirmada
R007,Irene Navarro,Centro Histórico,socio,2,80.00,confirmada
R008,Óscar Prieto,sierra nevada,socio,3,120.00,ANULADA
R009,Paula Serrano,Sierra Nevada,general,2,135.50,confirmada"""


# Muestra por pantalla los resultados del pipeline.
def mostrar_informe(resultado):

    # Mostramos el número de reservas leídas.
    print("Reservas leídas:", resultado["leidas"])

    # Mostramos las reservas que contienen errores.
    print("Reservas con errores:", resultado["errores"])

    # Mostramos las reservas anuladas.
    print("Reservas anuladas:", resultado["anuladas"])

    # Recuperamos el objeto InformeHoteles.
    informe = resultado["informe"]

    # Mostramos el número de reservas válidas.
    print("Reservas válidas:", len(informe))

    print("Informe de ingresos por hotel:")

    # Recorremos los hoteles ordenados por ingresos.
    for hotel, (noches, ingresos) in informe.por_hotel().items():

        # Calculamos el ingreso medio por noche.
        media = ingresos / noches

        # Mostramos los datos con el formato solicitado.
        print(
            f"  {hotel:<17}"
            f"{noches:>3} noches "
            f"{ingresos:>9.2f} €   "
            f"media/noche {media:>7.2f} €"
        )

    # Calculamos los totales generales.
    noches_totales, ingresos_totales = informe.total()

    # Mostramos la fila de totales.
    print(
        f"  {'TOTAL':<17}"
        f"{noches_totales:>3} noches "
        f"{ingresos_totales:>9.2f} €"
    )


# Función principal del programa.
def main():

    # Ejecutamos el proceso ETL completo.
    resultado = ejecutar_pipeline(datos)

    # Mostramos el informe por pantalla.
    mostrar_informe(resultado)

    # Exportamos el informe al fichero CSV.
    exportar_csv(resultado["informe"], FICHERO_SALIDA)

    print(f"Informe guardado en {FICHERO_SALIDA}")


# Esta condición permite ejecutar main() únicamente
# cuando ejecutamos directamente este archivo.
if __name__ == "__main__":
    main()