"""A trial on the canon of D59, not canon: a passing test rests on what its item says and what was run.

    python3 -B v04/archive/2026-12-25-d59-test-evidence-trial.py write v04/vibeloom-implementation.md {out}
    python3 -B v04/archive/2026-12-25-d59-test-evidence-trial.py states {text} [{text} ...]

`write` puts the trial text of the implementation into {out}. `states` builds one small project per change on each
text given and prints which test evidence stands afterwards, for a product requirement, an acceptance criterion and
the invariant that criterion depends on. Note: `2026-12-25-d59-test-evidence-trial.md`.

Today a passing outcome counts while the whole basis of its submission is the same (I7 `applicable`). The trial lets
it count while what its item says is the same (the item, the items it depends on and the terms these use, read from
the check of the submission itself) and no accepted work has changed what the test ran (I7 `reaches`, the relation D58
gave a failure). A passing run then counts for the items its test names, whoever delivered it.
"""
import importlib.util
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

PASS = [(
    """def applicable(s,g,a):
    return same(s.basis,capture(ids_of(s.basis.items),g,a))

def linked(i,g,a):
    return [t for s in work().values() if s.verdict == "accept" and applicable(s,g,a)
            for t in s.tests if i.id in tags(t,"ears") and t in a.tests
            and any(r.test_id == t.id and r.outcome == "pass" for r in s.valid_runs)]
""",
    """def says(i,g):
    m = closure({i.id},lambda k: [d for d in g[k].depends_on if d in g] + [
        p.id for p in g.values() if p.kind == "term" and uses(g[k],p)])
    return [(g[k],[(p,uses(g[k],g[p])) for p in sorted(m) if g[p].kind == "term"]) for k in sorted(m)]

def shown(s,i,g):
    at = {k.id:k for k in next(c for c in lines() if c.id == s.change_id).checks[0].inputs}
    if i.id not in at or not equivalent(at[i.id],ref(i)): return False
    then = {k:revision_view(v) for k,v in at.items()}
    was,now = says(then[i.id],then),says(i,g)
    return len(was) == len(now) and all(equivalent(ref(a),ref(b)) and u == v for (a,u),(b,v) in zip(was,now))

def linked(i,g,a):
    code,held = code_snapshot([],[],[],[]),[]
    for s in work().values():
        if s.verdict != "accept": continue
        b = overlay(code,s)
        held = [t for t in held if not reaches(changed(code,b),t,g)]
        code = b
        mine = [t for t in s.tests if i.id in tags(t,"ears")
                and any(r.test_id == t.id and r.outcome == "pass" for r in s.valid_runs)]
        if mine and shown(s,i,g):
            held += mine
    return [t for t in held if t in a.tests and not reaches(changed(code,a),t,g)]
""",
)]


def write(source, out):
    text = pathlib.Path(source).read_text(encoding="utf-8")
    for old, new in PASS:
        if text.count(old) != 1:
            raise SystemExit(f"expected one place for: {old[:60]!r}")
        text = text.replace(old, new)
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "test-evidence.md").write_text(text, encoding="utf-8")


def states(paths):
    spec = importlib.util.spec_from_file_location("fixtures", HERE / "2026-12-25-d54-fixtures.py")
    fx = importlib.util.module_from_spec(spec)
    sys.modules["fixtures"] = fx
    spec.loader.exec_module(fx)
    code = "src/a/lib.rs"

    def build(text):
        e = fx.project(text)
        e.add("INT-004", "term", words=["contacts"])
        e.add("DOM-002", "aggregate", ["DOM-001"], "Changed as one unit.")
        e.add("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold at least one address.")
        e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves, the system shall confirm it.",
              depends_on=["DOM-003"])
        e.submit({code: "v"}, tests={k: v + [("t2", [code], ["ears:USM-003"]), ("t3", [code], ["ears:DOM-003"])]
                                     for k, v in fx.verifies(code, "PRD-001").items()})
        return e

    def new_screen(e):
        e.write(e.item("UX-002", "screen", ["USM-002"]))
        e.change("SYS-001", None, parents=["PRD-001", "UX-002"])

    changes = [
        ("nothing", lambda e: None),
        ("a new screen becomes a parent of the container", new_screen),
        ("the story above the criterion changes meaning",
         lambda e: e.change("USM-002", "A user saves a contact and a note.")),
        ("the invariant the criterion depends on changes meaning",
         lambda e: e.change("DOM-003", "The aggregate shall hold at least two addresses.")),
        ("the term the requirement uses changes meaning", lambda e: e.change("INT-004", "People a user wrote down.")),
        ("the requirement changes meaning", lambda e: e.change("PRD-001", "The system shall store contacts for a year.")),
    ]
    items = ("PRD-001", "USM-003", "DOM-003")
    print(f"{'evidence that stands for ' + ', '.join(items):58} | " + " | ".join(pathlib.Path(p).name for p in paths))
    for label, act in changes:
        row = []
        for path in paths:
            e = build(pathlib.Path(path).read_text(encoding="utf-8"))
            act(e)
            g, a = e.ns["live_graph"](), e.ns["accepted"]()
            row.append(" ".join("yes" if e.ns["linked"](g[k], g, a) else "no " for k in items))
        print(f"{label:58} | " + " | ".join(row))


if __name__ == "__main__":
    if sys.argv[1] == "write":
        write(sys.argv[2], sys.argv[3])
    else:
        states(sys.argv[2:])
