"""D57 trials: one change followed to its end, on the test project with five system requirements.

    TEXT={implementation text} OUT={dir} python3 -B v04/archive/2026-12-25-d57-direct-review-waves.py
    TEXT={implementation text} OUT={dir} python3 -B v04/archive/2026-12-25-d57-direct-review-waves.py {share} {seed}
    TEXT={implementation text} OUT={dir} python3 -B v04/archive/2026-12-25-d57-direct-review-waves.py each
    TEXT={implementation text} python3 -B v04/archive/2026-12-25-d57-direct-review-waves.py term
    TEXT={implementation text} python3 -B v04/archive/2026-12-25-d57-direct-review-waves.py pass
    OUT={dir} python3 -B v04/archive/2026-12-25-d57-direct-review-waves.py sum

The project and the thirteen changes are those of `2026-12-25-d56-trials-measure.py design`. That script counts the
reviews one change ends at once. A text that ends fewer reviews at once may only put the others off, so this one goes
on: every review the change ended runs again and agrees, and each item the change made wrong (the `must` list of the
scenario) is revised once its own review has run again, as its reviewer would ask. The revisions end reviews in turn,
and so on until every review stands.

For each change the results hold, beside the counts of the first script:

    waves             rounds of reviews until all stand
    runs              reviews that ran in all, the changed items' own among them
    caught_in_waves   wrong items whose own review ran again in some wave
    read              wrong items that some review that ran again had in its pack
    never             wrong items that no review that ran again had as its target or in its pack
    pack_items        items in the packs of all those reviews, the common ones among them
    pack_bytes        bytes of the item texts in those packs

With a share and a seed, authors forget links, as in `2026-12-25-d55-simulation-extra.py omit`: that share of the
true links from criteria and interactions to invariants, entities and value objects is left out, drawn with the seed.

each: every item of the project in turn changes its meaning, on a copy of the reviewed project. Counted: the reviews of
other items that end at once. This is how far one change reaches, item by item, and so how many reviews one answer
to a dissent or a gap can set off.

term: on the standard project of the harness, a term changes its meaning. Its word stands in no item, in a
requirement that has an epic below it, in the intent constraint that binds every item below intent, or in the
definition of a second term whose word the requirement uses. Printed: the reviews of other items that end.

pass: on the standard project with its model, every item in turn is rewritten by a human and accepted, through the
real pass of I9. Printed: the reviews the pass asks for beside the live items left without a review that counts. The
two sets must be equal, or a review would end that nothing asks for again.

sum: the totals of every result file in $OUT, as one table in summary.json.

Results go to $OUT (default ./d55-out) as waves.json, waves-{share}-{seed}.json or each.json.
"""
import importlib.util, json, os, random, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def harness():
    path, text = os.path.join(HERE, "2026-12-25-d54-fixtures.py"), os.environ["TEXT"]
    spec = importlib.util.spec_from_file_location("fixtures", path)
    h = importlib.util.module_from_spec(spec)
    argv, sys.argv = sys.argv, [path, text]
    try:
        spec.loader.exec_module(h)
    finally:
        sys.argv = argv
    return h, open(text, encoding="utf-8").read()


def asks():
    h, source = harness()
    e = h.project(source)
    h._modelled(e)
    equal, total = 0, 0
    for k in sorted(e.ns["live_graph"]()):
        e = h.project(source)
        h._modelled(e)
        h._review_all(e)
        ns = e.ns
        old = h.View(*e.store[(k, ns["current"](k).revision)])
        rest = {f: getattr(old, f) for f, _ in ns["item"]._spec
                if f not in ("id", "aliases", "kind", "title", "text", "derives_from")}
        e.files[k] = e.item(k, old.kind, old.derives_from, (old.text or "A thing").rstrip(".") + " anew.", **rest)
        c = h.full_pass(e, decisions=[e.decision("accept", [k])])
        asked = {q.subjects[0].ref for q in c.requests if q.kind == "review"}
        due = {x.id for x in ns["active"]() if x.lifecycle == "current" and not ns["latest_review"](x)}
        total, equal = total + 1, equal + (asked == due)
        print(f"{k}: asked {len(asked)}, without a review {len(due)}" + (
            "" if asked == due else f", asked only {sorted(asked - due)}, unasked {sorted(due - asked)}"))
    print(f"{equal} of {total} items: the pass asks for exactly the reviews that ended")


def term():
    h, source = harness()
    for place in ("no item", "a requirement", "the intent constraint", "a term the requirement uses"):
        e, k, text = h.project(source), "INT-004", "What names a living person, and the pictures of one."
        if place == "the intent constraint":
            e.add("INT-003", "constraint", text="Personal data stays on the device.", constraint_type="limit")
        if place in ("a requirement", "a term the requirement uses"):
            e.add("PRD-001", "functional_requirement", ["INT-001"], "The system shall store personal data of contacts.")
        e.add("INT-004", "term", text="What names a living person.", words=["personal data"])
        if place == "a term the requirement uses":
            e.add("INT-005", "term", text="A human being alive today.", words=["living person"])
            k, text = "INT-005", "A human being, alive or dead."
        lost = h._lost(e, lambda: e.change(k, text)) - {k}
        print(f"the word stands in {place}: {len(lost)} reviews of other items end {sorted(lost)}")


def totals():
    out, table = os.environ.get("OUT", "d55-out"), {}
    for name in sorted(os.listdir(out)):
        if not (name.startswith("waves") and name.endswith(".json")):
            continue
        sc = json.load(open(os.path.join(out, name)))["scenarios"].values()
        row = table.setdefault(name[5:-5].strip("-").rsplit("-", 1)[0] if name != "waves.json" else "0", dict(
            draws=0, wrong=0, ended_at_once=0, runs=0, most_waves=0, pack_items=0, pack_bytes=0,
            caught_at_once=0, caught_in_waves=0, read=0, never=[], own_review_never_ran=[]))
        row["draws"] += 1
        row["most_waves"] = max([row["most_waves"]] + [v["waves"] for v in sc])
        for field, get in (("wrong", lambda v: len(v["must"])), ("ended_at_once", lambda v: v["ended"]),
                           ("runs", lambda v: v["runs"]), ("pack_items", lambda v: v["pack_items"]),
                           ("pack_bytes", lambda v: v["pack_bytes"]), ("caught_at_once", lambda v: len(v["caught"])),
                           ("caught_in_waves", lambda v: len(v["caught_in_waves"])), ("read", lambda v: len(v["read"]))):
            row[field] += sum(get(v) for v in sc)
        row["never"].append(sorted(k for v in sc for k in v["never"]))
        row["own_review_never_ran"].append(sorted(set(k for v in sc for k in set(v["must"]) - set(v["caught_in_waves"]))))
    if os.path.exists(os.path.join(out, "each.json")):
        table["each"] = json.load(open(os.path.join(out, "each.json")))["summary"]
    if os.path.exists(os.path.join(out, "waves.json")):
        table["runs_by_change"] = {k: v["runs"] for k, v in json.load(open(os.path.join(out, "waves.json")))["scenarios"].items()}
        table["ended_by_change"] = {k: v["ended"] for k, v in json.load(open(os.path.join(out, "waves.json")))["scenarios"].items()}
    json.dump(table, open(os.path.join(out, "summary.json"), "w"), indent=1)
    print(json.dumps(table, indent=1))


if sys.argv[1:] in (["sum"], ["term"], ["pass"]):
    {"sum": totals, "term": term, "pass": asks}[sys.argv[1]]()
    sys.exit(0)

MEASURE = open(os.path.join(HERE, "2026-12-25-d56-trials-measure.py"), encoding="utf-8").read()
space = {"__name__": "measure", "__file__": os.path.join(HERE, "2026-12-25-d56-trials-measure.py")}
exec(compile(MEASURE[:MEASURE.rindex('{"design": design')], "measure", "exec"), space)
once, FIRST, SYSTEM, MORE = space["once"], space["FIRST"], space["SYSTEM"], space["MORE"]

WAVES = '''
    wrong, fixed, seen, read, runs, waves, items, size = set(must), set(), set(), set(), 0, 0, 0, 0
    while True:
        due = sim.unreviewed(e)
        if not due: break
        waves += 1; runs += len(due); seen |= due
        for k in due:
            p = review_pack(e, k)
            read |= wrong & set(p["ids"]); items += len(p["ids"]); size += p["bytes"]
        for x in list(ns["active"]()):
            if x.lifecycle == "current" and not ns["latest_review"](x):
                e.review(ns["ref"](x))
        for k in sorted(wrong & seen - fixed):
            e.change(k, ns["live_graph"]()[k].text.rstrip(".") + " anew."); fixed.add(k)
    r.update(waves=waves, runs=runs, caught_in_waves=sorted(wrong & seen), read=sorted(read),
             never=sorted(wrong - seen - read), pack_items=items, pack_bytes=size)
    out["scenarios"][label] = r
    return e
'''



def each():
    ex = space["extra"]()
    ex["ITEMS"][:] = list(ex["ITEMS"]) + SYSTEM
    sim = ex["Sim"]([n for n in ex["VARIANTS"] if n.startswith("D55")][0])
    base, reach = ex["built"](sim), {}
    for row in ex["ITEMS"]:
        k, e = row[0], ex["again"](sim, base)
        e.change(k, (e.ns["live_graph"]()[k].text or "A thing").rstrip(".") + " anew.")
        reach[k] = len(sim.unreviewed(e) - {k})
    tiers = {}
    for k, n in reach.items():
        tiers.setdefault(ex["tier"](k), []).append(n)
    summary = {t: dict(items=len(v), mean=round(statistics.mean(v), 1), median=statistics.median(v), max=max(v))
               for t, v in tiers.items()}
    summary["all"] = dict(items=len(reach), mean=round(statistics.mean(reach.values()), 1),
                          median=statistics.median(reach.values()), max=max(reach.values()))
    os.makedirs(ex["OUT"], exist_ok=True)
    json.dump(dict(summary=summary, reach=reach), open(os.path.join(ex["OUT"], "each.json"), "w"), indent=1)
    print(json.dumps(summary))


if sys.argv[1:] == ["each"]:
    each()
    sys.exit(0)

s = once(FIRST, "\n]\n\n# The model items each", ",\n".join([""] + [" " + repr(i) for i in SYSTEM]).replace(",", "", 1) + "\n]\n\n# The model items each")
s = once(s, "\n# ---------------------------------------------------------------- a handoff that delivers one story\n", MORE)
FORGET = '''sim = Sim(name)
links = [(k, m) for k, ms in RELY.items() if KIND[k] in (AC, ACT) for m in ms if KIND[m] in (INV, ENT, VO)]
gone = set(random.Random(SEED).sample(links, round(SHARE * len(links))))
sim.edges = lambda k: ([], [m for m in RELY.get(k, []) if (k, m) not in gone])
'''
share, seed = (float(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) == 3 else (0.0, 0)
to = "waves.json" if not share else f"waves-{sys.argv[1]}-{seed}.json"
s = once(s, 'name.split()[0] + ".json"', repr(to))
s = once(s, "sim = Sim(name)\n", FORGET)
for call in ('out["handoff_story"] = handoff(["USM-002"])\n',
             'out["handoff_story_criteria"] = handoff(["USM-002", "USM-003", "USM-004", "USM-005"])\n',
             'out["handoff_story_criteria_context"] = handoff(["USM-002", "USM-003", "USM-004", "USM-005", "DOM-001", "DOM-020"])\n'):
    s = once(s, call, "")
s = once(s, "r = dict(ended=len(ended),", "r = dict(ended=len(ended), ids=sorted(ended),")
s = once(s, '\n    out["scenarios"][label] = r\n    return e\n', WAVES)
sys.argv = [sys.argv[0], "D55"]
exec(compile(s, "waves", "exec"), {"__name__": "__main__", "__file__": os.path.join(HERE, "2026-12-25-d55-simulation.py"),
                                    "random": random, "SHARE": share, "SEED": seed})
