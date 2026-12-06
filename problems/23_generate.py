"""23. Generation loop (Generation)

Write `generate(model, ids, n_new)` that runs greedy generation. `model(ids)` takes a list of token ids and returns the logits for the next token.

Call the model, append the argmax, and repeat `n_new` times. Return the full list of ids, prompt included, and do not change the list you were given.

Run: python check.py generate
"""

import numpy as np

def generate(model, ids, n_new):
    out = list(ids)
    # n_new times: logits = model(out); append the argmax
    return out
