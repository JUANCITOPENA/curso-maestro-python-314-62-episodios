# Terminal: pip install fpdf2 pandas pyodbc
from datetime import date
import pyodbc, pandas as pd
from fpdf import FPDF
CONN = 'DRIVER={ODBC Driver 17 for SQL Server};SERVER=(localdb)\\MSSQLLocalDB;DATABASE=ComercialJPV;Trusted_Connection=yes;'
with pyodbc.connect(CONN) as c:
    df = pd.read_sql('SELECT Cliente, Producto, TotalRD FROM vw_ReporteVentas', c)

pdf = FPDF(); pdf.add_page()
pdf.set_font('Helvetica', 'B', 14)
pdf.cell(0, 10, f'COMERCIAL JPV - VENTAS ({date.today()})', ln=1, align='C')
pdf.set_font('Helvetica', '', 11)
for _, r in df.iterrows():
    pdf.cell(65, 8, r['Cliente'], border=1)
    pdf.cell(65, 8, r['Producto'], border=1)
    pdf.cell(60, 8, f"RD$ {r['TotalRD']:,.2f}", border=1, ln=1)
pdf.set_font('Helvetica', 'B', 12)
pdf.cell(0, 10, f"GRAN TOTAL FACTURADO: RD$ {df['TotalRD'].sum():,.2f}", ln=1)
pdf.output('reporte_comercial_jpv.pdf')
print('[OK] PDF Comercial generado: reporte_comercial_jpv.pdf')
