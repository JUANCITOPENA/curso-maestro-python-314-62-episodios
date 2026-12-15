# Requiere: pip install seaborn matplotlib pandas
import pandas as pd, seaborn as sns, matplotlib.pyplot as plt

# Ejemplo 1: Datos en linea (Publicidad vs Ventas)
pub = [10, 20, 30, 40, 50]; vta = [110, 165, 220, 290, 360]
plt.scatter(pub, vta); plt.savefig('ej1_scatter.png')

# Ejemplo 2: Leer dataset CSV directo desde URL web
url = 'https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv'
df = pd.read_csv(url)
print(df[['total_bill', 'tip']].head(3).to_string(index=False))
fig, ax = plt.subplots(figsize=(8, 4))
sns.regplot(data=df, x='total_bill', y='tip', ax=ax)
ax.set_title('Cuenta Total vs Propina (Desde URL)')
plt.tight_layout(); plt.savefig('ej2_scatter_url.png', dpi=150)
