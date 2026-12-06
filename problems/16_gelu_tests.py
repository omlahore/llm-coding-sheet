import numpy as np

TESTS = [
    {"name": "matches GELU at a few points", "fn": "gelu", "args": (np.array([-3.0, -1.0, 0.0, 1.0, 3.0]),), "show": "[-3, -1, 0, 1, 3]", "expected": [-0.0036373921, -0.1588080094, 0.0, 0.8411919906, 2.9963626079], "hint": "Check the constants: sqrt(2 / pi) and 0.044715 * x ** 3."},
    {"name": "works on a matrix", "fn": "gelu", "args": (np.array([[0.5, -0.5], [2.0, -2.0]]),), "show": "[[0.5, -0.5], [2, -2]]", "expected": [[0.3457140098, -0.1542859902], [1.9545976941, -0.0454023059]], "hint": "Use np.tanh and plain arithmetic so the function works element by element."},
]
