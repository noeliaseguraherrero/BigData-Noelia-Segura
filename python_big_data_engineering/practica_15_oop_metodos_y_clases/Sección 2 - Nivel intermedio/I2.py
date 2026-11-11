class CuotaEquipo:
    # Atributo de clase: cuenta peticiones rechazadas globalmente entre todos los equipos
    peticiones_rechazadas = 0

    def __init__(self, equipo, limite_tokens):
        # Nombre del equipo (ej. "Marketing")
        self.equipo = equipo
        # Límite máximo de tokens asignados al mes
        self.limite_tokens = limite_tokens
        # Lista privada de tuplas: (caso_uso, tokens)
        self.__consumos = []

    def consumido(self):
        # Suma la cantidad de tokens consumidos en todas las peticiones
        return sum(tokens for _, tokens in self.__consumos)

    def restante(self):
        # Calcula cuánto crédito en tokens le queda disponible al equipo
        return self.limite_tokens - self.consumido()

    def registrar(self, caso_uso, tokens):
        # Si el token entra en la cuota restante lo aceptamos
        if tokens <= self.restante():
            self.__consumos.append((caso_uso, tokens))
            return True
        else:
            # Si supera el tope restante, se rechaza e incrementa el contador global
            CuotaEquipo.peticiones_rechazadas += 1
            return False

    def porcentaje(self):
        # Calcula el porcentaje gastado redondeado a 1 decimal
        porcentaje_val = (self.consumido() / self.limite_tokens) * 100
        return round(porcentaje_val, 1)

    def top_caso_uso(self):
        # Si no hay consumos registrados, devuelve None
        if not self.__consumos:
            return None
        # Acumula los tokens gastados agrupando por caso de uso
        totales_por_caso = {}
        for caso, tokens in self.__consumos:
            # busca en el diccionario. Como aún no existe esa clave, devuelve 0. Si ya existe coge su valor actual y suma los nuevos tokens
            totales_por_caso[caso] = totales_por_caso.get(caso, 0) + tokens
        # Devuelve el caso de uso que acumula la mayor suma de tokens
        return max(totales_por_caso, key=totales_por_caso.get)
        # Al añadir key=totales_por_caso.get, le dices a Python:
            # "No compares los nombres (las claves). Compara los valores asociados a cada nombre en el diccionario".

    def __bool__(self):
        # Retorna True mientras el equipo conserve al menos 1 token disponible
        return self.restante() > 0

    def __lt__(self, otro):
        # Compara dos objetos CuotaEquipo fijándose en su porcentaje consumido
        return self.porcentaje() < otro.porcentaje()

    def __str__(self):
        # Ajusta el nombre a un ancho fijo de 10 caracteres alineado a la izquierda
        nombre_formateado = f"{self.equipo:<10}"
        # Calcula el número de bloques '#' (cada 10% consumido es un '#', redondeado hacia abajo)
        num_almohadillas = int(self.porcentaje() // 10)
        # Completa con puntos hasta llegar a los 10 caracteres de la barra
        num_puntos = 10 - num_almohadillas
        barra = f"[{'#' * num_almohadillas}{'.' * num_puntos}]"
        # Formatea el porcentaje a 1 decimal
        porcentaje_str = f"{self.porcentaje():.1f} %"
        return f"{nombre_formateado} {barra} {porcentaje_str}"

marketing = CuotaEquipo("Marketing", 50_000)
legal = CuotaEquipo("Legal", 20_000)
soporte = CuotaEquipo("Soporte", 80_000)

marketing.registrar("copys campaña", 18_000)
marketing.registrar("traducciones", 9_000)
marketing.registrar("copys campaña", 5_000)
legal.registrar("resumen contratos", 15_000)
print(legal.registrar("resumen contratos", 6_000))
print(legal.registrar("cláusulas", 5_000))
soporte.registrar("respuestas tickets", 12_000)

panel = sorted([marketing, legal, soporte])
panel.reverse()
for cuota in panel:
    print(cuota)
print("Restante Legal:", legal.restante(), "| ¿Puede seguir?", bool(legal))
print("Top Marketing:", marketing.top_caso_uso())
print("Rechazadas en total:", CuotaEquipo.peticiones_rechazadas)
print(CuotaEquipo("I+D", 10_000).top_caso_uso())