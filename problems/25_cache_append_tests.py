import numpy as np

TESTS = [
    {"name": "starts an empty cache", "fn": "cache_append", "args": (None, np.array([1.0, 2.0]), np.array([3.0, 4.0]),), "show": "cache None, k [1, 2], v [3, 4]", "expected": ([[1.0, 2.0]], [[3.0, 4.0]]), "hint": "When cache is None, return k and v as (1, d) arrays, for example k[None, :]."},
    {"name": "adds a row to an existing cache", "fn": "cache_append", "args": ((np.array([[1.0, 2.0]]), np.array([[3.0, 4.0]])), np.array([5.0, 6.0]), np.array([7.0, 8.0]),), "show": "cache with 1 row, k [5, 6], v [7, 8]", "expected": ([[1.0, 2.0], [5.0, 6.0]], [[3.0, 4.0], [7.0, 8.0]]), "hint": "Stack the new row under the old rows with np.vstack."},
]
