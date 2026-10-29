# Ejemplo 6.2 · Eventos de log con formato homogéneo

class EventoLog:
    # Constructor: guarda los cuatro datos del evento
    def __init__(self, timestamp, nivel, servicio, mensaje):
        self.timestamp = timestamp
        self.nivel = nivel
        self.servicio = servicio
        self.mensaje = mensaje

    # Línea de log con nivel (5) y servicio (12) en columnas fijas
    def __str__(self):
        return f"{self.timestamp} [{self.nivel:<5}] {self.servicio:<12} | {self.mensaje}"

    # Representación resumida para el desarrollador
    def __repr__(self):
        return f"EventoLog('{self.timestamp}', '{self.nivel}', '{self.servicio}')"

# Lista con los cuatro eventos
eventos = [
    EventoLog("2026-10-26 02:00:01", "INFO", "ingesta", "Inicio de carga de ventas"),
    EventoLog("2026-10-26 02:03:47", "WARN", "ingesta", "Fichero tienda_12 llega vacío"),
    EventoLog("2026-10-26 02:05:10", "ERROR", "transform", "Columna 'importe' con texto no numérico"),
    EventoLog("2026-10-26 02:09:33", "INFO", "carga", "Lote publicado en zona curated"),
]

# Mostramos cada evento (usa __str__)
for evento in eventos:
    print(evento)

# Filtramos solo los eventos de nivel ERROR
errores = [e for e in eventos if e.nivel == "ERROR"]

# Mostramos la lista (cada elemento usa __repr__)
print(errores)
