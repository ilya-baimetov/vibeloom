"""What a handoff governs, answers for and holds when the stories of the dry-run project are delivered one after another.

    python3 dryrun/stories.py OUT CANON[,CANON...] [--more N] [--all] [--renew]

A CANON is a commit, or COMMIT+FILE for a trial text of the implementation. The project of `dry.py` is built with one delivery per
story. `--more N` lets the human add N further stories, each delivered on its own. `--all` serves everything owed in one delivery.
`--renew` runs the accepted tests again without a model where evidence ended and the statements stayed as they were."""
import json, os, pathlib, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import engine                                                       # noqa: E402


def proven(pj):
    "The statements that need a test, and those with evidence that still counts."
    ns = pj.ns
    with pj.still():
        g, a = ns["live_graph"](), ns["accepted"]()
        due = [i for i in g.values() if ns["is_ears"](i) and not i.untestable_reason]
        return len(due), sum(ns["covered"](i, ns["linked"](i, g, a)) for i in due)


def one(root, canon, more, mode):
    import events
    from human import human
    from loop import Loop
    from settle import watch
    rows, seen, (commit, _, trial) = [], [], canon.partition("+")
    watch(rows)
    cfg = json.loads((HERE / "config.json").read_text(encoding="utf-8")) | {"canon": commit, "deliver": mode, "renew": "--renew" in sys.argv}
    if os.environ.get("SETTLE_DESIGN"):         # each component also gets a requirement of its own, as in `settle.py`
        cfg["build"].append({"each": "component", "kinds": ["system_requirement"], "tier": "system"})
        cfg["caps"]["system"] += 2
    engine.Project.init(root, cfg, "A person keeps a reading list and wants to see what to read next.",
                        trial=pathlib.Path(trial).read_text(encoding="utf-8") if trial else None)
    loop = Loop(root, say=lambda s: print(s, flush=True))
    pj, ns = loop.pj, loop.pj.ns
    step = engine.Project.step

    def watched(self, ev, n):
        out = step(self, ev, n)
        if ev["t"] == "submit":
            due, held = proven(pj)
            if not ev["under"]:
                seen.append({"for": ev["for"].split(" ")[0], "verdict": out["verdict"], "findings": out["findings"], "governs": [], "criteria": ev["for"].split(" ")[1:],
                             "pack": 0, "items": len(ns["live_graph"]()), "due": due, "proven": held, "ended": rows[-1]["ended"], "calls": len(loop.caller.calls)})
                return out
            h = ns["handoff_for"](ev["under"])
            p = h.pack
            parts = {k: sorted({t.id for t in getattr(p, k)}) for k in ("targets", "near", "common")}
            seen.append({"for": ev["for"].split(" on ")[0], "verdict": out["verdict"], "findings": out["findings"], "governs": [t.id for t in h.governing],
                         "criteria": sorted(h.criteria), "scope": sorted(h.write_scope), "pack": len(set().union(*parts.values())), "parts": {k: len(v) for k, v in parts.items()},
                         "items": len(ns["live_graph"]()), "due": due, "proven": held, "ended": rows[-1]["ended"], "calls": len(loop.caller.calls)})
        return out
    engine.Project.step = watched

    def settle():
        for _ in range(60):
            why = loop.advance(60)
            if not why.startswith("waits"):
                return why
            human(loop, 0)
    why = settle()
    for n in range(more):
        p = pj.root / "spec" / "usm.md"
        first = next(k for k in sorted(ns["live_graph"]()) if ns["live_graph"]()[k].kind == "aggregate")
        p.write_text(p.read_text(encoding="utf-8") + f"\n## USM-{n + 1}90 — Added story {n + 1}\n\n```yaml\nkind: story\nderives_from: [USM-001, PRD-001]\n"
                     f"depends_on: [{first}]\n```\n\nA person sorts the shelf in way {n + 1}.\n", encoding="utf-8")
        events.edit(loop)
        loop.review(pending=True)
        events.decide(loop, [{"action": "accept", "targets": [f"USM-{n + 1}90"], "reason": "A further story."}])
        why = settle()
    (pathlib.Path(root) / "stories.json").write_text(json.dumps({"why": why, "rows": seen}, indent=1), encoding="utf-8")
    return why, seen


if __name__ == "__main__":
    engine.pinned()
    os.environ["PATH"] = f"{HERE / 'bin'}:{os.environ['PATH']}"
    os.environ.setdefault("STANDIN_FAULTS", "dissent=0,gap=0")
    more = int(sys.argv[sys.argv.index("--more") + 1]) if "--more" in sys.argv else 0
    for canon in sys.argv[2].split(","):
        root = pathlib.Path(sys.argv[1]) / (canon.partition("+")[0] + ("+" + pathlib.Path(canon.partition("+")[2]).stem if "+" in canon else ""))
        shutil.rmtree(root, ignore_errors=True)
        why, seen = one(str(root), canon, more, True if "--all" in sys.argv else "story")
        print(f"\n{root.name}: {why}\n\n| Delivery | Verdict | Governs | Answers for | Reads, of items | Proven, of statements | Reviews ended |\n|---|---|---|---|---|---|---|")
        for n, r in enumerate(seen, 1):
            print(f"| {n}: {r['for'][:70]} | {r['verdict']} | {len(r['governs'])} | {len(r['criteria'])} | {r['pack']} of {r['items']} | {r['proven']} of {r['due']} | {r['ended']} |")
