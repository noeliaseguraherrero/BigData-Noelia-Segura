class ConteoParcial:
    def __init__(self):
        # Diccionario privado para acumular {clave: valor}
        self.__conteos = {}

    def sumar(self, clave, valor):
        # Acumula el valor a la clave existente o inicia en 0 si no estaba
        self.__conteos[clave] = self.__conteos.get(clave, 0) + valor

    def get(self, clave):
        # Devuelve el valor acumulado o 0 si no existe la clave
        return self.__conteos.get(clave, 0)

    def __add__(self, otro):
        # Fusiona dos objetos ConteoParcial en uno nuevo sumando claves comunes
        if isinstance(otro, ConteoParcial):
            nuevo = ConteoParcial()
            # Copia y suma los elementos de la primera instancia
            for k, v in self.__conteos.items():
                nuevo.sumar(k, v)
            # Copia y suma los elementos de la segunda instancia
            for k, v in otro.__conteos.items():
                nuevo.sumar(k, v)
            return nuevo
        return NotImplemented

    def __len__(self):
        # Devuelve el número de claves únicas registradas
        return len(self.__conteos)

    def total(self):
        # Suma todos los valores acumulados en el diccionario
        return sum(self.__conteos.values())

    def top(self, n):
        # Convierte el diccionario a lista de tuplas (clave, valor)
        items = list(self.__conteos.items())
        # Ordena: 1º por valor descendente (-item[1]), 2º por clave alfabética (item[0])
        items_ordenados = sorted(items, key=lambda item: (-item[1], item[0]))
        return items_ordenados[:n]


class Particion:
    def __init__(self, id_particion, lineas):
        # Identificador del nodo/partición (ej. "p0")
        self.id_particion = id_particion
        # Lista de líneas de log raw asignadas a esta partición
        self.lineas = lineas

    def __len__(self):
        # Devuelve el número de líneas de log en la partición
        return len(self.lineas)

    def mapear(self, funcion_map):
        # Aplica la función map a cada línea y concatena los pares devueltos
        pares = []
        for linea in self.lineas:
            res = funcion_map(linea)
            if res:
                pares.extend(res)
        return pares


class TrabajoMapReduce:
    def __init__(self, nombre, funcion_map, usar_combinador=True):
        self.nombre = nombre
        self.funcion_map = funcion_map
        self.usar_combinador = usar_combinador
        # Lista privada de tuplas: (id_particion, lineas, pares_generados, pares_enviados)
        self.__estadisticas = []

    def ejecutar(self, particiones):
        # Reinicia el historial de estadísticas
        self.__estadisticas = []
        resultado_global = ConteoParcial()

        for p in particiones:
            # 1. Ejecutar función MAP en la partición
            pares = p.mapear(self.funcion_map)
            cant_lineas = len(p)
            cant_pares = len(pares)

            # 2. Agregación local en el nodo (Combiner)
            parcial_local = ConteoParcial()
            for k, v in pares:
                parcial_local.sumar(k, v)

            # 3. Determinar el tráfico de Shuffle según se use o no combinador
            if self.usar_combinador:
                cant_enviados = len(parcial_local)  # Número de claves agregadas únicas
            else:
                cant_enviados = cant_pares           # Todos los pares brutos sin agregar

            # Registrar la trazabilidad de esta partición
            self.__estadisticas.append((p.id_particion, cant_lineas, cant_pares, cant_enviados))

            # 4. Fusionar el parcial local con el total acumulado global (Reduce)
            resultado_global += parcial_local

        return resultado_global

    def estadisticas(self):
        # Genera el informe de ejecución
        modo = "con combinador" if self.usar_combinador else "sin combinador"
        lineas = [f"Trabajo {self.nombre} ({modo})"]
        total_enviados = 0

        for id_p, lin, par, env in self.__estadisticas:
            total_enviados += env
            lineas.append(f"  {id_p}: {lin} líneas → {par} pares → {env} enviados")

        lineas.append(f"  Shuffle total: {total_enviados} pares")
        return "\n".join(lineas)


# ------------------------------------------------------------------------------
# Funciones Map globales para procesar las líneas de log
# ------------------------------------------------------------------------------

def peticiones_por_pais(linea):
    partes = linea.split()
    if len(partes) != 5:
        return []
    pais = partes[1]
    return [(pais, 1)]


def bytes_ok_por_endpoint(linea):
    partes = linea.split()
    if len(partes) != 5:
        return []
    endpoint = partes[2]
    estado = partes[3]
    bytes_cnt = int(partes[4])
    if estado == "200":
        return [(endpoint, bytes_cnt)]
    return []


def errores_por_endpoint(linea):
    partes = linea.split()
    if len(partes) != 5:
        return []
    endpoint = partes[2]
    estado = int(partes[3])
    if estado >= 500:
        return [(endpoint, 1)]
    return []

particiones = [
    Particion("p0", ["10:01 ES /home 200 5120", "10:01 ES /checkout 200 830",
                     "10:02 FR /home 200 4980", "10:02 ES /home 500 0"]),
    Particion("p1", ["10:03 ES /search 200 2210", "10:03 PT /home 200 5003",
                     "linea corrupta", "10:04 ES /checkout 503 0", "10:04 FR /search 200 1990"]),
    Particion("p2", ["10:05 ES /home 200 5120", "10:05 ES /home 200 5120",
                     "10:06 ES /home 200 5120", "10:06 FR /checkout 500 0"]),
]

paises = TrabajoMapReduce("peticiones_por_pais", peticiones_por_pais)
resultado = paises.ejecutar(particiones)
print(paises.estadisticas())
print("Top 2:", resultado.top(2), "| Total:", resultado.total(), "| PT:", resultado.get("PT"), "| IT:", resultado.get("IT"))

sin_comb = TrabajoMapReduce("peticiones_por_pais", peticiones_por_pais, usar_combinador=False)
resultado_2 = sin_comb.ejecutar(particiones)
print(sin_comb.estadisticas())
print("Mismo resultado:", resultado_2.top(10) == resultado.top(10))

volumen = TrabajoMapReduce("bytes_ok", bytes_ok_por_endpoint).ejecutar(particiones)
print("Bytes OK:", volumen.top(3))
errores = TrabajoMapReduce("errores", errores_por_endpoint).ejecutar(particiones)
print("Errores:", errores.top(5), "| endpoints con error:", len(errores))