"""Day 27: monotonic stack - next greater element and daily temperatures."""


def next_greater(values):
    """Return the next strictly greater value to the right, or -1 if none."""
    result = [-1] * len(values)
    stack = []  # indices with decreasing values
    for i, value in enumerate(values):
        while stack and values[stack[-1]] < value:
            result[stack.pop()] = value
        stack.append(i)
    return result


def daily_temperatures(temperatures):
    """Days to wait for a warmer temperature, or 0 if none."""
    result = [0] * len(temperatures)
    stack = []
    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            j = stack.pop()
            result[j] = i - j
        stack.append(i)
    return result


if __name__ == "__main__":
    assert next_greater([2, 1, 2, 4, 3]) == [4, 2, 4, -1, -1]
    assert next_greater([]) == []
    assert next_greater([5, 4, 3]) == [-1, -1, -1]
    assert next_greater([1, 3, 2, 4]) == [3, 4, 4, -1]
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert daily_temperatures([30, 60, 90]) == [1, 1, 0]
    print("All monotonic stack tests passed!")
