# Day 22: Topological Sort

Kahn's algorithm: repeatedly emit a node with indegree zero and
decrement its neighbours. If fewer nodes come out than went in,
the graph contains a cycle and no valid ordering exists.

Run: `python3 topological_sort.py`
