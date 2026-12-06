import numpy as np

TESTS = [
    {"name": "keeps the smallest set reaching p", "fn": "top_p", "args": (np.array([0.5, 0.3, 0.15, 0.05]), 0.75,), "show": "[0.5, 0.3, 0.15, 0.05], p = 0.75", "expected": [0.625, 0.375, 0.0, 0.0], "hint": "Keep tokens until the running total first reaches p, including the token that crosses it."},
    {"name": "keeps one token when it reaches p alone", "fn": "top_p", "args": (np.array([0.5, 0.3, 0.15, 0.05]), 0.5,), "show": "[0.5, 0.3, 0.15, 0.05], p = 0.5", "expected": [1.0, 0.0, 0.0, 0.0], "hint": "Use >= p, so a total exactly equal to p stops the search."},
    {"name": "works on unsorted input", "fn": "top_p", "args": (np.array([0.1, 0.6, 0.3]), 0.7,), "show": "[0.1, 0.6, 0.3], p = 0.7", "expected": [0.0, 0.6666666667, 0.3333333333], "hint": "Sort by probability, choose which tokens to keep, then write them back at their original positions."},
    {"name": "renormalises what it keeps", "fn": "top_p", "args": (np.array([0.4, 0.4, 0.2]), 0.8,), "show": "[0.4, 0.4, 0.2], p = 0.8", "expected": [0.5, 0.5, 0.0], "hint": "Divide the kept probabilities by their sum so the result sums to 1."},
]
