import numpy as np

def R(seed, *shape):
    return np.round(np.random.default_rng(seed).normal(size=shape), 2)

TESTS = [
    {"name": "first token only sees itself", "fn": "causal_attention", "args": (R(7, 3, 2), R(8, 3, 2), np.array([[1.0], [2.0], [3.0]]),), "show": "Q (3, 2), K (3, 2), V = [[1], [2], [3]]", "expected": [[1.0], [1.3327927173], [1.7655347454]], "hint": "Add the mask to the scores before the softmax. Masking after the softmax leaves rows that do not sum to 1."},
    {"name": "matches full attention on the last row", "fn": "causal_attention", "args": (R(9, 4, 4), R(10, 4, 4), R(11, 4, 3),), "show": "Q (4, 4), K (4, 4), V (4, 3)", "expected": [[0.03, 1.36, 1.22], [-0.3323803638, 0.2460159188, 0.0456191915], [0.0755682253, 0.8802441361, 0.9209099211], [-0.5621572592, 0.2176675247, -0.1311348138]], "hint": "Scale by sqrt(d) and mask with -inf above the diagonal."},
]
