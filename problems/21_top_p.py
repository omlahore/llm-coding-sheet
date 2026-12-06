"""21. Top-p (nucleus) filtering (Sampling)

Write `top_p(probs, p)` for nucleus sampling. Sort the probabilities from high to low and keep the smallest set whose total is at least `p`. Set the rest to 0 and renormalise so the result sums to 1.

Return the result in the original order. Example: `top_p([0.5, 0.3, 0.15, 0.05], 0.75)` keeps 0.5 and 0.3 and returns `[0.625, 0.375, 0, 0]`.

Run: python check.py top_p
"""

import numpy as np

def top_p(probs, p):
    # sort high to low, cumulative sum, keep up to the first index where the sum reaches p
    pass
