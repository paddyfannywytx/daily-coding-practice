"""Day 29: segment tree - range sum queries with point updates."""


class SegmentTree:
    """Iterative segment tree over a list of numbers.

    Leaves sit at offset ``size`` (the next power of two >= n) in a flat
    array; each internal node stores the sum of its two children, so both
    point updates and range-sum queries touch O(log n) nodes.
    """

    def __init__(self, values):
        self.n = len(values)
        self.size = 1
        while self.size < self.n:
            self.size *= 2
        self.tree = [0] * (2 * self.size)
        self.tree[self.size:self.size + self.n] = values
        for i in range(self.size - 1, 0, -1):
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]

    def update(self, index, value):
        """Set position ``index`` to ``value``."""
        if not 0 <= index < self.n:
            raise IndexError(index)
        i = self.size + index
        self.tree[i] = value
        i //= 2
        while i:
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]
            i //= 2

    def range_sum(self, left, right):
        """Sum over the inclusive range [left, right]; 0 if empty."""
        if left > right or self.n == 0:
            return 0
        left = max(left, 0) + self.size
        right = min(right, self.n - 1) + self.size
        total = 0
        while left <= right:
            if left % 2 == 1:
                total += self.tree[left]
                left += 1
            if right % 2 == 0:
                total += self.tree[right]
                right -= 1
            left //= 2
            right //= 2
        return total


if __name__ == "__main__":
    st = SegmentTree([1, 3, 5, 7, 9, 11])
    assert st.range_sum(0, 5) == 36
    assert st.range_sum(1, 3) == 15
    assert st.range_sum(2, 2) == 5
    assert st.range_sum(4, 3) == 0
    st.update(1, 10)
    assert st.range_sum(1, 3) == 22
    assert st.range_sum(0, 5) == 43
    st.update(5, 0)
    assert st.range_sum(3, 5) == 16
    single = SegmentTree([42])
    assert single.range_sum(0, 0) == 42
    single.update(0, -1)
    assert single.range_sum(0, 0) == -1
    assert SegmentTree([]).range_sum(0, 0) == 0
    print("All segment tree tests passed!")
