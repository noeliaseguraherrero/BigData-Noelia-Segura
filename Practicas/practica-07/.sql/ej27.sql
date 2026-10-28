SELECT 
    g.nombre AS genero,
    COUNT(*) AS reproducciones_validas,
    CAST(SUM(r.segundos_escuchados * 1.0) / 60 AS DECIMAL(10,1)) AS minutos
FROM generos g
INNER JOIN canciones c ON g.genero_id = c.genero_id
INNER JOIN reproducciones r ON c.cancion_id = r.cancion_id
WHERE r.tipo_contenido = 'Canción' AND
    r.segundos_escuchados >= 30
GROUP BY g.nombre
--para traerte únicamente los géneros que superan las 3 reproducciones.
HAVING COUNT(*) > 3 --
ORDER BY reproducciones_validas DESC;
