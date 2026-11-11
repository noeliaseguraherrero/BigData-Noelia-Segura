class Tarea:
    def __init__(self, codigo, descripcion, duracion, dependencias=None):
        self.codigo = codigo
        self.descripcion = descripcion
        self.duracion = duracion
        # Evita el antipatrón de valores por defecto mutables (dependencias=[])
        self.dependencias = dependencias if dependencias is not None else []
        self.inicio = None
        self.fin = None

    def __repr__(self):
        return f"Tarea({self.codigo}, {self.duracion}d)"


class Proyecto:
    def __init__(self, nombre):
        self.nombre = nombre
        # Diccionario privado {codigo: Tarea}
        self.__tareas = {}

    def __iadd__(self, tarea):
        # Permite añadir tareas usando proyecto += tarea
        if isinstance(tarea, Tarea):
            self.__tareas[tarea.codigo] = tarea
        return self

    def __len__(self):
        return len(self.__tareas)

    def __contains__(self, codigo):
        return codigo in self.__tareas

    def dependencias_rotas(self):
        # Busca dependencias que apunten a códigos de tareas inexistentes
        rotas = []
        for t in self.__tareas.values():
            for dep in t.dependencias:
                if dep not in self.__tareas:
                    rotas.append(f"{t.codigo} → {dep}")
        return sorted(rotas)

    def orden_ejecucion(self):
        # Si existen dependencias rotas, no se puede calcular un orden válido
        if self.dependencias_rotas():
            return None

        orden = []
        pendientes = set(self.__tareas.keys())

        # Algoritmo de ordenación topológica
        while pendientes:
            listas = []
            for cod in pendientes:
                tarea = self.__tareas[cod]
                # Revisa si TODAS las dependencias de la tarea ya han sido planificadas en 'orden'
                if all(dep in orden for dep in tarea.dependencias):
                    listas.append(cod)

            # Si en una vuelta no hay ninguna tarea lista pero quedan pendientes -> Hay un ciclo
            if not listas:
                return None

            # Desempate alfabético por código de tarea
            listas.sort()
            siguiente = listas[0]

            orden.append(siguiente)
            pendientes.remove(siguiente)

        return orden

    def planificar(self):
        orden = self.orden_ejecucion()
        if orden is None:
            return False

        # Asigna tiempos de inicio y fin siguiendo el orden de ejecución
        for cod in orden:
            tarea = self.__tareas[cod]
            if not tarea.dependencias:
                tarea.inicio = 0
            else:
                # El día de inicio es el máximo día de finalización de sus dependencias
                tarea.inicio = max(self.__tareas[dep].fin for dep in tarea.dependencias)
            tarea.fin = tarea.inicio + tarea.duracion

        return True

    def duracion_total(self):
        if not self.__tareas:
            return 0
        return max(t.fin for t in self.__tareas.values() if t.fin is not None)

    def ruta_critica(self):
        if not self.__tareas or any(t.fin is None for t in self.__tareas.values()):
            return []

        # 1. Identificar la tarea final (la que termina el proyecto)
        duracion_max = self.duracion_total()
        candidatas = [t for t in self.__tareas.values() if t.fin == duracion_max]
        candidatas.sort(key=lambda t: t.codigo)
        actual = candidatas[0]

        camino = [actual.codigo]

        # 2. Recorrido inverso hacia atrás buscando la dependencia determinante
        while actual.dependencias:
            deps = [self.__tareas[d] for d in actual.dependencias]
            # Selecciona la dependencia cuyo día de fin coincide con el día de inicio actual
            coincidentes = [d for d in deps if d.fin == actual.inicio]
            coincidentes.sort(key=lambda d: d.codigo)
            actual = coincidentes[0]
            camino.append(actual.codigo)

        # Invertimos la lista para mostrar la ruta desde el origen hasta el final
        camino.reverse()
        return camino

    def diagrama(self):
        orden = self.orden_ejecucion()
        if orden is None:
            return "No se puede generar el diagrama."

        duracion_tot = self.duracion_total()
        lineas = []

        for cod in orden:
            t = self.__tareas[cod]
            # Construcción visual de la barra de Gantt
            espacios_izq = " " * t.inicio
            bloques = "█" * t.duracion
            espacios_der = " " * (duracion_tot - t.fin)

            barra = f"|{espacios_izq}{bloques}{espacios_der}|"
            lineas.append(f"{t.codigo:<3} {t.descripcion:<20} {barra} {t.inicio}-{t.fin}")

        return "\n".join(lineas)

obra = Proyecto("Nave logística Getafe")
obra += Tarea("T1", "Licencias", 4, ["T8"])
obra += Tarea("T2", "Cimentación", 6, ["T1"])
obra += Tarea("T3", "Estructura", 8, ["T2"])
obra += Tarea("T4", "Acometida eléctrica", 3, ["T1"])
obra += Tarea("T5", "Cubierta", 5, ["T3"])
obra += Tarea("T6", "Instalaciones", 7, ["T3", "T4"])
obra += Tarea("T7", "Acabados", 4, ["T5", "T6"])
obra += Tarea("T8", "Proyecto técnico", 3)
print(len(obra), "T6" in obra, obra.dependencias_rotas())
print(obra.orden_ejecucion())
print(obra.planificar())
print(obra.diagrama())
print("Duración total:", obra.duracion_total(), "días")
print("Ruta crítica:", " → ".join(obra.ruta_critica()))

ciclo = Proyecto("Con ciclo")
ciclo += Tarea("A", "Diseño", 2, ["C"])
ciclo += Tarea("B", "Revisión", 1, ["A"])
ciclo += Tarea("C", "Aprobación", 1, ["B"])
print(ciclo.orden_ejecucion(), ciclo.planificar())

roto = Proyecto("Incompleto")
roto += Tarea("X1", "Pedido", 2, ["X0", "X9"])
print(roto.dependencias_rotas(), roto.planificar())
print(Tarea("Z1", "Prueba", 1).dependencias is Tarea("Z2", "Prueba", 1).dependencias)