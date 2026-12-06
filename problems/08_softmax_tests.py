import numpy as np

TESTS = [
    {"name": "matches softmax on a vector", "fn": "softmax", "args": (np.array([1.0, 2.0, 3.0]),), "show": "[1, 2, 3]", "expected": [0.0900305732, 0.2447284711, 0.6652409558], "hint": "exp(x) / exp(x).sum() for a vector."},
    {"name": "does not overflow on large values", "fn": "softmax", "args": (np.array([1000.0, 1000.0]),), "show": "[1000, 1000]", "expected": [0.5, 0.5], "hint": "Subtract x.max() before calling np.exp."},
    {"name": "normalises each row of a matrix", "fn": "softmax", "args": (np.array([[1.0, 1.0], [0.0, 1000.0]]),), "show": "[[1, 1], [0, 1000]]", "expected": [[0.5, 0.5], [0.0, 1.0]], "hint": "Use axis=-1 with keepdims=True for both the max and the sum, so each row is handled on its own."},
]
