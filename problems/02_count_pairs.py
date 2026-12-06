"""02. Count pairs (Tokenizer)

Byte-pair encoding merges the most common pair of neighbouring tokens. First you need to count them.

Write `count_pairs(ids)` that returns a dict mapping each neighbouring pair `(a, b)` to how many times it appears.

Example: `count_pairs([1, 2, 1, 2])` returns `{(1, 2): 2, (2, 1): 1}`.

Run: python check.py count_pairs
"""

def count_pairs(ids):
    counts = {}
    # add 1 to counts[(a, b)] for each neighbouring pair
    return counts
