# Day 33: prefix sum

A prefix sum array stores cumulative totals, so the sum of any
contiguous range is a single subtraction instead of a fresh scan.
The same idea, paired with a frequency map, counts subarrays with a
given sum in one pass even when values can be negative.

Implemented here:

- `PrefixSum(nums)` with `range_sum(left, right)` - O(1) inclusive
  range sums after O(n) preprocessing
- `count_subarrays_with_sum(nums, target)` - number of subarrays
  summing to the target, via prefix frequencies

Run:

```bash
python3 day-33/prefix_sum.py
```
