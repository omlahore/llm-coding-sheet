import numpy as np

def counter(ids):
    # a toy model: the next token is always the last token plus one
    logits = np.zeros(10)
    logits[(ids[-1] + 1) % 10] = 1.0
    return logits

def repeat(ids):
    # a toy model: the next token is always the first token
    logits = np.zeros(10)
    logits[ids[0]] = 1.0
    return logits

TESTS = [
    {"name": "stops at the stop token", "fn": "generate_until", "args": (counter, [3], 10, 6,), "show": "counter, prompt [3], max 10, stop 6", "expected": [3, 4, 5, 6], "hint": "Append the token first, then break if it is the stop token."},
    {"name": "stops at max_new", "fn": "generate_until", "args": (counter, [3], 2, 6,), "show": "counter, prompt [3], max 2, stop 6", "expected": [3, 4, 5], "hint": "Loop at most max_new times."},
    {"name": "keeps going when the stop token never comes", "fn": "generate_until", "args": (counter, [0], 5, 42,), "show": "counter, prompt [0], max 5, stop 42", "expected": [0, 1, 2, 3, 4, 5], "hint": "If stop_id never appears, you still return max_new new tokens."},
]
