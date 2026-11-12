valoraciones = [4, 7, 5, 9, 3]

resultado_1 = [v for v in valoraciones if v >= 5]
resultado_2 = ["POSITIVA" if v >= 5 else "NEGATIVA" for v in valoraciones]

print(resultado_1)
print(resultado_2)

# 7, 5, 9
# NEGATIVA, POSITIVA, POSITIVA, POSITIVA, NEGATIVA
# Acerté!