import numpy as np

TESTS = [
    {"name": "adds position vectors", "fn": "embed", "args": ([2, 0], np.arange(8.0).reshape(4, 2), np.array([[0.5, 0.5], [1.0, 1.0], [9.0, 9.0]]),), "show": "ids [2, 0], 4 x 2 tokens, 3 x 2 positions", "expected": [[4.5, 5.5], [1.0, 2.0]], "hint": "Index the token table with the ids, then add pos_table[:len(ids)]."},
    {"name": "uses position 0 for a single token", "fn": "embed", "args": ([3], np.arange(8.0).reshape(4, 2), np.array([[0.5, 0.5], [1.0, 1.0], [9.0, 9.0]]),), "show": "ids [3]", "expected": [[6.5, 7.5]], "hint": "Only take as many position rows as there are tokens."},
]
