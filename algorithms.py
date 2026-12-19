"""Classic sorting and searching algorithms written from scratch.

Run the built-in self-test:  python algorithms.py
Each sort returns a new sorted list and leaves the input unchanged.
"""
import random


def bubble_sort(items):
    """O(n^2). Repeatedly swaps neighbouring items that are out of order."""
    data = list(items)
    for end in range(len(data) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if data[i] > data[i + 1]:
                data[i], data[i + 1] = data[i + 1], data[i]
                swapped = True
        if not swapped:  # already sorted, stop early
            break
    return data


def insertion_sort(items):
    """O(n^2) worst case, fast on nearly sorted input."""
    data = list(items)
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0 and data[j] > key:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = key
    return data


def merge_sort(items):
    """O(n log n), stable. Splits the list, sorts each half, merges them."""
    if len(items) <= 1:
        return list(items)
    middle = len(items) // 2
    left, right = merge_sort(items[:middle]), merge_sort(items[middle:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]


def quick_sort(items):
    """O(n log n) on average. Picks a pivot and partitions the rest around it."""
    if len(items) <= 1:
        return list(items)
    pivot = items[len(items) // 2]
    smaller = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    larger = [x for x in items if x > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


def linear_search(items, target):
    """Return the index of 'target', or -1. Works on unsorted lists."""
    for index, value in enumerate(items):
        if value == target:
            return index
    return -1


def binary_search(sorted_items, target):
    """Return the index of 'target' in a sorted list, or -1. O(log n)."""
    low, high = 0, len(sorted_items) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_items[mid] == target:
            return mid
        if sorted_items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def self_test():
    random.seed(1)
    cases = [[], [1], [2, 1], [5, 5, 5], list(range(20, 0, -1))]
    cases += [[random.randint(-50, 50) for _ in range(random.randint(0, 60))] for _ in range(200)]
    for case in cases:
        expected = sorted(case)
        for sort in (bubble_sort, insertion_sort, merge_sort, quick_sort):
            assert sort(case) == expected, f"{sort.__name__} failed on {case}"
        for target in set(case) | {999}:
            index = binary_search(expected, target)
            assert (index == -1) == (target not in expected)
            assert index == -1 or expected[index] == target
            assert (linear_search(case, target) == -1) == (target not in case)
    print(f"All algorithm checks passed on {len(cases)} lists.")


if __name__ == "__main__":
    self_test()
