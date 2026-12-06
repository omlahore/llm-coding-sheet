import json, sys, io, math, traceback


def _line(e):
    tb = traceback.extract_tb(e.__traceback__)
    return next((f.lineno for f in reversed(tb) if f.filename == "exercise.py"), getattr(e, "lineno", None))


def _plain(x):
    return x.tolist() if hasattr(x, "tolist") else x


def _same(a, b):
    a, b = _plain(a), _plain(b)
    if isinstance(a, float) or isinstance(b, float):
        try:
            return a == b or math.isclose(a, b, rel_tol=1e-4, abs_tol=1e-6)
        except TypeError:
            return False
    if isinstance(b, (list, tuple)):
        return isinstance(a, (list, tuple)) and len(a) == len(b) and all(_same(x, y) for x, y in zip(a, b))
    if isinstance(b, dict):
        return isinstance(a, dict) and a.keys() == b.keys() and all(_same(a[k], b[k]) for k in b)
    return a == b


def _show(x):
    x = _plain(x)
    if isinstance(x, float):
        return repr(round(x, 4))
    if isinstance(x, list):
        return "[" + ", ".join(_show(v) for v in x) + "]"
    if isinstance(x, tuple):
        return "(" + ", ".join(_show(v) for v in x) + ("," if len(x) == 1 else "") + ")"
    if isinstance(x, dict):
        return "{" + ", ".join(f"{_show(k)}: {_show(v)}" for k, v in x.items()) + "}"
    return repr(x)


def run_tests(user_src, tests_src):
    old, sys.stdout = sys.stdout, io.StringIO()
    try:
        ns = {}
        try:
            exec(compile(user_src, "exercise.py", "exec"), ns)
        except Exception as e:
            msg = e.msg if isinstance(e, SyntaxError) else e
            return json.dumps({"error": f"{type(e).__name__}: {msg}", "line": _line(e)})
        tns = {}
        exec(tests_src, tns)
        results = []
        for t in tns["TESTS"]:
            if t["fn"] not in ns:
                return json.dumps({"error": f"Define a function called {t['fn']}.", "line": None})
            r = {"name": t["name"], "hint": t.get("hint", ""), "input": t["show"], "expected": _show(t["expected"])}
            try:
                got = ns[t["fn"]](*t["args"])
                r["ok"] = bool(_same(got, t["expected"]))
                r["got"] = _show(got)
            except Exception as e:
                ln = _line(e)
                r["ok"] = False
                r["got"] = f"{type(e).__name__}: {e}" + (f" (line {ln})" if ln else "")
            results.append(r)
        return json.dumps({"tests": results})
    finally:
        sys.stdout = old
