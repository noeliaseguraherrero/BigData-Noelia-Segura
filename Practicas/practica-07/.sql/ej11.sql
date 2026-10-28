SELECT titulo, duracion_seg,
	-- Cuando necesitamos evaluar condiciones múltiples de tipo "si es X, haz A; si es Y, haz B",
	-- utilizar la estructura condicional CASE WHEN ... THEN ... ELSE ... END.
CASE 
	WHEN duracion_seg < 180 THEN 'Corta'
	WHEN duracion_seg BETWEEN 180 AND 240 THEN 'Media'
	ELSE 'Larga'
END AS categoria
FROM canciones
WHERE artista_id = 5
ORDER BY titulo;