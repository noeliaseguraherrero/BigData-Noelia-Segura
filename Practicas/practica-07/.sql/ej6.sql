SELECT nombre_usuario
FROM usuarios
WHERE nombre_usuario LIKE '%!_%' ESCAPE '!'
ORDER BY nombre_usuario ASC;