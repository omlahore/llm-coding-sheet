
TESTS = [
    {"name": "counts each neighbouring pair", "fn": "count_pairs", "args": ([1, 2, 3],), "show": "[1, 2, 3]", "expected": {(1, 2): 1, (2, 3): 1}, "hint": "Walk the list in neighbouring pairs, for example with zip(ids, ids[1:]), and add one for each pair."},
    {"name": "returns {} for a single token", "fn": "count_pairs", "args": ([7],), "show": "[7]", "expected": {}, "hint": "One token has no neighbour, so there are no pairs to count."},
    {"name": "counts a repeated pair twice", "fn": "count_pairs", "args": ([1, 2, 1, 2],), "show": "[1, 2, 1, 2]", "expected": {(1, 2): 2, (2, 1): 1}, "hint": "When a pair is already in the dict, add to its count instead of setting it to 1."},
]
