# Ejemplo 3.3 · Asignación compuesta, in y len() en un lote de tickets

class LoteTickets:
    # Constructor: tienda y lista privada de tickets
    def __init__(self, tienda):
        self.tienda = tienda
        self.__tickets = []

    # lote += ticket: añade el ticket y devuelve el mismo objeto
    def __iadd__(self, ticket):
        self.__tickets.append(ticket)
        return self     # sin esto, lote pasaría a valer None

    # len(lote): número de tickets
    def __len__(self):
        return len(self.__tickets)

    # id in lote: busca el id entre los tickets
    def __contains__(self, id_ticket):
        return id_ticket in [t["id"] for t in self.__tickets]

    # Texto para print (reutiliza len)
    def __str__(self):
        return f"Lote {self.tienda}: {len(self)} tickets"

# Lote vacío
lote = LoteTickets("T-07")
print(lote)

# Añadimos tickets con += (llama a __iadd__)
lote += {"id": "A-100", "importe": 23.5}
lote += {"id": "A-101", "importe": 8.75}
lote += {"id": "A-102", "importe": 112.0}

print(lote)
print(len(lote))              # llama a __len__
print("A-101" in lote)        # llama a __contains__
print("Z-999" in lote)
print("Z-999" not in lote)    # not in niega el resultado
