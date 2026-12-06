import numpy as np

def R(seed, *shape):
    return np.round(np.random.default_rng(seed).normal(size=shape), 2)

TESTS = [
    {"name": "adds the scaled low-rank update", "fn": "lora_forward", "args": (R(40, 2, 4), R(41, 4, 3), R(42, 4, 2), R(43, 2, 3), 16,), "show": "x (2, 4), W (4, 3), r = 2, alpha 16", "expected": [[-6.0775, -10.838044, 5.858192], [-2.645304, -3.030504, 3.090632]], "hint": "Scale the update by alpha / r, where r is A.shape[1]."},
    {"name": "changes nothing when B is zero", "fn": "lora_forward", "args": (R(44, 2, 4), R(45, 4, 3), R(46, 4, 2), np.zeros((2, 3)), 16,), "show": "B = 0", "expected": [[0.1277, -0.7091, -0.7487], [-0.5708, -0.8372, 1.2158]], "hint": "With B all zeros, the result is x @ W."},
]
