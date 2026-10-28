SELECT a.nombre, c.titulo, g.nombre
FROM artistas a 
JOIN canciones c ON a.artista_id = c.artista_id
JOIN generos g ON a.genero_id = g.genero_id
WHERE a.pais = 'ES'
ORDER BY a.nombre, c.titulo
