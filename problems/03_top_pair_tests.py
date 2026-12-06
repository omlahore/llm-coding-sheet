
TESTS = [
    {"name": "finds the most common pair", "fn": "top_pair", "args": ([1, 2, 3, 1, 2],), "show": "[1, 2, 3, 1, 2]", "expected": (1, 2), "hint": "Count every neighbouring pair first, then pick the pair with the highest count."},
    {"name": "breaks a tie by first appearance", "fn": "top_pair", "args": ([6, 5, 5, 6],), "show": "[6, 5, 5, 6]", "expected": (6, 5), "hint": "Dicts keep insertion order and max() returns the first maximum it sees, so max(counts, key=counts.get) breaks ties for you."},
    {"name": "returns None for one token", "fn": "top_pair", "args": ([7],), "show": "[7]", "expected": None, "hint": "With fewer than two ids there are no pairs. Return None before calling max()."},
]
