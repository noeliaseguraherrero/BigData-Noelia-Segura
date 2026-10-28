SELECT e.nombre AS empleado, e.puesto, 
	COALESCE(em.nombre, '(sin jefe)') AS jefe
FROM empleados e
LEFT JOIN empleados em ON e.jefe_id = em.empleado_id
ORDER BY e.empleado_id
-- e representa al empleado normal de la fila.
-- Miramos su columna e.jefe_id (que contiene, por ejemplo, el número de su jefe).
-- Usamos ese número para buscar en la segunda tabla (em) el registro donde su empleado_id 
--coincida con ese jefe_id.
-- Si el empleado es el CEO, su jefe_id será NULL, el LEFT JOIN no encontrará coincidencia,
--y el COALESCE entrará en acción para poner amablemente '(sin jefe)'.