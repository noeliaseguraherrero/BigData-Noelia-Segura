class Precio:
    # Atributo de clase: tasas de conversión respecto a 1 EUR
    TASAS_A_EUR = {"EUR": 1.0, "USD": 0.92, "GBP": 1.17}

    def __init__(self, cantidad, divisa="EUR"):
        # Guarda la cantidad redondeada siempre a 2 decimales
        self.cantidad = round(float(cantidad), 2)
        # Divisa de la instancia
        self.divisa = divisa

    def en_euros(self):
        # Convierte el importe actual a euros según la tasa de su divisa
        return self.cantidad * Precio.TASAS_A_EUR[self.divisa]

    def convertir_a(self, nueva_divisa):
        # 1. Convierte la cantidad actual a euros
        euros = self.en_euros()
        # 2. Transforma los euros a la divisa de destino dividiendo por su tasa
        nueva_cantidad = euros / Precio.TASAS_A_EUR[nueva_divisa]
        # Retorna una nueva instancia de Precio con la divisa solicitada
        return Precio(nueva_cantidad, nueva_divisa)

    def __add__(self, otro):
        # Si sumamos contra otro objeto Precio, convertimos el segundo a la divisa del primero
        if isinstance(otro, Precio):
            otro_en_mi_divisa = otro.convertir_a(self.divisa)
            return Precio(self.cantidad + otro_en_mi_divisa.cantidad, self.divisa)
        return NotImplemented

    def __mul__(self, numero):
        # Permite multiplicar el importe por un escalar (número)
        if isinstance(numero, (int, float)):
            return Precio(self.cantidad * numero, self.divisa)
        return NotImplemented

    def __eq__(self, otro):
        # Compara si ambos equivalen a la misma cantidad en EUR (redondeado a 2 decimales)
        if isinstance(otro, Precio):
            return round(self.en_euros(), 2) == round(otro.en_euros(), 2)
        return False

    def __lt__(self, otro):
        # Compara si el valor en euros es menor que el del otro objeto
        if isinstance(otro, Precio):
            return self.en_euros() < otro.en_euros()
        return NotImplemented

    def __float__(self):
        # Devuelve el valor equivalente en euros redondeado a 2 decimales
        return round(self.en_euros(), 2)

    @classmethod
    def actualizar_tasa(cls, divisa, tasa):
        # Método de clase para modificar/actualizar el valor de la divisa de referencia
        cls.TASAS_A_EUR[divisa] = tasa

    def __str__(self):
        # Garantiza que el número siempre se imprima con 2 decimales exactos
        return f"{self.cantidad:.2f} {self.divisa}"

auriculares = Precio(59.90)
cable = Precio(12.50, "USD")
funda = Precio(15, "GBP")
print(auriculares + cable)
print(cable + auriculares)
print(funda.convertir_a("EUR"), funda.convertir_a("USD"))
print(cable * 3)
print(Precio(9.20) == Precio(10, "USD"), Precio(9.20) is Precio(10, "USD"))
catalogo = [auriculares, cable, funda]
print("Más barato:", min(catalogo), "| Más caro:", max(catalogo))
print("Total en EUR:", round(sum([float(p) for p in catalogo]), 2))
Precio.actualizar_tasa("USD", 0.95)
print(cable.convertir_a("EUR"), float(cable))