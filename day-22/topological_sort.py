"""Day 22: Topological sort (Kahn's algorithm)."""
from collections import deque


def topological_sort(graph):
    """Return a topological ordering, or None if the graph has a cycle.

    graph: dict node -> iterable of nodes it must come before.
    Nodes appearing only as neighbours are included.
    """
    indegree = {node: 0 for node in graph}
    for neighbours in graph.values():
        for node in neighbours:
            indegree.setdefault(node, 0)
            indegree[node] += 1

    queue = deque(sorted(n for n, d in indegree.items() if d == 0))
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in sorted(graph.get(node, [])):
            indegree[neighbour] -= 1
            if indegree[neighbour] == 0:
                queue.append(neighbour)

    return order if len(order) == len(indegree) else None


if __name__ == "__main__":
    # Course prerequisites: take a course before the ones depending on it.
    order = topological_sort({
        "math": ["algorithms"],
        "programming": ["algorithms", "data-structures"],
        "data-structures": ["algorithms"],
        "algorithms": [],
    })
    assert order.index("math") < order.index("algorithms")
    assert order.index("programming") < order.index("data-structures") < order.index("algorithms")
    assert topological_sort({"a": ["b"], "b": ["a"]}) is None  # cycle
    assert topological_sort({}) == []
    assert topological_sort({"a": ["b"]}) == ["a", "b"]  # neighbour-only node
    print("All topological sort tests passed!")
