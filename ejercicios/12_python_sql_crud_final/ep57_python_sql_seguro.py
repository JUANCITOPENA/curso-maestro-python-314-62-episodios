# Terminal: pip install pyodbc python-dotenv
import os, pyodbc
from dotenv import load_dotenv
load_dotenv()  # Carga credenciales seguras desde .env

# 1) Cadena de conexion ODBC profesional
conn_str = (
    'DRIVER={ODBC Driver 17 for SQL Server};'
    f"SERVER={os.getenv('SQL_SERVER', '(localdb)\\MSSQLLocalDB')};"
    f"DATABASE={os.getenv('SQL_DB', 'ComercialJPV')};"
    'Trusted_Connection=yes;'
)
# 2) Consulta parametrizada (?) sobre vista comercial
with pyodbc.connect(conn_str) as conn:
    cur = conn.cursor()
    sql = 'SELECT Cliente, Producto, TotalRD FROM vw_ReporteVentas WHERE TotalRD >= ?'
    cur.execute(sql, (50000,))
    for cli, prod, tot in cur.fetchall():
        print(f'{cli:12} | {prod:12} | RD$ {tot:,.2f}')
