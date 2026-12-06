"""22. Sample a token (Sampling)

Write `sample(probs, u)` that picks a token index from `probs` using a uniform random number `u` in [0, 1).

Walk the running total of the probabilities and return the first index where the total is greater than `u`. Taking `u` as an argument keeps the function testable; in real use you pass `np.random.random()`.

Example: with `probs = [0.2, 0.5, 0.3]`, `u = 0.1` gives 0 and `u = 0.2` gives 1.

Run: python check.py sample
"""

import numpy as np

def sample(probs, u):
    pass
