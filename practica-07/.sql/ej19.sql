SELECT 
    u.nombre_usuario,
    COUNT(*) AS reproducciones,
    SUM(r.segundos_escuchados) AS segundos
FROM reproducciones r
JOIN usuarios u ON r.usuario_id = u.usuario_id
-- WHERE actúa antes de agrupar: Su trabajo es limpiar la tabla y descartar las filas 
--que no nos interesan.
WHERE r.tipo_contenido = 'Canción'
GROUP BY u.nombre_usuario
-- HAVING actúa después de agrupar: Su única función en la vida es filtrar resultados agregados
HAVING COUNT(*) > 3 AND SUM(r.segundos_escuchados) > 800
ORDER BY segundos DESC;