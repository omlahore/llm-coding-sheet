import numpy as np

TESTS = [
    {"name": "keeps the two largest", "fn": "top_k", "args": (np.array([1.0, 3.0, 2.0, 5.0]), 2,), "show": "[1, 3, 2, 5], k = 2", "expected": [-float('inf'), 3.0, -float('inf'), 5.0], "hint": "Find the indices of the k largest values with np.argsort(-logits)[:k] and keep only those."},
    {"name": "keeps everything when k is the length", "fn": "top_k", "args": (np.array([1.0, 3.0, 2.0]), 3,), "show": "[1, 3, 2], k = 3", "expected": [1.0, 3.0, 2.0], "hint": "When k covers every logit, nothing is set to -inf."},
    {"name": "keeps only the max when k is 1", "fn": "top_k", "args": (np.array([0.5, -1.0, 4.0]), 1,), "show": "[0.5, -1, 4], k = 1", "expected": [-float('inf'), -float('inf'), 4.0], "hint": "Start from an array full of -inf and copy the kept logits into it."},
]
