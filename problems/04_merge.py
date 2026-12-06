"""04. Merge a pair (Tokenizer)

Write `merge(ids, pair, new_id)` that returns a new list where every occurrence of `pair` is replaced by `new_id`.

Scan left to right. After a merge, skip past both tokens, so overlapping pairs are not merged twice.

Example: `merge([1, 2, 3, 1, 2], (1, 2), 256)` returns `[256, 3, 256]`.

Run: python check.py merge
"""

def merge(ids, pair, new_id):
    out = []
    # walk ids; when ids[i], ids[i + 1] equals pair, append new_id and skip both
    return out
