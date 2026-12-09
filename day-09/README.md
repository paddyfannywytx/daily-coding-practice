# Day 9: 链表——反转单链表（linked list）

用节点和指针实现单链表，并用迭代法反转它。

## 做法

- `Node` 类：一个值 `value` 加一个指向下一个节点的指针 `next`，尾节点的 `next` 是 `None`；
- `build_linked_list`：把普通列表转成单链表，返回头节点；
- `to_list`：把单链表转回普通列表，方便检查结果；
- `reverse_linked_list`：迭代反转。三个指针边走边改方向：`prev` 是已反转部分的新头，`current` 是正在处理的节点，`next_node` 先存下还没处理的剩余部分，这样改掉 `current.next` 后也不会丢掉后面的节点。时间复杂度 O(n)，额外空间 O(1)。

## 运行方法

```bash
python3 day-09/linked_list.py
```

输出 `All tests passed.` 表示自测全部通过。
