import numpy as np

TESTS = [
    {"name": "is all zeros for one token", "fn": "causal_mask", "args": (1,), "show": "n = 1", "expected": [[0.0]], "hint": "One token can see itself, so the mask is [[0]]."},
    {"name": "masks positions above the diagonal", "fn": "causal_mask", "args": (3,), "show": "n = 3", "expected": [[0.0, -float('inf'), -float('inf')], [0.0, 0.0, -float('inf')], [0.0, 0.0, 0.0]], "hint": "Fill an (n, n) array with -inf, then keep only the part above the diagonal with np.triu(..., k=1)."},
]
