"""27. Attention with a KV cache (KV cache)

Write `cached_attention(X, Wq, Wk, Wv)` that processes the rows of `X` one token at a time, the way generation does.

For each token: compute its q, k and v, append k and v to the cache, and attend from q over the cache. Return the outputs stacked into a (T, d) array.

The result must equal causal attention on the whole sequence, `causal_attention(X @ Wq, X @ Wk, X @ Wv)`. That equality is why the cache is safe.

Run: python check.py cached_attention
"""

import numpy as np

# Paste softmax, cache_append and attend_last here.

def cached_attention(X, Wq, Wk, Wv):
    cache, outs = None, []
    # for each row x of X: q, k, v = x @ Wq, x @ Wk, x @ Wv; update the cache; attend
    return np.array(outs)
