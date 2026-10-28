SELECT 
    r.fecha_hora,
    u.nombre_usuario,
    -- COALESCE para que si el título o el artista son nulos, 
    -- devuelva los textos por defecto (Anuncio) y -.
    COALESCE(c.titulo, '(Anuncio)') AS titulo,
    COALESCE(ar.nombre, '-') AS artista
FROM reproducciones r
LEFT JOIN usuarios u ON r.usuario_id = u.usuario_id
LEFT JOIN canciones c ON r.cancion_id = c.cancion_id
LEFT JOIN artistas ar ON c.artista_id = ar.artista_id
WHERE r.fecha_hora >= '2026-09-16 00:00:00' 
  AND r.fecha_hora < '2026-09-17 00:00:00'
ORDER BY r.fecha_hora ASC;