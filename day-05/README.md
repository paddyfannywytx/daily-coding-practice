# Day 5: 词频统计 (Word Frequency)

统计一段文本里每个单词出现的次数。

## 做法

- `word_frequency`：按空白切分单词，统一转小写、去掉两侧标点后，用字典 `counts[word] = counts.get(word, 0) + 1` 计数；空文本返回空字典。
- `most_common`：对计数结果按次数降序、单词升序排序，取前 n 个。
- 时间复杂度 O(n)（n 为单词总数）；空间复杂度 O(m)（m 为不同单词数）。

## 运行方法

```bash
python3 day-05/word_frequency.py
```

输出 `All tests passed.` 表示自测全部通过。
