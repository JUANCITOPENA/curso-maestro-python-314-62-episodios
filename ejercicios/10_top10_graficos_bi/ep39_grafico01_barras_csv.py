# Requiere: pip install matplotlib pandas
import pandas as pd, matplotlib.pyplot as plt

# Ejemplo 1: Datos en linea (Lista Python)
cats = ['Redes', 'Accesorios', 'Laptops']
tot  = [90, 160, 420]
plt.barh(cats, tot, color='#00B4D8'); plt.savefig('ej1_barras.png')

# Ejemplo 2: Leyendo archivo real ventas_equipo.csv
df = pd.read_csv('ventas_equipo.csv').sort_values('Ventas_RD')
print(df.to_string(index=False))
fig, ax = plt.subplots(figsize=(8, 4))
ax.barh(df['Vendedor'], df['Ventas_RD'], color='#00B4D8')
ax.set_title('Top Vendedores desde CSV (Miles RD$)')
plt.tight_layout(); plt.savefig('ej2_top_vendedores.png', dpi=150)
