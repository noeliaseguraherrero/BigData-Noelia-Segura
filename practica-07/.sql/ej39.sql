-- 1. Borrar primero la tabla hija (playlist_canciones) si existe
IF OBJECT_ID('dbo.playlist_canciones', 'U') IS NOT NULL
    DROP TABLE dbo.playlist_canciones;

-- 2. Borrar después la tabla padre (playlists) si existe
IF OBJECT_ID('dbo.playlists', 'U') IS NOT NULL
    DROP TABLE dbo.playlists;

-- 3. Comprobar que han vuelto a quedar exactamente las 8 tablas originales
SELECT name 
FROM sys.tables 
ORDER BY name ASC;