"""28. KV cache memory (KV cache)

A favourite follow-up question: how much memory does the cache take?

Write `kv_cache_bytes(n_layers, n_kv_heads, head_dim, seq_len, batch, bytes_per_value)`. Every layer stores a key and a value for every token, for every key/value head.

With grouped-query attention, `n_kv_heads` is smaller than the number of query heads, which is the point of it.

Run: python check.py kv_cache_bytes
"""

def kv_cache_bytes(n_layers, n_kv_heads, head_dim, seq_len, batch, bytes_per_value):
    pass
