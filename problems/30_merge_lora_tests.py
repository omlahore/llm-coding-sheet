import numpy as np

def R(seed, *shape):
    return np.round(np.random.default_rng(seed).normal(size=shape), 2)

TESTS = [
    {"name": "folds the adapter into W", "fn": "merge_lora", "args": (R(47, 4, 3), R(48, 4, 2), R(49, 2, 3), 8,), "show": "W (4, 3), r = 2, alpha 8", "expected": [[-9.5848, -0.9632, -1.6036], [-10.0796, 0.3156, 0.0028], [5.8364, -0.0664, -0.4852], [4.982, 4.44, 1.134]], "hint": "A @ B has the same shape as W. Scale it by alpha / r and add it."},
    {"name": "uses r from A", "fn": "merge_lora", "args": (R(50, 3, 3), R(51, 3, 1), R(52, 1, 3), 4,), "show": "W (3, 3), r = 1, alpha 4", "expected": [[2.4156, -1.0368, 0.8092], [0.6684, 1.0748, -0.0412], [0.2644, 0.8568, 0.2208]], "hint": "r is A.shape[1], which is 1 here."},
]
