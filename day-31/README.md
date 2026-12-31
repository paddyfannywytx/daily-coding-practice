# Day 31: greedy

A greedy algorithm makes the locally best choice at each step and
never revisits it. For interval scheduling that choice is provably
optimal: taking the compatible interval that finishes first leaves
the most room for everything after it.

Implemented here:

- `schedule(intervals)` - largest set of non-overlapping intervals,
  earliest-finish-first; touching intervals are compatible
- `min_rooms(intervals)` - fewest rooms so overlapping intervals
  never share, by sweeping start/end events in time order

Run:

```bash
python3 day-31/greedy.py
```
