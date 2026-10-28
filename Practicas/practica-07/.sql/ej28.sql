-- UNION une verticalmente los resultados de dos consultas diferentes y elimina automáticamente 
-- los duplicados (si España aparece en artistas y en usuarios, solo la muestra una vez).

-- UNION ALL une los resultados sin eliminar duplicados, acumulando todas las filas de ambas 
-- consultas. Por eso el enunciado indica que con UNION ALL salen 17 filas en total.

SELECT pais FROM artistas
UNION
SELECT pais FROM usuarios
ORDER BY pais ASC;