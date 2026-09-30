-- 1. Quitar la canción 110 de la playlist 2
DELETE FROM dbo.playlist_canciones
WHERE playlist_id = 2 AND cancion_id = 110;

-- 2. Intentar borrar la playlist 3 directamente (Lanzará el error Msg 547)
DELETE FROM dbo.playlists WHERE playlist_id = 3;

-- 3. Borrado correcto (Primero los hijos, luego el padre)
DELETE FROM dbo.playlist_canciones WHERE playlist_id = 3;
DELETE FROM dbo.playlists WHERE playlist_id = 3;