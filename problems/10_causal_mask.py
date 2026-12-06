"""10. Causal mask (Attention)

A decoder must not look at future tokens. Write `causal_mask(n)` that returns an (n, n) array with `0` on and below the diagonal and `-inf` above it.

Adding it to the attention scores makes every future position get a weight of exactly 0 after softmax.

Run: python check.py causal_mask
"""

import numpy as np

def causal_mask(n):
    # 0 where j <= i, -inf where j > i
    pass
