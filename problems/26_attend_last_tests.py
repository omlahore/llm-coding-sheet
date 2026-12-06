import numpy as np

def R(seed, *shape):
    return np.round(np.random.default_rng(seed).normal(size=shape), 2)

TESTS = [
    {"name": "attends over three cached tokens", "fn": "attend_last", "args": (R(27, 4), R(28, 3, 4), R(29, 3, 2),), "show": "q (4,), K (3, 4), V (3, 2)", "expected": [-0.1103450537, -0.1694911062], "hint": "Scores are K @ q, one per cached token. Scale by sqrt(d), softmax, multiply by V."},
    {"name": "returns V when there is one token", "fn": "attend_last", "args": (R(30, 2), R(31, 1, 2), np.array([[5.0, -1.0]]),), "show": "q (2,), one cached token", "expected": [5.0, -1.0], "hint": "With one token the softmax weight is 1, so the output is V[0]."},
]
