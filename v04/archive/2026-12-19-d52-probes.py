"""Probes for build items 54 and 55 (2026-12-19). They state what the canon does; none is a case.

Run from the repository root:
    python3 -B v04/archive/2026-12-19-d52-probes.py

1. A human changes the meaning of a requirement that has accepted code and an accepted test. Four
   submissions follow, each on a fresh copy: the old code with the old test run again, new code with
   the old test kept, new code with the old test replaced, the old code with the old test replaced.
2. A human removes a requirement that has accepted code and an accepted test. A submission deletes the
   test file and leaves the code.
3. A test carries a negative tag for a requirement that has no `If` clause.
4. Probe 2 again in a project that configures a mutation runner for the component's path (family
   `mutation`, in I3 since D52; since D53, cut 18, a runner is scoped by a path). The probe plays the runner: it reports a failure while code stays that no test
   exercises. What it shows is the engine's answer to that report, not the tool.
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CANON = os.path.join(HERE, "..", "vibeloom-implementation.md")
HARNESS = os.path.join(HERE, "2026-12-20-d53-fixtures.py")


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


def probe_mutation_runner():
    o = h.Engine(SRC)
    ns = o.ns
    ns["config"] = type(ns["config"])("0.4.0", runners=[ns["runner"]("unit", "tests", "workspace"),
                                                       ns["runner"]("mutants", "mutation", "src")])
    o.start()
    o.write(o.item("INT-001", "capability"),
            o.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts."),
            o.item("PRD-002", "functional_requirement", ["INT-001"], "The system shall export contacts."),
            o.item("SYS-001", "container", ["PRD-001"], container_layer="application"),
            o.item("SYS-002", "component", ["SYS-001", "PRD-001"], owns=["src"]))
    store, export, t_export = "src/store.rs", "src/export.rs", "src/tests/export.rs"
    report, unpinned = ns["runner_outcome"], []

    def played(runner, outcome, digest):
        return report(runner, "fail" if runner == "mutants" and unpinned else outcome, digest)
    ns["runner_outcome"] = played

    def line(name, s):
        x = ns["current"]("SYS-002")
        found = [(f.check, f.disposition, f.detail) for f in o.log[-1].checks[0].findings]
        print(f"   {name}: verdict {s.verdict}; findings {found}; runners "
              f"{[(r.runner, r.outcome) for r in s.runner_outcomes]}; component "
              f"{ns['status'](x, ns['findings_about'](x))}; code-repair requests "
              f"{[q.kind for q in ns['outstanding']() if q.kind == 'code' and q.subjects[0].ref == 'SYS-002']}")

    s = o.submit({store: "h1", export: "h1"},
                 tests={**h.verifies(store, "PRD-001"), **h.verifies(export, "PRD-002", id="two")})
    print("4. a mutation runner is configured for the component's path")
    line("code and tests for both requirements", s)
    o.change("PRD-002", "gone", removed=True)
    unpinned.append(export)
    line("delete the test file, leave the code", o.submit({t_export: None}, expect="reject"))
    unpinned.clear()
    line("delete the test file and the code", o.submit({t_export: None, export: None}))


if __name__ == "__main__":
    probe_meaning()
    probe_removal()
    probe_negative_tag()
    probe_mutation_runner()
