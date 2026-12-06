"""Run the tests for one problem, or all of them: python check.py [name]"""
import glob, json, os, sys

from harness import run_tests

HERE = os.path.dirname(os.path.abspath(__file__))


def check(path):
    with open(path) as f:
        code = f.read()
    with open(path[:-3] + "_tests.py") as f:
        tests = f.read()
    name = os.path.basename(path)[3:-3]
    r = json.loads(run_tests(code, tests))
    if "error" in r:
        line = f" (line {r['line']})" if r.get("line") else ""
        print(f"{name}: your code didn't run: {r['error']}{line}")
        return False
    passed = sum(t["ok"] for t in r["tests"])
    print(f"{name}: {passed} of {len(r['tests'])} tests passed")
    for t in r["tests"]:
        if not t["ok"]:
            print(f"  x {t['name']}\n    input     {t['input']}\n    expected  {t['expected']}\n    got       {t['got']}\n    hint      {t['hint']}")
            break
    return passed == len(r["tests"])


if __name__ == "__main__":
    files = sorted(p for p in glob.glob(os.path.join(HERE, "problems", "*.py")) if not p.endswith("_tests.py"))
    if len(sys.argv) > 1:
        files = [p for p in files if os.path.basename(p)[3:-3] == sys.argv[1]]
        if not files:
            sys.exit(f"No problem called {sys.argv[1]}. Names are the file names without the number, like top_pair.")
    ok = sum(check(p) for p in files)
    if len(files) > 1:
        print(f"\n{ok} of {len(files)} problems solved")
