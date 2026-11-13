# Importamos las constantes de configuración.
from .config import DESCUENTO_SOCIO, TASA_TURISTICA, TIPO_SOCIO


class Reserva:

    # Constructor: inicializa los atributos de una reserva.
    def __init__(self, id_reserva, cliente, hotel, tipo,
                 noches, precio_noche, estado):

        self.id_reserva = id_reserva
        self.cliente = cliente
        self.hotel = hotel
        self.tipo = tipo
        self.noches = noches
        self.precio_noche = precio_noche
        self.estado = estado

    # Property: permite consultar si el cliente es socio.
    # Se calcula a partir del atributo tipo.
    @property
    def es_socio(self):
        return self.tipo == TIPO_SOCIO

    # Property: calcula el importe total de la reserva.
    # No almacenamos el importe como atributo.
    @property
    def importe_total(self):

        # Calculamos el precio base: noches por precio por noche.
        base = self.noches * self.precio_noche

        # Si el cliente es socio, aplicamos el descuento.
        if self.es_socio:
            base = base * DESCUENTO_SOCIO

        # Sumamos la tasa turística, que no tiene descuento.
        total = base + (TASA_TURISTICA * self.noches)

        # Devolvemos el importe redondeado a dos decimales.
        return round(total, 2)

    # Representación del objeto cuando utilizamos repr().
    def __repr__(self):

        return (
            f"Reserva({self.id_reserva}, "
            f"{self.cliente}, {self.hotel}, "
            f"{self.noches} noches, "
            f"{self.importe_total} €)"
        )