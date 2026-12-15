from typing import List

def binary_search_trace(arr: List[int], target: int) -> int:
    izq, der = 0, len(arr) - 1
    paso = 0
    while izq <= der:
        paso += 1
        mid = (izq + der) // 2
        if arr[mid] == target:
            return paso
        elif arr[mid] < target: izq = mid + 1
        else: der = mid - 1
    return -1

nums = [10, 18, 25, 34, 42, 56, 68, 79, 92]
print(f'Hallado 68 en {binary_search_trace(nums, 68)} pasos!')
