class Mensaje:
    # Atributo de clase con los roles permitidos para la API
    ROLES_VALIDOS = ("system", "user", "assistant")

    def __init__(self, rol, contenido):
        # Guarda el rol del mensaje (system, user o assistant)
        self.rol = rol
        # Guarda el texto del mensaje
        self.contenido = contenido

    def tokens(self):
        # Cuenta cuántas palabras tiene el contenido separando por espacios
        return len(self.contenido.split())

    def a_dict(self):
        # Devuelve la representación requerida por la API del LLM
        return {"role": self.rol, "content": self.contenido}

    def __str__(self):
        # Representación en texto legible: "[rol] contenido"
        return f"[{self.rol}] {self.contenido}"


class Conversacion:
    def __init__(self, max_tokens):
        # Límite máximo de tokens permitidos en la conversación
        self.max_tokens = max_tokens
        # Lista privada que almacena los objetos Mensaje
        self.__mensajes = []

    def agregar(self, rol, contenido):
        # Si el rol no es válido, se rechaza y no se añade
        if rol not in Mensaje.ROLES_VALIDOS:
            return False
        # Crea el nuevo mensaje y lo añade a la lista
        nuevo_msg = Mensaje(rol, contenido)
        self.__mensajes.append(nuevo_msg)
        # Recorta mensajes antiguos si superamos el tope de tokens
        self._recortar()
        return True

    def __iadd__(self, tupla):
        # Permite usar el operador += pasando una tupla (rol, contenido)
        rol, contenido = tupla
        self.agregar(rol, contenido)
        return self

    def tokens_totales(self):
        # Suma los tokens de todos los mensajes guardados actualmente
        return sum(msg.tokens() for msg in self.__mensajes)

    def _recortar(self):
        # Mientras superemos el máximo de tokens permitidos...
        while self.tokens_totales() > self.max_tokens:
            # Busca el primer mensaje (más antiguo) que no sea de tipo "system"
            indice_a_borrar = None
            # Recorre la lista de mensajes de izquierda a derecha (es decir, desde el más antiguo al más reciente) dándonos dos cosas en cada paso:
                # i: la posición en la lista (0, 1, 2...).
                # msg: el objeto mensaje en esa posición.
            for i, msg in enumerate(self.__mensajes):
                if msg.rol != "system": # evisa si el rol del mensaje es distinto de "system"
                    indice_a_borrar = i
                    break
            # Si no hay más mensajes borrables (solo queda system), salimos para evitar bucle infinito
            if indice_a_borrar is None:
                break
            # Elimina el mensaje encontrado de la lista
            self.__mensajes.pop(indice_a_borrar)

    def __len__(self):
        # Devuelve el número de mensajes guardados
        return len(self.__mensajes)

    def __contains__(self, palabra):
        # Comprueba si la palabra existe en algún mensaje (ignorando mayúsculas/minúsculas)
        palabra_lower = palabra.lower()
        for msg in self.__mensajes:
            if palabra_lower in msg.contenido.lower():
                return True
        return False

    def para_api(self):
        # Retorna la lista de diccionarios llamando a a_dict() de cada mensaje
        return [msg.a_dict() for msg in self.__mensajes]

    def __str__(self):
        # Une las representaciones en texto de los mensajes con saltos de línea
        return "\n".join(str(msg) for msg in self.__mensajes)

conv = Conversacion(max_tokens=30)
conv += ("system", "Eres el asistente de siniestros de Seguros Brisamar")
conv += ("user", "Quiero dar un parte de mi coche")
conv += ("assistant", "Claro, ¿cuál es la matrícula del vehículo?")
print(conv.agregar("cliente", "Hola"))
print(len(conv), conv.tokens_totales())
conv += ("user", "Es la 4821 KLM y el golpe fue en un parking")
print(len(conv), conv.tokens_totales())
print(conv)
print("matrícula" in conv, "COCHE" in conv)
print(conv.para_api()[0])