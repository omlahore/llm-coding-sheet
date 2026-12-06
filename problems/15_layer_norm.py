"""15. Layer norm (Transformer block)

Write `layer_norm(x, gamma, beta, eps=1e-5)` that normalises each row of `x` to mean 0 and variance 1, then scales by `gamma` and shifts by `beta`.

Use the plain variance (divide by d, which is what `np.var` does) and add `eps` inside the square root.

Run: python check.py layer_norm
"""

import numpy as np

def layer_norm(x, gamma, beta, eps=1e-5):
    # per row: (x - mean) / sqrt(var + eps), then * gamma + beta
    pass
