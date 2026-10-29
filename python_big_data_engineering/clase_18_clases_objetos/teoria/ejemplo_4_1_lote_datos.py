# Ejemplo 4.1 · Lote de registros con métodos de consulta

class LoteDatos:
    # Constructor: guarda el id y crea una lista vacía propia de cada lote
    def __init__(self, id_lote):
        self.id_lote = id_lote
        self.registros = []

    # Método que añade un registro (diccionario) a la lista
    def agregar(self, registro):
        self.registros.append(registro)

    # Método que devuelve cuántos registros hay
    def total_registros(self):
        return len(self.registros)

    # Método que suma el campo "importe" de todos los registros
    def importe_total(self):
        total = 0
        for registro in self.registros:
            total += registro["importe"]
        return round(total, 2)

# Creamos el lote
lote = LoteDatos("L-2026-10-26-01")

# Añadimos los registros con el método agregar
lote.agregar({"ticket": "T1", "importe": 23.50})
lote.agregar({"ticket": "T2", "importe": 8.75})
lote.agregar({"ticket": "T3", "importe": 112.00})

# Mostramos el id, el número de registros y el importe total
print(lote.id_lote)
print(lote.total_registros())
print(lote.importe_total())

# Llamada desde la clase pasando el objeto: lote ocupa el lugar de self
print(LoteDatos.total_registros(lote))
