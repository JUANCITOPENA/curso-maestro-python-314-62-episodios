# Terminal: pip install pandas openpyxl
import json, pandas as pd

# Ejemplo 1: Limpiar precios texto -> float y guardar JSON
crudos = [('A Light in the Attic', '£51.77'),
          ('Tipping the Velvet',   '£53.74'),
          ('Soumission',           '£50.10')]
catalogo = [{'titulo': t, 'precio': float(p.replace('£',''))} for t, p in crudos]
with open('catalogo.json', 'w', encoding='utf-8') as f:
    json.dump(catalogo, f, indent=2, ensure_ascii=False)

# Ejemplo 2: Exportar a Excel y calcular KPIs con Pandas
df = pd.DataFrame(catalogo)
df.to_excel('catalogo.xlsx', index=False, engine='openpyxl')
print(df.to_string(index=False))
print(f'Promedio: {df["precio"].mean():.2f} | Max: {df["precio"].max():.2f}')
