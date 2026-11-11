class Climatizador:
    TEMP_MIN = 18
    TEMP_MAX = 27

    def __init__(self, sala, consigna_inicial):
        self.sala = sala
        self._historial = []
        consigna_valida = self._limitar(consigna_inicial)
        self.__consigna = consigna_valida
        self._historial.append(consigna_valida)

    def _limitar(self, valor):
        if valor < Climatizador.TEMP_MIN:
            return Climatizador.TEMP_MIN
        if valor > Climatizador.TEMP_MAX:
            return Climatizador.TEMP_MAX
        return valor

    def consigna(self):
        return self.__consigna

    def ajustar(self, grados):
        nueva_consigna = self._limitar(self.__consigna + grados)
        self.__consigna = nueva_consigna
        self._historial.append(nueva_consigna)
        return self.__consigna

    def __str__(self):
        cambios = len(self._historial) - 1
        return f"Sala {self.sala} · {self.__consigna} °C · {cambios} cambios"

sala_a = Climatizador("A", 22)
sala_b = Climatizador("B", 31)
print(sala_a.ajustar(-3), sala_a.ajustar(-4), sala_a.ajustar(6))
print(sala_a)
print(sala_b)
print(sala_a._historial)
print(vars(sala_b))
print(hasattr(sala_a, "__consigna"), hasattr(sala_a, "_Climatizador__consigna"))