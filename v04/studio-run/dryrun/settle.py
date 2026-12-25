"""Does a project settle when its reviewers change their minds? A dry run whose stand-in reviewer throws the dice again whenever
anything in its message changed, and the count of the reviews that every event ended.

    python3 dryrun/settle.py OUT CANON[,CANON...] RATE[,RATE...] SEED[,SEED...] [--events N]     runs all combinations, four at a time

A CANON is a commit, or COMMIT+FILE for a trial text of the implementation that takes the place of the commit's.
A RATE such as 8/4 says that 8% of the reviews dissent and 4% name a gap. The rates are made up. They say nothing about real reviewers."""
import collections, concurrent.futures, itertools, json, os, pathlib, statistics, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import engine                                                       # noqa: E402


def standing(pj):
    "The current revisions whose last review still counts."
    with pj.still():
        return {(x.id, x.revision) for x in pj.ns["active"]() if x.lifecycle == "current" and pj.ns["latest_review"](x)}


def watch(rows):
    "From here on every event of a project adds a row with what it did to the reviews."
    step = engine.Project.step

    def watched(self, ev, n):
        before, had = standing(self), {x.id: x.revision for x in self.ns["active"]() if x.lifecycle == "current"}
        out = step(self, ev, n)
        now = {(x.id, x.revision) for x in self.ns["active"]() if x.lifecycle == "current"}
        subs = [w for w in self.e.work if w._name == "submission"]
        lost = sorted(k for k, _ in (before & now) - standing(self))
        rows.append({"t": ev["t"], "for": (ev.get("for") or "")[:60], "ended": len(lost), "lost": lost, "current": len(now),
                     "replaced": sum(r > had.get(k, r) for k, r in now), "of_current": sum(r["target"] in {f"{k}@{v}" for k, v in had.items()} for r in ev.get("reviews", [])), "accepted": ev["t"] == "submit" and subs[-1].verdict == "accept",
                     "reviews": len(ev.get("reviews", [])), "gaps": sum(bool(r["gap"]) for r in ev.get("reviews", [])),
                     "dissents": sum(not r["agrees"] for r in ev.get("reviews", [])), "decisions": len(ev.get("decisions", []))})
        return out
    engine.Project.step = watched


def one(root, canon, limit):
    from human import human
    from loop import Loop
    rows, (commit, _, trial) = [], canon.partition("+")
    watch(rows)
    cfg = json.loads((HERE / "config.json").read_text(encoding="utf-8")) | {"canon": commit}
    if os.environ.get("SETTLE_DESIGN"):         # each component also gets a requirement of its own
        cfg["build"].append({"each": "component", "kinds": ["system_requirement"], "tier": "system"})
        cfg["caps"]["system"] += 2
    engine.Project.init(root, cfg, "A person keeps a reading list and wants to see what to read next.",
                        trial=pathlib.Path(trial).read_text(encoding="utf-8") if trial else None)
    loop, why = Loop(root, say=lambda s: None), ""
    while len(loop.pj.events) < limit:
        why = loop.advance(1)
        if why.startswith("waits"):
            human(loop, 0)
        elif why != "the turns asked for are done":
            break
    first = next((n for n, r in enumerate(rows) if r["accepted"]), len(rows))
    b, later = loop.pj.board(), rows[first:]
    out = {"settled": why == "nothing is owed", "why": why[:200], "events": len(rows), "items": len(b["items"]), "calls": len(loop.caller.calls),
           "ended_per_delivery": [r["ended"] for r in rows if r["accepted"]], "decisions": sum(r["decisions"] for r in rows),
           "after_the_first_delivery": {k: sum(r[k] for r in later) for k in ("reviews", "dissents", "gaps", "decisions")},
           "statuses": collections.Counter(i["status"] for i in b["items"]), "entries": collections.Counter(q["type"] for q in b["entries"])}
    (pathlib.Path(root) / "rows.json").write_text(json.dumps(rows), encoding="utf-8")
    print(json.dumps(out | {"rounds": rounds(rows)}, default=str))


def rounds(rows):
    """What happened between one review of all current revisions and the next, after the first delivery: the gaps answered, the reviews
    that contract changes ended or made necessary, and those that a delivery ended."""
    out, now = [], None
    for r in rows:
        if r["of_current"] and r["t"] == "pass" and not r["for"]:
            if now:
                out.append(now | {"reviews_of_current": r["of_current"]})
            now = {"gaps_found": r["gaps"], "answers": 0, "by_contract": 0, "by_delivery": 0}
        elif now:
            now["answers"] += r["t"] == "generate" and r["for"].startswith("gap ")
            now["by_delivery" if r["t"] == "submit" else "by_contract"] += r["ended"] + r["replaced"]
    return out


def main(out, canons, rates, seeds, limit):
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)

    def run(job):
        canon, rate, seed = job
        name = f"{canon.replace(canon.partition('+')[2], pathlib.Path(canon).stem) if '+' in canon else canon}-{rate.replace('/', '-')}-{seed}"
        dissent, gap = rate.split("/")
        env = os.environ | {"PATH": f"{HERE / 'bin'}:{os.environ['PATH']}", "STANDIN_FICKLE": "1", "STANDIN_SEED": seed, "STANDIN_FAULTS": f"dissent={dissent},gap={gap}"}
        p = subprocess.run([sys.executable, __file__, "--one", str(out / name), canon, str(limit)], env=env, capture_output=True, text=True)
        said = json.loads(p.stdout.strip().splitlines()[-1]) if not p.returncode else {"failed": p.stderr[-1500:]}
        row = {"canon": canon, "rate": rate, "seed": seed} | said
        with (out / "rows.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")
        print(json.dumps(row)[:700], flush=True)
        return row
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(run, itertools.product(canons, rates, seeds)))
    print("\n| Canon | Dissent/gap % | Settled | Events | Reviews ended per accepted delivery | Decisions after the first delivery |\n|---|---|---|---|---|---|")
    for (canon, rate), some in itertools.groupby(rows, key=lambda r: (r["canon"], r["rate"])):
        some = [r for r in some if "failed" not in r]
        ended = [n for r in some for n in r["ended_per_delivery"][1:]]
        print(f"| {canon} | {rate} | {sum(r['settled'] for r in some)} of {len(some)} | {', '.join(str(r['events']) for r in some)} | "
              + (f"{min(ended)} to {max(ended)}, median {statistics.median(ended):g}, {len(ended)} deliveries" if ended else "no second delivery")
              + f" | {', '.join(str(r['after_the_first_delivery']['decisions']) for r in some)} |")


if __name__ == "__main__":
    engine.pinned()
    if sys.argv[1] == "--one":
        one(sys.argv[2], sys.argv[3], int(sys.argv[4]))
    else:
        limit = int(sys.argv[sys.argv.index("--events") + 1]) if "--events" in sys.argv else 160
        main(sys.argv[1], *(a.split(",") for a in sys.argv[2:5]), limit)
