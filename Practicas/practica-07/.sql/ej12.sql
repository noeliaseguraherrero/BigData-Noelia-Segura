SELECT nombre,
	-- CONCAT(nombre, ' (', pais, ')') AS etiqueta,
	nombre || ' (' || pais || ')' AS etiqueta, 
	LEN(nombre) AS longitud
FROM artistas
ORDER BY nombre