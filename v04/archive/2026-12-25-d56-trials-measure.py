"""D56 trials, measured on the test project of `2026-12-25-d55-simulation.py`.

    TEXT={implementation text} OUT={dir} python3 -B v04/archive/2026-12-25-d56-trials-measure.py design
    TEXT={implementation text} OUT={dir} python3 -B v04/archive/2026-12-25-d56-trials-measure.py one
    TEXT={implementation text} OUT={dir} python3 -B v04/archive/2026-12-25-d56-trials-measure.py omit
    TEXT={implementation text} OUT={dir} python3 -B v04/archive/2026-12-25-d56-trials-measure.py delivery

The first script measures C1 to C10 on any text given as TEXT, and `2026-12-25-d55-simulation-extra.py omit D55 {share}
{seed}` the same with links left out. The D55 project holds no system requirement, and a trial about system
requirements shows little there. So:

design: the same project with five system requirements more, each on a component and on the contract item it serves.
They were written before any run of a trial. C1 to C10 run again, and three changes of the design follow: the text of
a component, the text of one of the requirements, and one more requirement.

one: the first project with a single one of the five, each in turn and none, under two changes: C1 (the text of an
invariant) and C11 (the text of a component).

omit: the second script's question about forgotten links, on the project with the five: none, a quarter and half of
the fine links left out, the last two with three draws each.

delivery: the first project with code, tests and signatures for the model, everything reviewed. One submission then
changes one of three code files and nothing else, and a second one changes that file and its test file.

Results go to $OUT (default ./d55-out) as JSON. The results of 2026-12-25 are in
`2026-12-25-d56-trials-results.json` and, for D57, in `2026-12-25-d57-trials-results.json`.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIRST = open(os.path.join(HERE, "2026-12-25-d55-simulation.py"), encoding="utf-8").read()
EXTRA = open(os.path.join(HERE, "2026-12-25-d55-simulation-extra.py"), encoding="utf-8").read()
SYSTEM = [
 ("SYS-040", "system_requirement", ["SYS-010", "DOM-006"], "If an order already holds its last line, then the ordering service shall answer with the limit.", None, {}),
 ("SYS-041", "system_requirement", ["SYS-012", "DOM-021"], "When a price changes, the catalog service shall keep the former price for a year.", None, {}),
 ("SYS-042", "system_requirement", ["SYS-014", "DOM-033"], "When a payment arrives, the billing service shall compare it with the total before it charges.", None, {}),
 ("SYS-043", "system_requirement", ["SYS-020", "PRD-003"], "When a buyer asks for past orders, the shop API shall answer in pages of 20.", None, {}),
 ("SYS-044", "system_requirement", ["SYS-032", "UX-007"], "While the address service is away, the address form shall accept a typed address.", None, {}),
]
MORE = '''
scenario("C11 a component is described anew", change("SYS-010", "Holds the ordering rules and announces every placed order."))
scenario("C12 a system requirement changes its meaning",
         change("SYS-040", "If an order already holds its last line, then the ordering service shall drop the oldest line."), must=["DOM-006"])
scenario("C13 one more system requirement arrives",
         lambda e: [e.add("SYS-045", "system_requirement", ["SYS-010", "DOM-009"], "While an order is paid, the ordering service shall refuse every command on its lines.").id])
'''


def once(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:70])
    return s.replace(old, new)


def design():
    s = once(FIRST, "\n]\n\n# The model items each", ",\n".join([""] + [" " + repr(i) for i in SYSTEM]).replace(",", "", 1) + "\n]\n\n# The model items each")
    s = once(s, "\n# ---------------------------------------------------------------- a handoff that delivers one story\n", MORE)
    s = once(s, 'name.split()[0] + ".json"', '"design.json"')
    s = once(s, "r = dict(ended=len(ended),", "r = dict(ended=len(ended), ids=sorted(ended),")
    sys.argv = [sys.argv[0], "D55"]
    exec(compile(s, "design", "exec"), {"__name__": "__main__", "__file__": os.path.join(HERE, "2026-12-25-d55-simulation.py")})


def extra():
    "The names of the second script: the test project, `built`, `again` and `Sim`."
    space = {"__name__": "extra", "__file__": os.path.join(HERE, "2026-12-25-d55-simulation-extra.py")}
    exec(compile(EXTRA, "extra", "exec"), space)
    return space


def written(space, out, to):
    os.makedirs(space["OUT"], exist_ok=True)
    json.dump(out, open(os.path.join(space["OUT"], to + ".json"), "w"), indent=1)
    print(json.dumps(out))


def one():
    space = extra()
    items, out = list(space["ITEMS"]), {}
    changes = {"C1": ("DOM-006", "The order shall hold at most 20 lines."),
               "C11": ("SYS-010", "Holds the ordering rules and announces every placed order.")}
    for row in [None] + SYSTEM:
        space["ITEMS"][:] = items + [row] * bool(row)
        sim = space["Sim"]([n for n in space["VARIANTS"] if n.startswith("D55")][0])
        base, r = space["built"](sim), {}
        for label, (k, text) in changes.items():
            e = space["again"](sim, base)
            e.change(k, text)
            r[label] = len(sim.unreviewed(e) - {k})
        out[row[0] + " on " + " and ".join(row[2]) if row else "none"] = r
    written(space, out, "one")


def omit():
    space = extra()
    space["ITEMS"].extend(SYSTEM)
    written(space, [space["omit"]("D55", share, seed) for share, seeds in ((0.0, 1), (0.25, 3), (0.5, 3))
                    for seed in range(1, seeds + 1)], "omit")


def delivery():
    space = extra()
    KIND, SIGNATURES = space["KIND"], space["SIGNATURES"]
    sim = space["Sim"]([n for n in space["VARIANTS"] if n.startswith("D55")][0])
    e = space["built"](sim); ns = e.ns; g = ns["live_graph"]()
    declared = [ns["sig"](f"{m}::{KIND[k]}::{k[4:]}::{n}", f"src/{m}/lib.rs", s, [k])
                for k, (m, sigs) in SIGNATURES.items() for n, s in enumerate(sigs)]
    of = {"DOM-00": "ordering", "DOM-01": "ordering", "DOM-02": "catalog", "DOM-03": "billing"}
    ears = [k for k, i in g.items() if ns["is_ears"](i)]
    def module(k):
        "The file whose code a test of the item exercises: that of the first model item it depends on or is."
        for m in [k] + list(g[k].depends_on):
            if m[:6] in of: return of[m[:6]]
        return "ordering"
    files = {f"src/{m}/lib.rs": "h1" for m in ("ordering", "catalog", "billing")}
    tests = {f"src/{m}/tests/all.rs": [(k, [f"src/{m}/lib.rs"], [f"ears:{k}"] + [f"negative:{k}"] * bool(ns["ears"](g[k])[1]))
                                       for k in ears if module(k) == m] for m in ("ordering", "catalog", "billing")}
    e.submit(files, tests=tests, declared=declared)
    e.reconcile(reviews=[e.reply(ns["ref"](x)) for x in ns["active"]()
                         if x.lifecycle == "current" and not ns["latest_review"](x)])
    assert not sim.unreviewed(e)
    out = dict(ears=len(ears), tests={p: len(ts) for p, ts in tests.items()}, deliveries={})
    base = space["copy"].deepcopy(e.dump())
    for m in ("ordering", "catalog", "billing"):
        for label, more in (("code", {}), ("code and tests", {f"src/{m}/tests/all.rs": "t2"})):
            o = sim.fresh(); o.__dict__.update(space["copy"].deepcopy(base))
            o.submit({f"src/{m}/lib.rs": "h2"} | more, tests={f"src/{m}/tests/all.rs": tests[f"src/{m}/tests/all.rs"]} if more else None)
            ended = sim.unreviewed(o)
            by = {}
            for k in ended: by[space["tier"](k)] = by.get(space["tier"](k), 0) + 1
            out["deliveries"][f"{m}: {label}"] = dict(ended=len(ended), by_tier=by)
    written(space, out, "delivery")


{"design": design, "one": one, "omit": omit, "delivery": delivery}[sys.argv[1]]()
