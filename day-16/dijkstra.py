"""Day 16: Dijkstra's shortest path on a weighted graph."""

from collections import defaultdict
import heapq
import math


def dijkstra(graph, start):
    """Return (distances, previous) for non-negative edge weights.

    graph maps a node to an iterable of (neighbor, weight) pairs.
    Nodes that cannot be reached keep a distance of math.inf.
    """
    distances = {start: 0}
    previous = {start: None}
    queue = [(0, start)]

    while queue:
        distance, node = heapq.heappop(queue)
        if distance != distances.get(node, math.inf):
            continue
        for neighbor, weight in graph.get(node, []):
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative weights")
            candidate = distance + weight
            if candidate < distances.get(neighbor, math.inf):
                distances[neighbor] = candidate
                previous[neighbor] = node
                heapq.heappush(queue, (candidate, neighbor))

    return distances, previous


def shortest_path(graph, start, goal):
    """Return (cost, path); cost is inf and path is [] if unreachable."""
    distances, previous = dijkstra(graph, start)
    if goal not in distances:
        return math.inf, []

    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = previous[node]
    path.reverse()
    return distances[goal], path


def build_graph(edges):
    graph = defaultdict(list)
    for source, target, weight in edges:
        graph[source].append((target, weight))
        graph[target].append((source, weight))
    return dict(graph)


if __name__ == "__main__":
    graph = build_graph(
        [
            ("A", "B", 4),
            ("A", "C", 2),
            ("C", "B", 1),
            ("B", "D", 5),
            ("C", "D", 8),
            ("C", "E", 10),
            ("D", "E", 2),
            ("D", "F", 6),
            ("E", "F", 3),
        ]
    )

    distances, _ = dijkstra(graph, "A")
    assert distances == {"A": 0, "C": 2, "B": 3, "D": 8, "E": 10, "F": 13}
    assert shortest_path(graph, "A", "F") == (13, ["A", "C", "B", "D", "E", "F"])
    assert shortest_path(graph, "A", "A") == (0, ["A"])
    assert shortest_path(graph, "A", "Z") == (math.inf, [])

    try:
        dijkstra({"A": [("B", -1)]}, "A")
    except ValueError:
        pass
    else:
        raise AssertionError("negative weights must be rejected")

    print("All Dijkstra tests passed!")
