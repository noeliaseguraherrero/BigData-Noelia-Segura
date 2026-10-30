# Ejemplo 1.2 · Name mangling: qué ocurre con __token

class ConexionProveedor:
    # Constructor: público, uso interno y privado
    def __init__(self, proveedor, token):
        self.proveedor = proveedor
        self._reintentos = 0
        self.__token = token    # se guarda como _ConexionProveedor__token

    # Método público que muestra solo los 3 primeros caracteres del token
    def token_enmascarado(self):
        return self.__token[:3] + "*" * (len(self.__token) - 3)

c = ConexionProveedor("logistica_sur", "tk_9f8e7d6c5b4a")

# vars muestra el nombre real con el que se guarda __token
print(vars(c))

# Un guion bajo es solo un aviso: se puede leer desde fuera
print(c._reintentos)

# Forma correcta de mostrar el token: a través de un método público
print(c.token_enmascarado())

# Con el nombre real funciona, pero es mala práctica
print(c._ConexionProveedor__token)

# ERROR: fuera de la clase __token no existe (AttributeError)
print(c.__token)
