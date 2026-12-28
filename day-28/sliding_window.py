"""Day 28: sliding window - longest unique substring, shortest subarray."""


def longest_unique_substring(text):
    """Length of the longest substring without repeated characters."""
    last_seen = {}
    left = 0
    best = 0
    for right, char in enumerate(text):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        best = max(best, right - left + 1)
    return best


def min_subarray_len(target, values):
    """Shortest contiguous subarray with sum >= target, or 0 if none.

    Assumes non-negative values, so shrinking from the left is safe.
    """
    left = 0
    total = 0
    best = None
    for right, value in enumerate(values):
        total += value
        while total >= target:
            length = right - left + 1
            best = length if best is None else min(best, length)
            total -= values[left]
            left += 1
    return best or 0


if __name__ == "__main__":
    assert longest_unique_substring("abcabcbb") == 3
    assert longest_unique_substring("bbbbb") == 1
    assert longest_unique_substring("pwwkew") == 3
    assert longest_unique_substring("") == 0
    assert longest_unique_substring("abba") == 2
    assert min_subarray_len(7, [2, 3, 1, 2, 4, 3]) == 2
    assert min_subarray_len(4, [1, 4, 4]) == 1
    assert min_subarray_len(11, [1, 1, 1, 1, 1]) == 0
    assert min_subarray_len(15, [5, 1, 3, 5, 10, 7, 4, 9, 2, 8]) == 2
    print("All sliding window tests passed!")
