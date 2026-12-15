import csv, json
# Datos reales de clientes en memoria
clientes = [
    {'id': 1, 'nombre': 'Ana Pérez',  'ciudad': 'Santo Domingo', 'saldo_rd': 12500},
    {'id': 2, 'nombre': 'Luis Gómez', 'ciudad': 'Santiago',      'saldo_rd': 8900},
    {'id': 3, 'nombre': 'María Peña', 'ciudad': 'La Vega',       'saldo_rd': 15200},
]
# Ejemplo 1: Exportar a JSON con sangria y acentos
with open('clientes.json', 'w', encoding='utf-8') as f:
    json.dump(clientes, f, indent=2, ensure_ascii=False)

# Ejemplo 2: Exportar los mismos datos a tabla CSV
campos = ['id', 'nombre', 'ciudad', 'saldo_rd']
with open('clientes.csv', 'w', newline='', encoding='utf-8') as f:
    escritor = csv.DictWriter(f, fieldnames=campos)
    escritor.writeheader(); escritor.writerows(clientes)
print(f'Exportados {len(clientes)} clientes a JSON y CSV')
