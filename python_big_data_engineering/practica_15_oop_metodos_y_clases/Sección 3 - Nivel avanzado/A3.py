class ConjuntoDatos:
    def __init__(self, x, y, nombre_x, nombre_y):
        # Listas de valores para las variables independiente (x) y dependiente (y)
        self.x = list(x)
        self.y = list(y)
        # Nombres descriptivos para la representación visual
        self.nombre_x = nombre_x
        self.nombre_y = nombre_y

    def __len__(self):
        # Número de observaciones registradas
        return len(self.x)

    def dividir(self, proporcion_train=0.75):
        # Calcula el punto de corte sin desordenar los datos (reproducible)
        corte = int(len(self) * proporcion_train)
        train = ConjuntoDatos(self.x[:corte], self.y[:corte], self.nombre_x, self.nombre_y)
        test = ConjuntoDatos(self.x[corte:], self.y[corte:], self.nombre_x, self.nombre_y)
        return train, test

    def __repr__(self):
        # Formato: ConjuntoDatos(inversion_k€ → altas, n=12)
        return f"ConjuntoDatos({self.nombre_x} → {self.nombre_y}, n={len(self)})"


class RegresionLinealSimple:
    # Atributo de clase: cuenta los modelos entrenados globalmente
    modelos_entrenados = 0

    def __init__(self):
        # Inicialmente el modelo no está entrenado (coeficientes en None)
        self.pendiente = None
        self.intercepto = None

    def entrenar(self, datos):
        # 1. Cálculo de las medias de x e y
        x_bar = sum(datos.x) / len(datos)
        y_bar = sum(datos.y) / len(datos)

        # 2. Aplicar la fórmula de Mínimos Cuadrados Ordinarios (OLS)
        num = sum((xi - x_bar) * (yi - y_bar) for xi, yi in zip(datos.x, datos.y))
        den = sum((xi - x_bar) ** 2 for xi in datos.x)

        # 3. Guardar los coeficientes entrenados
        self.pendiente = num / den
        self.intercepto = y_bar - (self.pendiente * x_bar)

        # Incrementa la cuenta global de modelos y devuelve self (interfaz fluida)
        RegresionLinealSimple.modelos_entrenados += 1
        return self

    def predecir(self, x):
        # Si se le pasa una lista de valores, devuelve la lista de predicciones
        if type(x).__name__ == "list":
            return [round(self.pendiente * xi + self.intercepto, 2) for xi in x]
        # Si se le pasa un número suelto (float o int), devuelve un único valor
        else:
            return round(self.pendiente * x + self.intercepto, 2)

    def r2(self, datos):
        # Coeficiente de determinación R²
        y_bar = sum(datos.y) / len(datos)
        # Calcula la predicción y_hat para cada elemento
        y_pred = [self.pendiente * xi + self.intercepto for xi in datos.x]

        # Suma de residuos al cuadrado y suma total de cuadrados
        ss_res = sum((yi - yhat) ** 2 for yi, yhat in zip(datos.y, y_pred))
        ss_tot = sum((yi - y_bar) ** 2 for yi in datos.y)

        return round(1 - (ss_res / ss_tot), 3)

    def mae(self, datos):
        # Error Absoluto Medio (MAE)
        y_pred = [self.pendiente * xi + self.intercepto for xi in datos.x]
        sum_abs = sum(abs(yi - yhat) for yi, yhat in zip(datos.y, y_pred))
        return round(sum_abs / len(datos), 3)

    def __bool__(self):
        # El modelo evalúa a True solo si ha sido entrenado previa y correctamente
        return self.pendiente is not None

    def __str__(self):
        if not self:
            return "Modelo sin entrenar"
        return f"altas = {self.pendiente:.2f} · inversion_k€ + {self.intercepto:.2f}"

inversion = [2.0, 3.5, 1.0, 4.0, 5.5, 3.0, 6.0, 2.5, 4.5, 7.0, 5.0, 1.5]
altas = [68, 95, 49, 112, 133, 88, 150, 74, 120, 162, 128, 60]
datos = ConjuntoDatos(inversion, altas, "inversion_k€", "altas")
train, test = datos.dividir(0.75)
print(datos, train, test)

modelo = RegresionLinealSimple()
print(modelo, bool(modelo))
modelo = modelo.entrenar(train)
print(modelo, bool(modelo))
print("R² train:", modelo.r2(train), "| R² test:", modelo.r2(test))
print("MAE test:", modelo.mae(test), "altas")
print("Predicción test:", modelo.predecir(test.x), "| real:", test.y)
print("¿Y si invertimos 8 k€?", modelo.predecir(8.0))
completo = RegresionLinealSimple().entrenar(datos)
print(completo, "| modelos entrenados:", RegresionLinealSimple.modelos_entrenados)