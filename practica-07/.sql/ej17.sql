SELECT dispositivo,
	COUNT(*) AS reproducciones,
	SUM(segundos_escuchados) AS segundos,
	-- Al multiplicar por 1.0, SQL Server convierte automáticamente el resultado de la suma en
	--un número decimal, preservando los decimales exactos antes de pasárselos al CAST.
	CAST(SUM(segundos_escuchados * 1.0) / 60 AS DECIMAL(10,1)) AS minutos
FROM reproducciones
-- Todas las columnas del SELECT que no tengan una función de agregación (como SUM o COUNT) 
-- deben aparecer obligatoriamente en el GROUP BY.
GROUP BY dispositivo
ORDER BY reproducciones DESC