from typing import List

def bubble_sort(arr: List[int]) -> List[int]:
    """Burbuja con parada temprana O(n)."""
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

datos = [64, 34, 25, 12, 22, 11, 90]
print(f'Ordenado: {bubble_sort(datos)}')
