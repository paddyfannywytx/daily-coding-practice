"""Day 4: 插入排序 (insertion sort)

把列表原地排成升序。每次取一个未排序的元素，
把它插入到已排序部分的正确位置。
时间复杂度：最好 O(n)，平均/最坏 O(n^2)；空间复杂度 O(1)。
"""


def insertion_sort(nums):
    """原地插入排序，返回同一列表（方便链式使用）。"""
    for i in range(1, len(nums)):
        key = nums[i]
        j = i - 1
        while j >= 0 and nums[j] > key:
            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] = key
    return nums


if __name__ == "__main__":
    # 自测：与 Python 内置 sorted 对照
    assert insertion_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert insertion_sort([]) == []
    assert insertion_sort([42]) == [42]
    assert insertion_sort([3, 3, 1, 2, 2]) == [1, 2, 2, 3, 3]
    assert insertion_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert insertion_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert insertion_sort([-3, 0, -1, 5, 2]) == [-3, -1, 0, 2, 5]
    import random

    random.seed(4)
    sample = [random.randint(-100, 100) for _ in range(50)]
    assert insertion_sort(sample[:]) == sorted(sample)
    print("All tests passed.")
