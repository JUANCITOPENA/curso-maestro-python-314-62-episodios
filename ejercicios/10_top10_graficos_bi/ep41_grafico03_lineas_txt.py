# Requiere: pip install matplotlib
import matplotlib.pyplot as plt

# Ejemplo 1: Tendencia rapida desde listas en linea
dias = ['Lun', 'Mar', 'Mie', 'Jue', 'Vie']
tasa = [59.8, 60.1, 60.0, 60.4, 60.5]
plt.plot(dias, tasa, marker='o'); plt.savefig('ej1_linea.png')

# Ejemplo 2: Leyendo historico real desde archivo .txt
d_txt, v_txt = [], []
with open('historico_usd.txt', 'r', encoding='utf-8') as f:
    for ln in f:
        d, v = ln.strip().split(',')
        d_txt.append(d); v_txt.append(float(v))
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(d_txt, v_txt, color='#FACC15', marker='o', lw=3)
ax.set_title('Tendencia Tasa USD desde TXT'); plt.savefig('ej2_linea_txt.png', dpi=150)
