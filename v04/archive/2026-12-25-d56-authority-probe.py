"""D56, section 8: which agent-written revisions take force without a direct accept.

Usage, from the repository root:

    python3 v04/archive/2026-12-25-d56-authority-probe.py {implementation}

It builds eleven small situations on the standard project of the harness, lets an independent review agree
with each revision an agent wrote, runs the real pass, and prints for each revision whether it took force
under an upstream accept or waits for a direct one. Run it on the canon and on a trial text of
`2026-12-25-d56-trials.py` to see the two side by side.

Restated for D60, where a human's rewording takes force with its review: the edits a human makes here change the
meaning, and a review says so before the accept. The harness beside it runs the text of its own day: use the
commit of an earlier text to run the probe on that text.
"""
import importlib.util
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def harness(text):
    spec = importlib.util.spec_from_file_location("fixtures", HERE / "2026-12-25-d54-fixtures.py")
    module = importlib.util.module_from_spec(spec)
    argv, sys.argv = sys.argv, [str(HERE / "2026-12-25-d54-fixtures.py"), text]
    try:
        spec.loader.exec_module(module)
    finally:
        sys.argv = argv
    return module


def main(text):
    h = harness(text)
    source = pathlib.Path(text).read_text(encoding="utf-8")

    def fresh(mode="pm", model=False, prepare=None):
        "The standard project, every item reviewed, the real pass from here on."
        e = h.project(source)
        if model:
            h._modelled(e)
        if prepare:
            prepare(e)
        h._review_all(e)
        h.use_pass(e)
        e.reconcile(mode=mode)
        return e

    def accept(e, id, item):
        "A human rewrites or removes an item and accepts the edit, once a review found the meaning changed."
        e.files[id] = item
        h.full_pass(e)
        said = [(e.reply(e.edit(id), True, None if item is None else False), [])]
        h.full_pass(e, replies=said, decisions=[e.decision("accept", [id])])
        assert e.ns["revision_view"](e.ns["current"](id)).removed if item is None else (
            e.ns["revision_view"](e.ns["current"](id)).text == item.text), "the edit took force"

    def reviewed(e, refs):
        "Independent reviews agree with every pending revision, and passes run until nothing moves."
        ns = e.ns
        for _ in range(3):
            replies = [e.reply(t, True, None if ns["state"](t).base is None else False, note="fits")
                       for t in refs if ns["state"](t).lifecycle == "pending"
                       and ns["latest_review"](ns["state"](t)) is None]
            h.full_pass(e, replies=[(r, []) for r in replies])
            if not replies:
                break

    def outcome(e, refs):
        ns, out = e.ns, []
        for t in refs:
            x = ns["state"](t)
            new = "new item" if x.base is None else "removal" if ns["revision_view"](x).removed else "rewrite"
            took = f"takes force under {x.approved_by}" if x.lifecycle == "current" else "waits for a direct accept"
            out.append(f"{x.id} ({new}, {x.origin}): {took}")
        return "; ".join(out)

    def report(label, e, refs, note=None):
        reviewed(e, refs)
        print(f"{label}\n    {outcome(e, refs)}" + (f"\n    ({note()})" if note else ""))

    rule = lambda e: e.item("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold at least two addresses.")
    criterion = lambda e: e.item("USM-003", "acceptance_criterion", ["USM-002"],
                                 "When a user saves two addresses, the system shall confirm it.", depends_on=["DOM-003"])

    for mode in ("pm", "vibe"):
        e = fresh(mode)
        u, _ = e.generate("derive", "usm", [h._now(e, "USM-001")],
                          [e.item("USM-new", "story", ["USM-001"], "A user exports a contact.")])
        report(f"A new story under an accepted epic, mode {mode}", e, u.outputs)

    e = fresh()
    accept(e, "PRD-001", e.item("PRD-001", "functional_requirement", ["INT-001"],
                                "The system shall store contacts and their notes."))
    u, _ = e.generate("derive", "usm", [h._now(e, "PRD-001")], [
        e.item("USM-001", "epic", ["PRD-001"], "Keeping contacts and notes."),
        e.item("USM-new", "epic", ["PRD-001"], "Keeping notes.")])
    report("A requirement changes its meaning: its epic is rewritten and a second epic is new", e, u.outputs)

    e = fresh()
    u, _ = e.generate("derive", "usm", [h._now(e, "USM-001")],
                      [e.item("USM-002", "story", ["USM-001"], "A user saves a contact twice.")])
    report("Nothing changed upstream: an agent derives a story again from its epic, with another meaning", e, u.outputs)

    for task in ("repair", "derive"):
        e = fresh(model=True)
        accept(e, "DOM-003", rule(e))
        root, why = (h._now(e, "USM-003"), {"reason": "the rule changed"}) if task == "repair" else (h._now(e, "USM-002"), {})
        u, _ = e.generate(task, "usm", [root], [criterion(e)], **why)
        by = e.ns["current"]("DOM-003").approved_by, e.ns["current"]("USM-002").approved_by
        report(f"An invariant changes its meaning: the criterion that depends on it is rewritten by a {task}", e, u.outputs,
               lambda: f"the invariant's change was accepted in {by[0]}, the story in {by[1]}")

    e = fresh(model=True)
    accept(e, "DOM-003", rule(e))
    h._review_all(e)
    u, _ = e.generate("repair", "usm", [h._now(e, "USM-003")], [criterion(e)], reason="on second thought")
    report("The same, after a fresh review agreed with the criterion as it stood against the new rule", e, u.outputs)

    e = fresh(model=True)
    e.files["DOM-003"] = e.item("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold one address or more.")
    h.full_pass(e)
    h.full_pass(e, replies=[(e.reply(e.edit("DOM-003"), True, True), [])], decisions=[e.decision("accept", ["DOM-003"])])
    assert e.ns["editorial"](e.ns["current"]("DOM-003")), "the rewording is editorial"
    u, _ = e.generate("repair", "usm", [h._now(e, "USM-003")], [criterion(e)], reason="reworded")
    report("The invariant is only reworded: an agent rewrites the criterion all the same", e, u.outputs)

    e = fresh(prepare=lambda e: e.add("USM-001", "epic", ["PRD-001", "PRD-002"], "Keeping and exporting contacts."))
    accept(e, "PRD-002", None)
    u, _ = e.generate("repair", "usm", [h._now(e, "USM-001")],
                      [e.item("USM-001", "epic", ["PRD-001"], "Keeping and exporting contacts.")], reason="the requirement is gone")
    report("An epic of two requirements loses one: a repair drops the lost parent", e, u.outputs)

    e = fresh(prepare=lambda e: e.add("DOM-009", "bounded_context", ["PRD-002"], "Exports."))
    accept(e, "PRD-002", None)
    u, _ = e.generate("derive", "domain", [h._now(e, "PRD-002")],
                      [e.item("DOM-009", "bounded_context", ["PRD-002"], "Exports.", removed=True)])
    report("A requirement is removed: a derivation removes the bounded context that hung from it alone", e, u.outputs)

    e = fresh(model=True)
    ns = e.ns
    accept(e, "DOM-003", rule(e))
    x = ns["current"]("USM-003")
    e.replies[:] = ["alternative"]
    h.full_pass(e, replies=[(e.reply(ns["ref"](x), False, None, note="one address no longer suffices"), [])])
    asked = [q.id for q in ns["outstanding"]() if q.kind == "repair" and q.subjects[0].ref == "USM-003"]
    entries = lambda: sorted(q.type for q in ns["entries"]() if ns["entry_open"](q))
    before = entries()
    e.drafts.append(e.result([criterion(e)], reason="follow the rule"))
    u = ns["generate"]("round", "usm", [ns["ref"](x)], asked)
    report("The same change, as the pass runs it: the review dissents and the round offers an alternative", e, u.outputs,
           lambda: f"open entries after the dissent: {before}; after the alternative's review: {entries()}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
