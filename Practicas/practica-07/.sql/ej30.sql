CREATE TABLE dbo.playlist_canciones (
    playlist_id INT NOT NULL, -- playlist_id	int	Obligatoria. Clave foránea a playlists
    cancion_id INT NOT NULL, -- cancion_id	int	Obligatoria. Clave foránea a canciones
    -- fecha_agregada	datetime2(0)	Obligatoria. Por defecto, la fecha y hora actuales
    fecha_agregada DATETIME2(0) NOT NULL CONSTRAINT DF_playlist_canciones_fecha DEFAULT SYSDATETIME(),

    -- La clave primaria es compuesta (playlist_id, cancion_id): una canción no puede estar dos veces en
    -- la misma playlist.
    CONSTRAINT PK_playlist_canciones PRIMARY KEY CLUSTERED (playlist_id, cancion_id),
    CONSTRAINT FK_playlist_canciones_playlists FOREIGN KEY (playlist_id) REFERENCES dbo.playlists(playlist_id),
    CONSTRAINT FK_playlist_canciones_canciones FOREIGN KEY (cancion_id) REFERENCES dbo.canciones(cancion_id)
);