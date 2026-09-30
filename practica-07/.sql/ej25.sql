SELECT ar.nombre AS artista, 
	-- Si usas COUNT(r.reproduccion_id), los valores nulos generados por el LEFT JOIN
	--se ignoran correctamente, por lo que Sara Cometa muestra 0.
	COUNT(r.reproduccion_id) AS reproducciones
FROM artistas ar
LEFT JOIN canciones c ON  ar.artista_id = c.artista_id
LEFT JOIN reproducciones r ON c.cancion_id = r.cancion_id
GROUP BY ar.nombre
ORDER BY COUNT(r.reproduccion_id) DESC, ar.nombre