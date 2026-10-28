SELECT TOP 2 WITH TIES reproduccion_id, usuario_id, cancion_id, segundos_escuchados
FROM reproducciones
ORDER BY segundos_escuchados DESC;

-- El SELECT TOP ... WITH TIES: Indicamos que queremos los 2 primeros, pero incluyendo empates.