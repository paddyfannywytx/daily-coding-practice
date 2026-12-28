# Day 28: sliding window

A sliding window keeps a contiguous range `[left, right]` and moves each
pointer only forward, so every element enters and leaves the window at
most once: O(n) time.

Implemented here:

- `longest_unique_substring(text)` - longest substring with no repeats
- `min_subarray_len(target, values)` - shortest subarray with sum >= target
  (non-negative values)

Run:

```bash
python3 day-28/sliding_window.py
```
