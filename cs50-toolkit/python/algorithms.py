import time
import random


def linear_search(arr, target):
    """O(n) linear search"""
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


def binary_search(arr, target):
    """O(log n) binary search (array must be sorted)"""
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def bubble_sort(arr):
    """O(n^2) bubble sort"""
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def merge_sort(arr):
    """O(n log n) merge sort"""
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


def test_algorithm(func, arr, *args):
    start = time.time()
    func(arr, *args) if args else func(arr)
    end = time.time()
    return round(end - start, 6)


if __name__ == "__main__":
    data = random.sample(range(1, 10000), 1000)
    target = data[500]

    print("Linear Search:", test_algorithm(linear_search, data, target))
    print("Binary Search:", test_algorithm(binary_search, sorted(data), target))
    print("Bubble Sort:", test_algorithm(bubble_sort, data.copy()))
    print("Merge Sort:", test_algorithm(merge_sort, data.copy()))
