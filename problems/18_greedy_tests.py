import numpy as np

TESTS = [
    {"name": "picks the largest logit", "fn": "greedy", "args": (np.array([0.1, 2.5, -1.0, 0.3]),), "show": "[0.1, 2.5, -1, 0.3]", "expected": 1, "hint": "np.argmax returns the index of the largest value."},
    {"name": "breaks ties by lowest index", "fn": "greedy", "args": (np.array([1.0, 3.0, 3.0]),), "show": "[1, 3, 3]", "expected": 1, "hint": "np.argmax already returns the first maximum."},
]
