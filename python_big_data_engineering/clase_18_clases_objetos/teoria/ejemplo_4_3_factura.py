# Ejemplo 4.3 · Métodos que llaman a otros métodos

class Factura:
    # Constructor: numero y cliente obligatorios, tipo_iva opcional
    def __init__(self, numero, cliente, tipo_iva=0.21):
        self.numero = numero
        self.cliente = cliente
        self.tipo_iva = tipo_iva
        self.lineas = []

    # Añade una línea como diccionario a la lista
    def agregar_linea(self, concepto, cantidad, precio_unitario):
        self.lineas.append({"concepto": concepto, "cantidad": cantidad, "precio": precio_unitario})

    # Suma cantidad x precio de todas las líneas
    def subtotal(self):
        return round(sum([linea["cantidad"] * linea["precio"] for linea in self.lineas]), 2)

    # Reutiliza subtotal() para calcular el IVA
    def impuestos(self):
        return round(self.subtotal() * self.tipo_iva, 2)

    # Reutiliza subtotal() e impuestos()
    def total(self):
        return round(self.subtotal() + self.impuestos(), 2)

    # Muestra la factura con las columnas alineadas
    def imprimir(self):
        # Cabecera
        print(f"Factura {self.numero} · Cliente: {self.cliente}")
        # Una línea por concepto
        for linea in self.lineas:
            importe = linea["cantidad"] * linea["precio"]
            print(f"  {linea['concepto']:<22} {linea['cantidad']:>3} x {linea['precio']:>8.2f} = {importe:>9.2f}")
        # Totales alineados a la derecha
        print(f"  {'Subtotal':<39}{self.subtotal():>9.2f}")
        print(f"  {'IVA ' + str(int(self.tipo_iva * 100)) + '%':<39}{self.impuestos():>9.2f}")
        print(f"  {'TOTAL':<39}{self.total():>9.2f}")

# Creamos la factura con el IVA por defecto
factura = Factura("F-2026-0412", "Logística Iberia S.L.")

# Añadimos las líneas
factura.agregar_linea("Licencia ETL (usuario)", 3, 49.90)
factura.agregar_linea("Soporte anual", 1, 1200.00)
factura.agregar_linea("Formación (jornada)", 2, 350.00)

# Mostramos la factura completa
factura.imprimir()
