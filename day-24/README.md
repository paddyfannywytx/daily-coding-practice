# Day 24: Fenwick Tree

Binary indexed tree: point updates and prefix sums in O(log n) each,
by storing partial sums in power-of-two blocks selected with the
lowbit trick (`i & -i`). Range sum is `prefix(right) - prefix(left - 1)`.
Much simpler than a segment tree when only sums are needed.

Run: `python3 fenwick_tree.py`
