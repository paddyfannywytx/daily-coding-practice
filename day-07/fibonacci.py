"""Day 7: 递归求斐波那契数列。

斐波那契数列：F(0) = 0，F(1) = 1，F(n) = F(n-1) + F(n-2)。
本练习对比三种写法：
- fib_recursive：朴素递归，思路最直接，但重复计算太多，时间复杂度 O(2^n)；
- fib_memo：带记忆化的递归，用字典缓存已算过的值，时间复杂度 O(n)；
- fib_iter：迭代写法，只保留前两项，时间复杂度 O(n)，空间复杂度 O(1)。

运行方法：
    python3 day-07/fibonacci.py
"""


def fib_recursive(n):
    """朴素递归。"""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_memo(n, memo=None):
    """带记忆化的递归。"""
    if n < 0:
        raise ValueError("n must be non-negative")
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n < 2:
        memo[n] = n
    else:
        memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


def fib_iter(n):
    """迭代写法。"""
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


if __name__ == "__main__":
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    for n, value in enumerate(expected):
        assert fib_recursive(n) == value
        assert fib_memo(n) == value
        assert fib_iter(n) == value
    assert fib_memo(30) == 832040
    assert fib_iter(30) == 832040
    assert fib_memo(100) == 354224848179261915075
    assert fib_iter(100) == 354224848179261915075
    try:
        fib_recursive(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative n should raise ValueError")
    print("All tests passed.")
