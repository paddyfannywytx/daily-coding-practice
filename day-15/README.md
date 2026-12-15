# Day 15: Union-Find

A disjoint set union (union-find) built from scratch in
`union_find.py`.

## What it does

- Starts with `n` separate sets, one per element `0 .. n-1`.
- `find(x)` returns the representative of `x`'s set and compresses
  the path, so later lookups are nearly O(1).
- `union(a, b)` merges two sets by rank (the shallower tree goes
  under the deeper one) and reports whether they were separate.
- `connected(a, b)` and `component_count()` answer membership and
  how many disjoint sets remain.

## How to run

```bash
python3 day-15/union_find.py
```

It runs a few built-in `assert` self-tests (merging, re-uniting the
same set, component counting, one final representative) and prints
`All union-find tests passed!` when they all pass.
