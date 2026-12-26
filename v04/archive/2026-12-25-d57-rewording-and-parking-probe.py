"""D56 note, sections 9 and 10: when a human's rewording takes force, and what a parked item still asks.

Usage, from the repository root:

    python3 v04/archive/2026-12-25-d57-rewording-and-parking-probe.py {implementation} [{harness}]

Part 1 runs on any text. A human rewords an aggregate of the standard project, in two orders: the review comes
before the accept, or the edit and the accept arrive together. An independent reviewer either confirms that the
meaning is unchanged or says that it changed. Printed: whether the revision is editorial, and how many reviews of
other items ended.

Part 2 runs where the text has the field `unrealized_reason` (the parking trial of `2026-12-25-d57-trials.py`,
with the harness copy that script writes as the second argument). A requirement with an epic, stories, a
criterion, a screen, a model and a design below it states why it is not realized yet, and later withdraws the
reason. Printed: the status of every item and what is asked, before, while and after, and the reviews that ended.
"""
import importlib.util
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def harness(text, path=None):
    path = pathlib.Path(path) if path else HERE / "2026-12-25-d54-fixtures.py"
    spec = importlib.util.spec_from_file_location("fixtures", path)
    module = importlib.util.module_from_spec(spec)
    argv, sys.argv = sys.argv, [str(path), text]
    try:
        spec.loader.exec_module(module)
    finally:
        sys.argv = argv
    return module


def main(text, path=None):
    h = harness(text, path)
    source = pathlib.Path(text).read_text(encoding="utf-8")

    def fresh():
        "The standard project with its model, every item reviewed, the real pass from here on."
        e = h.project(source)
        h._modelled(e)
        h._review_all(e)
        h.use_pass(e)
        h.full_pass(e, changed=[x.id for x in e.ns["active"]()])
        return e

    def reviewed(e):
        ns = e.ns
        return {x.id for x in ns["active"]() if x.lifecycle == "current" and ns["latest_review"](x)}

    print("1. A human rewords the aggregate DOM-002 and accepts the edit")
    for same in (True, False):
        for first in (True, False):
            e = fresh()
            ns = e.ns
            before = reviewed(e)
            e.files["DOM-002"] = e.item("DOM-002", "aggregate", ["DOM-001"], "Changed as a single unit.")
            if first:
                h.full_pass(e)
                t = e.edit("DOM-002")
                h.full_pass(e, replies=[(e.reply(t, True, same), [])], decisions=[e.decision("accept", ["DOM-002"])])
                waited = "the review came first"
            else:
                h.full_pass(e, decisions=[e.decision("accept", ["DOM-002"])])
                held = ns["pending"]("DOM-002")
                waited = "the revision waited for its review" if held else "the revision took force at once"
                t = ns["ref"](held[0]) if held else h._now(e, "DOM-002")
                h.full_pass(e, replies=[(e.reply(t, True, same), [])])
            x = ns["current"]("DOM-002")
            ended = sorted(before - reviewed(e) - {"DOM-002"})
            print(f"   reviewer: the meaning is {'unchanged' if same else 'changed'}; {waited}: "
                  f"editorial {ns['editorial'](x)}, reviews of other items ended: {len(ended)}")

    if "unrealized_reason" not in source:
        return
    print("2. The requirement PRD-001 states why it is not realized yet, and later withdraws the reason")

    def board(e, tag):
        ns = e.ns
        by, asks = {}, {}
        for x in ns["active"]():
            if x.lifecycle == "current":
                by.setdefault(x.status, []).append(x.id)
                kinds = sorted({q.kind for q in ns["requests_for"](x)})
                if kinds:
                    asks[x.id] = kinds
        print(f"   {tag}: ok {len(by.get('ok', []))}, unverified {len(by.get('unverified', []))} "
              f"{sorted(by.get('unverified', []))}, drift {len(by.get('drift', []))}; "
              f"{sum(map(len, asks.values()))} requests of {len(asks)} items")

    def edit(e, item):
        ns = e.ns
        before = reviewed(e)
        e.files[item.id] = item
        h.full_pass(e)
        t = e.edit(item.id)
        h.full_pass(e, replies=[(e.reply(t, True, True), [])], decisions=[e.decision("accept", [item.id])])
        assert ns["ref"](ns["current"](item.id)) == t and ns["editorial"](ns["current"](item.id))
        print(f"      reviews of other items ended: {len(before - reviewed(e) - {item.id})}")

    requirement = ("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts.")
    e = fresh()
    board(e, "as it stands, nothing built")
    edit(e, e.item(*requirement, unrealized_reason="Storage waits for the second release."))
    board(e, "with the reason")
    try:
        e.submit({"src/a/lib.rs": "1"}, tests={}, expect="accept")
        print("      a hot-fix to the code below it, with no test: accepted")
    except AssertionError:
        print("      a hot-fix to the code below it, with no test: refused")
    e = fresh()
    edit(e, e.item(*requirement, unrealized_reason="Storage waits for the second release."))
    edit(e, e.item(*requirement))
    board(e, "the reason withdrawn")
    e = fresh()
    ns = e.ns
    story = e.item("USM-010", "story", ["USM-001"], "A user exports a contact.", unrealized_reason="Export waits.")
    u, _ = e.generate("derive", "usm", [h._now(e, "USM-001")], [story])
    h.full_pass(e, replies=[(e.reply(u.outputs[0]), [])])
    x = ns["state"](u.outputs[0])
    print(f"   an agent derives a new story that states a reason, and a review agrees: "
          f"{'takes force under the upstream accept' if x.lifecycle == 'current' else 'waits for a direct accept'}")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
