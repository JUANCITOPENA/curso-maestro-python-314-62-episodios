import pyodbc
CONN = 'DRIVER={ODBC Driver 17 for SQL Server};SERVER=(localdb)\\MSSQLLocalDB;DATABASE=ComercialJPV;Trusted_Connection=yes;'
def conectar():
    return pyodbc.connect(CONN)

def crear_producto(nombre: str, precio: float):
    if not nombre.strip() or precio <= 0:
        return print('[ERROR] Nombre vacio o precio invalido')
    with conectar() as c:
        c.cursor().execute('INSERT INTO Productos (Nombre, PrecioRD) VALUES (?, ?)', (nombre.strip(), precio))
        c.commit()
        print(f'[OK] Creado: {nombre} -> RD$ {precio:,.2f}')

def listar_productos():
    with conectar() as c:
        filas = c.cursor().execute('SELECT ProductoId, Nombre, PrecioRD FROM Productos ORDER BY ProductoId').fetchall()
        for pid, nom, pr in filas:
            print(f'#{pid:02d} | {nom:15} | RD$ {pr:,.2f}')
crear_producto('Teclado RGB', 3500); listar_productos()
