"""Day 3: 二分查找 (binary search)

在已排序的列表中查找目标值，返回其下标；不存在时返回 -1。
包含迭代版和递归版两种实现。
"""


def binary_search(nums, target):
    """迭代版二分查找，时间复杂度 O(log n)。"""
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def binary_search_recursive(nums, target, left=0, right=None):
    """递归版二分查找，时间复杂度 O(log n)。"""
    if right is None:
        right = len(nums) - 1
    if left > right:
        return -1
    mid = (left + right) // 2
    if nums[mid] == target:
        return mid
    if nums[mid] < target:
        return binary_search_recursive(nums, target, mid + 1, right)
    return binary_search_recursive(nums, target, left, mid - 1)


if __name__ == "__main__":
    # 自测
    assert binary_search([1, 3, 5, 7, 9], 5) == 2
    assert binary_search([1, 3, 5, 7, 9], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4
    assert binary_search([1, 3, 5, 7, 9], 4) == -1
    assert binary_search([], 1) == -1
    assert binary_search([42], 42) == 0
    assert binary_search([42], 7) == -1
    assert binary_search_recursive([1, 3, 5, 7, 9], 7) == 3
    assert binary_search_recursive([1, 3, 5, 7, 9], 2) == -1
    assert binary_search_recursive([], 1) == -1
    assert binary_search_recursive([42], 42) == 0
    print("All tests passed.")
