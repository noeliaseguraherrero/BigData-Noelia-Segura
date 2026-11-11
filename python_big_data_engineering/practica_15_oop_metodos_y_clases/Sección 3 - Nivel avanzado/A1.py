class Etapa:
    # Tipos válidos de etapas
    TIPOS = ("transformar", "filtrar")

    def __init__(self, nombre, funcion, tipo="transformar"):
        # Nombre identificativo de la etapa
        self.nombre = nombre
        # Función que procesa los registros
        self.funcion = funcion
        # Tipo de etapa: "transformar" o "filtrar"
        self.tipo = tipo

    def aplicar(self, registros):
        # Lista donde guardaremos los registros resultantes de esta etapa
        resultado = []
        for reg in registros:
            if self.tipo == "transformar":
                # Creamos una copia para no alterar los datos originales de entrada
                reg_copia = dict(reg)
                resultado.append(self.funcion(reg_copia))
            elif self.tipo == "filtrar":
                # Si la función devuelve True, conservamos el registro
                if self.funcion(reg):
                    resultado.append(reg)
        return resultado

    def __repr__(self):
        # Representación técnica de la etapa
        return f"Etapa({self.nombre}, {self.tipo})"


class Pipeline:
    def __init__(self, nombre):
        # Nombre del pipeline
        self.nombre = nombre
        # Lista privada para almacenar las etapas
        self.__etapas = []
        # Lista privada para registrar las métricas: (nombre_etapa, entrada, salida)
        self.__metricas = []

    def __iadd__(self, etapa):
        # Valida que sea de clase Etapa usando type(etapa).__name__
        if type(etapa).__name__ == "Etapa":
            self.__etapas.append(etapa)
        return self

    def __len__(self):
        # Devuelve el número de etapas configuradas
        return len(self.__etapas)

    def ejecutar(self, registros):
        # Cada ejecución reinicia las métricas registradas
        self.__metricas = []
        actuales = registros

        # Procesamos la lista paso a paso en cada etapa
        for etapa in self.__etapas:
            num_entrada = len(actuales)
            actuales = etapa.aplicar(actuales)
            num_salida = len(actuales)
            # Guardamos la tupla de control de registros procesados
            self.__metricas.append((etapa.nombre, num_entrada, num_salida))

        return actuales

    def informe(self):
        # Construye el informe en texto formateado
        lineas = [f"Informe de {self.nombre}"]
        descartados_total = 0

        for nombre, entrada, salida in self.__metricas:
            descartados = entrada - salida
            descartados_total += descartados
            # Formateo de espacios para alinear columnas correctamente
            lineas.append(f"  {nombre:<20} {entrada:>2} → {salida:>3}  (-{descartados})")

        lineas.append(f"  Descartados en total: {descartados_total}")
        return "\n".join(lineas)

    def __str__(self):
        # Cadena que une los nombres de las etapas con flechas '→'
        nombres_etapas = " → ".join(e.nombre for e in self.__etapas)
        return f"Pipeline {self.nombre}: {nombres_etapas}"

def limpiar_tienda(r):
    r["tienda"] = r["tienda"].strip().upper()
    return r

def es_completado(r):
    return r["estado"] == "completado"

def con_iva(r):
    r["importe_iva"] = round(r["importe"] * 1.21, 2)
    return r

def es_grande(r):
    return r["importe_iva"] >= 50

ventas = [
    {"id": 1, "tienda": " mad-01", "estado": "completado", "importe": 120.0},
    {"id": 2, "tienda": "bcn-02 ", "estado": "cancelado", "importe": 80.0},
    {"id": 3, "tienda": "mad-01", "estado": "completado", "importe": 35.5},
    {"id": 4, "tienda": " vlc-03 ", "estado": "completado", "importe": 41.4},
    {"id": 5, "tienda": "bcn-02", "estado": "devuelto", "importe": 15.0},
    {"id": 6, "tienda": "vlc-03", "estado": "completado", "importe": 260.0},
]

p = Pipeline("ventas_diarias")
p += Etapa("limpiar_tienda", limpiar_tienda)
p += Etapa("solo_completados", es_completado, "filtrar")
p += Etapa("importe_con_iva", con_iva)
p += Etapa("solo_grandes", es_grande, "filtrar")
p += "esto no es una etapa"
print(p, "|", len(p), "etapas")
resultado = p.ejecutar(ventas)
for r in resultado:
    print(r)
print(p.informe())
print(ventas[0])
print(type(limpiar_tienda).__name__, Etapa("x", con_iva))