"""What the review pack of a pending requirement shows of the requirements written beside it (register D61,
second set of findings from the paper's run).

    python3 -B v04/archive/2026-12-27-what-a-review-sees.py v04
"""
import importlib.util
import pathlib
import sys

HARNESS = pathlib.Path(__file__).with_name("2026-12-25-d54-fixtures.py")
spec = importlib.util.spec_from_file_location("fixtures", HARNESS)
fx = importlib.util.module_from_spec(spec)
sys.modules["fixtures"] = fx
spec.loader.exec_module(fx)


def shown(e, t):
    p = e.ns["review_pack"](e.ns["state"](t))
    return {k.id for k in p.common + p.near + p.targets}


def product(source):
    "Two requirements that say the same, drafted from one capability in one generation, then the second alone."
    e = fx.project(source)
    same = "The system shall write nothing but decisions."
    parent = fx.rev(e, "INT-001")
    e.review(parent)
    assert e.ns["latest_review"](e.ns["state"](parent))
    two = [e.item(k, "functional_requirement", ["INT-001"], same) for k in ("PRD-003", "PRD-004")]
    u, _ = e.generate("derive", "prd", [fx.rev(e, "INT-001")], two)
    assert u.outcome == "ok"
    print("  product tier, both pending: the review of PRD-003 is shown PRD-004:", "PRD-004" in shown(e, u.outputs[0]))
    print("  the sibling in force since before, PRD-001, is shown:", "PRD-001" in shown(e, u.outputs[0]))
    first, second = u.outputs
    e.promote(first, accept=True)
    live = "PRD-003" in e.ns["live_graph"]()
    print("  PRD-003 in force:", live, "- the review of PRD-004 is shown PRD-003:", "PRD-003" in shown(e, second))
    e.promote(second, accept=True)
    print("  both in force: the review of their parent INT-001 stands:",
          bool(e.ns["latest_review"](e.ns["state"](parent))),
          "- and its next review is shown both:", {"PRD-003", "PRD-004"} <= shown(e, parent))


def intent(source):
    "An intent requirement whose stated reason speaks of another one, both drafted from the seed."
    e = fx.project(source)
    two = [e.item("INT-004", "constraint", text="Only the attention view is built first.", constraint_type="limit"),
           e.item("INT-005", "capability", unrealized_reason="The attention view comes first.")]
    u, _ = e.generate("agent", "intent", [fx.rev(e, "INT-001")], two, reason="from the seed")
    assert u.outcome == "ok", u
    print("  intent tier, both pending: the review of INT-005 is shown INT-004:", "INT-004" in shown(e, u.outputs[1]))
    print("  fields of a review pack:", [k for k in vars(e.ns["review_pack"](e.ns["state"](u.outputs[1])))])


def code(source):
    "A screen whose code also realizes an interface of the system design, both in force."
    e = fx.project(source)
    sig = e.ns["sig"]("b::screen", "src/b/screen.rs", "pub fn screen()", ["UX-001", "SYS-003"])
    e.submit({"src/a/api.rs": "h1", "src/b/screen.rs": "h1"}, tests=fx.verifies("src/a/api.rs", "PRD-001"),
             declared=[sig])
    p = e.ns["review_pack"](e.ns["state"](fx.rev(e, "UX-001")))
    print("  the review of UX-001 is shown the declaration that names", [d.realizes for d in p.signatures])
    print("  requirements in its pack:", sorted(shown(e, fx.rev(e, "UX-001"))),
          "- SYS-003 is in force:", "SYS-003" in e.ns["live_graph"]())


if __name__ == "__main__":
    text = (pathlib.Path(sys.argv[1]) / "vibeloom-implementation.md").read_text(encoding="utf-8")
    for f in (product, intent, code):
        print(f.__doc__)
        f(text)
