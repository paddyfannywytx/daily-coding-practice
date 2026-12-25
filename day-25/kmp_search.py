"""Day 25: KMP string matching.

Finds all (including overlapping) occurrences of a pattern in a text
in O(n + m) time using the prefix function (failure table), instead of
restarting the comparison from scratch after a mismatch.
"""


def prefix_function(pattern):
    """pi[i] = length of the longest proper prefix of pattern[:i+1]
    that is also a suffix of pattern[:i+1]."""
    pi = [0] * len(pattern)
    length = 0
    for i in range(1, len(pattern)):
        while length > 0 and pattern[i] != pattern[length]:
            length = pi[length - 1]
        if pattern[i] == pattern[length]:
            length += 1
        pi[i] = length
    return pi


def kmp_search(text, pattern):
    """Return the start indices of every occurrence of pattern in text."""
    if not pattern:
        return list(range(len(text) + 1))
    if len(pattern) > len(text):
        return []

    pi = prefix_function(pattern)
    matches = []
    j = 0  # length of the current partial match
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = pi[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = pi[j - 1]  # keep going so overlaps are found
    return matches


if __name__ == "__main__":
    assert prefix_function("ababaca") == [0, 0, 1, 2, 3, 0, 1]
    assert prefix_function("aaaa") == [0, 1, 2, 3]
    assert prefix_function("") == []

    assert kmp_search("ababcabcabababd", "ababd") == [10]
    assert kmp_search("aaaaa", "aaa") == [0, 1, 2]  # overlapping
    assert kmp_search("hello world", "world") == [6]
    assert kmp_search("hello", "xyz") == []
    assert kmp_search("abc", "abcd") == []
    assert kmp_search("", "a") == []
    assert kmp_search("abc", "") == [0, 1, 2, 3]

    print("All KMP search tests passed!")
