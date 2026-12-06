import numpy as np

TESTS = [
    {"name": "picks the first bucket", "fn": "sample", "args": (np.array([0.2, 0.5, 0.3]), 0.1,), "show": "[0.2, 0.5, 0.3], u = 0.1", "expected": 0, "hint": "Compare u with the running total np.cumsum(probs)."},
    {"name": "moves on at an exact boundary", "fn": "sample", "args": (np.array([0.2, 0.5, 0.3]), 0.2,), "show": "[0.2, 0.5, 0.3], u = 0.2", "expected": 1, "hint": "Return the first index where the total is greater than u, not greater than or equal."},
    {"name": "picks the last bucket", "fn": "sample", "args": (np.array([0.2, 0.5, 0.3]), 0.95,), "show": "[0.2, 0.5, 0.3], u = 0.95", "expected": 2, "hint": "The running total ends at 1, so any u below 1 lands in some bucket."},
]
