-- Insertar nuevos clientes si no existen
INSERT INTO dbo.Hub_Cliente (ClienteID, FechaCarga, RecordSource)
SELECT DISTINCT s.ClienteID, s.FechaCarga, s.RecordSource
FROM dbo.Stage_Ventas AS s
WHERE s.VentaID = 4
  AND NOT EXISTS (
      SELECT 1 FROM dbo.Hub_Cliente AS h WHERE h.ClienteID = s.ClienteID
  );

-- Insertar nuevos productos si no existen
INSERT INTO dbo.Hub_Producto (ProductoID, FechaCarga, RecordSource)
SELECT DISTINCT s.ProductoID, s.FechaCarga, s.RecordSource
FROM dbo.Stage_Ventas AS s
WHERE s.VentaID = 4
  AND NOT EXISTS (
      SELECT 1 FROM dbo.Hub_Producto AS p WHERE p.ProductoID = s.ProductoID
  );
GO