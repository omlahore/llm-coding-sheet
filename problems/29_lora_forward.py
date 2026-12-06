"""29. LoRA forward pass (LoRA)

LoRA fine-tunes a frozen weight `W` (d_in, d_out) by learning two small matrices, `A` (d_in, r) and `B` (r, d_out).

Write `lora_forward(x, W, A, B, alpha)` that returns `x @ W + (alpha / r) * (x @ A @ B)`, where `r = A.shape[1]`.

`B` starts at zero, so a freshly added adapter changes nothing.

Run: python check.py lora_forward
"""

import numpy as np

def lora_forward(x, W, A, B, alpha):
    pass
