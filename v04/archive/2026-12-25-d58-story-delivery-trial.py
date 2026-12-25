"""The story-by-story delivery on the canon of D58: a trial, not canon.

    python3 -B v04/archive/2026-12-25-d58-story-delivery-trial.py v04/vibeloom-implementation.md {out}

It writes `story-delivery.md`, the implementation with the trial's lines, and `story-delivery-fixtures.py`, the harness
with the cases and named edits of `2026-12-25-d57-story-delivery-cases.py`:

    python3 -B {out}/story-delivery-fixtures.py {out}/story-delivery.md

The rule is the one of `2026-12-25-d57-story-delivery.md`, section 3, with the repairs its checks led to. What a
delivery answers for is what it governs, what realizes that and what those depend on. It runs every accepted test again
that runs on the code it changes. Evidence of an item comes from a delivery that answered for it and stands until the
meaning of what that delivery rested on changes or its test file is rewritten.
"""
import ast
import pathlib
import sys

DELIVERY = [(
    # I3: the engine records what an accepted delivery answered for
    "           basis?: snapshot, valid_runs[]?, verdict?, follows?)\n",
    "           basis?: snapshot, criteria[]?, valid_runs[]?, verdict?, follows?)\n",
), (
    "Engine sets `change_id`, `basis`, `valid_runs`, `verdict` (null awaits evidence)",
    "Engine sets `change_id`, `basis`, `criteria` (the EARS items the work answers for), `valid_runs`, `verdict` (null awaits evidence)",
), (
    # I6: what a delivery proves
    "def capture(ids,g,a,target=None):\n",
    """def proves(ids,g):
    def realizing(k):
        kinds = {x for part in parts(g[k]) for x in part}
        return [j.id for j in children(g[k],g) if j.kind in kinds or is_ears(j)]
    below = closure(set(ids) & g.keys(),realizing)
    return below | {d for k in below for d in g[k].depends_on if d in g}

def capture(ids,g,a,target=None):
""",
), (
    "    ids = design(ids_of(roots),g,task == \"handoff\")\n    if writes is None and task != \"handoff\":\n",
    "    ids = design(ids_of(roots),g,task == \"handoff\")\n    if task == \"handoff\":\n"
    "        ids |= proves(ids_of(roots),g)\n    if writes is None and task != \"handoff\":\n",
), (
    "        around |= criteria(b) | {k for d in touched for k in d.realizes if k in g}\n",
    "        around |= proves(ids_of(roots),g) | {k for d in touched for k in d.realizes if k in g}\n",
), (
    # I7: criteria, currency. What a handoff asks for follows from its slice
    "def criteria(b):\n    return {t.id for t in b.items if is_ears(revision_view(t))}\n",
    "def criteria(ids,g):\n    return {k for k in proves(ids,g) if is_ears(g[k])}\n",
), (
    """    return (ids_of(h.governing) <= g.keys() and same(h.slice,b) and criteria(b) == set(h.criteria)
            and scope_paths(b) == set(h.write_scope)
            and [d for d in a.declared if inside(d.artifact,h.write_scope)] == h.signatures)
""",
    "    return same(h.slice,b)\n",
), (
    # I7: what a submission wrote, what it must run again, what it only keeps
    "def supplements(q,s):\n",
    """def wrote(a,b):
    paths = changed(a,b)
    before,after = ([(z.source,z.path,z.target) for z in links(code)] for code in (a,b))
    return {z[2] for z in before + after if before.count(z) != after.count(z)} | {
        k for t in b.tests if t.artifact in paths for k in tags(t,"ears")}

def kept(a,b,g):
    paths = changed(a,b)
    return [t for t in b.tests if t.artifact not in paths and reaches(paths,t,g)]

def guard(t,s,a):
    return not s.hotfix and t in a.tests and not tags(t,"ears").intersection(s.criteria)

def supplements(q,s):
""",
), (
    # I7: what it answers for
    "    roots = ids | cited\n    actual = basis(roots,g)\n    need = {k for k in actual if is_ears(g[k])}\n",
    "    mine = wrote(a,b) & g.keys()\n"
    "    told = mine | {k for t in s.tests if t not in kept(a,b,g) for k in tags(t,\"ears\") if k in g}\n"
    "    need = set(h.criteria) & g.keys() if h else {k for k in told if is_ears(g[k])}\n",
), (
    """        expected = h.slice.items
        need |= set(h.criteria) & g.keys()
        linked = {k for d in h.signatures for k in d.realizes}
        shown = h.pack.near + h.pack.common + h.pack.targets
        allowed = ids_of(expected) | {t.id for t in shown if t.id in linked and in_force([t])}
        if not slice_current(h,g,a) or not cited <= ids_of(expected) or not actual <= basis(allowed,g):
""",
    """        expected = h.slice.items
        shown = h.pack.near + h.pack.common + h.pack.targets
        allowed = need | {t.id for t in expected + shown if in_force([t]) and not is_ears(g[t.id])}
        if not slice_current(h,g,a) or not cited <= ids_of(expected) or not mine <= allowed:
""",
), (
    "        hot = slice(roots,g,a)\n        expected = hot.items\n        need |= criteria(hot)\n",
    "        expected = slice(ids | cited,g,a).items\n",
), (
    "    return ids,need,capture(ids_of(expected) | actual,g,b)\n",
    "    return ids,need,capture(ids_of(expected),g,b)\n",
), (
    # I7: every accepted test that runs on changed code runs again. One that is only kept has to pass, whoever wrote
    # it and whatever became of its item
    "    for t in s.tests:\n        v = live_artifact(s,t.artifact)\n",
    "    for t in kept(a,b,g):\n        if t not in s.tests:\n            emit(\"run\",\"block\",\"not run\",t)\n"
    "    for t in s.tests:\n        v = live_artifact(s,t.artifact)\n",
), (
    "        elif any(v.family == c.family for c in code) or (s.runs is not None and len(rs) != 1):\n",
    "        elif ((any(v.family == c.family for c in code) and not guard(t,s,a))\n"
    "              or (s.runs is not None and len(rs) != 1)):\n",
), (
    "              and unique([v.ref for v in s.artifacts]) and tagged(t,g)):\n",
    "              and unique([v.ref for v in s.artifacts]) and (guard(t,s,a) or tagged(t,g))):\n",
), (
    "    ids,need,s.basis = scope(s,h,a,b,g,replan)\n",
    "    ids,need,s.basis = scope(s,h,a,b,g,replan)\n    s.criteria = sorted(need)\n",
), (
    "        if not tagged(t,g):\n            emit(\"coverage\",\"block\",\"tags\",t)\n",
    "        if not guard(t,s,a) and not tagged(t,g):\n            emit(\"coverage\",\"block\",\"tags\",t)\n",
), (
    # I7: evidence stands on meaning and on the test file. Code is kept by every later delivery
    "    return same(s.basis,capture(ids_of(s.basis.items),g,a))\n",
    "    b = capture(ids_of(s.basis.items),g,a)\n    b.code = s.basis.code\n    return same(s.basis,b)\n",
), (
    "    return [t for s in work().values() if s.verdict == \"accept\" and applicable(s,g,a)\n"
    "            for t in s.tests if i.id in tags(t,\"ears\") and t in a.tests\n",
    "    return [t for s in work().values() if s.verdict == \"accept\" and i.id in s.criteria and applicable(s,g,a)\n"
    "            for t in s.tests if i.id in tags(t,\"ears\") and t in a.tests\n"
    "            and live_artifact(s,t.artifact) in a.artifacts\n",
), (
    # I7, for the canon as well: an answered request does not end a failure that nothing has ended
    "    return [k for p,k in failed if not fulfilled(x,\"code\",k)]\n",
    "    return [k for p,k in failed]\n",
), (
    # I8: a refused story asks for a handoff that the story alone can answer
    "        roots = ids_of(s.input_revisions) if s.verdict is None else impact(s,a,overlay(a,s),g)\n        ask(",
    """        b,h = overlay(a,s),handoff_for(s.work_id)
        roots = (ids_of(s.input_revisions) if s.verdict is None else impact(s,a,b,g) if s.hotfix else
                 ids_of(h.governing) | wrote(a,b) | {i.id for p in changed(a,b) for i in owners(p,g)})
        ask(""",
), (
    # I8: a request for evidence is answered by a delivery that answers for the item
    "        return (t in v.basis.items and (not is_ears(i) or covered(i,v.tests))\n",
    "        return (t in v.basis.items and (not is_ears(i) or (t.id in v.criteria and covered(i,v.tests)))\n",
), (
    "z.goal,z.reasons,sorted(criteria(b)),scope,z.invariants)\n",
    "z.goal,z.reasons,sorted(criteria(ids_of(roots),g)),scope,z.invariants)\n",
)]


def apply(text, pairs):
    for old, new in pairs:
        if text.count(old) != 1:
            raise SystemExit(f"expected one place, not {text.count(old)}, for: {old!r}")
        text = text.replace(old, new)
    return text


def span(source, node):
    "The text of the node, from the start of its first line to the end of its last."
    return "".join(source.splitlines(keepends=True)[node.lineno - 1:node.end_lineno])


def functions(source):
    return {n.name: n for n in ast.parse(source).body if isinstance(n, ast.FunctionDef)}


def with_cases(harness, cases):
    """The harness with the file of cases. A case that bears the name of one of the harness, or is named in INSTEAD,
    takes its place. The other functions and the constants that start with `_` stand after the harness's last case, in
    their order. EDITS changes lines, DROPPED removes named edits, NAMED and EXCUSED_NODES come before the harness's
    own, and SWEPT adds functions to sweep."""
    body = ast.parse(cases).body
    given = {n.targets[0].id: n.value for n in body if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}
    read = lambda name, default: ast.literal_eval(given[name]) if name in given else default
    harness = apply(harness, read("EDITS", []))
    instead = {new: old for old, new in read("INSTEAD", {}).items()}
    added = []
    for n in body:
        old = functions(harness).get(instead.get(n.name, n.name)) if isinstance(n, ast.FunctionDef) else None
        if old:
            harness = apply(harness, [(span(harness, old), span(cases, n))])
        elif isinstance(n, ast.FunctionDef):
            added.append(span(cases, n) + "\n\n")
        elif isinstance(n, ast.Assign) and ast.unparse(n.targets[0]).lstrip("(").startswith("_"):
            added.append(span(cases, n) + "\n")
    named = next(n.value for n in ast.parse(harness).body if isinstance(n, ast.Assign) and n.targets[0].id == "NAMED")
    starts = {k.value: k.lineno for k in named.keys}
    order = sorted(starts.values()) + [named.end_lineno]
    lines = harness.splitlines(keepends=True)
    for label in read("DROPPED", ()):
        first = starts[label]
        for n in range(first, order[order.index(first) + 1]):
            lines[n - 1] = ""
    pairs = [("def run(source, stop=False, limit=0):\n", "".join(added) + "def run(source, stop=False, limit=0):\n")]
    for name in ("NAMED", "EXCUSED_NODES"):
        if name in given:
            rows = "".join(span(cases, given[name]).splitlines(keepends=True)[1:-1])
            pairs.append((f"\n{name} = {{\n", f"\n{name} = {{\n{rows}"))
    pairs.append(("\nSWEPT = (", "\nSWEPT = (" + "".join(f'"{f}", ' for f in read("SWEPT", ()))))
    return apply("".join(lines), pairs)


def main(source, out_dir):
    out, here = pathlib.Path(out_dir), pathlib.Path(__file__)
    out.mkdir(parents=True, exist_ok=True)
    text = pathlib.Path(source).read_text(encoding="utf-8")
    (out / "story-delivery.md").write_text(apply(text, DELIVERY), encoding="utf-8")
    harness, cases = (here.with_name(name).read_text(encoding="utf-8")
                      for name in ("2026-12-25-d54-fixtures.py", "2026-12-25-d57-story-delivery-cases.py"))
    (out / "story-delivery-fixtures.py").write_text(with_cases(harness, cases), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
