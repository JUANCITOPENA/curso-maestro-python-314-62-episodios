import pyodbc
CONN = 'DRIVER={ODBC Driver 17 for SQL Server};SERVER=(localdb)\\MSSQLLocalDB;DATABASE=ComercialJPV;Trusted_Connection=yes;'
def actualizar_producto(pid: int, nombre: str, precio: float):
    with pyodbc.connect(CONN) as c:
        cur = c.cursor()
        cur.execute('UPDATE Productos SET Nombre=?, PrecioRD=? WHERE ProductoId=?', (nombre, precio, pid))
        c.commit()
        print(f'[OK] Filas actualizadas: {cur.rowcount}')

def eliminar_producto(pid: int, confirmar: str):
    if confirmar.strip().upper() != 'S':
        return print('[CANCELADO] Operacion abortada por usuario')
    try:
        with pyodbc.connect(CONN) as c:
            cur = c.cursor()
            cur.execute('DELETE FROM Productos WHERE ProductoId=?', (pid,))
            c.commit(); print(f'[OK] Eliminadas: {cur.rowcount}')
    except pyodbc.Error as err:
        print(f'[PROTEGIDO FK] Tiene ventas asociadas: {err}')
actualizar_producto(3, 'Teclado Mecanico RGB', 3900)
