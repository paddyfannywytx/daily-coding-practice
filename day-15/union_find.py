"""Day 15: union-find (disjoint set union).

Tracks which elements belong to the same set: find returns a set's
representative (with path compression), union merges two sets
(by rank), so both operations are nearly O(1) amortized.
"""


class UnionFind:
    """Disjoint sets over the elements 0 .. n-1."""

    def __init__(self, n):
        self._parent = list(range(n))
        self._rank = [0] * n
        self._components = n

    def find(self, x):
        """Return the representative of x's set, compressing the path."""
        root = x
        while self._parent[root] != root:
            root = self._parent[root]
        # Path compression: point every node on the way straight at root.
        while self._parent[x] != root:
            self._parent[x], x = root, self._parent[x]
        return root

    def union(self, a, b):
        """Merge the sets containing a and b. True if they were separate."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        # Union by rank: attach the shallower tree under the deeper one.
        if self._rank[ra] < self._rank[rb]:
            ra, rb = rb, ra
        self._parent[rb] = ra
        if self._rank[ra] == self._rank[rb]:
            self._rank[ra] += 1
        self._components -= 1
        return True

    def connected(self, a, b):
        """True when a and b are in the same set."""
        return self.find(a) == self.find(b)

    def component_count(self):
        """Number of disjoint sets remaining."""
        return self._components


if __name__ == "__main__":
    uf = UnionFind(6)
    assert uf.component_count() == 6
    assert not uf.connected(0, 1)

    assert uf.union(0, 1)
    assert uf.union(1, 2)
    assert uf.connected(0, 2)
    assert uf.component_count() == 4

    # Re-uniting the same set changes nothing.
    assert not uf.union(0, 2)
    assert uf.component_count() == 4

    assert uf.union(3, 4)
    assert not uf.connected(2, 3)
    assert uf.union(2, 4)
    assert uf.connected(0, 4)
    assert uf.component_count() == 2  # {0,1,2,3,4} and {5}

    # Everyone ends up sharing one representative.
    assert uf.union(4, 5)
    assert uf.component_count() == 1
    assert len({uf.find(i) for i in range(6)}) == 1

    print("All union-find tests passed!")
