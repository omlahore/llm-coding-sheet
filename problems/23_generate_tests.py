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
    {"name": "generates four tokens", "fn": "generate", "args": (counter, [3], 4,), "show": "counter model, prompt [3], 4 new", "expected": [3, 4, 5, 6, 7], "hint": "Feed the whole sequence so far into the model each step, then append its argmax."},
    {"name": "returns the prompt for n_new = 0", "fn": "generate", "args": (counter, [3, 4], 0,), "show": "counter model, prompt [3, 4], 0 new", "expected": [3, 4], "hint": "With n_new = 0 the loop never runs."},
    {"name": "passes the whole sequence to the model", "fn": "generate", "args": (repeat, [7, 1], 3,), "show": "repeat model, prompt [7, 1], 3 new", "expected": [7, 1, 7, 7, 7], "hint": "This model looks at the first token, so give it the full list, not only the last token."},
]
