"""12. Split into heads (Attention)

Multi-head attention splits the model dimension into heads. Write `split_heads(x, n_heads)` that turns an (T, d) array into (n_heads, T, d // n_heads).

Head h gets columns `h * d_head` to `(h + 1) * d_head` of every token. A plain `x.reshape(n_heads, T, d_head)` mixes tokens together, so reshape to (T, n_heads, d_head) first and then move the head axis to the front.

Run: python check.py split_heads
"""

import numpy as np

def split_heads(x, n_heads):
    # reshape to (T, n_heads, d_head), then transpose to (n_heads, T, d_head)
    pass
