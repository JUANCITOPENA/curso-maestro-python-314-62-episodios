-- Paso 1: Instalar SQL Server Express (gratis) + SSMS
-- Paso 2: Crear Login en el servidor y Usuario en la BD
CREATE LOGIN app_lectura WITH PASSWORD = 'ClaveFuerte#2026!';
USE ComercialJPV;
CREATE USER app_lectura FOR LOGIN app_lectura;

-- Paso 3: Permisos DCL (Minimo Privilegio)
GRANT SELECT ON SCHEMA::dbo TO app_lectura;
-- Si necesitas revocar un permiso peligroso:
REVOKE DELETE ON SCHEMA::dbo FROM app_lectura;
SELECT name, type_desc FROM sys.database_principals
WHERE name = 'app_lectura';
