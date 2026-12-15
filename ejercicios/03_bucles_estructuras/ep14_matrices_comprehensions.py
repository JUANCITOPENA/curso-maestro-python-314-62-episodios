# Ejemplo 1: Matriz 2D de ventas (3 sucursales)
ventas = [
    [120, 150, 180],
    [200, 210, 190],
    [90,  110, 130],
]
for i, fila in enumerate(ventas, 1):
    print(f'Sucursal {i} total: {sum(fila)}')

# Ejemplo 2: List Comprehension con filtro
precios = [800, 1500, 3200, 450, 2100]
con_desc = [p * 0.90 for p in precios if p >= 1000]
print(f'Con 10% desc (>=1000): {con_desc}')
