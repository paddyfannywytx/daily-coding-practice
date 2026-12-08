# Day 8: 队列（queue）

用 `collections.deque` 实现一个先进先出（FIFO）的队列，并演示按到达顺序处理任务。

## 做法

- `Queue` 类：队尾入队（`enqueue`）、队首出队（`dequeue`），还提供 `peek`（查看队首但不取出）、`is_empty`、`size`；
- 底层用 `deque`：两端操作都是 O(1)，比用列表 `pop(0)`（O(n)）更高效；
- `process_tasks`：把任务按到达顺序入队，再依次出队处理，处理顺序与到达顺序相同，这正是队列先进先出的特点；
- 空队列执行 `dequeue` 或 `peek` 会抛出 `IndexError`。

## 运行方法

```bash
python3 day-08/queue.py
```

输出 `All tests passed.` 表示自测全部通过。
