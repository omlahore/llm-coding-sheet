"""11. Causal attention (Attention)

Write `causal_attention(Q, K, V)` for self-attention over one sequence: `Q`, `K` and `V` all have n rows, one per token.

Add the causal mask to the scaled scores before the softmax, so token i only attends to tokens 0 to i.

A quick check: the first output row must equal `V[0]`, because the first token can only see itself.

Run: python check.py causal_attention
"""

import numpy as np

# Paste your softmax and causal_mask here.

def causal_attention(Q, K, V):
    # scaled scores + causal mask, softmax each row, multiply by V
    pass
