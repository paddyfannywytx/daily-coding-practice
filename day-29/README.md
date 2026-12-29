# Day 29: segment tree

A segment tree stores aggregates over intervals so range queries and
point updates both run in O(log n), instead of O(n) for a plain scan or
O(n) per update for a prefix-sum array.

Implemented here (iterative, flat-array layout):

- `SegmentTree(values)` - build in O(n)
- `update(index, value)` - set one position, O(log n)
- `range_sum(left, right)` - inclusive range sum, O(log n)

Run:

```bash
python3 day-29/segment_tree.py
```
