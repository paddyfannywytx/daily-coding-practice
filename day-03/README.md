# Day 3: 二分查找 (Binary Search)

在已排序的列表中查找目标值，返回其下标；不存在时返回 -1。

## 做法

- 迭代版 `binary_search`：维护左右边界，每次取中间元素比较，目标更大则向右半区找，更小则向左半区找，直到找到或区间为空。时间复杂度 O(log n)，空间复杂度 O(1)。
- 递归版 `binary_search_recursive`：同样的思路用递归表达，时间复杂度 O(log n)。

## 运行方法

```bash
python3 day-03/binary_search.py
```

输出 `All tests passed.` 表示自测全部通过。
