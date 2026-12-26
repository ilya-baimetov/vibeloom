"""Probe for D57 and its trials (2026-12-25): does I9 `walk` reach every item that a change touches? It states what a
text does; it is no case.

    python3 -B v04/archive/2026-12-25-d57-reach-of-a-change-probe.py {implementation text} {seed} {graphs} {changes}

It builds random lawful graphs from the kinds table of the harness, some 45 items each, on the standard project
with a model. Each change is made to the graph as it was built: an item is removed, reworded, given other relations,
or a new one arrives. A change that puts a blocking finding on the graph is held back, as I7 `guards` would, unless
it is a removal. Where the text has the field (D60), one item in eight states why it is not realized yet, and a
change may also state or withdraw such a reason. For every other item the probe then compares two things before and after the change:

    review    what the item's review context holds, as written
    status    what I7 `structural` and `realization` say of the item

An item that differs in either and that `walk` does not reach is MISSED: the pass would leave its review or its status
as it was. The probe calls the functions of the text on graphs and runs no pass, so it sees thousands of changes in
minutes. The other probe, `2026-12-25-d55-reach-probe.py`, runs real passes on one project. The first line printed
holds the counts, with the sum of the items reached and of the reviews ended. Each line after it is one kind of
miss: how often, the change, the kind changed, the kind missed, and what differed.
"""
import collections, copy, importlib.util, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "2026-12-25-d54-fixtures.py")
TEXT, SEED, GRAPHS, CHANGES = sys.argv[1], *map(int, sys.argv[2:5])
spec = importlib.util.spec_from_file_location("fixtures", PATH)
h = importlib.util.module_from_spec(spec)
sys.argv = [PATH, TEXT]
spec.loader.exec_module(h)

r, tally, missed = random.Random(SEED), collections.Counter(), collections.Counter()
PREFIX = {"intent": "INT", "prd": "PRD", "usm": "USM", "domain": "DOM", "ux": "UX", "system": "SYS"}
EARS = {"functional_requirement", "non_functional_requirement", "product_constraint", "acceptance_criterion",
        "invariant", "interaction", "ux_constraint", "system_requirement"}
DEPENDENT = {"story", "acceptance_criterion", "screen", "interaction", "epic"}
KINDS = ["constraint", "term", "functional_requirement", "functional_requirement", "product_constraint",
         "non_functional_requirement", "epic", "story", "acceptance_criterion", "bounded_context", "aggregate", "entity",
         "invariant", "value_object", "screen", "interaction", "container", "container", "component", "component",
         "component", "interface", "system_requirement", "trust_boundary"]
WORDS = ["ledger", "parcel", "tariff"]
PARKS = "unrealized_reason" in open(TEXT, encoding="utf-8").read()
STANDS = ("'missing'", "'hosting'", "'target'")     # what a removal may leave behind

e = h.project(open(TEXT, encoding="utf-8").read())
h._modelled(e)
ns = e.ns
accepted, base = ns["accepted"](), ns["live_graph"]()


def ids(g, *kinds, but=None):
    return sorted(i.id for i in g.values() if i.kind in kinds and i.id != but)


def drawn(pool, most):
    return r.sample(pool, min(len(pool), r.randint(0, most)))


def made(k, kind, g, n):
    "An item of the kind with random lawful relations, or None where the graph offers no parent."
    parents, rest = [], {}
    for least, most, kinds in h.PARENTS[kind][0]:
        pool = ids(g, *kinds, but=k)
        if not pool:
            return None
        parents += r.sample(pool, min(len(pool), r.randint(least, most or 2)))
    if kind in DEPENDENT:
        rest["depends_on"] = drawn(sorted(i for i in g if h.KIND_TIER[g[i].kind] == "domain"), 2)
    if kind == "component":
        layer = next(g[p].container_layer for p in parents if g[p].kind == "container")
        parents = [p for p in parents if g[p].kind != "bounded_context"]
        if layer == "domain":
            parents.append(r.choice(ids(g, "bounded_context")))
        elif len(parents) < 2:
            return None
        rest.update(owns=[f"src/x{n}"], depends_on=drawn(ids(g, "component", but=k), 1))
    if kind == "container":
        rest["container_layer"] = r.choice(["domain", "domain", "application", "presentation"])
    if kind == "constraint":
        rest["constraint_type"] = r.choice(["limit", "default"])
    if kind == "term":
        rest["words"] = [WORDS[n % 3]]
    if kind == "trust_boundary":
        rest["separates"] = r.sample(ids(g, "container"), 1)
    if kind == "product_constraint" and r.random() < .5:
        rest["container_layer"] = "domain"
    word = r.choice(WORDS + ["notes", "dates"])
    subject = r.choice(["The system", "The component"]) if kind == "system_requirement" else "The system"
    if PARKS and r.random() < .125:
        rest["unrealized_reason"] = f"It waits for the {word}."
    text = f"{subject} shall keep {word} number {n}." if kind in EARS else f"About {word}, number {n}."
    return view(e.item(k, kind, sorted(set(parents)), text, **rest), n)


def view(i, n):
    "The item as a current revision in a graph."
    v = copy.copy(base["PRD-001"])
    for field, _ in ns["item"]._spec:
        setattr(v, field, copy.deepcopy(getattr(i, field, None)))
    v.revision, v.lifecycle = n, "current"
    return v


def blocks(g):
    return [f for f in ns["structural"](g, accepted) if f.disposition == "block"]


def said(g):
    "What the graph check says of each item."
    found, out = ns["structural"](g, accepted), {k: set() for k in g}
    for f in found + ns["realization"](g, accepted, found, set(g)):
        for k in g:
            if ns["names"](f, g[k]):
                out[k].add((f.disposition, repr(f.detail)[:70]))
    return out


def context(k, g):
    "What the review context of the item holds, by the functions of the text."
    if "rests" in ns:
        members = ns["rests"](g[k], g)
    else:
        near = {k} | {i.id for i in g.values() if k in i.derives_from + i.separates} | ns["exposed"](g[k], g)
        members = ns["basis"](near, g)
    return {(j, g[j].text, getattr(g[j], "unrealized_reason", None), g[j].container_layer, *map(tuple, (g[j].derives_from, g[j].depends_on, g[j].separates)))
            for j in members}


def reached(ids, graphs):
    kept, ns["projections"] = ns["projections"], lambda: graphs
    try:
        return ns["walk"](ids)
    finally:
        ns["projections"] = kept


ACTS = ["remove", "remove", "text", "relations", "new"] + ["reason", "reason"] * PARKS
for _ in range(GRAPHS):
    g, n = dict(base), 20
    for kind in KINDS + r.sample(KINDS, 6):
        n += 1
        k = f"{PREFIX[h.KIND_TIER[kind]]}-{n:03d}"
        i = made(k, kind, g, n)
        if i and not blocks(g | {k: i}):
            g = g | {k: i}
    tally["items"] += len(g)
    before, held = said(g), blocks(g)
    read = {k: context(k, g) for k in g}
    for _ in range(CHANGES):
        k, act, n = r.choice(sorted(g)), r.choice(ACTS), n + 1
        if act == "remove":
            after = {j: i for j, i in g.items() if j != k}
        else:
            if act == "text":
                i = copy.deepcopy(g[k])
                i.text = i.text.rstrip(".") + f" and {r.choice(WORDS)}."
            elif act == "reason":
                i = copy.deepcopy(g[k])
                i.unrealized_reason = None if i.unrealized_reason else f"It waits for the {r.choice(WORDS)}."
            elif act == "relations":
                i = made(k, g[k].kind, g, n)
            else:
                kind = r.choice(KINDS)
                k = f"{PREFIX[h.KIND_TIER[kind]]}-{n:03d}"
                i = made(k, kind, g, n)
            if not i:
                continue
            after = g | {k: i}
        new = [f for f in blocks(after) if f not in held]
        if new and act != "remove":
            tally["held back"] += 1
            continue
        assert all(any(s in repr(f.detail) for s in STANDS) for f in new), new
        related = lambda x: set(ns["relatives"](x[k])) if k in x else set()
        seeds = {k} | (related(g) ^ related(after))
        reach, now = reached(seeds, [g, after]), said(after)
        others = g.keys() & after.keys() - {k}
        ended = {j for j in others if context(j, after) != read[j]}
        moved = {j for j in others if now[j] != before[j]}
        tally.update({"changes": 1, act: 1, "items reached": len(reach), "reviews ended": len(ended),
                      "MISSED": bool((ended | moved) - reach)})
        for j in (ended | moved) - reach:
            missed[act, (g.get(k) or after[k]).kind, g[j].kind, "review" if j in ended else "status",
                   str(sorted(d for _, d in now[j] ^ before[j]))] += 1
print(dict(tally))
for what, n in missed.most_common():
    print(n, *what)
