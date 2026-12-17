# Day 17: LRU Cache

A least-recently-used cache with O(1) `get` and `put`, built from a hash
map plus a doubly linked list.

## What's included

- `LRUCache(capacity)` holds at most `capacity` entries.
- `get(key, default=None)` returns the value and marks the entry as most
  recently used.
- `put(key, value)` inserts or updates an entry; when the cache is full,
  the least recently used entry is evicted first.
- Sentinel head/tail nodes keep list insert/remove free of edge cases.

## Run

```bash
python3 day-17/lru_cache.py
```

Expected output: `All LRU cache tests passed!`

## Complexity

Both `get` and `put` run in O(1) time; the cache uses O(capacity) space.
