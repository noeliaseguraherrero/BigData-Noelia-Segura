# Una aplicación de gestión de contenidos tiene varios tipos de usuario. Cada tipo **suma** permisos a los del tipo del que hereda.

# **Parte A. Crear las clases**

# | Clase | Hereda de | Permiso que añade |
# | --- | --- | --- |
# | `Usuario` | — | `"leer"` |
# | `Editor` | `Usuario` | `"editar"` |
# | `Moderador` | `Usuario` | `"borrar comentarios"` |
# | `Administrador` | `Editor` y `Moderador`, en ese orden | `"gestionar usuarios"` |

# Requisitos:

# 1. Todas las clases reciben solo el parámetro `nombre`. `Usuario` lo guarda como atributo.
# 2. El constructor de **cada** clase llama primero a `super().__init__(nombre)` y **después** muestra `"Configurando <Clase>"`. `Usuario` no llama a `super()` y solo muestra su mensaje.
# 3. Cada clase tiene un método `permisos()` que devuelve la lista de permisos. Las subclases **no repiten** los permisos de sus padres: los obtienen con `super().permisos()` y les añaden el suyo.
# 4. `Usuario` tiene además un método `puede(accion)` que devuelve `True` si la acción está en `self.permisos()`.

# **Parte B. Probar la clase**


# CLASE BASE: USUARIO
class Usuario:

    # Inicializamos el nombre
    def __init__(self, nombre):
        self.nombre = nombre
        print("Configurando Usuario")

    # Devolvemos el permiso básico
    def permisos(self):
        return ["leer"]

    # Comprobamos si tiene un permiso
    def puede(self, accion):
        return accion in self.permisos()


# CLASE HIJA: EDITOR
class Editor(Usuario):

    # Inicializamos el editor
    def __init__(self, nombre):
        super().__init__(nombre)
        print("Configurando Editor")

    # Añadimos el permiso de editar
    def permisos(self):
        permisos = super().permisos()
        permisos.append("editar")
        return permisos


# CLASE HIJA: MODERADOR
class Moderador(Usuario):

    # Inicializamos el moderador
    def __init__(self, nombre):
        super().__init__(nombre)
        print("Configurando Moderador")

    # Añadimos el permiso de borrar comentarios
    def permisos(self):
        permisos = super().permisos()
        permisos.append("borrar comentarios")
        return permisos


# CLASE CON HERENCIA MÚLTIPLE
class Administrador(Editor, Moderador):

    # Inicializamos el administrador
    def __init__(self, nombre):
        super().__init__(nombre)
        print("Configurando Administrador")

    # Añadimos el permiso de gestionar usuarios
    def permisos(self):
        permisos = super().permisos()
        permisos.append("gestionar usuarios")
        return permisos


# Creamos un administrador
admin = Administrador("Marina")

# Mostramos todos sus permisos
print(admin.permisos())
    # aunque el MRO sea Administrador → Editor → Moderador → Usuario, los permisos se van añadiendo en el orden Usuario → Moderador → Editor → Administrador.

# Comprobamos si tiene determinados permisos
print(
    admin.puede("borrar comentarios"),
    admin.puede("borrar la base de datos")
)

# Mostramos el orden de resolución de métodos
print([clase.__name__ for clase in Administrador.__mro__])
