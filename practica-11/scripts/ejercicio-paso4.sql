-- Insertar la nueva relación en el Link
INSERT INTO dbo.Link_Venta
    (VentaID, HubClienteKey, HubProductoKey, FechaCarga, RecordSource)
SELECT s.VentaID, c.HubClienteKey, p.HubProductoKey,
       s.FechaCarga, s.RecordSource
FROM dbo.Stage_Ventas AS s
JOIN dbo.Hub_Cliente AS c ON s.ClienteID = c.ClienteID
JOIN dbo.Hub_Producto AS p ON s.ProductoID = p.ProductoID
WHERE s.VentaID = 4
  AND NOT EXISTS (
      SELECT 1 FROM dbo.Link_Venta AS l WHERE l.VentaID = s.VentaID
  );

-- Insertar los detalles de la venta en su Satélite
INSERT INTO dbo.Sat_Venta
    (LinkVentaKey, FechaCarga, FechaVenta, Cantidad, RecordSource)
SELECT l.LinkVentaKey, s.FechaCarga, s.FechaVenta,
       s.Cantidad, s.RecordSource
FROM dbo.Stage_Ventas AS s
JOIN dbo.Link_Venta AS l ON s.VentaID = l.VentaID
WHERE s.VentaID = 4
  AND NOT EXISTS (
      SELECT 1 FROM dbo.Sat_Venta AS sv 
      WHERE sv.LinkVentaKey = l.LinkVentaKey AND sv.FechaCarga = s.FechaCarga
  );
GO