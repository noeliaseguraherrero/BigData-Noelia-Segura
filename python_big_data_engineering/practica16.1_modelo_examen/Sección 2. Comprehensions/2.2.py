# Crea con una list comprehension una lista en la que cada paquete aparezca como `"LIGERO"` si pesa menos de 5 kg o como `"PESADO"` en caso contrario. Después, muestra cuántos paquetes son pesados.

pesos = [0.5, 3.2, 12.0, 1.1, 25.4, 7.8]

clasificacion = ["LIGERO" if peso < 5 else "PESADO" for peso in pesos]
print(clasificacion)