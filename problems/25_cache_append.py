"""25. Append to the cache (KV cache)

During generation, keys and values for past tokens never change, so we keep them in a cache instead of recomputing them.

Write `cache_append(cache, k, v)`. `cache` is `None` or a tuple `(K, V)` of (t, d) arrays; `k` and `v` are (d,) vectors for the new token. Return the new `(K, V)` with one more row each.

Run: python check.py cache_append
"""

import numpy as np

def cache_append(cache, k, v):
    # start a (1, d) cache when cache is None, otherwise stack the new row under the old ones
    pass
