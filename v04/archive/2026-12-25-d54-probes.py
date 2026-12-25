"""Probes for D54 (2026-12-25). They state what the canon does; none is a case.

Run from the repository root:
    python3 -B v04/archive/2026-12-25-d54-probes.py

1. Reach. A project of 70 items in three branches, every item reviewed. One term is added, and the probe
   counts the items that use it, the items with it in their basis and the reviews that end.
2. A story's criterion and an invariant of the model that come to disagree. D54 placed the model beside the
   story map, so neither stood in the other's basis. Since D55 the criterion depends on the invariant, and the
   probe runs twice: first with the dependencies declared, then with none, which is what D54 measured and what
   a forgotten link leaves now. One handoff delivers both, the invariant then changes its meaning, and submissions follow under a
   handoff of the model items alone and under one that names both. The harness's own developer lists every
   accepted test again, which by itself brings every tested item into a submission, so part 4 repeats the
   question with a developer's tool that lists only what it changed and the tests beside it.
"""
import importlib.util
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
I = os.path.join(HERE, "..", "vibeloom-implementation.md")
H = os.path.join(HERE, "2026-12-25-d54-fixtures.py")
spec = importlib.util.spec_from_file_location("h", H)
h = importlib.util.module_from_spec(spec)
sys.argv = [H, I]
spec.loader.exec_module(h)
SRC = open(I, encoding="utf-8").read()

# ------------------------------------------------------------------ 1. reach
BR = [("order", "orders"), ("payment", "payments"), ("shipment", "shipments")]

def build_reach():
    e = h.project(SRC)
    for n, (one, many) in enumerate(BR, start=1):
        b = n * 10
        e.add(f"INT-{b:03}", "capability", [], f"Users manage their {many}.")
        e.add(f"PRD-{b:03}", "functional_requirement", [f"INT-{b:03}"], f"The system shall record {many}.")
        e.add(f"PRD-{b+1:03}", "functional_requirement", [f"INT-{b:03}"], f"The system shall list {many}.")
        e.add(f"USM-{b:03}", "epic", [f"PRD-{b:03}"], f"Recording {many}.")
        e.add(f"USM-{b+1:03}", "story", [f"USM-{b:03}"], f"A user records one {one}.")
        e.add(f"USM-{b+2:03}", "acceptance_criterion", [f"USM-{b+1:03}"], f"When a user records one {one}, the system shall confirm it.")
        e.add(f"USM-{b+3:03}", "story", [f"USM-{b:03}"], "A user adds a gift note." if n == 1 else f"A user corrects one {one}.")
        e.add(f"USM-{b+4:03}", "epic", [f"PRD-{b+1:03}"], f"Listing {many}.")
        e.add(f"USM-{b+5:03}", "story", [f"USM-{b+4:03}"], "A user filters the list by date.")
        e.add(f"DOM-{b:03}", "bounded_context", [f"PRD-{b:03}"], f"Everything about {many}.")
        e.add(f"DOM-{b+1:03}", "aggregate", [f"DOM-{b:03}"], "Changed as one unit.", title=one.capitalize())
        e.add(f"DOM-{b+2:03}", "entity", [f"DOM-{b+1:03}"], "Identified by its number.", title=f"{one.capitalize()} line")
        e.add(f"DOM-{b+3:03}", "invariant", [f"DOM-{b+1:03}"], f"The {one} shall keep its number.")
        e.add(f"UX-{b:03}", "screen", [f"USM-{b+1:03}"], "A form with a save button.")
        e.add(f"UX-{b+1:03}", "screen", [f"USM-{b+5:03}"], "A table with a date filter.")
        e.add(f"SYS-{b:03}", "container", [f"PRD-{b:03}"], "A service.", container_layer="domain")
        e.add(f"SYS-{b+1:03}", "component", [f"SYS-{b:03}", f"DOM-{b:03}"], "Holds the rules.", owns=[f"src/dom{n}"], depends_on=[])
        e.add(f"SYS-{b+2:03}", "interface", [f"SYS-{b+1:03}"], "Commands and queries.")
        e.add(f"SYS-{b+3:03}", "component", ["SYS-001", f"UX-{b:03}"], "The form.", owns=[f"src/ui{n}"], depends_on=[f"SYS-{b+1:03}"])
    return e

def reviewed(e):
    return {x.id for x in e.ns["active"]() if x.lifecycle == "current" and e.ns["latest_review"](x)}

def measure(label, words, prepare=None):
    e = build_reach(); ns = e.ns
    if prepare: prepare(e)
    for x in list(ns["active"]()):
        if x.lifecycle == "current" and not ns["latest_review"](x): e.review(ns["ref"](x))
    total = len(ns["live_graph"]()); assert reviewed(e) == set(ns["live_graph"]())
    e.add("INT-090", "term", text="A definition.", words=words)
    g = ns["live_graph"]()
    direct = sorted(k for k in g if k != "INT-090" and "INT-090" in ns["inputs"](g[k], g))
    basis = [k for k in g if k != "INT-090" and "INT-090" in ns["basis"]({k}, g)]
    ended = set(g) - {"INT-090"} - reviewed(e)
    print(f"{label:<46} | uses {len(direct):>2} | in basis {len(basis):>2} | reviews ended {len(ended):>2} of {total}")
    return e

print("1. Reach of a new term")
t = time.time()
measure("a phrase one story uses (`gift note`)", ["gift note", "gift notes"])
measure("the noun of one branch of three (`shipment`)", ["shipment", "shipments"])
measure("the noun of another branch (`order`)", ["order", "orders"])
measure("a word no item uses (`ledger`)", ["ledger"])
measure("a phrase in one intent constraint (`customer data`)", ["customer data"], lambda e: e.change("INT-003", "Keep customer data in one region."))
e = measure("a word every requirement uses (`system`)", ["system"])
print(f"{time.time()-t:.0f}s")


# ------------------------------------------------------------------ 2. disagreement
LINKED = True      # does the story depend on the aggregate, and its criterion on the invariant?
D = "src/d/lib.rs"; TD = "src/d/tests/lib.rs"; B = "src/b/lib.rs"; TB = "src/b/tests/lib.rs"
WATCH = ("PRD-001", "USM-002", "USM-003", "DOM-001", "DOM-002", "DOM-003")

def findings(e):
    return [(f.check, f.disposition, f.detail if isinstance(f.detail, str) else "...") for f in e.log[-1].checks[0].findings]

def build():
    e = h.project(SRC); ns = e.ns
    e.add("SYS-005", "container", ["PRD-001"], container_layer="domain")
    e.add("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/d"], depends_on=[])
    e.add("DOM-002", "aggregate", ["DOM-001"])
    e.add("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold at least one address.")
    if LINKED:
        e.add("USM-002", "story", ["USM-001"], ns["live_graph"]()["USM-002"].text, depends_on=["DOM-002"])
    e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user merges two contacts, the system shall keep both addresses.",
          depends_on=["DOM-003"] if LINKED else [])
    return e, ns

def hand(e, *roots):
    ns = e.ns
    e.drafts.append(ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    u = ns["generate"]("handoff", "system", [h.rev(e, k, ns["current"](k).revision) for k in roots])
    assert u.outcome == "ok", u.outcome
    return e.work[-1]

def stat(e):
    ns = e.ns
    return {k: ns["status"](ns["current"](k), ns["findings_about"](ns["current"](k))) for k in WATCH}

def owed(e, id):
    return sorted({q.kind for q in e.ns["outstanding"]() if q.subjects[0].ref == id})

def first(e, exercised=(B, D)):
    w = hand(e, "USM-002", "USM-003", "DOM-001", "DOM-002", "DOM-003")
    tests = {TB: [("t_criterion", list(exercised), ["ears:USM-003"])],
             TD: [("t_invariant", [D], ["ears:DOM-003"]), ("t_req", [D], ["ears:PRD-001"])]}
    e.submit({B: "h1", D: "h1"}, tests=tests, under=w, expect="accept")
    for k in WATCH:
        e.review(h.rev(e, k, e.ns["current"](k).revision))
    h.full_pass(e, list(WATCH))
    return w

def third(label, roots, files, tests, failing=(), expect="reject", exercised=None):
    e, ns = build(); first(e) if exercised is None else first(e, exercised)
    e.files["DOM-003"] = e.item("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold exactly one address.")
    h.full_pass(e, decisions=[e.decision("accept", ["DOM-003"])])
    w2 = hand(e, *roots)
    try:
        sub = e.submit(files, tests=tests, under=w2, expect=expect, failing=failing)
        print(f"{label}: {sub.verdict} {findings(e)}")
    except AssertionError as err:
        print(f"{label}: UNEXPECTED {str(err)[:300]}")
    print("      then owed by the invariant:", owed(e, "DOM-003"), "| by the criterion:", owed(e, "USM-003"), "| status", {k: v for k, v in stat(e).items() if k in ("USM-003", "DOM-003")})
    return e

MODEL = ("DOM-001", "DOM-002", "DOM-003")
BOTH = ("USM-002", "USM-003") + MODEL
inv2 = {TD: [("t_invariant2", [D], ["ears:DOM-003"]), ("t_req", [D], ["ears:PRD-001"])]}

# ---- the same question with a developer's tool that lists only what it changed and the tests beside it.
# The harness's own `submit` lists every accepted test again, which by itself brings every tested item in.
def narrow(e, files, tests, under, failing=()):
    ns = e.ns
    a, g = ns["accepted"](), ns["live_graph"]()
    files = dict(files)
    for p, ts in tests.items():
        files.setdefault(p, "t" + ns["hash_json"](ts)[:7])
    role = lambda p: "test" if "/tests/" in p else "plan" if p.endswith(".md") else "code"
    suite = [ns["test"](id, p, list(code), list(tags)) for p, ts in tests.items() for id, code, tags in ts]
    relied = {p for t in suite for p in [t.artifact] + t.exercises} - set(files)
    rows = [ns["artifact"](p, hh, role(p), *(("opus", "claude") if role(p) == "test" else ("astra", "gpt"))) for p, hh in files.items()]
    rows += [v for v in a.artifacts if v.ref in relied]
    declared = None
    if not any(s.declared is not None for s in ns["work"]().values() if s.verdict == "accept"):
        declared = []
    for v in rows:
        before = next((e.content[(u.ref, u.rev)] for u in a.artifacts if u.ref == v.ref), None)
        mine = before if before else {"signatures": [], "assertions": [], "plan": None}
        if v.rev is not None:
            e.content.setdefault((v.ref, v.rev), mine)
    s = ns["submission"]("0.4.0", under.work_id, False, None, [], [], rows, declared, suite)
    s.input_revisions = under.slice.items
    digest, scoped = ns["inputs_digest"](s), ns["runners"](s)
    unit = next((r.id for r in scoped if r.family == "tests"), None)
    s.runs = [ns["run_outcome"](t.id, "fail" if t.id in failing else "pass", unit, digest) for t in suite]
    s.runner_outcomes = [ns["runner_outcome"](r.id, "fail" if r.family == "tests" and any(t.id in failing for t in suite) else "pass", digest) for r in scoped]
    if any(v.role == "code" and ns["bound_path"](v.ref, g) and v.rev for v in rows):
        s.ci_evidence = True
    return ns["check_submission"](s)

def fourth(label, roots, exercised):
    e, ns = build(); first(e, exercised)
    e.files["DOM-003"] = e.item("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold exactly one address.")
    h.full_pass(e, decisions=[e.decision("accept", ["DOM-003"])])
    w2 = hand(e, *roots)
    v = narrow(e, {D: "h2"}, inv2, w2)
    print(f"{label}: {v} {findings(e)}")
    print("      then owed by the invariant:", owed(e, "DOM-003"), "| by the criterion:", owed(e, "USM-003"), "| status", {k: s for k, s in stat(e).items() if k in ("USM-003", "DOM-003")})

def disagree():
    print()
    print("2. A criterion and an invariant that come to disagree,", "the dependencies declared" if LINKED else "no dependency declared")
    e, ns = build()
    w = first(e)
    print("1. one handoff delivers the story and names the model items: accept. Scope", w.write_scope)
    print("   status:", stat(e))
    g = ns["live_graph"]()
    print("   criterion in the invariant's basis:", "USM-003" in ns["basis"]({"DOM-003"}, g),
          "| invariant in the criterion's basis:", "DOM-003" in ns["basis"]({"USM-003"}, g))
    before = stat(e)
    e.files["DOM-003"] = e.item("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold exactly one address.")
    h.full_pass(e, decisions=[e.decision("accept", ["DOM-003"])])
    after = stat(e)
    print("2. a human changes the invariant's meaning. Changed status:", {k: (before[k], after[k]) for k in WATCH if before[k] != after[k]})
    print("   owed by the invariant:", owed(e, "DOM-003"), "| by the criterion:", owed(e, "USM-003"), "| by the requirement:", owed(e, "PRD-001"))
    third("3a. handoff governed by the model items alone; the new code keeps the new rule; the criterion's accepted test fails",
          MODEL, {D: "h2"}, inv2, failing=("t_criterion",))
    third("3b. the same handoff; the criterion's accepted test still passes",
          MODEL, {D: "h2"}, inv2)
    third("3c. handoff governed by the story, its criterion and the model items; the criterion's test fails",
          BOTH, {D: "h2"}, inv2, failing=("t_criterion",))
    third("3d. the same handoff; the criterion's test passes",
          BOTH, {D: "h2"}, inv2, expect="accept")
    third("3e. handoff governed by the model items alone, where the criterion's test exercises no domain code (the harness's developer lists that test again)",
          MODEL, {D: "h2"}, inv2, exercised=(B,))
    print("With a tool that lists only the changed code, its test file and the tests in it:")
    fourth("4a. model items alone govern; the criterion's accepted test exercises the changed domain code", MODEL, (B, D))
    fourth("4b. model items alone govern; the criterion's accepted test exercises no domain code", MODEL, (B,))
    fourth("4c. story, criterion and model items govern; the criterion's test exercises the domain code and is not run", BOTH, (B, D))


for LINKED in (True, False):
    disagree()
