"""26. Attend from the newest token (KV cache)

With a cache, each step only computes attention for the newest token. Write `attend_last(q, K, V)` where `q` is the new token's (d,) query and `K`, `V` hold every cached key and value, the new token's included.

Return `softmax(K @ q / sqrt(d)) @ V`, a (d_v,) vector. No mask is needed: the cache only holds past tokens.

Run: python check.py attend_last
"""

import numpy as np

# Paste your softmax here.

def attend_last(q, K, V):
    pass
