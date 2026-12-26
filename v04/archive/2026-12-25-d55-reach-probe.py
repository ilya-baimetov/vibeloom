"""Probe for D55 (2026-12-25): does a pass reach every review that a change ends? It states what the text does; it is
no case.

    python3 -B v04/archive/2026-12-25-d55-reach-probe.py SEED TRIALS

The project is the harness's standard one with a model of two aggregates, and stories, criteria, screens, components
and an interface that rest on it. Every item is reviewed. Each trial then makes one random change that a human
accepts: a text, a new or removed domain item, other dependencies, another parent, a system requirement on a domain
item, or a decision record. After one full pass the probe compares the reviews that no longer stand with the items
the pass reached and with the reviews it asked for. A line MISSED names a review that ended and that the pass did not
reach or did not ask for. The last line gives, for each kind of change, the number of trials, the mean count of ended
reviews and the mean count of items reached.
"""
import copy
import importlib.util
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
H = os.path.join(HERE, "2026-12-25-d54-fixtures.py")
I = os.path.join(HERE, "..", "vibeloom-implementation.md")
SEED, TRIALS = int(sys.argv[1]), int(sys.argv[2])
spec = importlib.util.spec_from_file_location("h", H)
h = importlib.util.module_from_spec(spec)
sys.argv = [H, I]
spec.loader.exec_module(h)
SRC = open(I, encoding="utf-8").read()
FINE = ["USM-001", "USM-002", "USM-003", "USM-004", "USM-005", "UX-001", "UX-002"]


def build():
    e = h.project(SRC)
    h._modelled(e)
    e.add("DOM-005", "value_object", ["DOM-002"], "A postal address.")
    e.add("DOM-006", "bounded_context", ["PRD-002"], "Another part.")
    e.add("DOM-007", "aggregate", ["DOM-006"], "Changed apart.")
    e.add("DOM-008", "invariant", ["DOM-007", "PRD-002"], "The unit shall keep its owner.")
    e.add("USM-001", "epic", ["PRD-001"], "Keeping contacts.", depends_on=["DOM-001"])
    e.add("USM-004", "story", ["USM-001"], "A user exports.", depends_on=["DOM-007"])
    e.add("USM-005", "acceptance_criterion", ["USM-004"], "When a user exports, the system shall confirm it.",
          depends_on=["DOM-008", "DOM-002"])
    e.add("UX-002", "interaction", ["UX-001", "USM-003"], "When a user saves, the screen shall show the address.",
          depends_on=["DOM-005"])
    e.add("SYS-005", "container", ["PRD-001"], container_layer="domain")
    e.add("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/d"], depends_on=[])
    e.add("SYS-007", "interface", ["SYS-006"])
    e.add("SYS-002", "component", ["SYS-001", "PRD-001"], owns=["src/a"], depends_on=["SYS-004", "SYS-006"])
    return e


def changed(e, r, act, g):
    "The items a trial writes; a removed one is given as its ID."
    domain = sorted(k for k in g if k.startswith("DOM"))
    out = []
    if act in ("text", "both"):
        i = g[r.choice(sorted(g))]
        out.append(e.item(i.id, i.kind, i.derives_from, i.text[:-1] + " again.", depends_on=i.depends_on, owns=i.owns,
                          container_layer=i.container_layer, constraint_type=i.constraint_type))
    if act in ("new child", "both"):
        a = r.choice(["DOM-002", "DOM-007"])
        out.append(e.item("DOM-020", r.choice(["entity", "value_object"]), [a], "New one."))
    if act == "remove":
        out.append(r.choice(domain))
    if act == "relink":
        i = g[r.choice(FINE)]
        out.append(e.item(i.id, i.kind, i.derives_from, i.text, depends_on=sorted(r.sample(domain, r.randint(0, 3)))))
    if act == "reparent":
        i = g[r.choice(["DOM-003", "DOM-004", "DOM-005"])]
        out.append(e.item(i.id, i.kind, ["DOM-007"], i.text))
    if act == "system requirement":
        out.append(e.item("SYS-020", "system_requirement", [r.choice(["PRD-001", "SYS-006"]), r.choice(domain)],
                          "The component shall answer fast."))
    return out


r = random.Random(SEED)
base = build()
h._review_all(base)
kept = copy.deepcopy(base.dump())
missed, seen = 0, {}
for trial in range(TRIALS):
    e = h.project(SRC)
    e.__dict__.update(copy.deepcopy(kept))
    ns, g = e.ns, e.ns["live_graph"]()
    act = r.choice(["text", "new child", "remove", "relink", "reparent", "system requirement", "record", "both"])
    before = h._reviewed(e)
    if act == "record":
        what = [r.choice(sorted(k for k in g if k.startswith("DOM")))]
        e.record("PDR-001", what, "why")
        c = h.full_pass(e)
    else:
        items = changed(e, r, act, g)
        what = [i if isinstance(i, str) else i.id for i in items]
        for k, i in zip(what, items):
            e.files[k] = None if isinstance(i, str) else i
        c = h.full_pass(e, decisions=[e.decision("accept", [k]) for k in what])
    lost = (before - h._reviewed(e)) & set(ns["live_graph"]())
    reached = {x.id for x in c.items}
    asked = {q.subjects[0].ref for q in c.requests if q.kind == "review"}
    if lost - reached or lost - asked:
        missed += 1
        print("MISSED", act, what, "not reached", sorted(lost - reached), "not asked", sorted(lost - asked))
    seen.setdefault(act, []).append((len(lost), len(reached)))
mean = lambda ns: round(sum(ns) / len(ns), 1)
print(f"seed {SEED}: {TRIALS} changes, {missed} missed.",
      "; ".join(f"{k}: {len(v)}, {mean([a for a, _ in v])}, {mean([b for _, b in v])}" for k, v in sorted(seen.items())))
