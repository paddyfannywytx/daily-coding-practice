# Day 30: backtracking

Backtracking builds a solution one choice at a time and undoes the
choice when it returns, so a single shared `current` list can explore
every branch of the decision tree without copying at each step.

Implemented here:

- `subsets(values)` - all 2^n subsets, include-or-skip per item
- `permutations(values)` - all n! orderings, pick-next-unused per step

Run:

```bash
python3 day-30/backtracking.py
```
