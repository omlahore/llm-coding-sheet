
TESTS = [
    {"name": "learns two merges", "fn": "train_bpe", "args": ("aaab", 2,), "show": "\"aaab\", 2 merges", "expected": {(97, 97): 256, (256, 97): 257}, "hint": "Merge after each round. The second merge is found in the merged ids, so (256, 97) only exists after the first merge."},
    {"name": "learns nothing with 0 merges", "fn": "train_bpe", "args": ("ab", 0,), "show": "\"ab\", 0 merges", "expected": {}, "hint": "With num_merges = 0 the loop never runs, so return an empty dict."},
    {"name": "stops when no pairs are left", "fn": "train_bpe", "args": ("a", 3,), "show": "\"a\", 3 merges", "expected": {}, "hint": "One byte has no pairs. Stop when top_pair returns None instead of crashing."},
    {"name": "numbers merges from 256", "fn": "train_bpe", "args": ("abab", 1,), "show": "\"abab\", 1 merge", "expected": {(97, 98): 256}, "hint": "Ids 0 to 255 are taken by bytes, so the first merge gets 256."},
]
