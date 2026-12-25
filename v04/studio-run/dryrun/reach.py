"""How far a change reaches, on the test project of the ideation thread (a shop of 116 items), under several texts of the implementation.

    python3 dryrun/reach.py CANON TEXT [TEXT ...]     CANON is a commit that holds v04/archive/2026-12-25-d55-simulation.py, a TEXT a file

The project comes from that script, with its list of the model items that each story-map and UX item truly relies on (`RELY`). Four system
requirements are added, because the project has none and one of the texts on trial changes what they do. For every item the script asks
the specification for its review context. A change of an item ends the reviews of all items whose context holds it. Nothing is run
beyond that: no dice, no models and no order of events."""
import collections, concurrent.futures, contextlib, hashlib, io, json, os, pathlib, statistics, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
SIMULATION, HARNESS = "v04/archive/2026-12-25-d55-simulation.py", "v04/archive/2026-12-25-d54-fixtures.py"
DESIGN = [("SYS-040", ["SYS-010", "DOM-009"], "The Ordering service shall check the paid state in the transaction that changes a line."),
          ("SYS-041", ["SYS-014", "DOM-033"], "The Billing service shall compare a payment and a total in the smallest unit of the currency."),
          ("SYS-042", ["SYS-012", "DOM-024"], "The Catalog service shall publish a discontinued product within one second."),
          ("SYS-043", ["SYS-020", "PRD-006"], "The Shop API shall answer a refund within two seconds.")]


def git(canon, path):
    return subprocess.run(["git", "show", f"{canon}:{path}"], cwd=HERE, capture_output=True, text=True, check=True).stdout


def project(folder, text, design, keep):
    """The simulation's own project on a text. `keep` is the seed that decides which half of the fine links stands (None: all of them).
    A fine link names something below an aggregate. The links to contexts and aggregates always stand."""
    os.environ |= {"HARNESS": str(folder / "harness.py"), "TEXT": str(text)}
    code = (folder / "simulation.py").read_text(encoding="utf-8").split("# ====================================================================================== 4.")[0]
    ns = {"__name__": "simulation", "__file__": str(folder / "simulation.py")}
    exec(compile(code, "simulation.py", "exec"), ns)
    if design:
        ns["ITEMS"].extend((k, "system_requirement", ps, t, None, {}) for k, ps, t in DESIGN)
        ns["KIND"].update({k: "system_requirement" for k, _, _ in DESIGN})
    truth = {k: list(v) for k, v in ns["RELY"].items()}
    if keep is not None:
        whole = ("bounded_context", "aggregate")
        for k, ms in ns["RELY"].items():
            ns["RELY"][k] = [m for m in ms if ns["KIND"][m] in whole or int(hashlib.sha256(f"{keep} {k} {m}".encode()).hexdigest(), 16) % 2]
    sim = ns["Sim"]("D55 the canon as written")
    e = sim.fresh()
    e.write(*[sim.item(e, row) for row in ns["ITEMS"]])
    assert not sim.graph_findings(e), [str(f) for f in sim.graph_findings(e)][:3]
    return e, truth


def measure(folder, text, design, keep):
    e, truth = project(folder, text, design, keep)
    ns = e.ns
    g = ns["live_graph"]()
    holds = {x.id: sorted(r.id for r in ns["context"](x).items) for x in ns["active"]() if x.lifecycle == "current"}
    return {"holds": holds, "truth": truth, "kind": {k: i.kind for k, i in g.items()}, "parents": {k: sorted(set(i.derives_from) & g.keys()) for k, i in g.items()},
            "relatives": {k: sorted(set(ns["relatives"](i)) & g.keys()) for k, i in g.items()}}


def down(edges, k):
    "The item and everything that reaches it over the edges."
    out, todo = {k}, [k]
    while todo:
        j = todo.pop()
        for i, up in edges.items():
            if j in up and i not in out:
                out.add(i)
                todo.append(i)
    return out


def main(canon, texts):
    folder = pathlib.Path("/tmp/reach") / canon
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "simulation.py").write_text(git(canon, SIMULATION), encoding="utf-8")
    (folder / "harness.py").write_text(git(canon, HARNESS), encoding="utf-8")
    jobs = [(t, design, keep) for t in texts for design, keep in [(False, None), (True, None)] + [(True, s) for s in range(5)]]

    def run(job):
        p = subprocess.run([sys.executable, __file__, "--one", str(folder), job[0], json.dumps(job[1:])], capture_output=True, text=True)
        if p.returncode:
            raise SystemExit(f"{job}: {p.stderr[-1500:]}")
        return json.loads(p.stdout.strip().splitlines()[-1])
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        got = dict(zip(jobs, pool.map(run, jobs)))
    for design in (False, True):
        print(f"\n### {'With four system requirements' if design else 'The project as it is'}\n")
        print("Reviews that end when one item changes, the item itself included, as median and maximum. After the slash: the same without the items that"
              " derive from the changed one or rely on it.\n")
        tiers = {"INT": "Intent, no terms", "PRD": "Requirements", "DOM": "Domain", "USM": "Story map", "UX": "UX", "SYS": "System design"}
        print("| Text | " + " | ".join(tiers.values()) + " | One gap on a requirement: one child rewritten | The same, all below rewritten | Items in a context |\n|" + "---|" * (len(tiers) + 4))
        for t in texts:
            m = got[t, design, None]
            reach = {x: {y for y, held in m["holds"].items() if x in held} for x in m["holds"]}
            cells = []
            for pre in tiers:
                xs = [x for x in reach if x.startswith(pre) and m["kind"][x] != "term"]
                all_, rest = [len(reach[x]) for x in xs], [len(reach[x] - down(m["relatives"], x)) for x in xs]
                cells.append(f"{statistics.median(all_):g}, {max(all_)} / {statistics.median(rest):g}, {max(rest)}")
            kids = [k for k, ps in m["parents"].items() if m["kind"][k] in ("epic", "bounded_context") and any(p.startswith("PRD") for p in ps)]
            deep = [len(set().union(*(reach[j] for j in down(m["parents"], k)))) for k in kids]
            sizes = [len(v) for v in m["holds"].values()]
            print(f"| {pathlib.Path(t).stem} | {' | '.join(cells)} | {statistics.median([len(reach[k]) for k in kids]):g}, {max(len(reach[k]) for k in kids)} | "
                  f"{statistics.median(deep):g}, {max(deep)} | {statistics.mean(sizes):.1f}, {max(sizes)} |")
    print("\n### Wrong items caught\n\nEvery change of a model item, and the items that truly rely on it.\n")
    print("The last column but one counts a pair as well where the review of a third item ends and that reviewer reads both.\n")
    print("| Text | All links stated | Half of the fine links left out, five draws | The same, in front of some reviewer | Items that a lesser text loses in the draws |\n|---|---|---|---|---|")
    first = {}
    for t in texts:
        row, shown = [], []
        for keep in (None, *range(5)):
            m = got[t, True, keep]
            pairs = {(k, x) for k, ms in m["truth"].items() for x in ms}
            both = [set(h) for h in m["holds"].values()]
            shown.append(sum(any(x in h and k in h for h in both) for k, x in pairs))
            row.append((len({(k, x) for k, x in pairs if x in m["holds"][k]}), len(pairs), {(k, x) for k, x in pairs if x in m["holds"][k]}))
        lost = [sorted(first[n][2] - r[2]) for n, r in enumerate(row)] if first else [[]] * 6
        first = first or dict(enumerate(row))
        print(f"| {pathlib.Path(t).stem} | {row[0][0]} of {row[0][1]} | {', '.join(str(r[0]) for r in row[1:])} of {row[0][1]} | "
              f"{', '.join(map(str, shown[1:]))} | "
              f"{'; '.join(', '.join(f'{k} on {x}' for k, x in l) or 'none' for l in lost[1:])} |")
    (folder / "reach.json").write_text(json.dumps({str(k): v for k, v in got.items()}), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1] == "--one":
        with contextlib.redirect_stdout(io.StringIO()):
            out = measure(pathlib.Path(sys.argv[2]), sys.argv[3], *json.loads(sys.argv[4]))
        print(json.dumps(out))
    else:
        main(sys.argv[1], [str(pathlib.Path(t).resolve()) for t in sys.argv[2:]])
