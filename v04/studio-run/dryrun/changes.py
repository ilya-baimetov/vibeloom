"""The six changes and six faults of the protocol, each on its own copy of a finished dry run.

    python3 dryrun/changes.py FOLDER OUT [LABEL ...]      runs them, four at a time, and writes OUT/LABEL.md"""
import concurrent.futures, os, pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import engine                                                       # noqa: E402

ALL = ["C2", "C1", "C4", "C5", "C6", "C3", "F1", "F2", "F3", "F4", "F5", "F6"]


def change(root, label):
    "One change or fault, up to the point where nothing is owed or a human would have to repair it."
    import events, sheet
    from human import human
    from loop import Loop
    loop = Loop(root)
    pj, say = loop.pj, lambda t: print(f"-- {t}", flush=True)

    def write(name, old, new):
        path = pj.root / "spec" / name
        text = path.read_text(encoding="utf-8")
        assert re.search(old, text, re.S), (name, old)
        path.write_text(re.sub(old, new, text, count=1, flags=re.S), encoding="utf-8")

    def edited(accept=True):
        said = events.edit(loop, label)
        say(said)
        if accept:                          # the review comes first: only then can a rewording count as editorial (M5)
            say(str(loop.review(pending=True)))
            ids = said.split(": ")[1].split(";")[0].split()
            say(events.decide(loop, [{"action": "accept", "targets": [k], "reason": "This is what I want."} for k in ids]))

    def settle():
        for _ in range(30):
            why = loop.advance(60)
            say(why[:300])
            if not why.startswith("waits"):
                return
            human(loop)
    code = lambda p: (pj.root / p).read_text(encoding="utf-8")
    tested = sorted(p.stem for p in (pj.root / "src/core/tests").glob("*.rs") if p.stem != "mod")
    first = r"(## PRD-001.*?```\n\n)[^\n]+"
    if label == "C1":
        write("prd.md", first, r"\1When a person opens the shelf, the system shall show the newest work first.")
        edited()
        settle()
    elif label == "C2":
        write("prd.md", first, r"\1When a person opens the very same thing, the system shall show that thing.")
        edited()
        settle()
    elif label == "C3":
        write("usm.md", r"\Z", "\n## USM-090 \u2014 A fourth story\n\n```yaml\nkind: story\nderives_from: [USM-001, PRD-001]\ndepends_on: [DOM-002]\n```\n\nA person sorts the shelf by hand.\n")
        edited()
        settle()
    elif label == "C4":
        say(events.hotfix(loop, "The first work is shown although it is gone.", label=label))
        settle()
    elif label == "C5":
        say(events.hotfix(loop, "The first work is shown although it is gone.", label=label))
        say(events.upward(loop, "prd", ["PRD-001"], "A rejected hot-fix shows that PRD-001 is wrong for a work that is gone. Revise PRD-001."))
        settle()
    elif label == "C6":
        write("prd.md", r"## PRD-002.*?(?=\n## |\Z)", "")
        edited()
        settle()
    elif label == "F1":
        write("prd.md", first, r"\1The system should perhaps show the newest work.")
        edited(accept=False)
    elif label == "F2":
        write("domain.md", r"(## DOM-003.*?derives_from: )\[[^\]]*\]", r"\1[DOM-077]")
        edited(accept=False)
    elif label == "F3":
        name = tested[0]                    # one item can have a test in several components, and all of them go
        homes = sorted(p.parent.relative_to(pj.root).as_posix() + "/" for p in pj.root.glob(f"src/*/tests/{name}.rs"))
        say(events.hotfix(loop, files={h + name + ".rs": None for h in homes} | {h + "mod.rs": code(h + "mod.rs").replace(f"mod {name};\n", "") for h in homes}, label=label))
    elif label == "F4":
        say(events.hotfix(loop, files={"src/core/mod.rs": code("src/core/mod.rs").replace("holds(id: &str)", "holds(id: &str, _strict: Option<bool>)")} | {
            p: re.sub(r"holds\((\"[^\"]+\")\)", r"holds(\1, None)", code(p)) for p in (f"src/core/tests/{n}.rs" for n in tested)}, label=label))
    elif label == "F5":
        write("ux.md", r"(## UX-002.*?```\n\n)([^\n]+)", r"\1When a person selects the shelf, the system shall hide the rule of the shelf.")
        edited(accept=False)
        say(str(loop.review(pending=True)))
    elif label == "F6":
        path = f"src/core/tests/{tested[0]}.rs"
        say(events.hotfix(loop, files={path: re.sub(r"assert!\(.*?\);", "", code(path), count=1)}, label=label))
    elif label == "D1":                     # not in the protocol: a component is described anew
        write("system.md", r"(## SYS-002.*?```\n\n)([^\n]+)", r"\1It holds the rules of the shelf and nothing else.")
        edited()
        settle()
    s = sheet.sheet(root, label)
    print(sheet.words(s), flush=True)


def one(src, out, label):
    d = out / label
    shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(src, d, ignore=shutil.ignore_patterns("target", "work"))
    env = os.environ | {"PATH": f"{HERE / 'bin'}:{os.environ['PATH']}", "STANDIN_FAULTS": {"C2": "meaning=0,dissent=0,gap=0", "F5": "dissent=100", "D1": "dissent=0,gap=0"}.get(
        label, "dissent=3,gap=0")}
    p = subprocess.run([sys.executable, __file__, "--one", str(d), label], env=env, capture_output=True, text=True)
    (out / f"{label}.md").write_text(p.stdout + (f"\nFAILED\n{p.stderr[-3000:]}" if p.returncode else ""), encoding="utf-8")
    print(label, "failed" if p.returncode else "done", flush=True)


if __name__ == "__main__":
    engine.pinned()
    if sys.argv[1] == "--one":
        change(sys.argv[2], sys.argv[3])
    else:
        src, out = map(pathlib.Path, sys.argv[1:3])
        out.mkdir(parents=True, exist_ok=True)
        with concurrent.futures.ThreadPoolExecutor(4) as pool:
            list(pool.map(lambda l: one(src, out, l), sys.argv[3:] or ALL))
