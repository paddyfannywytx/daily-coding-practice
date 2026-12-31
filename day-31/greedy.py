"""Day 31: greedy - interval scheduling by earliest finish time."""


def schedule(intervals):
    """Pick the largest set of non-overlapping ``(start, end)`` intervals.

    Greedy choice: always take the compatible interval that finishes
    first. Finishing earliest leaves the most room for whatever comes
    next, which is why this local choice is globally optimal here.
    Intervals that merely touch (one ends exactly when the next
    starts) count as compatible.
    """
    chosen = []
    last_end = None
    for start, end in sorted(intervals, key=lambda iv: (iv[1], iv[0])):
        if last_end is None or start >= last_end:
            chosen.append((start, end))
            last_end = end
    return chosen


def min_rooms(intervals):
    """Fewest rooms needed so no two overlapping intervals share one.

    Sweep events in time order; an ending frees its room before a
    starting at the same moment needs one.
    """
    events = []
    for start, end in intervals:
        events.append((start, 1))   # a room is taken
        events.append((end, -1))    # a room is freed
    events.sort(key=lambda e: (e[0], e[1]))  # frees (-1) before takes (+1)
    rooms = peak = 0
    for _, delta in events:
        rooms += delta
        peak = max(peak, rooms)
    return peak


if __name__ == "__main__":
    talks = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11)]
    assert schedule(talks) == [(1, 4), (5, 7), (8, 11)]
    assert schedule([]) == []
    assert schedule([(2, 3)]) == [(2, 3)]
    # Touching intervals are compatible.
    assert schedule([(1, 2), (2, 3), (3, 4)]) == [(1, 2), (2, 3), (3, 4)]
    # Input order does not matter.
    assert schedule([(5, 7), (1, 4), (8, 11)]) == [(1, 4), (5, 7), (8, 11)]

    assert min_rooms(talks) == 4  # (0,6), (3,9), (5,7), (5,9) all overlap
    assert min_rooms([]) == 0
    assert min_rooms([(1, 2), (2, 3)]) == 1  # touching reuses the room
    assert min_rooms([(1, 10), (2, 3), (4, 5)]) == 2
    assert min_rooms([(1, 5), (2, 6), (3, 7), (4, 8)]) == 4

    print("All greedy tests passed!")
