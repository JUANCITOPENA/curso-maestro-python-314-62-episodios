# Terminal: pip install matplotlib seaborn plotly pandas openpyxl
import matplotlib.pyplot as plt

# Ejemplo 1: Anatomia basica de una figura profesional
meses  = ['Ene', 'Feb', 'Mar', 'Abr', 'May']
ventas = [110, 145, 130, 180, 210]
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(meses, ventas, color='#00B4D8', alpha=0.8)
ax.plot(meses, ventas, color='#FFB703', marker='o', lw=2.5)
ax.set_title('Mi Primer Grafico HD (Miles RD$)')
ax.set_ylabel('Miles RD$'); ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('mi_primer_grafico.png', dpi=150)
print('Entorno DataViz listo: mi_primer_grafico.png')
