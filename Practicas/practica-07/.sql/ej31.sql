-- 1. Añadir la columna descripcion
ALTER TABLE dbo.playlists
ADD descripcion NVARCHAR(200) NULL;

-- 2. Añadir la restricción CHECK para el nombre mínimo de 3 caracteres
ALTER TABLE dbo.playlists
ADD CONSTRAINT CK_playlists_nombre_minimo CHECK (LEN(nombre) >= 3);