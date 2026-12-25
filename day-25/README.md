# Day 25: KMP string matching

Finds every occurrence (including overlapping ones) of a pattern in a
text in O(n + m) time.

## How it works

- `prefix_function(pattern)` builds the failure table: for each position,
  the length of the longest proper prefix that is also a suffix.
- `kmp_search(text, pattern)` scans the text once. On a mismatch it falls
  back through the failure table instead of restarting, so characters
  already matched are never re-compared from scratch.
- After a full match it also falls back, which is what lets overlapping
  matches (e.g. `"aaa"` in `"aaaaa"` at 0, 1, 2) be reported.

## Run

```bash
python3 day-25/kmp_search.py
```

Expected output: `All KMP search tests passed!`
