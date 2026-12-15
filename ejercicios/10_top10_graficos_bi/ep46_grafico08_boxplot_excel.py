# Requiere: pip install seaborn matplotlib pandas openpyxl
import pandas as pd, seaborn as sns, matplotlib.pyplot as plt

# Ejemplo 1: Datos en linea (Sueldos con outlier)
sueldos = [35, 38, 40, 42, 45, 48, 120]  # 120 es outlier
plt.boxplot(sueldos); plt.savefig('ej1_box.png')

# Ejemplo 2: Auditoria leyendo inventario.xlsx
df = pd.read_excel('inventario.xlsx', engine='openpyxl')
print(df.groupby('Categoria')['Precio_RD'].median())
fig, ax = plt.subplots(figsize=(8, 4))
sns.boxplot(data=df, x='Categoria', y='Precio_RD', ax=ax)
ax.set_title('Auditoria de Precios y Outliers (Excel)')
plt.tight_layout(); plt.savefig('ej2_boxplot_excel.png', dpi=150)
