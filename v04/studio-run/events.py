"""What enters the project from outside the loop: a human's edits and decisions, and code work that has no handoff.

A hot-fix session (role `hotfixer`) sees the bug report and the code and nothing of the contract. A planted change takes the
same way into the project with files the operator wrote. Both end in a submission without a handoff, which the
specification judges (canon, M7 and I8). What a rejected fix shows about the contract goes up as a proposal (`upward`)."""
import json, pathlib, re, shutil

import crate, forms
from engine import Malformed

FIX = """# Bug report

%(report)s

# Answer

You fix this bug in the code below. You know nothing about the project beyond this message. Change as little as you can. Keep the public functions and types as they are unless the bug is in them.

Answer with the complete text of every file you change:

=== FILE src/module/mod.rs
(the file)
=== END

Write no test files and no `Cargo.lock`, and nothing outside the file blocks."""


def edit(loop, label=None):
    "Take the human's edits of the item files into the project. Each becomes a pending revision of human origin."
    edits = loop.pj.read_edits()
    if not edits:
        return "the item files hold no edit"
    out = loop.pj.do({"t": "pass", "edits": edits, "label": label})
    return f"{len(edits)} edit(s): {' '.join(sorted(edits))}; promoted {len(out['promoted'])}"


def park(loop, ids, reason):
    """Items the slice does not need. The human states in the item why it is not realized yet (canon, M4 `coverage`): neither the
    item nor what hangs from parked items alone owes a realization, a plan entry or a test. The statement is an edit, with its
    review and the human's accept. An empty reason takes it back. A text without that rule gets a note, and the loop derives
    nothing from the item."""
    pj = loop.pj
    if "unrealized" not in pj.ns:
        pj.do({"t": "note", "park" if reason else "unpark": list(ids), "text": reason})
    else:
        if pj.read_edits():
            return "the item files hold an open edit: take it in or undo it first"
        view = pj.files_view()
        pj.do({"t": "pass", "edits": {k: {f: v for f, v in view[k].items() if f != "unrealized_reason"} | ({"unrealized_reason": reason} if reason else {}) for k in ids}})
        loop.review(pending=True)
        decide(loop, [{"action": "accept", "targets": [k], "reason": reason or "It is realized now."} for k in ids])
    return f"{'parked' if reason else 'taken up again'}: {' '.join(ids)}"


def decide(loop, rows, label=None):
    """The human's decisions. A row: action, reason, and `entry` (ATT ID) or `targets` (a bare ID names the human's own edit).
    `redirect` lists the items to revisit. A batch decides a revision once. Where a revision has a dispute among its open
    entries, the decision goes through that one, because an accept there also upholds the revision (canon, M6)."""
    rows = [{"entry" if k == "entry_id" else k: v for k, v in r.items()} for r in rows]       # Studio's own form says `entry_id`
    for r in rows:                              # a slip of the hand is no event of the project
        if not (r.get("entry") or r.get("targets")) or not r.get("action") or not (r.get("reason") or "").strip() \
                or r.keys() - {"entry", "targets", "action", "reason", "redirect", "by"}:
            raise SystemExit(f"nothing is recorded, a decision needs `entry` or `targets`, `action` and `reason`: {json.dumps(r, ensure_ascii=False)}")
    out = loop.pj.do({"t": "pass", "decisions": rows, "label": label})
    return f"{len(rows)} decision(s); promoted {' '.join(out['promoted']) or 'nothing'}" + (
        "; THE SPECIFICATION REFUSED THE BATCH" if out["refused_decisions"] else "")


def hotfix(loop, report=None, files=None, by="hotfixer", tester="tester", label=None):
    "A submission without a handoff: from a session that sees only the code, or with files that are given (None deletes)."
    pj, calls = loop.pj, []
    work = pj.dir / "work" / "hotfix"
    crate.copy_tree(pj.root, work)
    if files is None:
        code = {p.relative_to(work).as_posix(): p.read_text(encoding="utf-8") for p in sorted(work.rglob("*"))
                if p.is_file() and p.name != "Cargo.lock" and "/tests/" not in p.as_posix() and not p.name.endswith(".md") and "fixtures" not in p.parts}
        files, calls = loop.caller.ask_until("hotfixer", "\n".join([forms.in_place("Code", code), FIX % {"report": report.strip()} + "\n"]), "hot-fix",
                                             lambda text: forms.read_files(text, lambda p: p in code or p.startswith("src/") and "/tests/" not in p)[0])
    for p, text in files.items():
        if text is None:
            (work / p).unlink()
        else:
            (work / p).parent.mkdir(parents=True, exist_ok=True)
            (work / p).write_text(text, encoding="utf-8")
    r, scan = loop.cfg["roles"], crate.report(work, pj.dir / "target")
    who = lambda k: [r[k]["model"], r[k]["family"]]
    ev = {"t": "submit", "under": None, "by": who(by), "tester": who(tester), "planner": who("author"), "declared": None, "label": label,
          "log": [report] if report else [], "calls": calls, "changed": sorted(files), "built": scan["built"], "violated": scan.get("violated"),
          "scan": {k: scan[k] for k in ("files", "tests", "extracted", "plans", "results", "ci_evidence")}}
    ev["answers"] = pj.answers_for(ev)
    out = pj.do(ev)
    if out["verdict"] == "accept":
        crate.bring_back(work, pj.root)
    return f"submission {out['work']}: {out['verdict'] or 'awaits evidence'}; {'; '.join(out['findings'])}"


def upward(loop, tier, roots, brief, label=None):
    "A proposal of the author to change items of a tier, because of what a lower tier has shown."
    roots = [loop.pj.name(loop.pj.ns["ref"](loop.pj.state(r))) for r in roots]
    out = loop.pj.do({"t": "generate", "task": "upward", "tier": tier, "roots": roots, "answers": [], "brief": brief, "label": label})
    return loop.pj.notes[-1].split(": ", 1)[1] if out["ok"] else f"failed: {out['reason']}"
