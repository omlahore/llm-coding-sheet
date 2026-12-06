
TESTS = [
    {"name": "applies learned merges", "fn": "encode", "args": ("aaab", {(97, 97): 256, (256, 97): 257},), "show": "\"aaab\", merges {(97, 97): 256, (256, 97): 257}", "expected": [257, 98], "hint": "Apply (97, 97) first, then (256, 97) on the result."},
    {"name": "returns bytes when there are no merges", "fn": "encode", "args": ("ab", {},), "show": "\"ab\", no merges", "expected": [97, 98], "hint": "With no merges, the answer is the UTF-8 bytes of the text."},
    {"name": "applies merges by id, not dict order", "fn": "encode", "args": ("aaab", {(256, 97): 257, (97, 97): 256},), "show": "\"aaab\", merges listed out of order", "expected": [257, 98], "hint": "Sort the merges by their new id before applying them. Pair (256, 97) can only match after 256 exists."},
]
