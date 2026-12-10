"""Day 10: 二叉树（binary tree）——中序遍历。

二叉树的每个节点存一个值和两个指针：左孩子 left、右孩子 right，
空孩子用 None 表示。中序遍历按“左子树 → 节点本身 → 右子树”
的顺序访问，得到的值是按这个顺序排好的。

运行方法：
    python3 day-10/binary_tree.py
"""


class TreeNode:
    """二叉树节点：一个值 + 左孩子和右孩子。"""

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def inorder_traversal(root):
    """递归中序遍历，返回按左、根、右顺序访问到的值列表。

    空树返回空列表。先递归遍历左子树，再把当前节点的值放进
    结果，最后递归遍历右子树。
    """
    if root is None:
        return []
    return inorder_traversal(root.left) + [root.value] + inorder_traversal(root.right)


def preorder_traversal(root):
    """递归前序遍历：根 → 左子树 → 右子树，方便对照检查树的形状。"""
    if root is None:
        return []
    return [root.value] + preorder_traversal(root.left) + preorder_traversal(root.right)


if __name__ == "__main__":
    assert inorder_traversal(None) == []
    assert preorder_traversal(None) == []
    assert inorder_traversal(TreeNode(7)) == [7]
    assert preorder_traversal(TreeNode(7)) == [7]

    #       4
    #      / \
    #     2   6
    #    / \ / \
    #   1  3 5  7
    tree = TreeNode(4,
                    TreeNode(2, TreeNode(1), TreeNode(3)),
                    TreeNode(6, TreeNode(5), TreeNode(7)))
    assert inorder_traversal(tree) == [1, 2, 3, 4, 5, 6, 7]
    assert preorder_traversal(tree) == [4, 2, 1, 3, 6, 5, 7]

    # 只有左孩子的链：中序和前序结果正好相反。
    left_chain = TreeNode(3, TreeNode(2, TreeNode(1)))
    assert inorder_traversal(left_chain) == [1, 2, 3]
    assert preorder_traversal(left_chain) == [3, 2, 1]

    # 只有右孩子的链：中序和前序结果相同。
    right_chain = TreeNode(1, None, TreeNode(2, None, TreeNode(3)))
    assert inorder_traversal(right_chain) == [1, 2, 3]
    assert preorder_traversal(right_chain) == [1, 2, 3]

    # 搜索二叉树的中序遍历得到有序序列。
    bst = TreeNode(10, TreeNode(5, TreeNode(2), TreeNode(8)), TreeNode(15))
    assert inorder_traversal(bst) == [2, 5, 8, 10, 15]
    print("All tests passed.")
