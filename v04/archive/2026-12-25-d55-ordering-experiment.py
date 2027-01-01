"""D55 experiments: where the domain model sits, and how UX joins it (2026-12-25). Runs, not cases.

Run from the repository root:
    python3 -B v04/archive/2026-12-25-d55-ordering-experiment.py

Every form runs the D54 engine text of v04/vibeloom-implementation.md with at most three in-memory patches;
no file is changed. The harness is v04/archive/2026-12-25-d54-fixtures.py.

Forms
  A   the canon as it stands: the model beside the story map; story-map packs hold every invariant.
  B   domain above the story map: stories may add bounded contexts, aggregates, entities, value objects
      and invariants as parents; the line that puts every invariant in story-map packs is removed.
  B'  as B, and a story-map pack holds the model items that share a product requirement with the task's
      targets (the scoped read).
  D   peers, as A, with a cross link from a story to the model items it touches, emulated by the story's
      `depends_on` (in `relatives`, so in the basis; not in `derives_from`, so no one-hop walk to the model
      and no child of a model item), with the scoped read of B'. Two in-memory patches let a story depend on
      a model item: the harness's shape check and the engine's dependency check.
  +UX any form, with a UX constraint whose subject is "the user interface" binding every screen and
      interaction (a new `binders` branch).

The shop: the harness's base project (13 items) plus 47: one capability, one trait and one constraint;
four functional requirements and one accessibility requirement; three bounded contexts (Ordering, Billing,
Fulfilment), each with an aggregate, an entity and an invariant; four epics, each with one story and one
acceptance criterion (the pay story spans Ordering and Billing, the sign-up story touches no domain); a
screen and an interaction per story and one UX constraint; one domain container with three components and
one web container with one component over the four screens.
"""
import contextlib
import importlib.util
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
I = os.path.join(HERE, "..", "vibeloom-implementation.md")
H = os.path.join(HERE, "2026-12-25-d54-fixtures.py")
spec = importlib.util.spec_from_file_location("h", H)
h = importlib.util.module_from_spec(spec)
sys.argv = [H, I]
spec.loader.exec_module(h)
SRC = open(I, encoding="utf-8").read()

READ_ALL = '              or (t == "usm" and i.kind == "invariant")\n'
READ_SCOPED = ('              or (t == "usm" and tier(i.id) == "domain" and any(tier(r) == "prd" for r in\n'
               '                  basis({i.id},live) & basis(targets,g)))\n')
UX_ANCHOR = ('        if design and p.kind == "system_requirement" and ears(p) and ears(p)[0].casefold() == "the system":\n'
             '            out.add(p.id)\n')
UX_BIND = ('        if i and i.kind in ("screen","interaction") and p.kind == "ux_constraint" and ears(p) and (\n'
           '                ears(p)[0].casefold() == "the user interface"):\n'
           '            out.add(p.id)\n')
for s in (READ_ALL, UX_ANCHOR):
    assert SRC.count(s) == 1, "the engine text moved: " + s.splitlines()[0]
DEP_CHECK = '            if g[k].kind != "external_system" and not i.kind == g[k].kind == "component":\n'
DEP_D = ('            if g[k].kind != "external_system" and not i.kind == g[k].kind == "component" and not (\n'
         '                    i.kind == "story" and tier(k) == "domain"):\n')
assert SRC.count(DEP_CHECK) == 1
STORY = h.PARENTS["story"]
SHAPE = h.shape_fault
FORM = {"name": "A"}


def shape_d(i, g, tiers, ears):
    "Form D: a story's links to model items are not a relation M3 gives to another kind."
    if FORM["name"] == "D" and i.kind == "story" and i.depends_on and all(k.startswith("DOM-") for k in i.depends_on):
        i = i._replace(depends_on=[]) if hasattr(i, "_replace") else _without_links(i)
    return SHAPE(i, g, tiers, ears)


def _without_links(i):
    import copy
    c = copy.copy(i)
    object.__setattr__(c, "depends_on", [])
    return c


h.shape_fault = shape_d


def source(form, ux=False):
    FORM["name"] = form
    h.PARENTS["story"] = (STORY[0], STORY[1] | h._DOMAIN) if form in ("B", "B'") else STORY
    src = SRC
    if form == "B":
        src = src.replace(READ_ALL, "")
    if form in ("B'", "D"):
        src = src.replace(READ_ALL, READ_SCOPED)
    if form == "D":
        src = src.replace(DEP_CHECK, DEP_D)
    if ux:
        src = src.replace(UX_ANCHOR, UX_ANCHOR + UX_BIND)
    return src


def reviewed(e):
    ns = e.ns
    return {x.id for x in ns["active"]() if x.lifecycle == "current" and ns["latest_review"](x)}


def review_all(e):
    ns = e.ns
    for x in list(ns["active"]()):
        if x.lifecycle == "current" and not ns["latest_review"](x):
            e.review(ns["ref"](x))
    assert reviewed(e) == set(ns["live_graph"]())


def build(form, ux=False, links=True, extra=0, hub=0):
    """The shop. `links`: the stories name their model parents (forms B and B' only). `extra`: unrelated
    contexts, each with a requirement, an aggregate, an entity and an invariant. `hub`: stories that all
    derive from the Cart aggregate, each with a criterion."""
    e = h.project(source(form, ux))
    on = form in ("B", "B'") and links
    dn = form == "D" and links

    def A(id, kind, parents=(), text="", model=(), **kw):
        "Add an item; a story's model items become parents (B, B') or links (D)."
        parents = list(parents) + (list(model) if on else [])
        if dn and model:
            kw["depends_on"] = list(model)
        return e.add(id, kind, parents, text, **kw)
    m = lambda *ids: {"model": list(ids)}
    A("INT-010", "capability", [], "Customers buy goods online.")
    A("INT-011", "trait", [], "Checkout takes under a minute.")
    A("INT-012", "constraint", [], "Meet WCAG 2.2 AA.", constraint_type="limit")
    A("PRD-010", "functional_requirement", ["INT-010"], "The system shall take orders.")
    A("PRD-011", "functional_requirement", ["INT-010"], "The system shall take payments.")
    A("PRD-012", "functional_requirement", ["INT-010"], "The system shall ship goods.")
    A("PRD-013", "functional_requirement", ["INT-010"], "The system shall let users sign up.")
    A("PRD-014", "non_functional_requirement", ["INT-012"], "The system shall meet WCAG 2.2 AA.")
    model = [("PRD-010", "Ordering", "Cart", "A cart shall hold at most 50 lines."),
             ("PRD-011", "Billing", "Charge", "A charge shall never exceed the cart total."),
             ("PRD-012", "Fulfilment", "Parcel", "A parcel shall ship only after its charge settles.")]
    for n, (req, ctx, agg, inv) in enumerate(model):
        b = 10 + n * 10
        A(f"DOM-{b:03}", "bounded_context", [req], f"{ctx}.")
        A(f"DOM-{b+1:03}", "aggregate", [f"DOM-{b:03}"], "Changed as one unit.", title=agg)
        A(f"DOM-{b+2:03}", "entity", [f"DOM-{b+1:03}"], "Identified by its number.", title=f"{agg} line")
        A(f"DOM-{b+3:03}", "invariant", [f"DOM-{b+1:03}"], inv)
    for n in range(extra):
        b = 100 + n * 10
        A(f"PRD-{b:03}", "functional_requirement", ["INT-010"], f"The system shall keep register {n}.")
        A(f"DOM-{b:03}", "bounded_context", [f"PRD-{b:03}"], f"Register {n}.")
        A(f"DOM-{b+1:03}", "aggregate", [f"DOM-{b:03}"], "Changed as one unit.", title=f"Register{n}")
        A(f"DOM-{b+2:03}", "entity", [f"DOM-{b+1:03}"], "Identified by its number.", title=f"Register{n} line")
        A(f"DOM-{b+3:03}", "invariant", [f"DOM-{b+1:03}"], f"A register {n} entry shall keep its number.")
    A("USM-010", "epic", ["PRD-010"], "Shopping.")
    A("USM-011", "story", ["USM-010"], "A user adds goods to the cart.", **m("DOM-011", "DOM-013"))
    A("USM-012", "acceptance_criterion", ["USM-011"], "When the user adds a 51st line, the system shall refuse it.")
    A("USM-020", "epic", ["PRD-011"], "Paying.")
    A("USM-021", "story", ["USM-020"], "A user checks out and pays.", **m("DOM-011", "DOM-021", "DOM-023"))
    A("USM-022", "acceptance_criterion", ["USM-021"], "When the user pays, the system shall charge the cart total.")
    A("USM-030", "epic", ["PRD-012"], "Delivery.")
    A("USM-031", "story", ["USM-030"], "A user tracks a parcel.", **m("DOM-031", "DOM-033"))
    A("USM-032", "acceptance_criterion", ["USM-031"], "When the parcel ships, the system shall show its status.")
    A("USM-040", "epic", ["PRD-013"], "Onboarding.")
    A("USM-041", "story", ["USM-040"], "A user signs up with an email address.")
    A("USM-042", "acceptance_criterion", ["USM-041"], "When the address is taken, the system shall say so.")
    for n in range(hub):
        b = 200 + n * 2
        A(f"USM-{b:03}", "story", ["USM-010"], f"A user edits the cart, variant {n}.", **m("DOM-011"))
        A(f"USM-{b+1:03}", "acceptance_criterion", [f"USM-{b:03}"], f"When the user edits variant {n}, the system shall save it.")
    for s, scr, act in [("USM-011", "UX-010", "UX-011"), ("USM-021", "UX-020", "UX-021"),
                        ("USM-031", "UX-030", "UX-031"), ("USM-041", "UX-040", "UX-041")]:
        A(scr, "screen", [s], "A page.")
        A(act, "interaction", [scr, s], "When the user submits, the screen shall confirm.")
    A("UX-090", "ux_constraint", ["PRD-014"], "The user interface shall keep a 4.5:1 contrast.")
    A("SYS-010", "container", ["PRD-010"], "Shop service.", container_layer="domain")
    for n, ctx in enumerate(["DOM-010", "DOM-020", "DOM-030"]):
        A(f"SYS-{11+n:03}", "component", ["SYS-010", ctx], "Holds the rules.", owns=[f"src/d{n}"], depends_on=[])
    A("SYS-020", "container", ["PRD-010", "UX-010"], "Web app.", container_layer="presentation")
    A("SYS-021", "component", ["SYS-020", "UX-010", "UX-020", "UX-030", "UX-040"], "The pages.",
      owns=["src/web"], depends_on=["SYS-011", "SYS-012", "SYS-013"])
    review_all(e)
    return e


def measure(e, act):
    "One human change; returns (changed id, ids with it in their basis, reviews ended)."
    ns = e.ns
    before = reviewed(e)
    changed = act(e)
    g = ns["live_graph"]()
    ended = sorted(before - reviewed(e) - {changed})
    inb = sorted(k for k in g if k != changed and changed in ns["basis"]({k}, g))
    return changed, inb, ended


def by_tier(ids, g):
    out = {}
    for k in ids:
        t = h.KIND_TIER[g[k].kind] if k in g else "?"
        out[t] = out.get(t, 0) + 1
    return " ".join(f"{t}:{n}" for t, n in sorted(out.items()))


def chg(id, text, **kw):
    def act(e):
        e.change(id, text, **kw)
        return id
    return act


def addterm(words):
    def act(e):
        e.add("INT-090", "term", text="A definition.", words=words)
        return "INT-090"
    return act


SCEN = [
    ("S1 the Billing invariant changes meaning", chg("DOM-023", "A charge shall never exceed the cart total plus fees.")),
    ("S2 the Cart aggregate changes meaning", chg("DOM-011", "Changed as one unit, per customer session.")),
    ("S3 a one-context story changes (track)", chg("USM-031", "A user tracks every parcel of an order.")),
    ("S4 the two-context story changes (pay)", chg("USM-021", "A user checks out and pays in two steps.")),
    ("S5 the domain-free story changes (sign up)", chg("USM-041", "A user signs up with a phone number.")),
    ("S6 a screen changes (checkout page)", chg("UX-020", "A two-step page.")),
    ("S7 the UX constraint changes", chg("UX-090", "The user interface shall keep a 7:1 contrast.")),
    ("S8 an epic changes (paying)", chg("USM-020", "Paying, including refunds.")),
    ("S9 a requirement changes (payments)", chg("PRD-011", "The system shall take payments and refunds.")),
    ("S10 a new term `cart`", addterm(["cart", "carts"])),
    ("S11 a new term `parcel`", addterm(["parcel", "parcels"])),
    ("S12 a new term `contrast`", addterm(["contrast"])),
]


def quiet(f, *a, **kw):
    with contextlib.redirect_stdout(io.StringIO()):
        return f(*a, **kw)


def runs(forms, scen=SCEN, detail=(), **kw):
    for label, act in scen:
        for form, ux in forms:
            e = quiet(build, form, ux, **kw)
            g0 = e.ns["live_graph"]()
            changed, inb, ended = measure(e, act)
            name = form + ("+UX" if ux else "")
            print(f"  {name:<5} | {label:<42} | in basis {len(inb):>2} | reviews ended {len(ended):>2} of {len(g0) - 1:>2}"
                  f" | {by_tier(ended, e.ns['live_graph']())}")
            if label.split()[0] in detail:
                print(f"        ended: {' '.join(ended)}")


def derive(e, root, item):
    "An agent derives one item from `root` (a list of IDs) and the engine judges the draft."
    ns = e.ns
    roots = [ns["item_rev"](k, ns["current"](k).revision) for k in root]
    u, p = quiet(e.generate, "derive", "usm", roots, [item])
    read = sorted(set(ns["ids_of"](p.targets + p.common + p.near)))
    return u.outcome, read


def pack_size(e, root):
    ns = e.ns
    g, a = ns["live_graph"](), ns["accepted"]()
    roots = [ns["item_rev"](k, ns["current"](k).revision) for k in root]
    b = ns["generation_basis"]("derive", "usm", roots, g, a)
    p = ns["pack_for"]("derive", "usm", roots, b, g, a)
    ids = set(ns["ids_of"](p.targets + p.common + p.near))
    return len(ids), sorted(k for k in ids if k.startswith("DOM-"))


if __name__ == "__main__":
    print("1. What a story's basis holds of the model")
    for form in ("A", "B'", "D"):
        e = quiet(build, form)
        g = e.ns["live_graph"]()
        print(f"  form {form}: {len(g)} items")
        for s in ("USM-011", "USM-021", "USM-031", "USM-041", "UX-021"):
            b = e.ns["basis"]({s}, g)
            print(f"    {s}: basis {len(b):>2}, model items {sorted(k for k in b if k.startswith('DOM-'))}")

    print("\n2. One change each: reach and reviews ended")
    runs([("A", False), ("B'", False), ("D", False)], detail=("S1", "S2", "S4", "S8"))

    print("\n3. Can an agent derive a story that names a model parent?")
    for form in ("A", "B", "B'"):
        e = quiet(build, form, links=False)
        out, read = derive(e, ["USM-020"], e.item("USM-new", "story", ["USM-020", "DOM-023"], "A user pays a refund."))
        print(f"  form {form:<2} | story from the Paying epic naming the Billing invariant | {out} | "
              f"model items in the pack {[k for k in read if k.startswith('DOM-')]}")
    e = quiet(build, "D", links=False)
    out, read = derive(e, ["USM-020"], e.item("USM-new", "story", ["USM-020"], "A user pays a refund.", depends_on=["DOM-023"]))
    print(f"  form D  | story from the Paying epic linking the Billing invariant | {out} | "
          f"model items in the pack {[k for k in read if k.startswith('DOM-')]}")
    for form in ("B'",):
        e = quiet(build, form, links=False)
        out, _ = derive(e, ["USM-020"], e.item("USM-new", "story", ["USM-020", "DOM-011"], "A user pays for the cart."))
        print(f"  form {form:<2} | story from the Paying epic naming the Cart aggregate (other context) | {out}")
        out, _ = derive(e, ["USM-020", "DOM-011"], e.item("USM-new", "story", ["USM-020", "DOM-011"], "A user pays for the cart."))
        print(f"  form {form:<2} | the same, with the Cart aggregate as a second root of the task | {out}")

    print("\n4. A missing link: the pay story names no model parent (form B'), against A")
    runs([("A", False), ("B'", False), ("D", False)], scen=[SCEN[0]], links=False)

    print("\n5. A hub aggregate: ten more stories derive from Cart")
    runs([("A", False), ("B'", False), ("D", False)],
         scen=[SCEN[1], ("S13 one hub story changes", chg("USM-200", "A user edits the cart twice."))], hub=10, detail=("S13",))
    print("  pack of a story derivation from the Shopping epic with the Cart aggregate as a second root (hub of 10):")
    for form in ("B'", "D"):
        e = quiet(build, form, hub=10)
        n, dom = pack_size(e, ["USM-010", "DOM-011"] if form == "B'" else ["USM-010"])
        print(f"    form {form:<2} | pack {n:>3} items | model items {len(dom):>2}")

    print("\n6. Pack size of a story derivation from the Paying epic, as the model grows")
    for extra in (0, 9, 27):
        for form in ("A", "B'", "D"):
            e = quiet(build, form, extra=extra)
            n, dom = pack_size(e, ["USM-020"])
            print(f"  {3 + extra:>2} contexts | form {form:<2} | pack {n:>3} items | model items {len(dom):>2}")

    print("\n7. Removal of the Charge aggregate: what the graph check says about the pay story")
    for form in ("A", "B'", "D"):
        e = quiet(build, form)
        ns = e.ns
        quiet(e.change, "DOM-021", "gone", removed=True)
        fs = ns["structural"](ns["live_graph"](), ns["accepted"]())
        print(f"  form {form:<2} | findings on the story map:", [(f.check, f.disposition, f.detail, [u.ref for u in f.subjects])
                                                     for f in fs if any(u.ref.startswith("USM-") for u in f.subjects)])

    print("\n8. The UX binding: a UX constraint on 'the user interface' binds every screen and interaction")
    runs([("B'", False), ("B'", True)], scen=[SCEN[6], SCEN[5], SCEN[11], SCEN[0]], detail=("S7",))

    print("\n9. Mode `ux`: reviews that end on human-owned tiers for S1")
    for form in ("B'", "D"):
        e = quiet(build, form)
        owned = set(e.ns["MODES"]["ux"])
        _, _, ended = measure(e, SCEN[0][1])
        print(f"  form {form:<2} | human-owned in `ux`: {sorted(owned)} | ended there:",
              [k for k in ended if h.KIND_TIER[e.ns['live_graph']()[k].kind] in owned])
