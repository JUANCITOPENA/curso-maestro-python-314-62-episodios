# Requiere: pip install matplotlib pandas openpyxl
import pandas as pd, matplotlib.pyplot as plt

# Ejemplo 1: Datos en linea (Trimestres en lista)
trim = ['Q1', 'Q2', 'Q3', 'Q4']; v = [280, 340, 315, 460]
plt.bar(trim, v, color='#34D399'); plt.savefig('ej1_col.png')

# Ejemplo 2: Leyendo libro real de Excel (.xlsx)
df = pd.read_excel('ventas_anuales.xlsx', engine='openpyxl')
print(df.to_string(index=False))
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(df['Trimestre'], df['Ventas_RD'], color='#38BDF8')
ax.set_title('Ventas por Trimestre desde Excel (Miles RD$)')
plt.tight_layout(); plt.savefig('ej2_columnas_excel.png', dpi=150)
