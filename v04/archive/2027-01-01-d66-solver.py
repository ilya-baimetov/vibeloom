"""D66: the solver rule of I7 run with Z3, alone and inside the engine.

    python3 2027-01-01-d66-solver.py [implementation.md]

Needs `pip install z3-solver` (run with 5.5.0). The fixtures of D54 stand in for the store, as everywhere.
The translations below are written by hand, to show what the query does with a right one. How well models
translate is another question: see the trial of 2026-12-28 (decision register, D66)."""
import importlib.util
import os
import re
import sys

import z3

HERE = os.path.dirname(os.path.abspath(__file__))
TIMEOUT = 5000   # milliseconds for one question to the solver


def solve(t, contradiction):
    """I5 `solve`: every minimal set of two or more requirements that some situation triggers together and that no
    outcome can satisfy together, each with one such situation. None where the translation is unfit.

    The query picks a situation and some of the requirements it triggers, none of the sets found before among them,
    such that every outcome fails one of these requirements or a fact. What it picks is then cut down, in that
    situation, until every requirement left is needed. It ends when nothing more can be picked."""
    def read(formula):
        return z3.parse_smt2_string(f"{t.declarations}\n(assert {formula})")[0]
    try:
        z3.parse_smt2_string(t.declarations)
        facts = [read(f.formula) for f in t.facts]
        said = {k: (read(f.condition), read(f.response)) for k, f in t.formulas.items() if f}
    except z3.Z3Exception:
        return None
    names = {str(v): v for f in facts + [g for pair in said.values() for g in pair] for v in _symbols(f)}
    out = [v for n, v in names.items() if n.endswith("!")]
    other = [(v, z3.Const(f"{v}other", v.sort())) for v in out]
    # every situation meets the facts, and some outcome in it meets them too
    hold = [z3.substitute(f, *other) for f in facts]
    for c, _ in said.values():
        if _check(hold + [c])[0] != z3.sat:
            return None     # the facts leave this requirement no situation that triggers it
    pick = {k: z3.Bool(f"pick {k}") for k in said}
    hold += [z3.Implies(pick[k], c) for k, (c, _) in said.items()]
    meets = z3.And(facts + [z3.Implies(pick[k], r) for k, (_, r) in said.items()])
    hold.append(z3.ForAll(out, z3.Not(meets)) if out else z3.Not(meets))
    found = []
    while True:
        ok, m = _check(hold)
        if ok != z3.sat:
            return found    # all of them, or as many as the time limit allows
        here = [(v, m.eval(v, model_completion=True)) for n, v in sorted(names.items()) if not n.endswith("!")]
        frame = [z3.substitute(f, *here) for f in facts]
        demand = {k: z3.substitute(said[k][1], *here) for k in said if z3.is_true(m.eval(pick[k]))}
        core = list(demand)
        for k in demand:
            less = [j for j in core if j != k]
            if _check(frame + [demand[j] for j in less])[0] == z3.unsat:
                core = less
        hold.append(z3.Not(z3.And([pick[k] for k in core])))
        if len(core) > 1:
            found.append(contradiction(core, _case(core, here, demand, frame)))


def _symbols(f):
    if z3.is_const(f) and f.decl().kind() == z3.Z3_OP_UNINTERPRETED:
        return [f]
    return [v for c in f.children() for v in _symbols(c)]


def _check(fs):
    s = z3.Solver()
    s.set("timeout", TIMEOUT)
    s.add(*fs)
    ok = s.check()
    return ok, s.model() if ok == z3.sat else None


def _case(core, here, demand, frame):
    "The situation, and what each requirement by itself makes of it, with the symbols' own names."
    say = lambda v, x: str(v) if z3.is_true(x) else f"not {v}" if z3.is_false(x) else f"{v} = {x}"
    parts = []
    for k in core:
        o = _check(frame + [demand[k]])[1]
        parts.append(f"{k}: " + ", ".join(sorted({say(v, o.eval(v, model_completion=True)) for v in _symbols(demand[k])}) if o else ["nothing will do"]))
    return "; ".join(say(v, x) for v, x in here) + ". " + ". ".join(parts) + "."


# ---------------------------------------------------------------- the examples

WORDS = """
(declare-const customer_cancels Bool) (declare-const user_archives Bool) (declare-const user_restores Bool)
(declare-const price Real) (declare-const hours_before_start Real)
(declare-const paid_back! Real) (declare-const fee_kept! Real) (declare-const archived! Bool)
"""
PRICE = ("A booking has a price above zero.", "(> price 0)")
ONE = ("A user gives one command at a time.", "(not (and user_archives user_restores))")
FULL = ("When a customer cancels a booking, the system shall pay back the full price.",
        "customer_cancels", "(= paid_back! price)")
HALF = ("When a customer cancels a booking, the system shall pay back half the price.",
        "customer_cancels", "(= paid_back! (/ price 2))")
EXAMPLES = [
    ("full price against half the price", [PRICE], {"USM-004": FULL, "USM-007": HALF}, [{"USM-004", "USM-007"}]),
    ("the same two, each on its side of 24 hours", [PRICE],
     {"USM-004": ("While 24 hours or more remain before the start, when a customer cancels a booking, the system shall pay back the full price.",
                  "(and customer_cancels (>= hours_before_start 24))", "(= paid_back! price)"),
      "USM-007": ("While less than 24 hours remain before the start, when a customer cancels a booking, the system shall pay back half the price.",
                  "(and customer_cancels (< hours_before_start 24))", "(= paid_back! (/ price 2))")}, []),
    ("the same two, both right at 24 hours", [PRICE],
     {"USM-004": ("While 24 hours or more remain before the start, when a customer cancels a booking, the system shall pay back the full price.",
                  "(and customer_cancels (>= hours_before_start 24))", "(= paid_back! price)"),
      "USM-007": ("While 24 hours or less remain before the start, when a customer cancels a booking, the system shall pay back half the price.",
                  "(and customer_cancels (<= hours_before_start 24))", "(= paid_back! (/ price 2))")}, [{"USM-004", "USM-007"}]),
    ("three that hold together two by two", [PRICE],
     {"USM-004": FULL,
      "PRD-005": ("When a customer cancels a booking, the system shall keep a fee of 10.", "customer_cancels", "(= fee_kept! 10)"),
      "DOM-003": ("What is paid back and what is kept shall add up to the price.", "true", "(=> customer_cancels (= (+ paid_back! fee_kept!) price))")},
     [{"USM-004", "PRD-005", "DOM-003"}]),
    ("two contradictions that every situation shows together", [],
     {"PRD-010": ("The system shall keep a fee of 10.", "true", "(= fee_kept! 10)"),
      "PRD-011": ("The system shall keep no fee.", "true", "(= fee_kept! 0)"),
      "PRD-012": ("The archive shall be used.", "true", "archived!"),
      "PRD-013": ("The archive shall not be used.", "true", "(not archived!)")}, [{"PRD-010", "PRD-011"}, {"PRD-012", "PRD-013"}]),
    ("opposite commands", [ONE],
     {"USM-010": ("When a user archives a booking, the system shall move it to the archive.", "user_archives", "archived!"),
      "USM-011": ("When a user restores a booking, the system shall take it out of the archive.", "user_restores", "(not archived!)")}, []),
    ("opposite commands, the fact left out", [],
     {"USM-010": ("When a user archives a booking, the system shall move it to the archive.", "user_archives", "archived!"),
      "USM-011": ("When a user restores a booking, the system shall take it out of the archive.", "user_restores", "(not archived!)")},
     [{"USM-010", "USM-011"}]),
    ("a fact under which nobody ever cancels", [("Nobody cancels.", "(not customer_cancels)")],
     {"USM-004": FULL, "USM-007": HALF}, None),
    ("a formula that is not well formed", [], {"USM-004": FULL, "USM-007": ("", "customer_cancels", "(= paid_bck! 1)")}, None),
]


def translated(ns, facts, said):
    return ns["translation"](WORDS, [ns["fact"](*f) for f in facts],
                             {k: v and ns["formula"](*v[1:]) for k, v in said.items()})


def alone(ns):
    bad = 0
    for name, facts, said, want in EXAMPLES:
        got = solve(translated(ns, facts, said), ns["contradiction"])
        right = (got is None) == (want is None) and (got is None or sorted(map(sorted, want)) == sorted(sorted(p.ids) for p in got))
        bad += not right
        print(("as expected " if right else "WRONG       ") + name + ": "
              + ("the translation is refused" if got is None else "no contradiction found" if not got
                 else " | ".join(f"{', '.join(p.ids)} ({p.situation})" for p in got)))
    return bad


def inside(h, source):
    """The two refund criteria under epics of their own. No review shows the one to the other. Two readers see nothing
    and only translate. The engine asks the human, takes the ruling, and after the repair finds nothing more."""
    e = h.project(source)
    ns = e.ns
    ns["solve"] = lambda t: solve(t, ns["contradiction"])
    h._families(e, "claude", "gpt")
    h._shop(e)
    def read(family, said):
        ids = ns["statements"](ns["drafted"]())
        return ns["reading"](ns["stated"](), family + "-model", family, [], translated(ns, [PRICE], {k: said.get(k) for k in ids}))
    both = {"USM-004": FULL, "USM-007": HALF}
    h._take(e, read("claude", both), read("gpt", both))
    q, = h._opposed(e)
    print("entry:", ", ".join(k.id for k in q.targets), "|", *q.reasons)
    print("status:", {k: h._status(e, k) for k in h.ids(q.targets)})
    d = e.decision("reject", entry=q.id, redirect=["USM-007", "DOM-002"], reason="A cancelled booking is paid back in full.")
    h.full_pass(e, decisions=[d])
    print("after the ruling:", {k: h._status(e, k) for k in h.ids(q.targets)}, "owed:", h._owed(e, "USM-007"), h._owed(e, "DOM-002"))
    e.change("USM-007", FULL[0])
    e.add("DOM-003", "invariant", ["DOM-002"], "If a booking is cancelled, then the booking shall owe the customer its full price.")
    rule = ("", "customer_cancels", "(= paid_back! price)")
    both = {"USM-004": FULL, "USM-007": FULL, "DOM-003": rule}
    h._take(e, read("claude", both), read("gpt", both))
    print("after the repair:", len(h._opposed(e)), "open contradictions, readings due:", ns["unread"]())
    return bool(h._opposed(e)) or ns["unread"]() != []


if __name__ == "__main__":
    spec = importlib.util.spec_from_file_location("fixtures", os.path.join(HERE, "2026-12-25-d54-fixtures.py"))
    h = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(h)
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "vibeloom-implementation.md")
    source = open(path, encoding="utf-8").read()
    print("Z3", z3.get_version_string())
    bad = alone(h.project(source).ns)
    print()
    sys.exit(1 if inside(h, source) or bad else 0)
