# Ejemplo 4.2 · Métodos que controlan el ciclo de vida de una tarea

class TareaIngesta:
    # Constructor: nombre obligatorio y dos atributos de estado iniciales
    def __init__(self, nombre):
        self.nombre = nombre
        self.estado = "pendiente"
        self.filas_cargadas = 0

    # Solo se puede iniciar si está pendiente
    def iniciar(self):
        if self.estado != "pendiente":
            print(f"[{self.nombre}] No se puede iniciar: estado actual '{self.estado}'")
            return  # sale del método sin cambiar nada
        self.estado = "en_ejecucion"
        print(f"[{self.nombre}] Iniciada")

    # Solo se puede cargar si está en ejecución
    def cargar(self, filas):
        if self.estado != "en_ejecucion":
            print(f"[{self.nombre}] Carga rechazada: la tarea no está en ejecución")
            return  # sale del método sin sumar nada
        self.filas_cargadas += filas
        print(f"[{self.nombre}] +{filas} filas (acumulado: {self.filas_cargadas})")

    # Si está en ejecución pasa a completada; siempre muestra el estado final
    def finalizar(self):
        if self.estado == "en_ejecucion":
            self.estado = "completada"
        print(f"[{self.nombre}] Estado final: {self.estado} con {self.filas_cargadas} filas")

# Creamos la tarea y llamamos a los métodos en el orden pedido
tarea = TareaIngesta("ventas_diarias")
tarea.cargar(500)      # rechazada: aún está pendiente
tarea.iniciar()        # pasa a en_ejecucion
tarea.cargar(12000)
tarea.cargar(8500)
tarea.iniciar()        # rechazada: ya está en ejecución
tarea.finalizar()      # pasa a completada
