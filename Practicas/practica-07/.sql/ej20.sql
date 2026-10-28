SELECT u.plan_suscripcion, r.tipo_contenido,
COUNT(r.reproduccion_id) AS reproducciones
FROM reproducciones r
INNER JOIN usuarios u ON r.usuario_id = u.usuario_id
GROUP BY u.plan_suscripcion, r.tipo_contenido
ORDER BY u.plan_suscripcion, r.tipo_contenido