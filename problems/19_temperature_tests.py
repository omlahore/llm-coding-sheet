import numpy as np

TESTS = [
    {"name": "is plain softmax at t = 1", "fn": "temperature", "args": (np.array([1.0, 2.0, 3.0]), 1.0,), "show": "[1, 2, 3], t = 1", "expected": [0.0900305732, 0.2447284711, 0.6652409558], "hint": "Divide the logits by t, then take a softmax."},
    {"name": "sharpens at t = 0.5", "fn": "temperature", "args": (np.array([1.0, 2.0, 3.0]), 0.5,), "show": "[1, 2, 3], t = 0.5", "expected": [0.01587624, 0.1173104278, 0.8668133322], "hint": "Divide by t, do not multiply."},
    {"name": "flattens at t = 2", "fn": "temperature", "args": (np.array([1.0, 2.0, 3.0]), 2.0,), "show": "[1, 2, 3], t = 2", "expected": [0.1863237232, 0.3071958857, 0.5064803911], "hint": "Divide by t before the softmax, not after."},
]
