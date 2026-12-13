# Day 13: Graph Breadth-First Search

A small undirected graph and breadth-first search (BFS) in `graph_bfs.py`.

## What it does

- Stores the graph as an **adjacency list**: each node maps to its neighbors.
- `bfs(start)` visits nodes level by level with a queue, marking each node
  visited when it is enqueued so it is never queued twice.
- `shortest_path(start, goal)` records each node's parent during BFS and
  walks back from the goal, giving a fewest-edges path in an unweighted
  graph (or `None` when the goal is unreachable).

## How to run

```bash
python3 day-13/graph_bfs.py
```

It runs a few built-in `assert` self-tests (level order, a separate
component staying unreached, shortest paths, unreachable and unknown
nodes) and prints `All graph BFS tests passed!` when they all pass.
