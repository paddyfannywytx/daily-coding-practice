# Day 10: 二叉树——中序遍历（binary tree）

用节点和左右孩子指针实现二叉树，并用递归做中序遍历。

## 做法

- `TreeNode` 类：一个值 `value` 加左孩子 `left`、右孩子 `right`，空孩子是 `None`；
- `inorder_traversal`：递归中序遍历，按“左子树 → 节点本身 → 右子树”的顺序访问，返回值的列表。时间复杂度 O(n)，递归深度等于树的高度；
- `preorder_traversal`：递归前序遍历（根 → 左 → 右），用来对照检查树的形状；
- 搜索二叉树的中序遍历结果是有序的，这是本练习最后一条自测验证的性质。

## 运行方法

```bash
python3 day-10/binary_tree.py
```

输出 `All tests passed.` 表示自测全部通过。
