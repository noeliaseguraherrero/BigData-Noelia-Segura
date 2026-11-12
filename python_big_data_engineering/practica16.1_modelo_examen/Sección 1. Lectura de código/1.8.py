class Bebida:
    def ingredientes(self):
        return ["café"]

class ConLeche(Bebida):
    def ingredientes(self):
        return super().ingredientes() + ["leche"]

class ConHielo(Bebida):
    def ingredientes(self):
        return super().ingredientes() + ["hielo"]

class Frappe(ConLeche, ConHielo):
    def ingredientes(self):
        return super().ingredientes() + ["nata"]

class CafeFrio(ConHielo, ConLeche):
    pass

print(Frappe().ingredientes())
print(CafeFrio().ingredientes())
print([clase.__name__ for clase in Frappe.__mro__])

# cafe + leche + hielo + nata, cafe + hielo + leche, ConLeche -> Bebida -> ConHielo
# Fallé: cafe, hielo, leche, nata / cafe, leche, hielo / Frappe -> ConLeche -> ConHielo -> Bebida -> object
# el super() no llama directamente siempre a la clase padre sigue el orden mro