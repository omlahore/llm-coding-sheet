"""13. Multi-head attention (Attention)

Write `multi_head_attention(x, Wq, Wk, Wv, Wo, n_heads)` for causal self-attention.

1. Project: `Q = x @ Wq`, `K = x @ Wk`, `V = x @ Wv`. All are (T, d).
2. Split each into heads of size d // n_heads.
3. Run causal attention in each head, scaling by `sqrt(d_head)`.
4. Put the heads back together into (T, d), in head order, and return `that @ Wo`.

Interviewers often ask for this one from scratch.

Run: python check.py multi_head_attention
"""

import numpy as np

# Paste softmax, causal_mask and split_heads here.

def multi_head_attention(x, Wq, Wk, Wv, Wo, n_heads):
    # project, split heads, causal attention per head, merge heads, apply Wo
    pass
