
TESTS = [
    {"name": "expands merged ids", "fn": "decode", "args": ([257, 98], {(97, 97): 256, (256, 97): 257},), "show": "[257, 98], merges {(97, 97): 256, (256, 97): 257}", "expected": 'aaab', "hint": "vocab[256] is vocab[97] + vocab[97], and vocab[257] is vocab[256] + vocab[97]."},
    {"name": "decodes plain bytes", "fn": "decode", "args": ([104, 105], {},), "show": "[104, 105], no merges", "expected": 'hi', "hint": "Ids below 256 are single bytes. Join them and decode the result as UTF-8."},
    {"name": "decodes a two-byte character", "fn": "decode", "args": ([195, 169], {},), "show": "[195, 169], no merges", "expected": 'é', "hint": "Join all the bytes first and decode once. Decoding each id on its own breaks multi-byte characters."},
    {"name": "replaces a broken character", "fn": "decode", "args": ([195], {},), "show": "[195], no merges", "expected": '�', "hint": "195 starts a two-byte character that never finishes. Pass errors='replace' to decode()."},
]
