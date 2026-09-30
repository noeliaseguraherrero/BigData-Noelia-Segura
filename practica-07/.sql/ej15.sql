SELECT COUNT(*) AS num_canciones,
	MIN(duracion_seg) AS duracion_min,
	MAX(duracion_seg) AS duracion_max,
	AVG(duracion_seg) AS media_entera,
	-- Para forzar que aparezcan decimales precisos, debemos convertir (castear) 
	-- al menos uno de los valores a tipo decimal o flotante antes de dividir
	CAST(SUM(duracion_seg) AS DECIMAL(10,2)) / COUNT(*) AS media_decimal
FROM canciones;