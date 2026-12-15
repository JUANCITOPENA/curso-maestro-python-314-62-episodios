-- 1) INNER JOIN uniendo las 3 tablas + filtro WHERE
SELECT c.Nombre AS Cliente, p.Nombre AS Producto, v.Cantidad,
       (v.Cantidad * p.PrecioRD) AS TotalRD
FROM Ventas v
INNER JOIN Clientes c  ON v.ClienteId  = c.ClienteId
INNER JOIN Productos p ON v.ProductoId = p.ProductoId
WHERE v.Cantidad >= 2;

-- 2) CTE (Prueba Tecnica): Clientes VIP > RD$ 50,000
WITH VentasCTE AS (
    SELECT c.Nombre, SUM(v.Cantidad * p.PrecioRD) AS Total
    FROM Ventas v JOIN Clientes c ON v.ClienteId=c.ClienteId
    JOIN Productos p ON v.ProductoId=p.ProductoId GROUP BY c.Nombre)
SELECT Nombre, Total FROM VentasCTE WHERE Total > 50000;
