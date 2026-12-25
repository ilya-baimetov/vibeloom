"""A dry run: a made-up project from its seed to accepted code, with stand-ins for the models and for the human.

    python3 dryrun/dry.py FOLDER [--turns N] [--reject PERCENT]"""
import argparse, collections, json, os, pathlib, sys, time

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
from engine import Project, pinned                                  # noqa: E402
from human import human                                             # noqa: E402
from loop import Loop                                               # noqa: E402

pinned()
args = argparse.ArgumentParser()
args.add_argument("folder")
args.add_argument("--turns", type=int, default=200)
args.add_argument("--reject", type=int, default=5)
args.add_argument("--no-code", action="store_true")
a = args.parse_args()
os.environ["PATH"] = f"{HERE / 'bin'}:{os.environ['PATH']}"
if not (pathlib.Path(a.folder) / ".run" / "events.jsonl").exists():
    cfg = json.loads((HERE / "config.json").read_text(encoding="utf-8"))
    if a.no_code:
        cfg["deliver"] = False
    Project.init(a.folder, cfg, "A person keeps a reading list and wants to see what to read next.")
clock = time.time()
loop = Loop(a.folder, say=lambda s: print(f"{time.time() - clock:6.1f}s {s}", flush=True))


for _ in range(a.turns):
    why = loop.advance(a.turns)
    print(f"{time.time() - clock:6.1f}s == {why[:300]}", flush=True)
    if not why.startswith("waits"):
        break
    human(loop, a.reject)
b = loop.pj.board()
print(json.dumps({"events": b["events"], "items": len(b["items"]), "by": collections.Counter(f"{i['tier']} {i['status']}" for i in b["items"]),
                  "requests": [(q["kind"], q["subjects"], q["detail"]) for q in b["requests"]][:0], "calls": len(loop.caller.calls),
                  "code": b["code"]}, indent=1, default=str)[:3000])
