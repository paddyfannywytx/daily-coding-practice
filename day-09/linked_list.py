"""Day 9: 链表（linked list）——反转单链表。

单链表由一个个节点组成，每个节点存一个值和指向下一个节点的指针，
最后一个节点的 next 是 None。反转链表就是把所有指针的方向调过来：
原来的头节点变成尾节点，原来的尾节点变成头节点。

运行方法：
    python3 day-09/linked_list.py
"""


class Node:
    """单链表节点：一个值 + 指向下一个节点的指针。"""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build_linked_list(values):
    """把一个列表转成单链表，返回头节点；空列表返回 None。"""
    head = None
    tail = None
    for value in values:
        node = Node(value)
        if head is None:
            head = node
        else:
            tail.next = node
        tail = node
    return head


def to_list(head):
    """把单链表转回普通列表，方便检查结果。"""
    values = []
    current = head
    while current is not None:
        values.append(current.value)
        current = current.next
    return values


def reverse_linked_list(head):
    """迭代反转单链表，返回新的头节点。

    用三个指针边走边改方向：prev 是已反转部分的新头，
    current 是正在处理的节点，next_node 先存下还没处理的剩余部分，
    这样改掉 current.next 后也不会丢掉后面的节点。
    """
    prev = None
    current = head
    while current is not None:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev


if __name__ == "__main__":
    assert to_list(build_linked_list([])) == []
    assert to_list(build_linked_list([7])) == [7]
    assert to_list(build_linked_list([1, 2, 3])) == [1, 2, 3]

    assert to_list(reverse_linked_list(None)) == []
    assert to_list(reverse_linked_list(build_linked_list([]))) == []
    assert to_list(reverse_linked_list(build_linked_list([7]))) == [7]
    assert to_list(reverse_linked_list(build_linked_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_linked_list(build_linked_list(["a", "b", "c"]))) == ["c", "b", "a"]

    # 反转两次回到原样。
    head = build_linked_list([1, 2, 3])
    assert to_list(reverse_linked_list(reverse_linked_list(head))) == [1, 2, 3]

    # 原链表的头节点反转后变成尾节点，next 应为 None。
    head = build_linked_list([1, 2, 3])
    reversed_head = reverse_linked_list(head)
    assert reversed_head.value == 3
    assert to_list(reversed_head) == [3, 2, 1]
    print("All tests passed.")
