"""Probe for D54 (2026-12-25): a word that moves from one term to another. It states what a text does; it is no case.

Neon's second review, section 4. A requirement says `account` and `billing account`, both words of a ledger
term, and `login`, a word of an identity term. The ledger term drops `account`, then the identity term takes it.
Each revision changes words alone and an independent review confirms its meaning, so each is editorial.

On the second form of D54 (commit b30b0a1) the reviews of the requirement and of the epic below it stand
through both steps. On the third form each step ends them. Run from the repository root:

    python3 -B v04/archive/2026-12-25-d54-flip-probe.py
    git show b30b0a1:v04/archive/2026-12-25-d54-fixtures.py > /tmp/H.py
    git show b30b0a1:v04/vibeloom-implementation.md > /tmp/I.md
    python3 -B v04/archive/2026-12-25-d54-flip-probe.py /tmp/H.py /tmp/I.md
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
H = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "2026-12-25-d54-fixtures.py")
I = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "vibeloom-implementation.md")
spec = importlib.util.spec_from_file_location("h", H)
h = importlib.util.module_from_spec(spec)
sys.argv = [H, I]
spec.loader.exec_module(h)
e = h.project(open(I, encoding="utf-8").read())
ns = e.ns
ledger, identity = "A ledger of what a customer owes.", "An identity a person signs in with."
e.add("INT-004", "term", text=ledger, words=["billing account", "account"])
e.add("INT-005", "term", text=identity, words=["login"])
e.add("PRD-003", "functional_requirement", ["INT-002"],
      "When a login fails three times, the system shall lock the account on the billing account.")
e.add("USM-003", "epic", ["PRD-003"], "Unlock the account.")
read = ("PRD-003", "USM-003")


def kept():
    return [bool(ns["latest_review"](ns["current"](k))) for k in read]


def terms(k):
    g = ns["live_graph"]()
    return sorted(p for p in ns["basis"]({k}, g) if g[p].kind == "term")


def review():
    for k in read:
        if not ns["latest_review"](ns["current"](k)):
            e.review(h.rev(e, k))


review()
print("start                                   | reviews stand", kept(), "| terms in each basis", [terms(k) for k in read])
t = e.change("INT-004", ledger, editorial=True, words=["billing account"])
print("1. the ledger term drops `account`      | editorial", bool(ns["editorial"](ns["state"](t))), "| reviews stand", kept())
review()
t = e.change("INT-005", identity, editorial=True, words=["login", "account"])
print("2. the identity term takes `account`    | editorial", bool(ns["editorial"](ns["state"](t))), "| reviews stand", kept())
