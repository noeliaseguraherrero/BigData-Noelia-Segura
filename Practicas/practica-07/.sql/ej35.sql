-- 1. Actualizar descripción de la playlist 2
UPDATE dbo.playlists
SET descripcion = 'Guitarras para la oficina'
WHERE playlist_id = 2;

-- 2. Hacer públicas las playlists de usuarios Premium
UPDATE p
SET p.es_publica = 1
FROM dbo.playlists p
JOIN dbo.usuarios u ON p.usuario_id = u.usuario_id
WHERE u.plan_suscripcion = 'Premium';