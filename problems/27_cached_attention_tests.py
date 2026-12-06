import numpy as np

def R(seed, *shape):
    return np.round(np.random.default_rng(seed).normal(size=shape), 2)

TESTS = [
    {"name": "matches causal attention", "fn": "cached_attention", "args": (R(32, 4, 3), R(33, 3, 3), R(34, 3, 3), R(35, 3, 3),), "show": "X (4, 3), d = 3", "expected": [[-0.4398, 1.79, 1.0321], [1.0914521463, 0.0009539171, 0.0516737469], [1.2701833589, 0.117202735, 0.0793929329], [0.2649392817, -1.6179705517, -0.9856523821]], "hint": "Attend over the cache after appending the current token's k and v, so each token can see itself."},
    {"name": "handles a single token", "fn": "cached_attention", "args": (R(36, 1, 2), R(37, 2, 2), R(38, 2, 2), R(39, 2, 2),), "show": "X (1, 2)", "expected": [[-0.0855, -0.0696]], "hint": "One token attends only to itself, so its output is its own v."},
]
