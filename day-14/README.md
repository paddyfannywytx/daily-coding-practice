# Day 14: Min Heap

A small binary min-heap (priority queue) built from scratch in
`min_heap.py`.

## What it does

- Stores items in a list as a complete binary tree: the children of
  index `i` live at `2*i + 1` and `2*i + 2`.
- Keeps the heap property: every parent is no larger than its
  children, so the smallest item is always at the root.
- `push` appends at the end and bubbles the item up; `pop` takes the
  root, moves the last item to the top, and sifts it down. Both are
  O(log n). Building from a list heapifies bottom-up in O(n).
- Supports `push`, `pop`, `peek`, and `len`.

## How to run

```bash
python3 day-14/min_heap.py
```

It runs a few built-in `assert` self-tests (push/pop in sorted order,
heapify from a list, interleaved push/pop, empty-heap error) and
prints `All min heap tests passed!` when they all pass.
