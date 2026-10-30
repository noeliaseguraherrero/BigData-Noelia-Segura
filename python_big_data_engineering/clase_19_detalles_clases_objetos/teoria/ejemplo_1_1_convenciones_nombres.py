# Ejemplo 1.1 · Conexión a la API de un proveedor logístico

class ConexionProveedor:
    # Constructor con atributos públicos, de uso interno y privados
    def __init__(self, proveedor, endpoint, token):
        self.proveedor = proveedor      # público: se usa desde fuera
        self.endpoint = endpoint        # público
        self._reintentos = 0            # uso interno: un guion bajo (solo aviso)
        self.__token = token            # privado: dos guiones bajos (name mangling)

    # Método privado: comprueba que el token tenga al menos 12 caracteres
    def __token_valido(self):
        return len(self.__token) >= 12

    # Método de uso interno: suma un reintento
    def _registrar_reintento(self):
        self._reintentos += 1

    # Método público: la "puerta de entrada" que se usa desde fuera
    def conectar(self):
        if not self.__token_valido():
            self._registrar_reintento()
            return f"{self.proveedor}: token no válido (reintentos: {self._reintentos})"
        return f"{self.proveedor}: conectado a {self.endpoint}"

# Un proveedor con token válido y otro con token corto
aws = ConexionProveedor("logistica_sur", "https://api.logsur.com/v1", "tk_9f8e7d6c5b4a")
mal = ConexionProveedor("transportes_rio", "https://api.trio.es/v3", "tk_123")

# Desde fuera solo usamos el método público
print(aws.conectar())
print(mal.conectar())
print(mal.conectar())   # cada fallo suma un reintento

# _ indica que la variable del bucle no se usa
for _ in range(3):
    print("-", end="")  # end="" evita el salto de línea
print()
