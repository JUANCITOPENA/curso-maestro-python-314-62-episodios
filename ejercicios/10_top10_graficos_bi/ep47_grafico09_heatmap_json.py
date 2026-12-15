# Requiere: pip install seaborn matplotlib pandas
import pandas as pd, seaborn as sns, matplotlib.pyplot as plt

# Ejemplo 1: Matriz 2D de trafico dia vs hora
mat = [[12, 28, 45, 32], [18, 52, 88, 64], [10, 35, 70, 48]]
sns.heatmap(mat, annot=True); plt.savefig('ej1_heat.png')

# Ejemplo 2: Mapa de calor leyendo archivo trafico.json
df = pd.read_json('trafico.json')
print(df.to_string())
fig, ax = plt.subplots(figsize=(8, 4))
sns.heatmap(df, annot=True, fmt='d', cmap='YlOrRd', ax=ax)
ax.set_title('Mapa de Calor: Horas Pico (JSON)')
plt.tight_layout(); plt.savefig('ej2_heatmap_json.png', dpi=150)
