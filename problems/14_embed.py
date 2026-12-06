"""14. Token and position embeddings (Transformer block)

Write `embed(ids, tok_table, pos_table)` that looks up a vector for each token id and adds the vector for its position.

`tok_table` is (vocab, d) and `pos_table` is (max_len, d). Return a (len(ids), d) array.

Run: python check.py embed
"""

import numpy as np

def embed(ids, tok_table, pos_table):
    # tok_table rows for ids, plus pos_table rows 0 .. len(ids) - 1
    pass
