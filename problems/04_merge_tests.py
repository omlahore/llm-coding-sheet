
TESTS = [
    {"name": "merges every occurrence of the pair", "fn": "merge", "args": ([1, 2, 3, 1, 2], (1, 2), 256,), "show": "[1, 2, 3, 1, 2], pair (1, 2)", "expected": [256, 3, 256], "hint": "Check each position i against the pair and append new_id when ids[i], ids[i + 1] match."},
    {"name": "does not merge overlapping pairs twice", "fn": "merge", "args": ([97, 97, 97], (97, 97), 256,), "show": "[97, 97, 97], pair (97, 97)", "expected": [256, 97], "hint": "After a merge, move i on by two, not one, so the middle 97 is not used twice."},
    {"name": "leaves ids alone when the pair is missing", "fn": "merge", "args": ([1, 2], (3, 4), 256,), "show": "[1, 2], pair (3, 4)", "expected": [1, 2], "hint": "When no pair matches, every id is copied across unchanged."},
    {"name": "keeps a trailing single token", "fn": "merge", "args": ([1, 2, 5], (1, 2), 256,), "show": "[1, 2, 5], pair (1, 2)", "expected": [256, 5], "hint": "The last token has no neighbour. Copy it across instead of stopping early."},
]
