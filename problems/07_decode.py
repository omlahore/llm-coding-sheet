"""07. Decode (Tokenizer)

Write `decode(ids, merges)` that turns token ids back into text.

Build a table from id to bytes: ids 0 to 255 map to a single byte, and each merged id maps to the bytes of its pair joined together. Build merged ids in order of their id. Join the bytes and decode them as UTF-8 with `errors="replace"`, because a cut-off sequence of tokens can end in the middle of a character.

Example: `decode([257, 98], {(97, 97): 256, (256, 97): 257})` returns `"aaab"`.

Run: python check.py decode
"""

def decode(ids, merges):
    vocab = {i: bytes([i]) for i in range(256)}
    # add each merged id, then join the bytes and decode as UTF-8
    return ""
