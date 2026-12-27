# Day 27: monotonic stack

A monotonic stack keeps indices in decreasing value order. When a larger
value arrives, it resolves every smaller index still waiting on the stack,
so each index is pushed and popped at most once: O(n) time, O(n) space.

Implemented here:

- `next_greater(values)` - next strictly greater value to the right, or -1
- `daily_temperatures(temperatures)` - days to wait for a warmer day, or 0

Run:

```bash
python3 day-27/monotonic_stack.py
```
