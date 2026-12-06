import numpy as np

def R(seed, *shape):
    return np.round(np.random.default_rng(seed).normal(size=shape), 2)

TESTS = [
    {"name": "attends with identity queries", "fn": "attention", "args": (np.eye(2), np.eye(2), np.array([[1.0, 2.0], [3.0, 4.0]]),), "show": "Q = K = I(2), V = [[1, 2], [3, 4]]", "expected": [[1.6604769013, 2.6604769013], [2.3395230987, 3.3395230987]], "hint": "Compute Q @ K.T, scale it, softmax each row, then multiply by V."},
    {"name": "divides scores by sqrt(d)", "fn": "attention", "args": (R(1, 2, 4), R(2, 3, 4), R(3, 3, 2),), "show": "Q (2, 4), K (3, 4), V (3, 2)", "expected": [[1.2374540542, -1.7122318119], [0.4681352703, -0.7256177638]], "hint": "Divide the scores by np.sqrt(Q.shape[-1]) before the softmax."},
    {"name": "handles one query over three keys", "fn": "attention", "args": (R(4, 1, 2), R(5, 3, 2), R(6, 3, 1),), "show": "Q (1, 2), K (3, 2), V (3, 1)", "expected": [[0.6536649326]], "hint": "The softmax runs over the keys, which is the last axis of Q @ K.T."},
]
