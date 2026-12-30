"""Day 30: backtracking - subsets and permutations by choose/explore/undo."""


def subsets(values):
    """All subsets of ``values``, built by deciding include-or-skip per item."""
    result = []
    current = []

    def dfs(index):
        if index == len(values):
            result.append(list(current))
            return
        current.append(values[index])  # choose
        dfs(index + 1)                  # explore
        current.pop()                   # undo
        dfs(index + 1)                  # skip this item

    dfs(0)
    return result


def permutations(values):
    """All orderings of ``values``, built by picking the next unused item."""
    result = []
    current = []
    used = [False] * len(values)

    def dfs():
        if len(current) == len(values):
            result.append(list(current))
            return
        for i, value in enumerate(values):
            if used[i]:
                continue
            used[i] = True
            current.append(value)  # choose
            dfs()                  # explore
            current.pop()          # undo
            used[i] = False

    dfs()
    return result


if __name__ == "__main__":
    subs = subsets([1, 2, 3])
    assert len(subs) == 8
    assert [] in subs and [1, 2, 3] in subs and [1, 3] in subs
    assert subsets([]) == [[]]

    perms = permutations([1, 2, 3])
    assert len(perms) == 6
    assert [3, 1, 2] in perms and [1, 2, 3] in perms
    assert permutations([]) == [[]]
    assert permutations([7]) == [[7]]

    print("All backtracking tests passed!")
