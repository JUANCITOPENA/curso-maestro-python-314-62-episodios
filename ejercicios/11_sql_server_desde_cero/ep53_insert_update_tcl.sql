-- 1) INSERT de 1 registro vs multiples registros en bloque
INSERT INTO Clientes (Nombre, Ciudad) VALUES ('Ana Pérez','Santo Domingo');
INSERT INTO Productos (Nombre, PrecioRD) VALUES
    ('Laptop Pro', 45000), ('Monitor 4K', 18500), ('Mouse Gamer', 1200);

-- 2) UPDATE 1 campo vs varios campos (SIEMPRE con WHERE)
UPDATE Productos SET PrecioRD = 46500 WHERE ProductoId = 1;
UPDATE Clientes  SET Nombre='Ana M. Pérez', Ciudad='Santiago' WHERE ClienteId=1;

-- 3) TCL: Transaccion segura con BEGIN TRAN + COMMIT
BEGIN TRANSACTION;
    UPDATE Productos SET PrecioRD = PrecioRD * 1.05 WHERE ProductoId = 2;
COMMIT TRANSACTION; -- O ROLLBACK TRANSACTION si hubo error
