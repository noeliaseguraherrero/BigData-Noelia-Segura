-- 1. Playlist 1
INSERT INTO dbo.playlist_canciones (playlist_id, cancion_id)
VALUES (1, 103), (1, 104), (1, 113);

-- 2. Playlist 2
INSERT INTO dbo.playlist_canciones (playlist_id, cancion_id)
VALUES (2, 106), (2, 107), (2, 110);

-- 3. Playlist 3 (Mediante JOIN con géneros)
INSERT INTO dbo.playlist_canciones (playlist_id, cancion_id)
SELECT 3, c.cancion_id
FROM canciones c
JOIN generos g ON c.genero_id = g.genero_id
WHERE g.nombre IN ('House', 'Techno');