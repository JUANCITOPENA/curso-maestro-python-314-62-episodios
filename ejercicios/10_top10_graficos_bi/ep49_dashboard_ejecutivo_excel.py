# Requiere: pip install matplotlib pandas openpyxl
import pandas as pd, matplotlib.pyplot as plt

# 1) Leer ventas reales desde libro de Excel
df = pd.read_excel('ventas_comercial.xlsx', engine='openpyxl')
total  = df['Ingreso_RD'].sum()
margen = (total - df['Costo_RD'].sum()) / total * 100
top = df.sort_values('Ingreso_RD', ascending=False)
print(f'KPI Ventas: RD$ {total:,} | Margen: {margen:.1f}%')

# 2) Construir Dashboard 1x2 y exportar en HD
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.barh(top['Categoria'], top['Ingreso_RD'], color='#38BDF8')
ax2.pie(top['Ingreso_RD'], labels=top['Categoria'], autopct='%1.0f%%')
fig.suptitle(f'DASHBOARD BI | Ventas: RD$ {total:,} | Margen: {margen:.1f}%')
plt.tight_layout(); plt.savefig('dashboard_bi.png', dpi=150)
