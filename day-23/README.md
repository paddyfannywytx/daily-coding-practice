# Day 23: Coin Change

Dynamic programming: compute the fewest coins for every amount up to
the target, reusing smaller answers, and remember the last coin chosen
so the actual coins can be reconstructed. Beats greedy, which fails
on denominations like [1, 3, 4] for amount 6 (4+1+1 vs optimal 3+3).

Run: `python3 coin_change.py`
