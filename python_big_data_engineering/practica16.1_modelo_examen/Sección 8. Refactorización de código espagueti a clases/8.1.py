# ## Sección 8. Refactorización: de código espagueti a clases

# Una agencia de viajes tiene un programa que **funciona**, pero está escrito todo seguido. Tiene listas con posiciones difíciles de recordar, muchos `if/elif` según el tipo de reserva y cálculos repetidos. Cada vez que la agencia quiere vender un nuevo tipo de reserva hay que tocar el programa en varios sitios.

# Tu tarea es **reorganizarlo usando clases, objetos, herencia y polimorfismo**, sin cambiar lo que muestra por pantalla.

# ### Parte A. Analizar el código original

# Copia el código, ejecútalo y anota su salida. **No lo modifiques todavía.**

# ### Parte B. Crear la superclase

# Crea una clase `Reserva` con:

# - **Atributos:** `cliente`, `destino`, `cantidad` y `precio_unitario`.
# - **Método `precio_base()`:** devuelve cantidad × precio unitario.
# - **Método `precio_total()`:** en la superclase devuelve el precio base.
# - **Método `unidad()`:** devuelve el texto de la unidad, por ejemplo `"unidades"`.
# - **Método `__str__`:** devuelve la línea completa con el formato del programa original. El tipo (`VUELO`, `HOTEL`…) se obtiene a partir del nombre de la clase, y la unidad, con `unidad()`.

# ### Parte C. Crear las subclases

# Crea `ReservaVuelo`, `ReservaHotel` y `ReservaTren`. Cada una debe:

# - sobrescribir `unidad()`;
# - sobrescribir `precio_total()` **solo si lo necesita**, reutilizando `precio_base()` o `super().precio_total()` en lugar de repetir la multiplicación.

# Pista para el tipo: si la clase se llama `ReservaVuelo`, puedes obtener `"VUELO"` con `type(self).__name__.replace("Reserva", "").upper()`.

# ### Parte D. Crear una clase que agrupe las reservas (composición)

# Crea una clase `Agencia` que **contenga** una lista de reservas y tenga estos métodos:

# - `agregar(reserva)`;
# - `mostrar()`, que imprime cada reserva;
# - `total()`, que devuelve la suma de los precios totales;
# - `contar_superiores_a(importe)`, que devuelve cuántas reservas superan ese importe.

# ### Parte E. Reescribir el programa principal
# ### Parte F. Ampliación

# La agencia empieza a vender **cruceros**. La cantidad son los camarotes y el precio es camarotes × precio más un 12 % de tasas portuarias. Crea `ReservaCrucero` y añade esta reserva:

# ### Restricciones

# - En el programa final **no puede quedar ningún `if/elif` que pregunte por el tipo de reserva**.
# - No se puede usar `isinstance()` para decidir cómo calcular el precio.
# - El cálculo de cada tipo de reserva debe estar escrito **en un único sitio**.
# - Para añadir el crucero **no debes modificar** ni `Reserva` ni `Agencia`.


# ==========================================
# PARTE B: SUPERCLASE RESERVA
# ==========================================

class Reserva:

    def __init__(self, cliente, destino, cantidad, precio_unitario):
        # Guardamos los datos comunes de todas las reservas
        self.cliente = cliente
        self.destino = destino
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario

    def precio_base(self):
        # Calculamos cantidad por precio unitario
        return self.cantidad * self.precio_unitario

    def precio_total(self):
        # Por defecto, el precio total es el precio base
        return self.precio_base()

    def unidad(self):
        # Unidad genérica
        return "unidades"

    def __str__(self):
        # Obtenemos el tipo a partir del nombre de la clase
        tipo = type(self).__name__.replace("Reserva", "").upper()

        # Calculamos el precio final
        precio = round(self.precio_total(), 2)

        # Construimos la línea que se muestra por pantalla
        return (
            f"{tipo} | {self.cliente} | {self.destino} | "
            f"{self.cantidad} {self.unidad()} | {precio} €"
        )


# ==========================================
# PARTE C: SUBCLASES
# ==========================================

class ReservaVuelo(Reserva):

    def unidad(self):
        # La cantidad representa pasajeros
        return "pasajeros"

    def precio_total(self):
        # Calculamos el precio base
        precio = super().precio_base()

        # Añadimos 25 € de tasas
        precio += 25

        # Si el billete cuesta más de 200 €, añadimos 30 € por pasajero
        if self.precio_unitario > 200:
            precio += self.cantidad * 30

        return precio


class ReservaHotel(Reserva):

    def unidad(self):
        # La cantidad representa noches
        return "noches"

    def precio_total(self):
        # Calculamos el precio base
        precio = super().precio_base()

        # Aplicamos un 10 % de descuento si son 3 noches o más
        if self.cantidad >= 3:
            precio *= 0.9

        # Añadimos 1,5 € de tasa turística por noche
        precio += self.cantidad * 1.5

        return precio


class ReservaTren(Reserva):

    def unidad(self):
        # La cantidad representa billetes
        return "billetes"


# ==========================================
# PARTE D: CLASE AGENCIA (COMPOSICIÓN)
# ==========================================

class Agencia:

    def __init__(self):
        # Lista donde almacenamos todas las reservas
        self.reservas = []

    def agregar(self, reserva):
        # Añadimos una reserva a la lista
        self.reservas.append(reserva)

    def mostrar(self):
        # Recorremos e imprimimos todas las reservas
        for reserva in self.reservas:
            print(reserva)

    def total(self):
        # Sumamos el precio total de todas las reservas
        return sum(reserva.precio_total() for reserva in self.reservas)

    def contar_superiores_a(self, importe):
        # Contamos las reservas cuyo precio supera el importe
        return sum(
            1 for reserva in self.reservas
            if reserva.precio_total() > importe
        )


# ==========================================
# PARTE F: NUEVA SUBCLASE RESERVACRUCERO
# ==========================================

class ReservaCrucero(Reserva):

    def unidad(self):
        # La cantidad representa camarotes
        return "camarotes"

    def precio_total(self):
        # Calculamos el precio base
        precio = super().precio_base()

        # Añadimos un 12 % de tasas portuarias
        precio *= 1.12

        return precio


# ==========================================
# PARTE E Y F: PROGRAMA PRINCIPAL
# ==========================================

# Creamos una agencia
agencia = Agencia()

# Añadimos las reservas originales
agencia.agregar(ReservaVuelo("Ana López", "Madrid-Roma", 2, 120.0))
agencia.agregar(ReservaHotel("Luis Pérez", "Hotel Mar Azul", 3, 85.0))
agencia.agregar(ReservaTren("Marta Gil", "Madrid-Sevilla", 1, 45.0))
agencia.agregar(ReservaVuelo("Pablo Ruiz", "Madrid-Nueva York", 1, 300.0))
agencia.agregar(ReservaHotel("Eva Sanz", "Hotel Centro", 2, 140.0))

# Añadimos la nueva reserva de crucero
agencia.agregar(ReservaCrucero("Jorge Vidal", "Crucero Mediterráneo", 1, 900.0))

# Mostramos todas las reservas
agencia.mostrar()

# Mostramos el importe total
print(f"TOTAL AGENCIA: {round(agencia.total(), 2)} €")

# Contamos las reservas superiores a 200 €
print(f"Reservas de más de 200 €: {agencia.contar_superiores_a(200)}")
