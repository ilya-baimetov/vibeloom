"""The first calls to real models, before the freeze: a throwaway project on the settings of the run.

    python3 dryrun/pilot.py FOLDER --calls N            goes on until N new calls are made or nothing is owed, then prints the cost

It shows whether the tools answer, whether their answers can be decoded, and what a call costs in tokens and minutes. The
stand-in for the human accepts everything, so nothing here is evidence about the method. Call it again to go on. The contract is
kept to about 17 items. It has nothing to do with Studio, so no model meets the intent of the run before the freeze."""
import argparse, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
from engine import Project, pinned                                  # noqa: E402
from human import human                                             # noqa: E402
from loop import Loop                                               # noqa: E402

SEED = """A small garden club shares its tools. I keep the list. A member asks for a tool, and I want to see at once who has it and
since when. When a member brings a tool back, I note it, and the tool is free again. Nobody may take a tool that somebody else has.
It runs as one command on my laptop and keeps its list in one file."""
CAPS = {"prd": 3, "domain": 4, "usm": 4, "ux": 2, "system": 4}

pinned()
args = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
args.add_argument("folder")
args.add_argument("--calls", type=int, required=True)
args.add_argument("--config", default=str(HERE.parent / "inputs" / "config.json"))
a = args.parse_args()
if not (pathlib.Path(a.folder) / ".run" / "events.jsonl").exists():
    cfg = json.loads(pathlib.Path(a.config).read_text(encoding="utf-8"))
    Project.init(a.folder, cfg | {"caps": CAPS, "intent_brief": "Distil the seed into at most 5 intent items. Each says what the seed says and adds nothing."}, SEED)
loop = Loop(a.folder, budget=a.calls, say=lambda s: print(s, flush=True))
while (why := loop.advance()).startswith("waits"):
    human(loop)
print(f"== {why[:600]}")
rows = loop.caller.calls
for c in rows:
    print(f"{c['n']:3} {c['role']:9} {c['what'][:44]:44} {'ok ' if c['ok'] else 'BAD'} {c['seconds']:6.0f} s, prompt {c['prompt_chars']:6}, answer {c['answer_chars']:6}"
          + (f", {c['error'][:160]}" if c["error"] else ""))
