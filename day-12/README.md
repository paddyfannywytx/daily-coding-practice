# Day 12: Hash Table

A small hash table built from scratch in `hash_table.py`.

## What it does

- Hashes each key into one of several buckets (`hash(key) % capacity`).
- Resolves collisions with **separate chaining**: every bucket holds a
  list of `(key, value)` pairs.
- Grows automatically: when the load factor passes 0.75 the table
  doubles its bucket count and rehashes every entry.
- Supports `put`, `get`, `delete`, `in`, and `len`, like a small `dict`.

## How to run

```bash
python3 day-12/hash_table.py
```

It runs a few built-in `assert` self-tests (basic put/get, overwrite,
delete, 100 keys through a tiny 4-bucket table to force collisions and
growth) and prints `All hash table tests passed!` when they all pass.
