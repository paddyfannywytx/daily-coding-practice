# Day 32: two pointers

Two pointers walk a sorted list from opposite ends (or at two speeds)
and discard one position per step, turning a quadratic pair search
into a single linear pass.

Implemented here:

- `pair_sum(sorted_nums, target)` - indices of two values adding to
  the target, converging from both ends; `None` if no pair exists
- `dedupe_sorted(sorted_nums)` - in-place duplicate removal with a
  slow/fast pointer pair, returning the new length

Run:

```bash
python3 day-32/two_pointers.py
```
