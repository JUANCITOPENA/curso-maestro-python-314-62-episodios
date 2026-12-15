import pandas as pd
# Ejemplo 1: Crear DataFrame de ventas reales
datos = {
    'Producto':  ['Laptop Pro', 'Mouse Gamer', 'Monitor 4K'],
    'Cantidad':  [2, 10, 3],
    'Precio_RD': [45000, 1200, 18500],
}
df = pd.DataFrame(datos)
df['Total_RD'] = df['Cantidad'] * df['Precio_RD']

# Ejemplo 2: Agregar fila de Gran Total y exportar Excel
gran_total = df['Total_RD'].sum()
df.to_excel('reporte_ventas.xlsx', sheet_name='Ventas_2026',
            index=False, engine='openpyxl')
print(df.to_string(index=False))
print(f'Gran Total Exportado: RD$ {gran_total:,}')
