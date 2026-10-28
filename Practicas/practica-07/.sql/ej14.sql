SELECT 
    reproduccion_id,
    -- La columna original es de tipo datetime2 (que incluye fecha y hora detallada). 
    -- Para cambiar el tipo de datos al vuelo (castear), usamos la función 
    -- CAST(expresion AS nuevo_tipo). Al pasar de datetime2 a date recortamos la hora, 
    --y al pasar a time(0) recortamos la fecha y los milisegundos.
    CAST(fecha_hora AS DATE) AS fecha,
    CAST(fecha_hora AS TIME(0)) AS hora,
    segundos_escuchados
FROM reproducciones
WHERE usuario_id = 3
ORDER BY fecha_hora;