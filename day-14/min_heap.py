"""Day 14: min heap (priority queue).

A small binary min-heap built from scratch on a list: the smallest
element is always at the root, push bubbles up, pop sifts down.
"""


class MinHeap:
    """Minimal min-heap: peek/pop always return the smallest item."""

    def __init__(self, items=None):
        self._data = list(items) if items else []
        # Heapify bottom-up: sift down every parent, from last to root.
        for i in range(len(self._data) // 2 - 1, -1, -1):
            self._sift_down(i)

    def __len__(self):
        return len(self._data)

    def peek(self):
        """Return the smallest item without removing it."""
        if not self._data:
            raise IndexError("peek from empty heap")
        return self._data[0]

    def push(self, item):
        """Insert item, then bubble it up to its right level."""
        self._data.append(item)
        self._bubble_up(len(self._data) - 1)

    def pop(self):
        """Remove and return the smallest item."""
        if not self._data:
            raise IndexError("pop from empty heap")
        smallest = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sift_down(0)
        return smallest

    def _bubble_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self._data[index] >= self._data[parent]:
                break
            self._data[index], self._data[parent] = (
                self._data[parent],
                self._data[index],
            )
            index = parent

    def _sift_down(self, index):
        n = len(self._data)
        while True:
            left = 2 * index + 1
            right = left + 1
            smallest = index
            if left < n and self._data[left] < self._data[smallest]:
                smallest = left
            if right < n and self._data[right] < self._data[smallest]:
                smallest = right
            if smallest == index:
                break
            self._data[index], self._data[smallest] = (
                self._data[smallest],
                self._data[index],
            )
            index = smallest


if __name__ == "__main__":
    heap = MinHeap()
    for value in [5, 1, 4, 1, 9, 2, 6]:
        heap.push(value)
    assert len(heap) == 7
    assert heap.peek() == 1
    assert [heap.pop() for _ in range(7)] == [1, 1, 2, 4, 5, 6, 9]
    assert len(heap) == 0

    # Heapify from an existing list, then pop in sorted order.
    heap = MinHeap([10, 3, 7, 3, 0, -2, 8])
    assert heap.peek() == -2
    assert [heap.pop() for _ in range(len(heap))] == [-2, 0, 3, 3, 7, 8, 10]

    # Interleaved push/pop keeps the minimum on top.
    heap = MinHeap()
    heap.push(4)
    heap.push(2)
    assert heap.pop() == 2
    heap.push(1)
    heap.push(3)
    assert heap.pop() == 1
    assert heap.pop() == 3
    assert heap.pop() == 4

    # Empty heap raises instead of returning a bogus value.
    try:
        MinHeap().pop()
        raise AssertionError("expected IndexError")
    except IndexError:
        pass

    print("All min heap tests passed!")
