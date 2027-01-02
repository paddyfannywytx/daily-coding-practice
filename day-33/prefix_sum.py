"""Day 33: prefix sum - answer range sums in O(1) after O(n) setup."""


class PrefixSum:
    """Precompute cumulative sums so any range sum is one subtraction.

    ``prefix[i]`` is the sum of the first ``i`` values, so the sum of
    ``nums[left:right + 1]`` is ``prefix[right + 1] - prefix[left]``.
    """

    def __init__(self, nums):
        self.prefix = [0]
        for value in nums:
            self.prefix.append(self.prefix[-1] + value)

    def range_sum(self, left, right):
        """Return sum of the original list over inclusive [left, right]."""
        if left < 0 or right >= len(self.prefix) - 1 or left > right:
            raise IndexError("range out of bounds")
        return self.prefix[right + 1] - self.prefix[left]


def count_subarrays_with_sum(nums, target):
    """Count subarrays summing to ``target`` using prefix frequencies.

    A subarray (i..j) sums to target exactly when an earlier prefix
    equals the current prefix minus target, so one pass with a
    frequency map counts them all, negatives included.
    """
    seen = {0: 1}
    running = 0
    count = 0
    for value in nums:
        running += value
        count += seen.get(running - target, 0)
        seen[running] = seen.get(running, 0) + 1
    return count


if __name__ == "__main__":
    ps = PrefixSum([2, -1, 3, 5, -2])
    assert ps.range_sum(0, 4) == 7
    assert ps.range_sum(1, 3) == 7
    assert ps.range_sum(2, 2) == 3
    assert ps.range_sum(4, 4) == -2
    assert PrefixSum([]).prefix == [0]

    assert count_subarrays_with_sum([1, 1, 1], 2) == 2
    assert count_subarrays_with_sum([1, -1, 0], 0) == 3
    assert count_subarrays_with_sum([], 0) == 0
    assert count_subarrays_with_sum([3], 3) == 1
    assert count_subarrays_with_sum([1, 2, 3], 7) == 0

    print("All prefix sum tests passed!")
