SELECT nombre_usuario, fecha_alta,
	-- función especializada fantástica para calcular diferencias entre fechas llamada 
	-- DATEDIFF(unidad, fecha_inicial, fecha_final). Como nos piden días, la unidad será DAY.
	DATEDIFF(DAY, fecha_alta, '2026-09-24') AS dias_antiguedad
FROM usuarios
ORDER BY dias_antiguedad DESC;