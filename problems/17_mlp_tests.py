import numpy as np

def R(seed, *shape):
    return np.round(np.random.default_rng(seed).normal(size=shape), 2)

TESTS = [
    {"name": "runs the block", "fn": "mlp", "args": (R(22, 2, 3), R(23, 3, 12), R(24, 12), R(25, 12, 3), R(26, 3),), "show": "x (2, 3), widen to 12 and back", "expected": [[7.8368160137, -4.1764673213, -0.7017850549], [-1.6985164513, -4.0633624377, 2.9261670162]], "hint": "Apply gelu after the first layer only, not after the second."},
]
