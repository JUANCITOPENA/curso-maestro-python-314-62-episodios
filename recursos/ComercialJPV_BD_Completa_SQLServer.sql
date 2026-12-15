/* ============================================================================
   BASE DE DATOS COMERCIAL COMPLETA — CURSO MAESTRO PYTHON 3.14 + SQL SERVER
   Autor: Ing. Juancito Peña Vizcaíno (Arquitecto Digital)
   Incluye: Creación de BD, 3 Tablas (3FN + IDENTITY + FK + CHECK), Datos Semilla,
            CRUD completo (INSERT, SELECT, UPDATE, DELETE), JOINs, CTE y Vista.
   ============================================================================ */

-- 1. CREAR Y ACTIVAR LA BASE DE DATOS
IF DB_ID('ComercialJPV') IS NULL
    CREATE DATABASE ComercialJPV;
GO
USE ComercialJPV;
GO

-- 2. LIMPIAR OBJETOS SI EXISTEN (ORDEN SEGURO POR LLAVES FORÁNEAS)
IF OBJECT_ID('dbo.vw_ReporteVentas', 'V') IS NOT NULL DROP VIEW dbo.vw_ReporteVentas;
IF OBJECT_ID('dbo.Ventas', 'U') IS NOT NULL DROP TABLE dbo.Ventas;
IF OBJECT_ID('dbo.Productos', 'U') IS NOT NULL DROP TABLE dbo.Productos;
IF OBJECT_ID('dbo.Clientes', 'U') IS NOT NULL DROP TABLE dbo.Clientes;
GO

-- 3. TABLA CLIENTES (PK INT IDENTITY)
CREATE TABLE dbo.Clientes (
    ClienteId INT IDENTITY(1,1) PRIMARY KEY,
    Nombre    NVARCHAR(80) NOT NULL,
    Ciudad    NVARCHAR(50) NOT NULL,
    Email     NVARCHAR(100) NULL
);
GO

-- 4. TABLA PRODUCTOS (PK INT IDENTITY + CHECK)
CREATE TABLE dbo.Productos (
    ProductoId INT IDENTITY(1,1) PRIMARY KEY,
    Nombre     NVARCHAR(80) NOT NULL,
    PrecioRD   DECIMAL(10,2) NOT NULL CHECK (PrecioRD > 0)
);
GO

-- 5. TABLA VENTAS (HECHOS + 2 LLAVES FORÁNEAS + INTEGRIDAD REFERENCIAL)
CREATE TABLE dbo.Ventas (
    VentaId    INT IDENTITY(1,1) PRIMARY KEY,
    ClienteId  INT NOT NULL FOREIGN KEY REFERENCES dbo.Clientes(ClienteId),
    ProductoId INT NOT NULL FOREIGN KEY REFERENCES dbo.Productos(ProductoId),
    Cantidad   INT NOT NULL CHECK (Cantidad > 0),
    Fecha      DATETIME NOT NULL DEFAULT GETDATE()
);
GO

-- 6. INSERTAR DATOS SEMILLA (1 REGISTRO Y MÚLTIPLES EN BLOQUE)
INSERT INTO dbo.Clientes (Nombre, Ciudad, Email) VALUES
    ('Ana Pérez',  'Santo Domingo', 'ana.perez@correo.com'),
    ('Luis Gómez', 'Santiago',      'luis.gomez@correo.com'),
    ('María Peña', 'La Vega',       'maria.pena@correo.com');

INSERT INTO dbo.Productos (Nombre, PrecioRD) VALUES
    ('Laptop Pro',  45000.00),
    ('Monitor 4K',  18500.00),
    ('Mouse Gamer',  1200.00);

INSERT INTO dbo.Ventas (ClienteId, ProductoId, Cantidad) VALUES
    (1, 1, 2),  -- Ana Pérez: 2 x Laptop Pro = RD$ 90,000
    (2, 2, 3),  -- Luis Gómez: 3 x Monitor 4K = RD$ 55,500
    (3, 3, 5);  -- María Peña: 5 x Mouse Gamer = RD$ 6,000
GO

-- 7. VISTA COMERCIAL AVANZADA (USADA POR PYTHON, EXCEL Y PDF)
CREATE OR ALTER VIEW dbo.vw_ReporteVentas AS
SELECT
    v.VentaId,
    v.Fecha,
    c.Nombre AS Cliente,
    c.Ciudad,
    p.Nombre AS Producto,
    v.Cantidad,
    p.PrecioRD,
    (v.Cantidad * p.PrecioRD) AS TotalRD
FROM dbo.Ventas v
INNER JOIN dbo.Clientes c  ON v.ClienteId  = c.ClienteId
INNER JOIN dbo.Productos p ON v.ProductoId = p.ProductoId;
GO

-- 8. CONSULTAS DE VERIFICACIÓN (SELECT, CTE Y ORDEN LÓGICO)
SELECT * FROM dbo.vw_ReporteVentas ORDER BY TotalRD DESC;

WITH VentasVIP AS (
    SELECT Cliente, SUM(TotalRD) AS TotalComprado
    FROM dbo.vw_ReporteVentas
    GROUP BY Cliente
)
SELECT Cliente, TotalComprado
FROM VentasVIP
WHERE TotalComprado > 50000
ORDER BY TotalComprado DESC;
GO
