
TESTS = [
    {"name": "sizes a 7B model with full attention", "fn": "kv_cache_bytes", "args": (32, 32, 128, 4096, 1, 2,), "show": "32 layers, 32 KV heads, head_dim 128, 4,096 tokens, fp16", "expected": 2147483648, "hint": "Multiply everything together, and do not forget the 2: one for keys, one for values."},
    {"name": "sizes a model with grouped-query attention", "fn": "kv_cache_bytes", "args": (32, 8, 128, 8192, 1, 2,), "show": "32 layers, 8 KV heads, head_dim 128, 8,192 tokens, fp16", "expected": 1073741824, "hint": "Use the number of key/value heads, not query heads."},
    {"name": "scales with batch size", "fn": "kv_cache_bytes", "args": (2, 4, 64, 100, 8, 4,), "show": "2 layers, 4 KV heads, head_dim 64, 100 tokens, batch 8, fp32", "expected": 3276800, "hint": "Every sequence in the batch has its own cache."},
]
