# SUPERCLASE
class Empleado:

    def __init__(self, id_empleado, nombre, salario_base, departamento):

        # Atributos comunes a todos los empleados
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.salario_base = salario_base
        self.departamento = departamento

    # Método común para mostrar la información
    def mostrar_informacion(self):

        print("ID:", self.id_empleado)
        print("Nombre:", self.nombre)
        print("Departamento:", self.departamento)
        print("Salario base:", self.salario_base, "€")


# SUBCLASE DESARROLLADOR
class Desarrollador(Empleado):

    def __init__(self, id_empleado, nombre, salario_base, departamento,
                 lenguaje_principal, nivel):

        # Inicializamos los atributos de la clase padre
        Empleado.__init__(self, id_empleado, nombre, salario_base, departamento)

        # Atributos propios del desarrollador
        self.lenguaje_principal = lenguaje_principal
        self.nivel = nivel

    # Sobrescribimos el método de la clase padre
    def mostrar_informacion(self):

        # Mostramos los atributos comunes
        Empleado.mostrar_informacion(self)

        # Mostramos los atributos propios
        print("Lenguaje principal:", self.lenguaje_principal)
        print("Nivel:", self.nivel)


# SUBCLASE ANALISTA DE DATOS
class AnalistaDatos(Empleado):

    def __init__(self, id_empleado, nombre, salario_base, departamento,
                 herramienta_bi, especialidad):

        # Inicializamos los atributos de la clase padre
        Empleado.__init__(self, id_empleado, nombre, salario_base, departamento)

        # Atributos propios del analista
        self.herramienta_bi = herramienta_bi
        self.especialidad = especialidad

    # Sobrescribimos el método de la clase padre
    def mostrar_informacion(self):

        # Mostramos los atributos comunes
        Empleado.mostrar_informacion(self)

        # Mostramos los atributos propios
        print("Herramienta BI:", self.herramienta_bi)
        print("Especialidad:", self.especialidad)


# SUBCLASE ADMINISTRADOR DE SISTEMAS
class AdministradorSistemas(Empleado):

    def __init__(self, id_empleado, nombre, salario_base, departamento,
                 sistema_operativo, certificacion):

        # Inicializamos los atributos de la clase padre
        Empleado.__init__(self, id_empleado, nombre, salario_base, departamento)

        # Atributos propios del administrador
        self.sistema_operativo = sistema_operativo
        self.certificacion = certificacion

    # Sobrescribimos el método de la clase padre
    def mostrar_informacion(self):

        # Mostramos los atributos comunes
        Empleado.mostrar_informacion(self)

        # Mostramos los atributos propios
        print("Sistema operativo:", self.sistema_operativo)
        print("Certificación:", self.certificacion)


# CREACIÓN DE LOS OBJETOS

# Dos desarrolladores
desarrollador1 = Desarrollador(
    "E001", "Ana López", 2800, "Desarrollo",
    "Python", "Senior"
)

desarrollador2 = Desarrollador(
    "E002", "Carlos Pérez", 2400, "Desarrollo",
    "Java", "Junior"
)


# Dos analistas de datos
analista1 = AnalistaDatos(
    "E003", "Laura Gómez", 2600, "Datos",
    "Power BI", "Análisis de ventas"
)

analista2 = AnalistaDatos(
    "E004", "Pedro Martín", 2500, "Datos",
    "Tableau", "Big Data"
)


# Dos administradores de sistemas
administrador1 = AdministradorSistemas(
    "E005", "María Sánchez", 2900, "Infraestructura",
    "Linux", "AZ-104"
)

administrador2 = AdministradorSistemas(
    "E006", "Javier Ruiz", 2700, "Infraestructura",
    "Windows Server", "CCNA"
)


# LISTA DE EMPLEADOS

# Guardamos todos los objetos en una misma lista
empleados = [
    desarrollador1,
    desarrollador2,
    analista1,
    analista2,
    administrador1,
    administrador2
]


# MOSTRAR INFORMACIÓN

# Recorremos todos los empleados
for empleado in empleados:

    # Cada objeto ejecuta su propia versión del método
    empleado.mostrar_informacion()

    # Línea separadora
    print("-" * 40)
