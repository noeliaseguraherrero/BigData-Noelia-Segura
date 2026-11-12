# Usa una sola list comprehension para obtener los precios con IVA (21 %), pero solo de los productos que cuestan más de 10 € sin IVA. Redondea cada precio a 2 decimales.

precios = [8.50, 12.00, 3.20, 45.90, 19.99, 7.00]

precios_con_iva = [ round(precio * 1.21, 2)for precio in precios if precio > 10]
print(precios_con_iva)