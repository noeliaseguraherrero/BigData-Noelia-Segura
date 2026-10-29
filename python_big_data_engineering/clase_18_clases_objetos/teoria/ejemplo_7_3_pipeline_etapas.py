# Ejemplo 7.3 · Composición: un pipeline formado por etapas

class Etapa:
    # Constructor: nombre, duración y estado inicial sin ejecutar
    def __init__(self, nombre, duracion_seg):
        self.nombre = nombre
        self.duracion_seg = duracion_seg
        self.ejecutada = False

    # Marca la etapa como ejecutada y devuelve el texto
    def ejecutar(self):
        self.ejecutada = True
        return f"  OK  {self.nombre} ({self.duracion_seg}s)"

class Pipeline:
    # Constructor: nombre y lista vacía de etapas
    def __init__(self, nombre):
        self.nombre = nombre
        self.etapas = []

    # Añade un objeto Etapa a la lista
    def agregar_etapa(self, etapa):
        self.etapas.append(etapa)

    # Suma la duración de todas las etapas
    def duracion_total(self):
        return sum([etapa.duracion_seg for etapa in self.etapas])

    # Ejecuta cada etapa en orden usando su propio método ejecutar()
    def ejecutar(self):
        print(f"Pipeline '{self.nombre}' ({len(self.etapas)} etapas)")
        for etapa in self.etapas:
            print(etapa.ejecutar())
        print(f"Duración total: {self.duracion_total()}s")

# Creamos el pipeline y le añadimos las etapas en orden
pipeline = Pipeline("ventas_nocturno")
pipeline.agregar_etapa(Etapa("extraer_ficheros_tiendas", 120))
pipeline.agregar_etapa(Etapa("validar_esquema", 35))
pipeline.agregar_etapa(Etapa("deduplicar_tickets", 48))
pipeline.agregar_etapa(Etapa("publicar_zona_curated", 60))

# Estado antes de ejecutar
print([etapa.ejecutada for etapa in pipeline.etapas])

# Ejecutamos el pipeline
pipeline.ejecutar()

# Estado después de ejecutar
print([etapa.ejecutada for etapa in pipeline.etapas])
