# Ejemplo 3.2 · Valores por defecto y atributos de estado

# Clase con 2 parámetros obligatorios y 2 opcionales (con valor por defecto)
class TareaIngesta:
    def __init__(self, nombre, origen, formato="csv", reintentos_max=3):
        # Atributos que vienen de los parámetros
        self.nombre = nombre
        self.origen = origen
        self.formato = formato
        self.reintentos_max = reintentos_max
        # Atributos de estado: no son parámetros, toda tarea empieza igual
        self.estado = "pendiente"
        self.filas_cargadas = 0

# t1 usa los valores por defecto de formato y reintentos_max
t1 = TareaIngesta("ventas_diarias", "sftp_tiendas")

# t2 cambia los valores opcionales
t2 = TareaIngesta("clics_web", "blob_logs", formato="json", reintentos_max=5)

# Recorremos las tareas y mostramos sus datos alineados
# :<15 y :<5 rellenan con espacios a la derecha hasta 15 y 5 caracteres
for tarea in [t1, t2]:
    print(f"{tarea.nombre:<15} formato={tarea.formato:<5} reintentos={tarea.reintentos_max} "
          f"estado={tarea.estado} filas={tarea.filas_cargadas}")
