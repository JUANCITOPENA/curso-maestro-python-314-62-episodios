CREATE DATABASE ComercialJPV; GO
USE ComercialJPV; GO
CREATE TABLE Clientes (
    ClienteId INT IDENTITY(1,1) PRIMARY KEY,
    Nombre    NVARCHAR(80) NOT NULL,
    Ciudad    NVARCHAR(50) NOT NULL);
CREATE TABLE Productos (
    ProductoId INT IDENTITY(1,1) PRIMARY KEY,
    Nombre     NVARCHAR(80) NOT NULL,
    PrecioRD   DECIMAL(10,2) CHECK (PrecioRD > 0));
CREATE TABLE Ventas (
    VentaId    INT IDENTITY(1,1) PRIMARY KEY,
    ClienteId  INT FOREIGN KEY REFERENCES Clientes(ClienteId),
    ProductoId INT FOREIGN KEY REFERENCES Productos(ProductoId),
    Cantidad   INT CHECK (Cantidad > 0),
    Fecha      DATETIME DEFAULT GETDATE());
