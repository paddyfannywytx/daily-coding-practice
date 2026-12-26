# Day 26: Edit distance

Computes the Levenshtein distance between two strings: the minimum
number of single-character insertions, deletions, or substitutions
needed to turn one into the other.

## How it works

- Dynamic programming over prefixes: the distance between `a[:i]` and
  `b[:j]` is the cheapest of substituting (or matching) the last
  characters, deleting from `a`, or inserting into `a`.
- Only the previous DP row is kept, so space is O(len(b)) while time
  stays O(len(a) * len(b)).
- The shorter string is used for the row to keep memory small; the
  distance is symmetric, so swapping the arguments changes nothing.

## Run

```bash
python3 day-26/edit_distance.py
```

Expected output: `All edit distance tests passed!`
