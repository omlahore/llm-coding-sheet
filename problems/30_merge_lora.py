"""30. Merge an adapter (LoRA)

For serving, the adapter can be folded into the weight so inference costs nothing extra.

Write `merge_lora(W, A, B, alpha)` that returns `W + (alpha / r) * (A @ B)`. Then `x @ merge_lora(W, A, B, alpha)` equals `lora_forward(x, W, A, B, alpha)`.

Run: python check.py merge_lora
"""

import numpy as np

def merge_lora(W, A, B, alpha):
    pass
