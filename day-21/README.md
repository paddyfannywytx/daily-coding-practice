# Day 21: Trie

A trie (prefix tree) that stores words character by character, so words
sharing a prefix share the same path.

## What's included

- `Trie(words)` builds a trie, optionally from an iterable of words.
- `insert(word)` adds a word; re-inserting an existing word is a no-op.
- `word in trie` checks exact membership.
- `starts_with(prefix)` checks whether any stored word has the prefix.
- `words_with_prefix(prefix)` returns matching words in sorted order,
  the core of autocomplete.

## Run

```bash
python3 day-21/trie.py
```

Expected output: `All trie tests passed!`

## Complexity

Insert, membership and prefix checks run in O(L) time for a word or
prefix of length L, independent of how many words are stored. Listing
completions costs O(L + total length of the matches). Space is
O(total characters stored), less when prefixes are shared.
