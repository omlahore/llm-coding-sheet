"""08. Stable softmax (Attention)

Write `softmax(x)` for a numpy array, applied along the last axis, so each row of a 2D input sums to 1.

`np.exp(1000)` overflows to infinity. Subtract each row's maximum before exponentiating; the result is the same and nothing overflows.

Example: `softmax(np.array([1000.0, 1000.0]))` returns `[0.5, 0.5]`.

Run: python check.py softmax
"""

import numpy as np

def softmax(x):
    # subtract the row max, exponentiate, divide by the row sum (last axis)
    pass
