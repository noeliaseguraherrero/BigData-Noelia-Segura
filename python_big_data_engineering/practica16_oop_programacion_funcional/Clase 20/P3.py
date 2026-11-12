
# CLASE PADRE

class RecursoComputacional:

    def __init__(self, id_recurso, nombre, fabricante, potencia_w, horas_uso):
        self.id_recurso = id_recurso
        self.nombre = nombre
        self.fabricante = fabricante
        self.potencia_w = potencia_w
        self.horas_uso = horas_uso

    def mostrar_informacion(self):
        print(f"ID: {self.id_recurso}")
        print(f"Nombre: {self.nombre}")
        print(f"Fabricante: {self.fabricante}")
        print(f"Potencia: {self.potencia_w} W")
        print(f"Horas de uso: {self.horas_uso} h")

    def calcular_consumo(self):
        return (self.potencia_w * self.horas_uso) / 1000


# CLASE HIJA: ORDENADOR

class Ordenador(RecursoComputacional):

    def __init__(self, id_recurso, nombre, fabricante, potencia_w,
                 horas_uso, procesador, ram_gb, sistema_operativo):

        super().__init__(id_recurso, nombre, fabricante, potencia_w, horas_uso)

        self.procesador = procesador
        self.ram_gb = ram_gb
        self.sistema_operativo = sistema_operativo

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Procesador: {self.procesador}")
        print(f"RAM: {self.ram_gb} GB")
        print(f"Sistema operativo: {self.sistema_operativo}")


# CLASE HIJA: SERVIDOR

class Servidor(RecursoComputacional):

    def __init__(self, id_recurso, nombre, fabricante, potencia_w,
                 horas_uso, num_cpu, ram_gb, almacenamiento_tb):

        super().__init__(id_recurso, nombre, fabricante, potencia_w, horas_uso)

        self.num_cpu = num_cpu
        self.ram_gb = ram_gb
        self.almacenamiento_tb = almacenamiento_tb

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Número de CPU: {self.num_cpu}")
        print(f"RAM: {self.ram_gb} GB")
        print(f"Almacenamiento: {self.almacenamiento_tb} TB")


# CLASE HIJA: DISPOSITIVO EDGE

class DispositivoEdge(RecursoComputacional):

    def __init__(self, id_recurso, nombre, fabricante, potencia_w,
                 horas_uso, modelo_gpu, memoria_gpu_gb, tipo_inferencia):

        super().__init__(id_recurso, nombre, fabricante, potencia_w, horas_uso)

        self.modelo_gpu = modelo_gpu
        self.memoria_gpu_gb = memoria_gpu_gb
        self.tipo_inferencia = tipo_inferencia

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Modelo GPU: {self.modelo_gpu}")
        print(f"Memoria GPU: {self.memoria_gpu_gb} GB")
        print(f"Tipo de inferencia: {self.tipo_inferencia}")


# CREAR LOS OBJETOS

ordenador1 = Ordenador(1, "PC Desarrollo", "Dell", 300, 8,
                       "Intel i7", 32, "Windows 11")

ordenador2 = Ordenador(2, "PC Análisis", "HP", 250, 6,
                       "AMD Ryzen 7", 16, "Ubuntu")

servidor1 = Servidor(3, "Servidor Principal", "IBM", 600, 24,
                     2, 128, 10)

servidor2 = Servidor(4, "Servidor Secundario", "Dell", 750, 20,
                     4, 256, 20)

edge1 = DispositivoEdge(5, "Edge Cámara", "NVIDIA", 80, 10,
                        "Jetson Nano", 4, "Tiempo real")

edge2 = DispositivoEdge(6, "Edge Industrial", "Intel", 120, 12,
                        "Intel GPU", 8, "Procesamiento por lotes")


# CREAR UNA LISTA CON TODOS LOS RECURSOS

recursos = [
    ordenador1, ordenador2,
    servidor1, servidor2,
    edge1, edge2
]


# MOSTRAR INFORMACIÓN Y CALCULAR CONSUMO TOTAL

consumo_total = 0

for recurso in recursos:

    recurso.mostrar_informacion()

    consumo = recurso.calcular_consumo()
    print(f"Consumo: {consumo} kWh")

    consumo_total += consumo

    print("--------------------------")

print(f"Consumo total: {consumo_total} kWh")


# CONTAR LOS RECURSOS DE CADA TIPO

contador_ordenadores = 0
contador_servidores = 0
contador_edge = 0

for recurso in recursos:

    if isinstance(recurso, Ordenador):
        contador_ordenadores += 1

    elif isinstance(recurso, Servidor):
        contador_servidores += 1

    elif isinstance(recurso, DispositivoEdge):
        contador_edge += 1

print(f"Ordenadores: {contador_ordenadores}")
print(f"Servidores: {contador_servidores}")
print(f"Dispositivos Edge: {contador_edge}")


# ENCONTRAR EL RECURSO CON MAYOR CONSUMO

recurso_mayor_consumo = max(
    recursos,
    key=lambda recurso: recurso.calcular_consumo()
)

print("Recurso con mayor consumo:")
recurso_mayor_consumo.mostrar_informacion()

print(f"Consumo: {recurso_mayor_consumo.calcular_consumo()} kWh")
