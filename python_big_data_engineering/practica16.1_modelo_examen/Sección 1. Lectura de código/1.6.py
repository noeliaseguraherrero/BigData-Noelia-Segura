class Tarjeta:
    def __init__(self):
        self.titular = "Ana"
        self._saldo = 500
        self.__pin = 1234

t = Tarjeta()
print(t.titular)        # Línea A
print(t._saldo)         # Línea B
print(t._Tarjeta__pin)  # Línea C
print(t.__pin)          # Línea D

# Ana, 500, None, 1234
# Fallé: Ana, 500, 1234 (Funciona porque estamos utilizando el nombre transformado), Produce un error porque Python no encuentra un atributo llamado exactamente __pin en el objeto