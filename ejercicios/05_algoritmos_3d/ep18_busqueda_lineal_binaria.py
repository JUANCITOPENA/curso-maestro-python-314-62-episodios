# Ejemplo 1: Busqueda Lineal O(n)
def busqueda_lineal(lista, obj):
    for i, val in enumerate(lista):
        if val == obj: return i + 1
    return -1

# Ejemplo 2: Busqueda Binaria O(log n)
def busqueda_binaria(lista, obj):
    izq, der, pasos = 0, len(lista) - 1, 0
    while izq <= der:
        pasos += 1; mid = (izq + der) // 2
        if lista[mid] == obj: return pasos
        elif lista[mid] < obj: izq = mid + 1
        else: der = mid - 1
nums = list(range(1, 1001))
print(f'Lineal: {busqueda_lineal(nums, 950)} pasos | Binaria: {busqueda_binaria(nums, 950)} pasos')
