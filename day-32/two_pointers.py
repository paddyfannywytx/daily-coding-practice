"""Day 32: two pointers - converge from both ends of a sorted list."""


def pair_sum(sorted_nums, target):
    """Return indices ``(i, j)`` with ``sorted_nums[i] + sorted_nums[j] == target``.

    One pointer starts at each end. If the sum is too small, only moving
    the left pointer right can grow it; if too large, only moving the
    right pointer left can shrink it. Each step discards one end for
    good, so the scan is linear. Returns ``None`` when no pair exists.
    """
    i, j = 0, len(sorted_nums) - 1
    while i < j:
        total = sorted_nums[i] + sorted_nums[j]
        if total == target:
            return (i, j)
        if total < target:
            i += 1
        else:
            j -= 1
    return None


def dedupe_sorted(sorted_nums):
    """Remove duplicates from a sorted list in place, return new length.

    ``slow`` marks the end of the kept prefix; ``fast`` scans ahead and
    copies each value that differs from the last kept one. The first
    ``length`` slots hold the unique values in order.
    """
    if not sorted_nums:
        return 0
    slow = 0
    for fast in range(1, len(sorted_nums)):
        if sorted_nums[fast] != sorted_nums[slow]:
            slow += 1
            sorted_nums[slow] = sorted_nums[fast]
    return slow + 1


if __name__ == "__main__":
    nums = [1, 2, 4, 7, 11, 15]
    assert pair_sum(nums, 15) == (2, 4)   # 4 + 11
    assert pair_sum(nums, 3) == (0, 1)    # 1 + 2
    assert pair_sum(nums, 26) == (4, 5)   # 11 + 15
    assert pair_sum(nums, 100) is None
    assert pair_sum([], 1) is None
    assert pair_sum([5], 10) is None      # an element cannot pair with itself
    assert pair_sum([-3, 0, 3], 0) == (0, 2)

    data = [1, 1, 2, 2, 2, 3, 4, 4]
    length = dedupe_sorted(data)
    assert length == 4
    assert data[:length] == [1, 2, 3, 4]
    assert dedupe_sorted([]) == 0
    single = [7, 7, 7]
    assert dedupe_sorted(single) == 1
    assert single[:1] == [7]

    print("All two pointers tests passed!")
