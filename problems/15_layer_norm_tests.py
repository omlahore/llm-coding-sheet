import numpy as np

TESTS = [
    {"name": "normalises each row", "fn": "layer_norm", "args": (np.array([[1.0, 2.0, 3.0], [2.0, 2.0, 8.0]]), np.ones(3), np.zeros(3),), "show": "x (2, 3), gamma 1, beta 0", "expected": [[-1.2247356859, 0.0, 1.2247356859], [-0.7071063392, -0.7071063392, 1.4142126785]], "hint": "Take the mean and variance along axis=-1 with keepdims=True, so each row is normalised on its own."},
    {"name": "applies gamma and beta", "fn": "layer_norm", "args": (np.array([[1.0, 2.0, 3.0]]), np.array([2.0, 1.0, 0.5]), np.array([0.0, 1.0, -1.0]),), "show": "x (1, 3), gamma [2, 1, 0.5], beta [0, 1, -1]", "expected": [[-2.4494713718, 1.0, -0.387632157]], "hint": "Multiply by gamma and add beta after normalising."},
    {"name": "uses eps for a constant row", "fn": "layer_norm", "args": (np.array([[4.0, 4.0]]), np.ones(2), np.zeros(2),), "show": "x [[4, 4]]", "expected": [[0.0, 0.0]], "hint": "A constant row has variance 0. Add eps inside the square root so you never divide by zero."},
]
