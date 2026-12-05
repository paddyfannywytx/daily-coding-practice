"""Day 5: 词频统计 (word frequency)

统计一段文本里每个单词出现的次数。
单词统一转小写、去掉两侧标点后，用字典计数；
most_common 返回出现次数最多的前 n 个单词。
时间复杂度：O(n)，n 为单词总数；空间复杂度 O(m)，m 为不同单词数。
"""

import string


def word_frequency(text):
    """返回 {单词: 次数}；空文本返回空字典。"""
    counts = {}
    for raw in text.split():
        word = raw.strip(string.punctuation).lower()
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def most_common(text, n=3):
    """返回出现次数最多的前 n 个 (单词, 次数)，按次数降序、单词升序排列。"""
    counts = word_frequency(text)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


if __name__ == "__main__":
    assert word_frequency("") == {}
    assert word_frequency("hello world hello") == {"hello": 2, "world": 1}
    assert word_frequency("Hello, HELLO! hello.") == {"hello": 3}
    assert word_frequency("a a a b b c") == {"a": 3, "b": 2, "c": 1}
    assert word_frequency("... !!!") == {}
    assert word_frequency("one\ttwo\none two one") == {"one": 3, "two": 2}
    assert most_common("a a a b b c", 2) == [("a", 3), ("b", 2)]
    assert most_common("b b a a c", 2) == [("a", 2), ("b", 2)]
    assert most_common("", 3) == []
    assert most_common("x y z", 10) == [("x", 1), ("y", 1), ("z", 1)]
    print("All tests passed.")
