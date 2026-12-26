"""Day 26: Edit distance (Levenshtein distance).

Minimum number of single-character insertions, deletions, or
substitutions needed to turn one string into another, computed with
dynamic programming in O(len(a) * len(b)) time and O(len(b)) space.
"""


def edit_distance(a, b):
    """Return the Levenshtein distance between strings a and b."""
    # Keep b the shorter string so the DP row stays small.
    if len(b) > len(a):
        a, b = b, a

    # previous[j] = distance between a[:i] and b[:j] for the last i.
    previous = list(range(len(b) + 1))
    for i, char_a in enumerate(a, start=1):
        current = [i]
        for j, char_b in enumerate(b, start=1):
            substitution = previous[j - 1] + (0 if char_a == char_b else 1)
            deletion = previous[j] + 1
            insertion = current[j - 1] + 1
            current.append(min(substitution, deletion, insertion))
        previous = current
    return previous[len(b)]


if __name__ == "__main__":
    assert edit_distance("", "") == 0
    assert edit_distance("abc", "abc") == 0
    assert edit_distance("", "abc") == 3
    assert edit_distance("abc", "") == 3
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("flaw", "lawn") == 2
    assert edit_distance("intention", "execution") == 5
    assert edit_distance("saturday", "sunday") == 3
    assert edit_distance("a", "b") == 1
    assert edit_distance("ab", "ba") == 2

    print("All edit distance tests passed!")
