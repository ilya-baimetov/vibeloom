"""The mutation report of the fixture harness on several cores (2026-12-25, D55). From the repository root:

    PYTHONHASHSEED=1 python3 -B v04/archive/2026-12-25-d55-sweep.py v04/archive/2026-12-25-d54-fixtures.py \\
        v04/vibeloom-implementation.md named,token,node,harness 4 [only=fn,fn] [cache=FILE]

The third argument is a comma list of named, token, node and harness, and the fourth the number of processes. `only`
sweeps the functions it names in place of the harness's SWEPT. `cache` keeps the case that failed each edit, and a
later run starts with it. An edit survives only if every case passes, each under the harness's own limit for a case.
The order of the cases differs from the harness's: a case that failed an earlier edit of the same function runs
first. The order cannot change which edits survive. It can change which failing case is met first, so the split of
the failures into assertion, crash and timeout is by this order. The output lists the edits that survive, are
excused, are stale or never end, and the counts."""
import collections, json, multiprocessing as mp, os, resource, signal, sys, time
F, I, kinds = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
opts = dict(a.split("=", 1) for a in sys.argv[4:] if "=" in a)
jobs = next((int(a) for a in sys.argv[4:] if a.isdigit()), 4)
head = open(F, encoding="utf-8").read()
def load(text=head):
    ns = {"__name__": "fx", "__file__": F}
    exec(compile(text, F, "exec"), ns)
    return ns
ns = load()
src = open(I, encoding="utf-8").read()
lines = src.split("\n")
if "only" in opts: ns["SWEPT"] = tuple(opts["only"].split(","))
def cases(n): return [k for k in n if k.startswith(("case_", "known_"))]
cache = {}
if os.path.exists(opts.get("cache", "")): cache = json.load(open(opts["cache"]))
hints = collections.defaultdict(collections.Counter)
cost = {}
def throw(*_): raise TimeoutError("an edit that never ends")
def one(n, name, text):
    signal.alarm(ns["LIMIT"])
    try:
        e = n["project"](text); n[name](e); n["lawful"](e)
    except Exception as err:
        return f"{type(err).__name__}: {err}"
    finally:
        signal.alarm(0)
def timed(k):
    signal.signal(signal.SIGALRM, throw)
    s = time.time(); err = one(ns, k, src)
    return k, err, time.time() - s
def judge(job):
    kind, group, label, line, old, new = job
    signal.signal(signal.SIGALRM, throw)
    resource.setrlimit(resource.RLIMIT_AS, (4 << 30, 4 << 30))
    n, text = ns, src
    if kind == "harness":
        a, b, c = head.partition(ns["MARK"])
        if a.count(old) != 1: return job, "stale", a.count(old), ""
        try: n = load(a.replace(old, new) + b + c)
        except SyntaxError: return job, "invalid", None, ""
    else:
        if kind == "named":
            if src.count(old) != 1: return job, "stale", src.count(old), ""
            text = src.replace(old, new)
        else: text = new
        try: n["_compiled"](text)
        except SyntaxError: return job, "invalid", None, ""
    names = cases(n)
    first = [cache.get("|".join((kind, group, str(line), label)))] + [k for k, _ in hints[kind, group].most_common(12)] 
    order = list(dict.fromkeys([k for k in first if k in n] + sorted(names, key=lambda k: cost.get(k, 0))))
    for k in order:
        err = one(n, k, text)
        if err:
            hints[kind, group][k] += 1
            v = "assertion" if err.startswith(("AssertionError", "Abort")) else "timeout" if err.startswith("TimeoutError") else "crash"
            return job, v, k, err[:200]
    assert len(order) == len(names)
    return job, "survives", None, ""
def work():
    if "named" in kinds:
        for label, (old, new) in ns["NAMED"].items(): yield "named", "", label, 0, old, new
    if "token" in kinds:
        for name, k, line, changed in ns["sweep"](src):
            yield "token", name, f"{line.strip()}  =>  {changed.strip()}", k, "", "\n".join(lines[:k - 1] + [changed] + lines[k:])
    if "node" in kinds:
        for name, k, label, changed in ns["node_sweep"](src): yield "node", name, label, k, "", changed
    if "harness" in kinds:
        for label, (old, new) in ns["HARNESS"].items(): yield "harness", "", label, 0, old, new
if __name__ == "__main__":
    t = time.time()
    signal.signal(signal.SIGALRM, throw)
    with mp.Pool(jobs) as pool:
        for k, err, sec in pool.imap_unordered(timed, cases(ns), chunksize=1):
            cost[k] = sec
            assert not err, ("the text as written fails", k, err)
    print(f"{len(cost)} cases pass on the text as written, slowest {max(cost.values()):.1f}s, sum {sum(cost.values()):.0f}s, seed {os.environ.get('PYTHONHASHSEED')}", flush=True)
    tally = collections.defaultdict(collections.Counter); found = {}
    with mp.Pool(jobs) as pool:
        for (kind, group, label, line, _, _), v, who, err in pool.imap_unordered(judge, work(), chunksize=1):
            if v == "survives" and kind == "token" and tuple(label.split("  =>  ")) in ns["EXCUSED"]: v = "excused"
            if v == "survives" and kind == "node" and any((group, label) == (f, x) and lines[line - 1].strip().startswith(s) for f, s, x in ns["EXCUSED_NODES"]): v = "excused"
            tally[kind][v] += 1
            if v in ("assertion", "crash", "timeout"): found["|".join((kind, group, str(line), label))] = who
            if v in ("survives", "stale", "excused", "timeout") or (v == "invalid" and kind in ("named", "harness")):
                print(f"{v.upper():9} {kind} {group} line {line}: {label}" + (f"   | {lines[line-1].strip()[:100]}" if kind == "node" else "") + (f" [{who}]" if who else ""), flush=True)
    for kind, c in tally.items(): print(kind, sum(c.values()) - c["invalid"] * (kind in ("token", "node")), "edits:", dict(c))
    if "cache" in opts: json.dump(cache | found, open(opts["cache"], "w"))
    print(f"{time.time() - t:.0f}s")
