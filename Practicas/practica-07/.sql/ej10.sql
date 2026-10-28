SELECT titulo
FROM canciones
ORDER BY titulo ASC -- La paginación en SQL Server exige que los datos estén ordenados
-- OFFSET y FETCH): Nos saltamos 5 filas (la página 1 completa) y tomamos las siguientes 5.
OFFSET 5 ROWS -- Cuántas filas nos saltamos (ignoramos) desde el principio.
FETCH NEXT 5 ROWS ONLY; -- Cuántas filas queremos traer una vez hecho el salto.