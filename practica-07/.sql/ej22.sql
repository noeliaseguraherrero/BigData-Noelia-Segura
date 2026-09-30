SELECT r.fecha_hora, u.nombre_usuario, c.titulo, a.nombre AS artista
FROM reproducciones r
INNER JOIN usuarios u ON r.usuario_id = u.usuario_id
INNER JOIN canciones c ON r.cancion_id = c.cancion_id
INNER JOIN artistas a ON a.artista_id = c.artista_id
WHERE r.fecha_hora >= '2026-09-16 00:00:00' 
  AND r.fecha_hora < '2026-09-17 00:00:00'
ORDER BY r.fecha_hora