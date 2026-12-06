
TESTS = [
    {"name": "turns ASCII into byte values", "fn": "to_bytes", "args": ("hi",), "show": "\"hi\"", "expected": [104, 105], "hint": "Encode the string with text.encode('utf-8') and turn the result into a list."},
    {"name": "returns [] for an empty string", "fn": "to_bytes", "args": ("",), "show": "\"\"", "expected": [], "hint": "An empty string has no bytes."},
    {"name": "uses two bytes for \u00e9", "fn": "to_bytes", "args": ("é",), "show": "\"é\"", "expected": [195, 169], "hint": "ord('é') is 233, but UTF-8 stores é as two bytes. Encode the string instead of using ord()."},
]
