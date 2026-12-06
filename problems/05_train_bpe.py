"""05. Train BPE (Tokenizer)

Now put it together. Write `train_bpe(text, num_merges)` that learns up to `num_merges` merges.

Start from the UTF-8 bytes of `text`. Each round, find the most common pair (ties go to the pair seen first), give it the next id starting at 256, and merge it. Stop early when no pairs are left.

Return a dict mapping each merged pair to its new id, in the order learned.

Example: `train_bpe("aaab", 2)` returns `{(97, 97): 256, (256, 97): 257}`.

Run: python check.py train_bpe
"""

# Paste your to_bytes, top_pair and merge from earlier problems here.

def train_bpe(text, num_merges):
    merges = {}
    # ids = to_bytes(text); repeat: find the top pair, give it id 256 + i, merge it
    return merges
