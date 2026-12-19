"""Probes for build items 54 and 55 (2026-12-19). They state what the canon does today; none is a case.

Run from the repository root:
    python3 -B v04/archive/2026-12-19-d52-probes.py

1. A human changes the meaning of a requirement that has accepted code and an accepted test. Four
   submissions follow, each on a fresh copy: the old code with the old test run again, new code with
   the old test kept, new code with the old test replaced, the old code with the old test replaced.
2. A human removes a requirement that has accepted code and an accepted test. A submission deletes the
   test file and leaves the code.
3. A test carries a negative tag for a requirement that has no `If` clause.
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CANON = os.path.join(HERE, "..", "vibeloom-implementation.md")
HARNESS = os.path.join(HERE, "2026-12-18-d51-fixtures.py")


def load():
    spec = importlib.util.spec_from_file_location("h", HARNESS)
    h = importlib.util.module_from_spec(spec)
    sys.argv = [HARNESS, CANON]
    spec.loader.exec_module(h)
    return h


h = load()
SRC = open(CANON, encoding="utf-8").read()
A, B, TB = "src/a/lib.rs", "src/b/lib.rs", "src/b/tests/lib.rs"


def open_on(e, id):
    return sorted({(q.kind, q.detail if isinstance(q.detail, str) else "...")
                   for q in e.ns["outstanding"]() if q.subjects[0].ref == id})


def state(e, id="PRD-001"):
    ns = e.ns
    x, a, g = ns["current"](id), ns["accepted"](), ns["live_graph"]()
    fs = ns["findings_about"](x)
    return (f"revision {x.revision} {ns['status'](x, fs)}; tests counted {[t.id for t in ns['linked'](g[id], g, a)]}; "
            f"findings {[(f.check, f.disposition, f.detail) for f in fs]}; open {open_on(e, id)}")


def meaning_change():
    e = h.project(SRC)
    e.submit({A: "h1"}, tests=h.verifies(A, "PRD-001"))
    e.review(h.rev(e, "PRD-001"))
    h.full_pass(e, ["PRD-001"])
    before = state(e)
    e.files["PRD-001"] = e.item("PRD-001", "functional_requirement", ["INT-001"],
                                "The system shall store contacts until the user deletes them.")
    h.full_pass(e, decisions=[e.decision("accept", ["PRD-001"])])
    return e, before, state(e)


def probe_meaning():
    variants = {
        "old code, old test run again": lambda e: e.submit({}),
        "new code, old test kept": lambda e: e.submit({A: "h2"}),
        "new code, old test replaced": lambda e: e.submit({A: "h2"}, tests=h.verifies(A, "PRD-001", id="t2")),
        "old code, old test replaced": lambda e: e.submit({}, tests=h.verifies(A, "PRD-001", id="t2")),
    }
    first = True
    for name, submit in variants.items():
        e, before, changed = meaning_change()
        if first:
            print("1. accepted:", before)
            print("   after the meaning revision:", changed)
            first = False
        h.use_pass(e)
        s = submit(e)
        found = [(f.check, f.disposition, f.detail) for f in e.log[-1].checks[0].findings]
        print(f"   {name}: verdict {s.verdict}; findings {found}")
        print("      then:", state(e))
        r = e.reply(h.rev(e, "PRD-001", 2))
        h.full_pass(e, ["PRD-001"], replies=[(r, [])])
        print("      after an agreeing independent review:", state(e))


def probe_removal():
    e = h.project(SRC)
    ns = e.ns
    e.submit({A: "h1", B: "h1"}, tests={**h.verifies(A, "PRD-001"), **h.verifies(B, "PRD-002", id="two")})
    e.files["PRD-002"] = None
    h.full_pass(e, decisions=[e.decision("accept", ["PRD-002"])])
    fs = ns["structural"](ns["live_graph"](), ns["accepted"]())
    print("2. after the removal, graph findings:",
          [(f.check, f.disposition, f.detail, [u.ref for u in f.subjects]) for f in fs])
    h.use_pass(e)
    s = e.submit({TB: None})
    found = [(f.check, f.disposition, f.detail) for f in e.log[-1].checks[0].findings]
    print(f"   delete the test file, leave the code: verdict {s.verdict}; findings {found}; "
          f"files left {sorted(v.ref for v in ns['accepted']().artifacts)}; graph findings "
          f"{len(ns['structural'](ns['live_graph'](), ns['accepted']()))}; open on the code's component "
          f"{[k for k in open_on(e, 'SYS-004') if k[0] != 'review']}")


def probe_negative_tag():
    e = h.project(SRC)
    e.submit({A: "h1"}, tests=h.verifies(A, "PRD-001", negative=["PRD-001"]), expect="reject")
    print("3. negative tag on a requirement with no If clause: reject,",
          [(f.check, f.disposition, f.detail) for f in e.log[-1].checks[0].findings])


if __name__ == "__main__":
    probe_meaning()
    probe_removal()
    probe_negative_tag()
