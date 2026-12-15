from typing import List

def quick_sort(arr: List[int]) -> List[int]:
    """Quick Sort elegante O(n log n)."""
    if len(arr) <= 1:
        return arr
    pivote = arr[-1]
    menores = [x for x in arr[:-1] if x <= pivote]
    mayores = [x for x in arr[:-1] if x > pivote]
    return quick_sort(menores) + [pivote] + quick_sort(mayores)

datos = [64, 34, 25, 12, 22, 11, 90]
print(f'Quick Sort: {quick_sort(datos)}')
