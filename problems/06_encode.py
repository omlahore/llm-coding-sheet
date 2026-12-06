"""06. Encode (Tokenizer)

Write `encode(text, merges)` that turns text into token ids using merges learned by `train_bpe`.

Start from the UTF-8 bytes, then apply the merges in the order they were learned, lowest new id first. Do not rely on the dict's order.

Example: with `merges = {(97, 97): 256, (256, 97): 257}`, `encode("aaab", merges)` returns `[257, 98]`.

Run: python check.py encode
"""

# Paste your to_bytes and merge here.

def encode(text, merges):
    # start from bytes, then apply each merge, lowest new id first
    return []
