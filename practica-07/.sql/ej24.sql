SELECT u.nombre_usuario, u.plan_suscripcion, u.fecha_alta
FROM usuarios u
LEFT JOIN reproducciones r ON r.usuario_id = u.usuario_id
WHERE r.reproduccion_id IS NULL