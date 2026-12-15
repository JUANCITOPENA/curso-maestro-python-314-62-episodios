# Ejemplo 1: Bubble Sort (Burbuja) paso a paso
nums = [64, 25, 12, 22, 11]
n = len(nums)
for i in range(n):
    for j in range(0, n - i - 1):
        if nums[j] > nums[j + 1]:
            nums[j], nums[j + 1] = nums[j + 1], nums[j]
print(f'Burbuja ordenado: {nums}')

# Ejemplo 2: sorted() Timsort en diccionarios
tienda = [
    {'prod': 'Monitor', 'precio': 12500},
    {'prod': 'Mouse',   'precio': 950},
    {'prod': 'Teclado', 'precio': 2400},
]
top = sorted(tienda, key=lambda x: x['precio'], reverse=True)
print(f'Mas caro primero: {top[0]["prod"]} -> {top[0]["precio"]}')
