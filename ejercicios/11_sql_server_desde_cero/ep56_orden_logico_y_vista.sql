-- ORDEN LOGICO DE EJECUCION EN SQL SERVER:
-- 1.FROM -> 2.JOIN -> 3.WHERE -> 4.GROUP BY -> 5.HAVING
-- 6.SELECT -> 7.DISTINCT -> 8.ORDER BY -> 9.TOP

-- Vista Comercial Avanzada para Python, Excel y PDF:
CREATE OR ALTER VIEW vw_ReporteVentas AS
SELECT v.VentaId, v.Fecha, c.Nombre AS Cliente, c.Ciudad,
       p.Nombre AS Producto, v.Cantidad, p.PrecioRD,
       (v.Cantidad * p.PrecioRD) AS TotalRD
FROM Ventas v
INNER JOIN Clientes c  ON v.ClienteId  = c.ClienteId
INNER JOIN Productos p ON v.ProductoId = p.ProductoId;
GO
SELECT TOP 5 * FROM vw_ReporteVentas ORDER BY TotalRD DESC;
