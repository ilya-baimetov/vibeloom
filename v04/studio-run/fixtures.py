"""The fixture projects that Studio's slice reads, produced by running the specification.

    python3 fixtures.py COMMIT HARNESS [FOLDER]          writes inputs/fixtures/ (or FOLDER)

A small made-up contract about a club library goes through real passes until entries of all six types are open. The
answers of the models are scripted here. What stands in `attention.json` is the canon's `query attention` on that state."""
import json, pathlib, shutil, sys, tempfile

import attention, engine

HERE = pathlib.Path(__file__).resolve().parent
A, B = {"model": "model-a", "family": "family-a"}, {"model": "model-b", "family": "family-b"}


def item(id, kind, text, parents=(), title=None, **more):
    return {"id": id, "kind": kind, "text": text, "derives_from": list(parents)} | ({"title": title} if title else {}) | more


INTENT = [item("INT-loan", "term", "The lending of one book to one member until the day it is due.", title="Loan", words=["loan", "loans"]),
          item("INT-borrow", "capability", "A member borrows a book and knows when it is due.", title="Borrow a book"),
          item("INT-return", "capability", "A member returns a book, and a late return is noticed.", title="Return a book"),
          item("INT-limit", "constraint", "A member has at most three books at a time.", title="Three books", constraint_type="limit")]
PRODUCT = {"INT-002": [item("PRD-record", "functional_requirement", "When a member borrows a book, the system shall record the loan with the day it is due.",
                            ["INT-002"], "Record a loan")],
           "INT-003": [item("PRD-close", "functional_requirement", "When a member returns a book, the system shall close the loan.", ["INT-003"], "Close a loan")],
           "INT-004": [item("PRD-refuse", "product_constraint", "If a member has three open loans, then the system shall refuse a further one.",
                            ["INT-004"], "Refuse a fourth loan")]}


class Script:
    "Gives the scripted answers in their order, in place of the models."
    def __init__(self):
        self.drafts, self.rounds = [], []

    def draft(self, *_):
        items, reason = self.drafts.pop(0)
        return {"ok": True, "items": items, "reason": reason} | A

    def round(self, *_):
        return self.rounds.pop(0)


def build(root, canon, harness):
    say, config = Script(), {"canon": canon, "harness": harness, "mode": "pm", "max_rounds": 1, "families": [A["family"], B["family"]],
                             "runners": [["unit", "tests", "workspace"]]}
    engine.Project.init(root, config, "A club library lends its books to its members.")
    pj = engine.Project(root, oracle=say)

    def generate(task, tier, roots, items, reason=None, answers=()):
        say.drafts.append((items, reason))
        out = pj.do({"t": "generate", "task": task, "tier": tier, "roots": roots, "answers": list(answers)})
        assert out["ok"], out
        return out["outputs"]

    def review(target, agrees=True, note="It follows from its parents.", gap=None, same=None):
        pj.do({"t": "pass", "reviews": [{"target": target, "agrees": agrees, "same_meaning": same, "gap": gap, "note": note} | B]})

    def decide(action, entry_of, reason, **more):
        rows = [q for q in pj.open_entries() if entry_of(q)]
        assert rows, "no entry fits"
        out = pj.do({"t": "pass", "decisions": [{"action": action, "entry": q["id"], "reason": reason} | more for q in rows]})
        assert not out["refused_decisions"]

    def asked(id, kind):
        return [q.id for q in pj.ns["outstanding"]() if q.kind == kind and q.subjects[0].ref == id]
    # intent: accepted
    for t in generate("agent", "intent", [], INTENT, "The items say what the seed asks for."):
        review(t)
    decide("accept", lambda q: q["type"] == "proposal", "This is the library I run.")
    # product: accepted
    for root, items in PRODUCT.items():
        generate("derive", "prd", [f"{root}@1"], items)
    for id in ("PRD-001", "PRD-002", "PRD-003"):
        review(f"{id}@1")
    decide("accept", lambda q: q["type"] == "approval", "These three cover the first release.")
    # a gap that the next derivation did not close, in the eyes of one reviewer: a gap and a dispute on one item
    late = "A late return is noticed: no child says what happens then."
    review("INT-003@1", gap=late)
    generate("derive", "prd", ["INT-003@1"], [item("PRD-late", "functional_requirement", "When a member returns a book after the day it is due, the system shall "
                                                   "show how many days late it is.", ["INT-003"], "Show a late return")], answers=asked("INT-003", "realization"))
    review("PRD-004@1")
    if any(q["targets"] == ["PRD-004@1"] for q in pj.open_entries()):       # since D60 every new item of the tier waits for its accept
        decide("accept", lambda q: q["targets"] == ["PRD-004@1"], "The desk needs to see it.")
    kept = "The late return is shown and not kept, so nobody can notice it later."
    say.rounds.append({"kind": "review", "argument": "Showing the days is what the capability asks for.", "agrees": False, "same_meaning": None, "gap": kept,
                       "note": "Coverage: a return is noticed later only when something keeps it."} | B)
    review("INT-003@1", False, "Coverage: showing the days late once does not make a late return noticed.", gap=kept)
    # the first epic: waits for its approval and is disputed
    generate("derive", "usm", ["PRD-001@1", "PRD-002@1"], [item("USM-desk", "epic", "Members borrow, return and reserve books at the desk.", ["PRD-001", "PRD-002"],
                                                                "Lending at the desk")])
    say.rounds.append({"kind": "review", "argument": "Reserving belongs to lending at a desk.", "agrees": False, "same_meaning": None, "gap": None,
                       "note": "Faithful refinement: no requirement speaks of reserving a book."} | B)
    review("USM-001@1", False, "Faithful refinement: the epic lets members reserve books, and no requirement does.")
    # a bounded context whose decision the human put off
    generate("derive", "domain", ["PRD-001@1", "PRD-002@1", "PRD-003@1"], [item("DOM-lending", "bounded_context", "Books, members and the loans between them.",
                                                                                ["PRD-001", "PRD-002", "PRD-003"], "Lending")])
    review("DOM-001@1")
    decide("defer", lambda q: q["targets"] == ["DOM-001@1"], "After the story map is settled.")
    # a proposal from below
    generate("upward", "prd", ["PRD-003@1"], [item("PRD-003", "product_constraint", "If a member has three open loans or a late one, then the system shall refuse a "
                                                   "further one.", ["INT-004"], "Refuse a fourth loan")], "The desk already refuses members with a late loan.")
    review("PRD-003@2", note="The limit now also covers late loans.", same=False)
    # a human edit that was accepted and cannot take effect
    edit = pj.as_dict(pj.item_of(pj.ns["ref"](pj.state("PRD-001@1")))) | {"text": "Loans should be recorded with the day they are due."}
    pj.do({"t": "pass", "edits": {"PRD-001": edit}})
    pj.do({"t": "pass", "decisions": [{"action": "accept", "targets": ["PRD-001"], "reason": "Shorter."}]})
    # a problem report
    pj.do({"t": "pass", "reports": [{"reason": "The intent does not say who may change the limit of three books.", "refs": ["INT-004"]}]})
    return pj


README = """# Fixture projects

Each folder is what Studio finds on disk. `open` and `empty` were produced by running the canon's specification at commit
`%s` (`python3 fixtures.py`). The others are made from them by hand as named here.

| Folder | What it is |
|---|---|
| `open` | A project of a club library with %d open entries: %s |
| `empty` | A project that was just started. No entry is open |
| `damaged` | The project `open`, with `.vibeloom/attention.json` cut off in the middle |
| `missing` | A project folder without `.vibeloom/attention.json` |
| `no-project` | A folder with a text file and nothing of VibeLoom |
"""


def main(canon, harness, out):
    out = pathlib.Path(out)
    shutil.rmtree(out, ignore_errors=True)

    def put(name, pj):
        d = out / name
        (d / ".vibeloom").mkdir(parents=True)
        view = attention.project(pj)
        (d / ".vibeloom" / "attention.json").write_text(attention.dump(view), encoding="utf-8")
        config = {"schema": "0.4.0", "mode": pj.cfg["mode"], "max_rounds": pj.cfg["max_rounds"], "families": pj.cfg["families"],
                  "runners": [dict(zip(("id", "family", "scope"), r)) for r in pj.cfg["runners"]]}
        (d / ".vibeloom" / "config.json").write_text(json.dumps(config, indent=1) + "\n", encoding="utf-8")
        if (pj.root / "spec").is_dir() and any((pj.root / "spec").iterdir()):
            shutil.copytree(pj.root / "spec", d / "spec")
        return view
    with tempfile.TemporaryDirectory() as tmp:
        pj = build(f"{tmp}/open", canon, harness)
        view = put("open", pj)
        put("empty", engine.Project.init(f"{tmp}/empty", {k: v for k, v in pj.cfg.items() if not k.startswith("seed")}, "A club library lends its books to its members."))
    text = (out / "open" / ".vibeloom" / "attention.json").read_text(encoding="utf-8")
    shutil.copytree(out / "open", out / "damaged")
    (out / "damaged" / ".vibeloom" / "attention.json").write_text(text[:len(text) // 2], encoding="utf-8")
    shutil.copytree(out / "empty", out / "missing")
    (out / "missing" / ".vibeloom" / "attention.json").unlink()
    (out / "no-project").mkdir()
    (out / "no-project" / "notes.txt").write_text("Buy new shelves.\n", encoding="utf-8")
    rows = [f"`{q['id']}` {q['type']} on {', '.join(x['id'] for x in q['targets'] + q['refs']) or 'no item'}" for q in view["entries"]]
    (out / "README.md").write_text(README % (canon, len(rows), ", ".join(rows)), encoding="utf-8")
    assert {q["type"] for q in view["entries"]} == {"proposal", "approval", "held", "dispute", "gap", "report"}
    return view


if __name__ == "__main__":
    engine.pinned()
    view = main(*sys.argv[1:3], sys.argv[3] if len(sys.argv) > 3 else HERE / "inputs" / "fixtures")
    for q in view["entries"]:
        print(q["id"], q["type"], [f"{x['id']}@{x['revision']} {x['status']}" for x in q["targets"]], [x["id"] for x in q["refs"]], q["reasons"][:2],
              "deferred" if any(x["decision"] and x["decision"]["action"] == "defer" for x in q["targets"]) else "")
