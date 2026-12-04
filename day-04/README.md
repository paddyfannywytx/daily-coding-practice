# Day 4: 插入排序 (Insertion Sort)

把列表原地排成升序。

## 做法

- `insertion_sort`：从第二个元素开始，逐个把未排序的元素插入到已排序部分的正确位置——比它大的元素依次后移，空出位置后放下该元素。
- 时间复杂度：最好 O(n)（已有序），平均/最坏 O(n²)；空间复杂度 O(1)，原地排序。

## 运行方法

```bash
python3 day-04/insertion_sort.py
```

输出 `All tests passed.` 表示自测全部通过（包括与内置 `sorted` 的随机对照）。
