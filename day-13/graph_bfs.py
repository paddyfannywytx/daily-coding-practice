"""Day 13: graph breadth-first search (BFS).

A small undirected graph stored as an adjacency list, plus BFS that
visits nodes level by level using a queue. BFS also gives the shortest
path (fewest edges) between two nodes in an unweighted graph.
"""

from collections import deque


class Graph:
    """Minimal undirected graph with an adjacency-list representation."""

    def __init__(self):
        self._adjacency = {}

    def add_edge(self, u, v):
        """Add an undirected edge between u and v (creating nodes)."""
        self._adjacency.setdefault(u, []).append(v)
        self._adjacency.setdefault(v, []).append(u)

    def neighbors(self, node):
        return list(self._adjacency.get(node, []))

    def bfs(self, start):
        """Return nodes in breadth-first order starting from start."""
        if start not in self._adjacency:
            return []
        visited = {start}
        order = []
        queue = deque([start])
        while queue:
            node = queue.popleft()
            order.append(node)
            for nxt in self._adjacency[node]:
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append(nxt)
        return order

    def shortest_path(self, start, goal):
        """Return a shortest (fewest-edge) path, or None if unreachable."""
        if start not in self._adjacency or goal not in self._adjacency:
            return None
        parent = {start: None}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            if node == goal:
                break
            for nxt in self._adjacency[node]:
                if nxt not in parent:
                    parent[nxt] = node
                    queue.append(nxt)
        if goal not in parent:
            return None
        path = []
        node = goal
        while node is not None:
            path.append(node)
            node = parent[node]
        return list(reversed(path))


if __name__ == "__main__":
    graph = Graph()
    #   A - B - D
    #   |   |   |
    #   C - E   F        G (isolated pair with H)
    for u, v in [
        ("A", "B"), ("A", "C"), ("B", "D"), ("B", "E"),
        ("C", "E"), ("D", "F"), ("G", "H"),
    ]:
        graph.add_edge(u, v)

    # BFS visits level by level: A, then its neighbors, then theirs.
    order = graph.bfs("A")
    assert order[0] == "A"
    assert set(order[:3]) == {"A", "B", "C"}
    assert set(order) == {"A", "B", "C", "D", "E", "F"}
    assert "G" not in order  # separate component is not reached

    # Shortest paths use the fewest edges.
    assert graph.shortest_path("A", "A") == ["A"]
    assert graph.shortest_path("A", "F") == ["A", "B", "D", "F"]
    assert len(graph.shortest_path("C", "D")) == 4  # C-A-B-D or C-E-B-D
    assert graph.shortest_path("A", "G") is None  # unreachable
    assert graph.bfs("Z") == []  # unknown start node

    print("All graph BFS tests passed!")
