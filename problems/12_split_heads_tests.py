import numpy as np

TESTS = [
    {"name": "splits columns into heads", "fn": "split_heads", "args": (np.arange(12).reshape(3, 4), 2,), "show": "x = arange(12) as (3, 4), 2 heads", "expected": [[[0, 1], [4, 5], [8, 9]], [[2, 3], [6, 7], [10, 11]]], "hint": "Head 0 should hold columns 0 and 1 of every row. Reshape to (T, n_heads, d_head), then transpose(1, 0, 2)."},
    {"name": "one head keeps the whole row", "fn": "split_heads", "args": (np.arange(6).reshape(2, 3), 1,), "show": "x = arange(6) as (2, 3), 1 head", "expected": [[[0, 1, 2], [3, 4, 5]]], "hint": "With one head the result is x with an extra axis in front."},
]
