"""24. Stop token (Generation)

Write `generate_until(model, ids, max_new, stop_id)` like `generate`, but stop as soon as the model produces `stop_id`. Keep the stop token in the output.

Never add more than `max_new` tokens, even if the stop token never comes.

Run: python check.py generate_until
"""

import numpy as np

def generate_until(model, ids, max_new, stop_id):
    out = list(ids)
    return out
