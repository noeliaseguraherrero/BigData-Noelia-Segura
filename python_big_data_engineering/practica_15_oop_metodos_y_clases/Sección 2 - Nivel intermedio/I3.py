class ReglaCalidad:
    def __init__(self, columna, tipo, obligatoria=True, minimo=None):
        # Nombre de la columna a evaluar
        self.columna = columna
        # Tipo de dato esperado ("int", "float", "str")
        self.tipo = tipo
        # Indica si la columna debe estar presente obligatoriamente
        self.obligatoria = obligatoria
        # Valor mínimo permitido (opcional)
        self.minimo = minimo

    def comprobar(self, registro):
        # 1. Comprobación de existencia / nulos
        if self.columna not in registro or registro[self.columna] is None:
            if self.obligatoria:
                return f"{self.columna}: falta"
            # Si no es obligatoria y no está, la regla se cumple correctamente
            return None

        valor = registro[self.columna]

        # 2. Comprobación de tipo de dato
        if type(valor).__name__ != self.tipo:
            return f"{self.columna}: se esperaba {self.tipo}"

        # 3. Comprobación de valor mínimo
        if self.minimo is not None and valor < self.minimo:
            return f"{self.columna}: menor que {self.minimo}"

        # Si supera todas las comprobaciones, la regla no genera ningún error
        return None

    def __repr__(self):
        # Formato básico: Regla(columna:tipo...)
        res = f"Regla({self.columna}:{self.tipo}"
        if self.minimo is not None:
            res += f">={self.minimo}"
        if not self.obligatoria:
            res += "?"
        res += ")"
        return res


class ValidadorLote:
    def __init__(self, nombre):
        # Nombre identificador del lote de ingesta
        self.nombre = nombre
        # Lista privada para guardar las reglas de calidad
        self.__reglas = []
        # Registros procesados con éxito
        self.validos = []
        # Registros rechazados junto con sus motivos: tupla (registro, errores)
        self.rechazados = []

    def __iadd__(self, regla):
        # Permite añadir reglas mediante validador += regla
        self.__reglas.append(regla)
        return self

    def __len__(self):
        # Devuelve el número de reglas configuradas
        return len(self.__reglas)

    def validar(self, registro):
        # Aplica todas las reglas a un registro e ignora los aciertos (None)
        errores = []
        for regla in self.__reglas:
            # Si el registro falla la regla: devuelve un texto con la causa (por ejemplo: "importe: menor que 0.01" o "cliente: falta").
                # Guardamos ese resultado en la variable err.
            err = regla.comprobar(registro)
            if err is not None:
                errores.append(err)
        return errores

    def procesar(self, lote):
        # Reinicia las listas para cada nuevo lote procesado
        self.validos = []
        self.rechazados = []
        for registro in lote:
            errores = self.validar(registro)
            if not errores:
                self.validos.append(registro)
            else:
                self.rechazados.append((registro, errores))

    def tasa_calidad(self):
        # Devuelve el porcentaje de registros válidos redondeado a 1 decimal
        total = len(self.validos) + len(self.rechazados)
        if total == 0:
            return 0.0
        return round((len(self.validos) / total) * 100, 1)

    def __str__(self):
        # Encabezado con información del lote
        lineas = [
            f"Validador {self.nombre} · {len(self)} reglas",
            f"Válidos: {len(self.validos)} | Rechazados: {len(self.rechazados)} | Calidad: {self.tasa_calidad():.1f} %"
        ]
        # Lista detallada de registros rechazados con sus errores
        for reg, errores in self.rechazados:
            errores_str = "; ".join(errores)
            lineas.append(f"- {reg['id_pedido']}: {errores_str}")
        return "\n".join(lineas)

validador = ValidadorLote("pedidos_silver")
validador += ReglaCalidad("id_pedido", "int")
validador += ReglaCalidad("cliente", "str")
validador += ReglaCalidad("importe", "float", minimo=0.01)
validador += ReglaCalidad("unidades", "int", minimo=1)
validador += ReglaCalidad("cupon", "str", obligatoria=False)

lote = [
    {"id_pedido": 5001, "cliente": "C-17", "importe": 89.9, "unidades": 2},
    {"id_pedido": 5002, "cliente": "C-03", "importe": "45,00", "unidades": 1},
    {"id_pedido": 5003, "importe": 12.5, "unidades": 0, "cupon": "BF26"},
    {"id_pedido": 5004, "cliente": "C-17", "importe": 230.0, "unidades": 4, "cupon": "BF26"},
    {"id_pedido": 5005, "cliente": "C-88", "importe": -5.0, "unidades": 1, "cupon": 10},
]
validador.procesar(lote)
print(validador)
print([r["id_pedido"] for r in validador.validos])
print(ReglaCalidad("importe", "float", minimo=0.01), ReglaCalidad("cupon", "str", obligatoria=False))