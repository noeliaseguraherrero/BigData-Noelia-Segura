class FranjaHoraria:
    def __init__(self, inicio_str, fin_str):
        # Guarda la hora original en texto para su uso en __str__
        self.inicio_str = inicio_str
        self.fin_str = fin_str
        # Convierte las cadenas "HH:MM" a minutos absolutos desde las 00:00
        self.__inicio_min = self._a_minutos(inicio_str)
        self.__fin_min = self._a_minutos(fin_str)

    def _a_minutos(self, texto):
        # Convierte "HH:MM" separando horas y minutos
        horas, mins = texto.split(":")
        return int(horas) * 60 + int(mins)

    def __len__(self):
        # Duración total de la franja horaria expresada en minutos
        return self.__fin_min - self.__inicio_min

    def __contains__(self, hora_str):
        # Comprueba si una hora "HH:MM" está dentro del rango [inicio, fin)
        minutos = self._a_minutos(hora_str)
        return self.__inicio_min <= minutos < self.__fin_min

    def solapa(self, otra):
        # Dos franjas se solapan si el inicio de una es menor que el fin de la otra y viceversa
        return self.__inicio_min < otra.__fin_min and otra.__inicio_min < self.__fin_min

    def __lt__(self, otra):
        # Permite comparar franjas por su hora de inicio
        return self.__inicio_min < otra.__inicio_min

    def __str__(self):
        # Muestra el intervalo horaria completo "HH:MM-HH:MM"
        return f"{self.inicio_str}-{self.fin_str}"


class Sala:
    def __init__(self, nombre, capacidad):
        # Identificador de la sala y capacidad máxima de personas
        self.nombre = nombre
        self.capacidad = capacidad
        # Lista privada de tuplas: (franja, responsable, asistentes)
        self.__reservas = []

    def reservar(self, inicio, fin, responsable, asistentes):
        # 1. Comprueba si los asistentes sobrepasan la capacidad máxima
        if asistentes > self.capacidad:
            return "RECHAZADA: aforo"

        nueva_franja = FranjaHoraria(inicio, fin)

        # 2. Comprueba si la nueva franja solapa con alguna de las ya guardadas
        for franja, resp, _ in self.__reservas:
            if nueva_franja.solapa(franja):
                return f"RECHAZADA: solapa con {franja} ({resp})"

        # 3. Si todo está correcto, registra la nueva reserva
        self.__reservas.append((nueva_franja, responsable, asistentes))
        return f"OK {nueva_franja}"

    def ocupada_a(self, hora):
        # Busca si hay una reserva activa a la hora consultada y devuelve el responsable
        for franja, responsable, _ in self.__reservas:
            if hora in franja:
                return responsable
        return None

    def ocupacion(self, jornada_min=600):
        # Calcula los minutos totales ocupados y obtiene el porcentaje respecto a la jornada
        minutos_reservados = sum(len(franja) for franja, _, _ in self.__reservas)
        return round((minutos_reservados / jornada_min) * 100, 1)

    def agenda(self):
        # Ordena las reservas cronológicamente según la hora de inicio de su franja
        # Extrae y devuelve únicamente la posición r[0], que es el objeto FranjaHoraria (franja).
        reservas_ordenadas = sorted(self.__reservas, key=lambda r: r[0])
        # Genera el texto con una línea por cada reserva
        lineas = [f"{franja} · {resp} ({asist} pers.)" for franja, resp, asist in reservas_ordenadas]
        return "\n".join(lineas)
        # se encarga de unir todas las cadenas de texto que hay dentro de una lista en un único texto largo, colocando un salto de línea (\n) entre cada una de ellas.

sala = Sala("Atlas", 8)
print(sala.reservar("10:00", "11:30", "Ana", 6))
print(sala.reservar("09:00", "10:00", "Luis", 4))
print(sala.reservar("11:00", "12:00", "Marta", 5))
print(sala.reservar("12:00", "12:45", "Iker", 12))
print(sala.reservar("15:15", "16:00", "Iker", 7))
print(sala.agenda())
print(sala.ocupada_a("10:59"), sala.ocupada_a("11:30"), sala.ocupada_a("15:15"))
print("Ocupación:", sala.ocupacion(), "%")
f = FranjaHoraria("08:45", "09:20")
print(f, len(f), "09:20" in f)