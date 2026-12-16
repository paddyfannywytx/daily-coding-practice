# Day 16: Dijkstra's Shortest Path

A small implementation of Dijkstra's algorithm for graphs with non-negative
edge weights, using a binary heap as the priority queue.

## What's included

- `dijkstra(graph, start)` returns the shortest distance to every reachable
  node, plus the predecessor map used to rebuild paths.
- `shortest_path(graph, start, goal)` returns the total cost and the node
  sequence, or `(inf, [])` when the goal is unreachable.
- `build_graph(edges)` builds an undirected adjacency list from
  `(source, target, weight)` triples.
- Negative weights raise `ValueError`, since Dijkstra's greedy step is only
  valid when every edge weight is non-negative.

## Run

```bash
python3 day-16/dijkstra.py
```

Expected output: `All Dijkstra tests passed!`

## Complexity

With `V` nodes and `E` edges, the heap-based version runs in
`O((V + E) log V)` time and uses `O(V + E)` space.
