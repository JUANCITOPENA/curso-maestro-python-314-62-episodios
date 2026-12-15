# Requiere: pip install seaborn matplotlib pandas
import pandas as pd, seaborn as sns, matplotlib.pyplot as plt

# Ejemplo 1: Distribucion de edades desde lista
edades = [22, 25, 25, 28, 30, 31, 35, 40, 42]
plt.hist(edades, bins=5); plt.savefig('ej1_hist.png')

# Ejemplo 2: Tickets de compra leyendo tickets.csv
df = pd.read_csv('tickets.csv')
print(f'Media: RD$ {df["Monto"].mean():,.0f} | Total: {len(df)}')
fig, ax = plt.subplots(figsize=(8, 4))
sns.histplot(df['Monto'], bins=10, kde=True, color='#00B4D8', ax=ax)
ax.set_title('Distribucion de Tickets de Compra (CSV)')
plt.tight_layout(); plt.savefig('ej2_hist_csv.png', dpi=150)
