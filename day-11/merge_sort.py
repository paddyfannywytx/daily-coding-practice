"""Day 11: merge sort.

Merge sort splits a list in half, sorts each half recursively,
and merges the two sorted halves back together.

Time complexity: O(n log n) in all cases.
Space complexity: O(n) for the merged output.
Stable: equal elements keep their original relative order.
"""


def merge_sort(items):
    """Return a new sorted list, leaving the input unchanged."""
    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([3, 1, 2]) == [1, 2, 3]
    assert merge_sort([5, 2, 9, 1, 7, 6, 3]) == [1, 2, 3, 5, 6, 7, 9]
    assert merge_sort([4, 4, 2, 2, 1]) == [1, 2, 2, 4, 4]
    assert merge_sort([9, 8, 7, 6, 5]) == [5, 6, 7, 8, 9]
    assert merge_sort([-3, 0, -1, 5, 2]) == [-3, -1, 0, 2, 5]

    original = [5, 2, 9, 1]
    assert merge_sort(original) == [1, 2, 5, 9]
    assert original == [5, 2, 9, 1], "input must not be mutated"

    print("All tests passed!")
    print(merge_sort([38, 27, 43, 3, 9, 82, 10]))
