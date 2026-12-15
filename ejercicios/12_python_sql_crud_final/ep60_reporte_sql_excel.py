# Terminal: pip install pandas openpyxl pyodbc
import pyodbc, pandas as pd
CONN = 'DRIVER={ODBC Driver 17 for SQL Server};SERVER=(localdb)\\MSSQLLocalDB;DATABASE=ComercialJPV;Trusted_Connection=yes;'

# 1) Leer Vista Comercial desde SQL Server a DataFrame
sql = 'SELECT Cliente, Producto, Cantidad, TotalRD FROM vw_ReporteVentas ORDER BY TotalRD DESC'
with pyodbc.connect(CONN) as c:
    df = pd.read_sql(sql, c)
gran_total = df['TotalRD'].sum()

# 2) Reporte formateado en Consola
print('=' * 52)
print('  REPORTE COMERCIAL DE VENTAS (SQL SERVER)')
print('=' * 52)
print(df.to_string(index=False))
print(f'GRAN TOTAL FACTURADO: RD$ {gran_total:,.2f}')

# 3) Exportar a Microsoft Excel (.xlsx) profesional
df.to_excel('reporte_ventas_sql.xlsx', sheet_name='Ventas_SQL', index=False, engine='openpyxl')
