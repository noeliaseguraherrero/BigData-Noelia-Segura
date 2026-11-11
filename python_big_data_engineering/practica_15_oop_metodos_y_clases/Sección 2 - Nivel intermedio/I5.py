"""
================================================================================
RESPUESTAS A LAS PREGUNTAS DEL EJERCICIO I5:

1. ¿Por qué cada línea de la salida original es incorrecta?
   - Línea 1: "Data Lake: ['Ana', 'Luis', 'Sara'] · 200 h"
     'miembros' era un atributo de clase compartido entre TODAS las instancias. Al incorporar 
     a 'Sara' en 'ml', se añadió a la misma lista global que utilizaba 'datos'.
   - Línea 2: "Churn ML: ['Ana', 'Luis', 'Sara'] · 60 h"
     Por la misma razón, 'ml' muestra a los miembros del equipo 'datos'.
   - Línea 3: "0 0"
     En el __init__, 'self.equipos_creados += 1' no incrementaba el atributo de clase 
     EquipoProyecto.equipos_creados, sino que creaba un atributo DE INSTANCIA nuevo 
     ocultando al de clase. Lo mismo ocurrió con 'horas_empresa' dentro de 'incorporar'.
   - Línea 4: "True"
     'datos.miembros is ml.miembros' daba True porque ambas instancias estaban apuntando 
     al mismo objeto lista declarado a nivel de clase.
   - Línea 5: "{'nombre': 'Data Lake', 'horas': 200, 'equipos_creados': 1, 'horas_empresa': 200}"
     Muestra que 'equipos_creados' y 'horas_empresa' acabaron equivocadamente como atributos 
     de instancia en 'datos', en lugar de gestionarse a nivel de clase.

2. ¿Por qué vars(datos) contiene 'equipos_creados' y 'horas_empresa'?
   Porque al hacer 'self.equipos_creados += 1' y 'self.horas_empresa += horas', Python 
   intenta ASIGNAR sobre 'self'. Cuando asignas a 'self.atributo', Python crea una nueva 
   variable dentro del diccionario de la INSTANCIA (vars/dict del objeto), en lugar de 
   modificar la variable de la clase. Para modificar variables de clase se debe usar 
   'EquipoProyecto.variable', no 'self.variable'.
================================================================================
"""

class EquipoProyecto:
    # Atributos de clase reales (compartidos por toda la empresa)
    horas_empresa = 0
    equipos_creados = 0

    def __init__(self, nombre):
        # Nombre del equipo (de instancia)
        self.nombre = nombre
        # Horas del equipo (de instancia)
        self.horas = 0
        # Lista de miembros propia e independiente para CADA equipo (de instancia)
        self.miembros = []
        # Incrementa el atributo de CLASE de equipos creados
        EquipoProyecto.equipos_creados += 1

    def incorporar(self, persona, horas):
        # Añade la persona a la lista de la instancia
        self.miembros.append(persona)
        # Acumula las horas a nivel de equipo (instancia)
        self.horas += horas
        # Acumula las horas a nivel global de empresa (clase)
        EquipoProyecto.horas_empresa += horas

    def __str__(self):
        # Devuelve la representación formateada esperada
        return f"{self.nombre}: {self.miembros} · {self.horas} h"

datos = EquipoProyecto("Data Lake")
ml = EquipoProyecto("Churn ML")
datos.incorporar("Ana", 120)
datos.incorporar("Luis", 80)
ml.incorporar("Sara", 60)
print(datos)
print(ml)
print(EquipoProyecto.equipos_creados, EquipoProyecto.horas_empresa)
print(datos.miembros is ml.miembros)
print(vars(datos))