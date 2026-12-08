"""Day 8: 队列（queue）。

队列是先进先出（FIFO）的数据结构：先入队的元素先出队，
就像排队买票一样。本练习用 collections.deque 实现一个简单的队列，
并演示按到达顺序处理任务。

运行方法：
    python3 day-08/queue.py
"""

from collections import deque


class Queue:
    """基于 deque 的队列：队尾入队，队首出队。"""

    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        """入队：把元素加到队尾。"""
        self._items.append(item)

    def dequeue(self):
        """出队：取出并返回队首元素，队列为空时抛出 IndexError。"""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def peek(self):
        """查看队首元素但不取出，队列为空时抛出 IndexError。"""
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._items[0]

    def is_empty(self):
        """队列是否为空。"""
        return not self._items

    def size(self):
        """队列当前的元素个数。"""
        return len(self._items)


def process_tasks(tasks):
    """按到达顺序处理任务，返回处理完成的顺序。

    tasks 是按到达顺序排列的任务名列表，处理顺序与到达顺序相同，
    这正是队列先进先出的特点。
    """
    queue = Queue()
    for task in tasks:
        queue.enqueue(task)
    done = []
    while not queue.is_empty():
        done.append(queue.dequeue())
    return done


if __name__ == "__main__":
    q = Queue()
    assert q.is_empty()
    assert q.size() == 0

    q.enqueue("a")
    q.enqueue("b")
    q.enqueue("c")
    assert q.size() == 3
    assert q.peek() == "a"
    assert q.dequeue() == "a"
    assert q.dequeue() == "b"
    assert q.peek() == "c"
    assert q.size() == 1
    assert q.dequeue() == "c"
    assert q.is_empty()

    try:
        q.dequeue()
    except IndexError:
        pass
    else:
        raise AssertionError("dequeue from empty queue should raise IndexError")
    try:
        q.peek()
    except IndexError:
        pass
    else:
        raise AssertionError("peek from empty queue should raise IndexError")

    assert process_tasks(["打印", "发邮件", "备份"]) == ["打印", "发邮件", "备份"]
    assert process_tasks([]) == []
    print("All tests passed.")
