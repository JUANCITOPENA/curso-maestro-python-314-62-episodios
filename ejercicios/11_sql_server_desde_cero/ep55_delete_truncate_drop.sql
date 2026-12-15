-- Tabla temporal de prueba segura
CREATE TABLE #Prueba (Id INT IDENTITY(1,1), Dato NVARCHAR(30));
INSERT INTO #Prueba (Dato) VALUES ('A'), ('B'), ('C');

-- 1) DELETE (DML): Borra solo filas que cumplen WHERE
DELETE FROM #Prueba WHERE Id = 2; -- Mantiene estructura e ID

-- 2) TRUNCATE (DDL): Vacia TODA la tabla y reinicia IDENTITY
TRUNCATE TABLE #Prueba; -- Sin WHERE, siguiente ID vuelve a 1

-- 3) DROP (DDL): Destruye la tabla completa (irreversible)
DROP TABLE #Prueba; -- La tabla deja de existir
