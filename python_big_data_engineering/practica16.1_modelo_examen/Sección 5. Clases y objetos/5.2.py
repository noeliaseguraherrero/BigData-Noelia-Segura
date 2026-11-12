# Crea una clase `Cuenta` con:

# - **Atributo de clase `total_cuentas`:** cuenta cuántas cuentas se han creado.
# - **Atributo de clase `COMISION_RETIRADA`:** vale 1.5 €.
# - **Atributos de instancia:** `titular` y `_saldo`. El saldo inicial vale 0.0 si no se indica. El guion bajo indica que el saldo no debe modificarse directamente desde fuera de la clase.
# - **Método `ingresar(importe)`:** suma el importe al saldo solo si es positivo.
# - **Método `retirar(importe)`:**
#     - resta el importe **más la comisión**, solo si hay saldo suficiente para ambos;
#     - devuelve `True` o `False` según se haya podido retirar o no.
# - **Método `consultar_saldo()`:** devuelve el saldo.
# - **Método de clase `cuentas_creadas()`:** usa `@classmethod` y devuelve el valor de `total_cuentas`.
# - **Método `__repr__`:** devuelve un texto como `Cuenta('Laura', 150.0)`.


class Cuenta:

    # Atributos de clase: son compartidos por todas las cuentas
    total_cuentas = 0
    COMISION_RETIRADA = 1.5

    # Inicializamos cada cuenta
    def __init__(self, titular, saldo=0.0):
        self.titular = titular
        self._saldo = saldo

        # Cada vez que creamos una cuenta, aumentamos el contador
        Cuenta.total_cuentas += 1

    # Añadimos dinero si el importe es positivo
    def ingresar(self, importe):
        if importe > 0:
            self._saldo += importe

    # Retiramos dinero si hay saldo suficiente para cubrir importe y comisión
    def retirar(self, importe):

        # Calculamos el total que se va a descontar
        total = importe + self.COMISION_RETIRADA

        if importe > 0 and self._saldo >= total:
            self._saldo -= total
            return True

        # Si no hay suficiente dinero, no hacemos ningún cambio
        return False

    # Consultamos el saldo de la cuenta
    def consultar_saldo(self):
        return self._saldo

    # Método de clase: trabaja con atributos de la clase
    @classmethod
    def cuentas_creadas(cls):
        return cls.total_cuentas

    # Representación del objeto
    def __repr__(self):
        return f"Cuenta('{self.titular}', {self._saldo})"


# Creamos dos cuentas
c1 = Cuenta("Laura", 100.0)
c2 = Cuenta("Diego")

# Ingresamos dinero en la primera cuenta
c1.ingresar(50)
c1.ingresar(-20)

# Intentamos retirar dinero
print(c1.retirar(48.5))
print(c2.retirar(10))

# Mostramos las cuentas
print(c1, c2)

# Consultamos cuántas cuentas se han creado
print("Cuentas creadas:", Cuenta.cuentas_creadas())
