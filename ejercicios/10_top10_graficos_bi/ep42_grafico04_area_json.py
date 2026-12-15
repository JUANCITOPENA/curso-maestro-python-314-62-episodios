# Requiere: pip install matplotlib (json es nativo)
import json, matplotlib.pyplot as plt

# Ejemplo 1: Datos en linea (Usuarios acumulados)
m = ['Ene', 'Feb', 'Mar']; u = [100, 240, 410]
plt.fill_between(m, u, alpha=0.4); plt.savefig('ej1_area.png')

# Ejemplo 2: Flujo de caja leyendo finanzas.json
with open('finanzas.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
meses = [x['mes'] for x in data]
acum  = [x['acumulado'] for x in data]
fig, ax = plt.subplots(figsize=(8, 4))
ax.fill_between(meses, acum, color='#38BDF8', alpha=0.35)
ax.plot(meses, acum, color='#FACC15', marker='o', lw=3)
ax.set_title('Flujo Acumulado desde JSON'); plt.savefig('ej2_area_json.png', dpi=150)
