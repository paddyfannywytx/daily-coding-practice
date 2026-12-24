"""Day 24: Fenwick tree (binary indexed tree).

Supports point updates and prefix sums, both in O(log n), by storing
partial sums in blocks whose sizes are powers of two. The lowbit
(i & -i) tells each index how large its block is, so an update climbs
through the blocks covering it and a prefix query adds up O(log n)
disjoint blocks. Range sum is just prefix(right) - prefix(left - 1).
"""


class FenwickTree:
    """Point updates and prefix/range sums over a fixed-size array."""

    def __init__(self, values):
        self.n = len(values)
        self.bit = [0] * (self.n + 1)  # 1-indexed internally
        for i, value in enumerate(values):
            self.add(i, value)

    def add(self, index, delta):
        """Add delta to the element at 0-based index."""
        i = index + 1
        while i <= self.n:
            self.bit[i] += delta
            i += i & -i  # move to the next block covering index

    def prefix_sum(self, index):
        """Sum of elements [0..index]; 0 when index < 0."""
        total, i = 0, index + 1
        while i > 0:
            total += self.bit[i]
            i -= i & -i  # strip the lowest set bit
        return total

    def range_sum(self, left, right):
        """Sum of elements [left..right], inclusive."""
        return self.prefix_sum(right) - self.prefix_sum(left - 1)


if __name__ == "__main__":
    tree = FenwickTree([1, 2, 3, 4, 5])
    assert tree.prefix_sum(0) == 1
    assert tree.prefix_sum(4) == 15
    assert tree.range_sum(1, 3) == 9
    tree.add(2, 10)  # [1, 2, 13, 4, 5]
    assert tree.prefix_sum(2) == 16
    assert tree.range_sum(2, 4) == 22
    tree.add(0, -1)  # [0, 2, 13, 4, 5]
    assert tree.range_sum(0, 4) == 24
    assert FenwickTree([]).prefix_sum(-1) == 0
    print("All fenwick tree tests passed!")
