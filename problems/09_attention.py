"""09. Scaled dot-product attention (Attention)

Write `attention(Q, K, V)` that returns `softmax(Q @ K.T / sqrt(d)) @ V`, where `d` is the size of each query and key (`Q.shape[-1]`).

`Q` is (n, d), `K` is (m, d) and `V` is (m, d_v). The result is (n, d_v).

The scale keeps the scores from growing with `d`, which would push softmax towards one-hot.

Run: python check.py attention
"""

import numpy as np

# Paste your softmax here.

def attention(Q, K, V):
    # scores = Q @ K.T / sqrt(d); weights = softmax(scores); return weights @ V
    pass
