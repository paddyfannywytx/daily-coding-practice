"""Day 12: hash table (separate chaining).

A small hash table built from scratch: keys are hashed into buckets,
collisions are resolved by chaining (a list per bucket), and the table
grows (rehashes) once it gets too full.
"""


class HashTable:
    """Minimal dict-like hash table with separate chaining."""

    def __init__(self, capacity=8):
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _bucket_index(self, key):
        return hash(key) % len(self._buckets)

    def _resize(self):
        old_buckets = self._buckets
        self._buckets = [[] for _ in range(len(old_buckets) * 2)]
        self._size = 0
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)

    def put(self, key, value):
        """Insert or overwrite the value for key."""
        bucket = self._buckets[self._bucket_index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size > len(self._buckets) * 3 // 4:  # load factor > 0.75
            self._resize()

    def get(self, key, default=None):
        """Return the value for key, or default when the key is absent."""
        bucket = self._buckets[self._bucket_index(key)]
        for k, value in bucket:
            if k == key:
                return value
        return default

    def delete(self, key):
        """Remove key; return True when something was removed."""
        bucket = self._buckets[self._bucket_index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def __contains__(self, key):
        return self.get(key, _MISSING) is not _MISSING

    def __len__(self):
        return self._size


_MISSING = object()


if __name__ == "__main__":
    table = HashTable()

    # Basic put / get.
    table.put("apple", 3)
    table.put("banana", 5)
    assert table.get("apple") == 3
    assert table.get("banana") == 5
    assert table.get("cherry") is None
    assert "apple" in table
    assert "cherry" not in table
    assert len(table) == 2

    # Overwrite keeps one entry.
    table.put("apple", 10)
    assert table.get("apple") == 10
    assert len(table) == 2

    # Delete.
    assert table.delete("banana") is True
    assert table.get("banana") is None
    assert table.delete("banana") is False
    assert len(table) == 1

    # Collisions and growth: force many keys through a tiny table.
    small = HashTable(capacity=4)
    for i in range(100):
        small.put(f"key-{i}", i * i)
    assert len(small) == 100
    for i in range(100):
        assert small.get(f"key-{i}") == i * i

    # Integer keys and negative values also work.
    table.put(42, -1)
    assert table.get(42) == -1

    print("All hash table tests passed!")
