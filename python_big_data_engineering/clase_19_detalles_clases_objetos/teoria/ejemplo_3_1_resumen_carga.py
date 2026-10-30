# Ejemplo 3.1 · Sumar y comparar resúmenes de carga

class ResumenCarga:
    # Constructor con valores por defecto
    def __init__(self, filas=0, rechazadas=0, megas=0.0):
        self.filas = filas
        self.rechazadas = rechazadas
        self.megas = megas

    # resumen + otro: devuelve un resumen NUEVO con las sumas
    def __add__(self, otro):
        return ResumenCarga(self.filas + otro.filas,
                            self.rechazadas + otro.rechazadas,
                            round(self.megas + otro.megas, 2))

    # resumen - otro: devuelve un resumen NUEVO con las diferencias
    def __sub__(self, otro):
        return ResumenCarga(self.filas - otro.filas,
                            self.rechazadas - otro.rechazadas,
                            round(self.megas - otro.megas, 2))

    # resumen * número: multiplica cada indicador por el factor
    def __mul__(self, factor):
        return ResumenCarga(self.filas * factor,
                            self.rechazadas * factor,
                            round(self.megas * factor, 2))

    # Texto legible para print (:, añade separador de miles)
    def __str__(self):
        return f"filas={self.filas:,} rechazadas={self.rechazadas} megas={self.megas}"

# Resúmenes de los dos días
lunes = ResumenCarga(120_000, 35, 48.6)
martes = ResumenCarga(98_500, 12, 40.15)

# Operaciones con operadores (Python llama a __add__, __sub__ y __mul__)
semana = lunes + martes
diferencia = lunes - martes
proyeccion_mes = martes * 30

# Mostramos los resultados
print("Total     :", semana)
print("Diferencia:", diferencia)
print("Proyección:", proyeccion_mes)

# Llamar directamente a __add__ da lo mismo que usar +
print("Equivale a:", lunes.__add__(martes))
