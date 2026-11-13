# Importamos csv para trabajar con archivos CSV.
import csv


class InformeHoteles:

    def __init__(self):

        # Lista donde almacenaremos las reservas.
        self.reservas = []

    # Carga las reservas recibidas en el informe.
    def cargar(self, reservas):

        self.reservas = list(reservas)

    # Permite utilizar len() para conocer el número de reservas.
    def __len__(self):

        return len(self.reservas)

    # Agrupa las noches y los ingresos de cada hotel.
    def por_hotel(self):

        # Diccionario donde guardaremos los resultados.
        resultados = {}

        # Recorremos todas las reservas.
        for reserva in self.reservas:

            hotel = reserva.hotel

            # Si el hotel todavía no existe, lo inicializamos.
            if hotel not in resultados:
                resultados[hotel] = [0, 0.0]

            # Sumamos las noches de la reserva.
            resultados[hotel][0] += reserva.noches

            # Sumamos el importe de la reserva.
            resultados[hotel][1] += reserva.importe_total

        # Redondeamos los ingresos y convertimos las listas en tuplas.
        resultados = {
            hotel: (noches, round(ingresos, 2))
            for hotel, (noches, ingresos) in resultados.items()
        }

        # Ordenamos los hoteles de mayor a menor ingreso.
        return dict(
            sorted(
                resultados.items(),
                key=lambda elemento: elemento[1][1],
                reverse=True
            )
        )

    # Calcula el total de noches y de ingresos de todos los hoteles.
    def total(self):

        noches_totales = sum(
            reserva.noches for reserva in self.reservas
        )

        ingresos_totales = round(
            sum(reserva.importe_total for reserva in self.reservas),
            2
        )

        return noches_totales, ingresos_totales


# Exporta el informe a un archivo CSV.
def exportar_csv(informe, ruta):

    # Obtenemos los datos agrupados por hotel.
    datos = informe.por_hotel()

    # Abrimos el archivo en modo escritura.
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:

        # Creamos el escritor CSV.
        escritor = csv.writer(archivo)

        # Escribimos la cabecera.
        escritor.writerow(["hotel", "noches", "ingresos"])

        # Escribimos una fila por cada hotel.
        for hotel, (noches, ingresos) in datos.items():

            escritor.writerow([hotel, noches, ingresos])