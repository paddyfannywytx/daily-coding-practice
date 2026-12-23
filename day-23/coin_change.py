"""Day 23: Coin change (dynamic programming).

Given coin denominations and a target amount, find the fewest coins
that sum to the amount, and which coins they are. Greedy fails here
(e.g. coins [1, 3, 4], amount 6: greedy takes 4+1+1, optimal is 3+3),
so build up optimal answers for every smaller amount first.
"""


def coin_change(coins, amount):
    """Return (count, coins_used) for the fewest coins summing to amount.

    Returns (0, []) for amount 0, and None if the amount cannot be made.
    """
    if amount < 0:
        return None
    # best[a] = fewest coins for amount a; choice[a] = last coin used.
    unreachable = amount + 1
    best = [unreachable] * (amount + 1)
    choice = [None] * (amount + 1)
    best[0] = 0
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and best[a - coin] + 1 < best[a]:
                best[a] = best[a - coin] + 1
                choice[a] = coin
    if best[amount] == unreachable:
        return None
    used, a = [], amount
    while a > 0:
        used.append(choice[a])
        a -= choice[a]
    return best[amount], sorted(used, reverse=True)


if __name__ == "__main__":
    assert coin_change([1, 3, 4], 6) == (2, [3, 3])  # greedy would fail
    assert coin_change([1, 5, 10, 25], 63) == (6, [25, 25, 10, 1, 1, 1])
    assert coin_change([2], 3) is None  # impossible
    assert coin_change([1, 5], 0) == (0, [])
    assert coin_change([7], 14) == (2, [7, 7])
    print("All coin change tests passed!")
