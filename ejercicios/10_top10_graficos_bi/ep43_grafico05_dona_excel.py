# Requiere: pip install matplotlib pandas openpyxl
import pandas as pd, matplotlib.pyplot as plt

# Ejemplo 1: Pastel rapido desde listas en linea
areas = ['Nomina', 'Tech', 'Mkt']; pct = [50, 30, 20]
plt.pie(pct, labels=areas, autopct='%1.0f%%'); plt.savefig('ej1_pie.png')

# Ejemplo 2: Dona moderna leyendo presupuesto desde Excel
df = pd.read_excel('gastos.xlsx', engine='openpyxl')
print(df.to_string(index=False))
fig, ax = plt.subplots(figsize=(7, 5))
ax.pie(df['Monto_RD'], labels=df['Area'], autopct='%1.0f%%',
       startangle=90, wedgeprops={'width': 0.45})
ax.set_title('Distribucion de Presupuesto (Excel)')
plt.tight_layout(); plt.savefig('ej2_dona_excel.png', dpi=150)
