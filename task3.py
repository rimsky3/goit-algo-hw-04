import random
import timeit


# ---------------------------
# Сортування вставками
# ---------------------------
def insertion_sort(arr):
    arr = arr.copy()

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# ---------------------------
# Сортування злиттям
# ---------------------------
def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# ---------------------------
# Timsort (вбудоване sorted)
# ---------------------------
def timsort(arr):
    return sorted(arr)


# ---------------------------
# Тестування
# ---------------------------
sizes = [100, 1000, 5000]

print(f"{'Розмір':<10} {'Insertion':<15} {'Merge':<15} {'Timsort':<15}")

for size in sizes:
    data = [random.randint(0, 100000) for _ in range(size)]

    insertion_time = timeit.timeit(lambda: insertion_sort(data), number=1)

    merge_time = timeit.timeit(lambda: merge_sort(data), number=1)

    timsort_time = timeit.timeit(lambda: timsort(data), number=1)

    print(
        f"{size:<10} {insertion_time:<15.6f} {merge_time:<15.6f} {timsort_time:<15.6f}"
    )
