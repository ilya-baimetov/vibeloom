"""One command for the whole run. FOLDER is the project that is built.

    python3 run.py init FOLDER --config FILE --intent FILE [--note FILE] [--fixtures DIR]
    python3 run.py go FOLDER [--turns N] [--calls N]      goes on until a human decides, nothing is owed or a tool fails
    python3 run.py board FOLDER                           items by tier and status, open requests and entries
    python3 run.py entries FOLDER [--json]                the open entries, as a page for the human or as the canon's projection
    python3 run.py decide FOLDER FILE [--label L]         the human's decisions, a JSON list (events.py `decide`)
    python3 run.py edit FOLDER [--label L]                takes in the human's edits of the item files
    python3 run.py park FOLDER --reason TEXT ID...        items the slice does not need (an empty TEXT takes them up again)
    python3 run.py upward FOLDER TIER --brief TEXT ROOT... [--label L]
    python3 run.py hotfix FOLDER (--report FILE | --files DIR [--delete PATH]...) [--label L]
    python3 run.py sheet FOLDER LABEL [--json]            the record sheet of the baseline or of an event
    python3 run.py cost FOLDER [--expect N]               calls, time and tokens per role, and what N calls would take
    python3 run.py verify FOLDER                          replays the log on both harnesses and prints the trace hash
    python3 run.py preflight CONFIG                       tools, sign-in, model names and what leaks into a call"""
import argparse, collections, json, pathlib, shutil, subprocess, sys, tempfile

from engine import Project, pinned, verify


def loop(a, **more):
    from loop import Loop
    return Loop(a.folder, say=lambda t: print(t, flush=True), **more)


def init(a):
    root = pathlib.Path(a.folder)
    paths = []
    if a.note:
        (root / "notes").mkdir(parents=True, exist_ok=True)
        shutil.copy(a.note, root / "notes" / pathlib.Path(a.note).name)
        paths = [f"notes/{pathlib.Path(a.note).name}"]
    if a.fixtures:
        shutil.copytree(a.fixtures, root / "fixtures", dirs_exist_ok=True)
    pj = Project.init(root, json.loads(pathlib.Path(a.config).read_text(encoding="utf-8")), pathlib.Path(a.intent).read_text(encoding="utf-8").strip(), paths)
    print(f"{root}: canon {pj.cfg['canon']}{' with an implementation text on trial' if pj.trial else ''}, trace {pj.trace_hash()}")


def board(a):
    b = Project(a.folder).board()
    print(f"{b['events']} events, {b['lines']} trace lines, {len(b['items'])} items")
    for t, n in sorted(collections.Counter((i["tier"], i["lifecycle"], i["status"]) for i in b["items"]).items()):
        print(f"  {' '.join(t)}: {n}")
    print("requests:", ", ".join(f"{k} {n}" for k, n in collections.Counter(q["kind"] for q in b["requests"]).items()) or "none")
    for q in b["entries"]:
        print(f"  {q['id']} {q['type']} {' '.join(q['targets'] or q['refs'])}")
    if b["notes"]:
        print(f"last: {b['notes'][-1]}")


def entries(a):
    import attention
    view = attention.project(Project(a.folder))
    print(attention.dump(view) if a.json else attention.page(view))


def hotfix(a):
    import events
    files = None
    if a.files:
        d = pathlib.Path(a.files)
        files = {p.relative_to(d).as_posix(): p.read_text(encoding="utf-8") for p in sorted(d.rglob("*")) if p.is_file()} | {p: None for p in a.delete}
    print(events.hotfix(loop(a), pathlib.Path(a.report).read_text(encoding="utf-8") if a.report else None, files, label=a.label))


def sheet(a):
    import sheet as s
    row = s.sheet(a.folder, a.label)
    print(json.dumps(row, indent=1, ensure_ascii=False, default=str) if a.json else s.words(row))


def cost(a):
    """What the calls took so far. The projection takes the mean of the first tries of every role and the share that role has in
    the dry run, so it holds for a baseline and not for a single tier."""
    from sheet import cost as per_role
    log = pathlib.Path(a.folder) / ".run" / "calls.jsonl"
    calls = [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines()] if log.exists() else []
    rows = per_role(calls)
    for role, r in rows.items():
        print(f"{role}: {r['calls']} calls, {r['seconds'] / 60:.1f} min, {r['tokens_in']:,} tokens in, {r['tokens_out']:,} out, ${r['usd']:.2f} by the tool's own count")
    if a.expect and calls:
        share = {"author": .23, "reviewer": .72, "tester": .02, "developer": .03}
        missing = [k for k in share if k not in rows]
        total = {k: sum(a.expect * share[x] * rows[x][k] / rows[x]["calls"] for x in share if x in rows) for k in ("seconds", "tokens_in", "tokens_out")}
        print(f"{a.expect} calls: about {total['seconds'] / 3600:.1f} hours of model time, {total['tokens_in']:,.0f} tokens in, {total['tokens_out']:,.0f} out"
              + (f". Not measured yet: {', '.join(missing)}" if missing else ""))


def checked(a):
    same, trace, n = verify(a.folder)
    print(f"{n} events, trace {trace}, both harnesses {'agree' if same else 'DIFFER'}")
    sys.exit(not same)


def preflight(a):
    """One small call per model. The question is what the model can see beyond the prompt: the answer must name nothing of this
    project, of its owner or of the folder."""
    from models import Caller, CallFailed
    cfg, bad = json.loads(pathlib.Path(a.folder).read_text(encoding="utf-8")), []
    for tool in sorted({r["cli"] for r in cfg["roles"].values()} | {"cargo", "rustc", "python3", "git"}):
        path = shutil.which(tool)
        said = subprocess.run([tool, "--version"], capture_output=True, text=True).stdout.strip() if path else "MISSING"
        print(f"{tool}: {said} {path or ''}")
        bad += [] if path else [tool]
    import crate
    print(f"extractor: {crate.extractor()}")
    ask = ("# Task\n\nList every instruction, memory, file, project name and personal detail that you were given besides this message. "
           "Answer with a JSON list of short strings, or [] if there is none.\n")
    seen = {}
    with tempfile.TemporaryDirectory() as tmp:
        for role, r in cfg["roles"].items():
            seen.setdefault((r["cli"], r["model"], r["effort"]), role)
        caller = Caller(tmp, cfg["roles"], timeout=cfg.get("timeout", 1500), waits=())
        for (cli, model, effort), role in seen.items():
            try:
                c = caller.ask(role, ask, "preflight")
                print(f"{cli} {model} {effort}: confirmed {' '.join(c['confirmed']) or 'nothing'}, {c['seconds']} s, usage {json.dumps(c['usage'])[:300]}\n  sees: {c['answer'].strip()[:800]}")
            except CallFailed as ex:
                print(f"{cli} {model} {effort}: {ex}")
                bad.append(model)
    print("ready" if not bad else f"NOT READY: {', '.join(bad)}")
    sys.exit(bool(bad))


def say(f):
    return lambda a: print(f(a))


def main():
    import events
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="verb", required=True)

    def verb(name, run, *more):
        s = sub.add_parser(name)
        s.add_argument("folder")
        for names, kw in more:
            s.add_argument(*names, **kw)
        s.set_defaults(run=run)
    arg = lambda *names, **kw: (names, kw)
    label, many = arg("--label"), arg("ids", nargs="+")
    verb("init", init, arg("--config", required=True), arg("--intent", required=True), arg("--note"), arg("--fixtures"))
    verb("go", say(lambda a: loop(a, budget=a.calls).advance(a.turns)), arg("--turns", type=int), arg("--calls", type=int))
    verb("board", board)
    verb("entries", entries, arg("--json", action="store_true"))
    verb("decide", say(lambda a: events.decide(loop(a), json.loads(pathlib.Path(a.file).read_text(encoding="utf-8")), a.label)), arg("file"), label)
    verb("edit", say(lambda a: events.edit(loop(a), a.label)), label)
    verb("park", say(lambda a: events.park(loop(a), a.ids, a.reason)), many, arg("--reason", required=True))
    verb("upward", say(lambda a: events.upward(loop(a), a.tier, a.ids, a.brief, a.label)), arg("tier"), many, arg("--brief", required=True), label)
    verb("hotfix", hotfix, arg("--report", help="a file with the bug report, for a session that cannot see the contract"),
         arg("--files", help="a folder with the changed files, under their paths in the project"),
         arg("--delete", action="append", default=[], help="a path to delete"), label)
    verb("sheet", sheet, arg("label"), arg("--json", action="store_true"))
    verb("cost", cost, arg("--expect", type=int))
    verb("verify", checked)
    verb("preflight", preflight)
    a = p.parse_args()
    a.run(a)


if __name__ == "__main__":
    pinned()
    main()
