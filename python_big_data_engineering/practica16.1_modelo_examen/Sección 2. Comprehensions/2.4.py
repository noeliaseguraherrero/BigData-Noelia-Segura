# Un cine guarda cuántas butacas quedan libres en cada sala para la sesión de esta noche:

# Con **comprehensions**, crea:

# 1. Una **lista** con los nombres de las salas completas (0 butacas libres). Para esta usa una list comprehension.
# 2. Un diccionario que asocie cada sala con un estado:
#     - `"COMPLETA"` si tiene 0 butacas libres;
#     - `"ÚLTIMAS PLAZAS"` si tiene menos de 10;
#     - `"DISPONIBLE"` en cualquier otro caso.
# 3. Un diccionario solo con las salas que **no** están completas, en el que el valor sea el **porcentaje de ocupación**, sabiendo que todas las salas tienen 150 butacas. Redondea a 1 decimal.

butacas_libres = {"Sala 1": 0, "Sala 2": 34, "Sala 3": 6, "Sala 4": 0, "Sala 5": 120}

salas_completas = [nombre for nombre, valor in butacas_libres.items() if valor == 0]

print(salas_completas)

estados = {nombre: "COMPLETA" if libres == 0 else "ÚLTIMAS PLAZAS" if libres < 10 else "DISPONIBLE"
            for nombre, libres in butacas_libres.items()}

print(estados)

ocupacion = {nombre: round((150 - libres) / 150 * 100, 1)
                      for nombre, libres in butacas_libres.items() 
                        if libres > 0}

print(ocupacion)