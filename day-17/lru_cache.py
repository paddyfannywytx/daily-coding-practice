"""Day 17: LRU cache.

A least-recently-used cache with O(1) get and put, built from a hash map
plus a doubly linked list. The map finds a node instantly; the list keeps
nodes ordered from most recently used (head side) to least recently used
(tail side), so eviction is just removing the tail node.
"""


class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    """Fixed-capacity cache that evicts the least recently used entry."""

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._map = {}
        # Sentinel head/tail nodes keep insert/remove free of edge cases.
        self._head = _Node()
        self._tail = _Node()
        self._head.next = self._tail
        self._tail.prev = self._head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_front(self, node):
        node.next = self._head.next
        node.prev = self._head
        self._head.next.prev = node
        self._head.next = node

    def get(self, key, default=None):
        node = self._map.get(key)
        if node is None:
            return default
        # A hit counts as use: refresh recency.
        self._remove(node)
        self._add_to_front(node)
        return node.value

    def put(self, key, value):
        node = self._map.get(key)
        if node is not None:
            node.value = value
            self._remove(node)
            self._add_to_front(node)
            return
        node = _Node(key, value)
        self._map[key] = node
        self._add_to_front(node)
        if len(self._map) > self.capacity:
            lru = self._tail.prev
            self._remove(lru)
            del self._map[lru.key]

    def __contains__(self, key):
        return key in self._map

    def __len__(self):
        return len(self._map)


def _tests():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1
    # "b" is now least recently used, so inserting "c" evicts it.
    cache.put("c", 3)
    assert cache.get("b") is None
    assert cache.get("a") == 1
    assert cache.get("c") == 3

    # Updating an existing key refreshes it instead of evicting another.
    cache.put("a", 10)
    cache.put("d", 4)
    assert cache.get("a") == 10
    assert cache.get("c") is None
    assert len(cache) == 2

    # Capacity 1 keeps only the newest entry.
    single = LRUCache(1)
    single.put("x", 1)
    single.put("y", 2)
    assert "x" not in single
    assert single.get("y") == 2
    assert single.get("missing", -1) == -1

    try:
        LRUCache(0)
    except ValueError:
        pass
    else:
        raise AssertionError("capacity 0 should raise ValueError")

    print("All LRU cache tests passed!")


if __name__ == "__main__":
    _tests()
