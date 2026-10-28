-- Satélite de Cliente para la nueva venta (si procede)
INSERT INTO dbo.Sat_Cliente (HubClienteKey, FechaCarga, ClienteNombre, RecordSource)
SELECT h.HubClienteKey, s.FechaCarga, s.ClienteNombre, s.RecordSource
FROM dbo.Stage_Ventas AS s
JOIN dbo.Hub_Cliente AS h ON h.ClienteID = s.ClienteID
WHERE s.VentaID = 4
  AND NOT EXISTS (
      SELECT 1 FROM dbo.Sat_Cliente AS sc 
      WHERE sc.HubClienteKey = h.HubClienteKey AND sc.FechaCarga = s.FechaCarga
  );

-- Satélite de Producto para la nueva venta
INSERT INTO dbo.Sat_Producto (HubProductoKey, FechaCarga, ProductoNombre, RecordSource)
SELECT h.HubProductoKey, s.FechaCarga, s.ProductoNombre, s.RecordSource
FROM dbo.Stage_Ventas AS s
JOIN dbo.Hub_Producto AS h ON h.ProductoID = s.ProductoID
WHERE s.VentaID = 4
  AND NOT EXISTS (
      SELECT 1 FROM dbo.Sat_Producto AS sp 
      WHERE sp.HubProductoKey = h.HubProductoKey AND sp.FechaCarga = s.FechaCarga
  );
GO