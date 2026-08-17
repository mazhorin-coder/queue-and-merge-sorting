import random
import time
from merge_sort import merge_sort

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

sizes = [10, 100, 1000]

for size in sizes:
    merge_data = [random.randint(1, 10000) for _ in range (size)]

    start = time.perf_counter()
    merge_sort(merge_data)
    merge_time = time.perf_counter() - start

    bubble_data = [random.randint(1, 10000) for _ in range(size)]

    start = time.perf_counter()
    bubble_sort(bubble_data)
    bubble_time = time.perf_counter() - start

    print(f"Размер списка: {size}")
    print(f"Время выполнения сортировки MergeSort: {merge_time} сек.")
    print(f"Время выполения сортировки BubbleSort: {bubble_time} сек. \n")




