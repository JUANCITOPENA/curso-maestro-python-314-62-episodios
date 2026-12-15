# Requiere: pip install plotly pandas matplotlib
import pandas as pd, plotly.express as px

# Ejemplo 1: Grafico interactivo rapido desde diccionario
datos = {'Mes': ['Ene','Feb','Mar','Abr'], 'Ventas': [120,145,138,172]}
fig1 = px.bar(datos, x='Mes', y='Ventas', title='Ventas Interactivas')
fig1.write_html('ej1_interactivo.html')

# Ejemplo 2: Leer URL en vivo y exportar grafico Plotly HTML
url = 'https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv'
df = pd.read_csv(url)
res = df.groupby('day', as_index=False)['total_bill'].sum()
fig2 = px.bar(res, x='day', y='total_bill', color='day', title='Ventas por Dia (URL)')
fig2.write_html('reporte_interactivo.html')
print('Web interactiva lista: reporte_interactivo.html')
