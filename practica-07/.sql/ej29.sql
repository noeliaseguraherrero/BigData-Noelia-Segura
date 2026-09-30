CREATE TABLE dbo.playlists (
    playlist_id INT IDENTITY(1,1) NOT NULL, -- playlist_id	int	Clave primaria, autonumérica empezando en 1
    usuario_id INT NOT NULL, -- usuario_id	int	Obligatoria. Clave foránea a usuarios
    nombre NVARCHAR(100) NOT NULL,-- nombre	nvarchar(100)	Obligatoria
    -- es_publica	bit	Obligatoria. Por defecto 0
    es_publica BIT NOT NULL CONSTRAINT DF_playlists_es_publica DEFAULT 0, 
    -- fecha_creacion	datetime2(0)	Obligatoria. Por defecto, la fecha y hora actuales
    fecha_creacion DATETIME2(0) NOT NULL CONSTRAINT DF_playlists_fecha_creacion DEFAULT SYSDATETIME(),

    CONSTRAINT PK_playlists PRIMARY KEY CLUSTERED (playlist_id),
    CONSTRAINT FK_playlists_usuarios FOREIGN KEY (usuario_id) REFERENCES dbo.usuarios(usuario_id),
    CONSTRAINT UQ_playlists_usuario_nombre UNIQUE (usuario_id, nombre)
);