"""Day 20: Trie (prefix tree).

A trie stores words character by character, so words that share a
prefix share the same path. That makes exact lookup, prefix checks and
autocomplete-style completion all proportional to the length of the
query rather than the number of stored words.
"""


class _Node:
    __slots__ = ("children", "is_end")

    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    """A set of words with prefix queries."""

    def __init__(self, words=()):
        self._root = _Node()
        self._size = 0
        for word in words:
            self.insert(word)

    def insert(self, word):
        node = self._root
        for ch in word:
            node = node.children.setdefault(ch, _Node())
        if not node.is_end:
            node.is_end = True
            self._size += 1

    def _walk(self, prefix):
        node = self._root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def __contains__(self, word):
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._walk(prefix) is not None

    def words_with_prefix(self, prefix):
        """All stored words starting with prefix, in sorted order."""
        node = self._walk(prefix)
        if node is None:
            return []
        results = []

        def collect(node, path):
            if node.is_end:
                results.append(path)
            for ch in sorted(node.children):
                collect(node.children[ch], path + ch)

        collect(node, prefix)
        return results

    def __len__(self):
        return self._size


def _tests():
    trie = Trie(["apple", "app", "application", "banana", "band"])
    assert len(trie) == 5
    assert "app" in trie
    assert "apple" in trie
    assert "appl" not in trie
    assert "apples" not in trie
    assert trie.starts_with("appl")
    assert trie.starts_with("ban")
    assert not trie.starts_with("cat")
    assert trie.words_with_prefix("app") == ["app", "apple", "application"]
    assert trie.words_with_prefix("ban") == ["banana", "band"]
    assert trie.words_with_prefix("z") == []
    # Re-inserting an existing word does not change the size.
    trie.insert("app")
    assert len(trie) == 5
    trie.insert("apricot")
    assert "apricot" in trie
    assert len(trie) == 6
    print("All trie tests passed!")


if __name__ == "__main__":
    _tests()
