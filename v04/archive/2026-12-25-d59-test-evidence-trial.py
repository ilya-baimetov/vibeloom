"""A trial on the canon of D59, not canon: a passing test rests on what its item says and what was run.

    python3 -B v04/archive/2026-12-25-d59-test-evidence-trial.py write v04/vibeloom-implementation.md {out} \
        [v04/vibeloom-methodology.md]
    python3 -B v04/archive/2026-12-25-d59-test-evidence-trial.py states {text} [{text} ...]

`write` puts the trial text of the implementation into {out}, and of the methodology when its path is given as a
third argument. `states` builds one small project per change on each text given and prints which test evidence stands
afterwards, for a product requirement, a criterion that depends on an invariant, the invariant, a criterion that
depends on the aggregate, an interaction, and a system requirement of a component and of the container.
Note: `2026-12-25-d59-test-evidence-trial.md`.

Today a passing outcome counts while the whole basis of its submission is the same (I7 `applicable`). The trial lets
it count while what its item says is the same (the item, the aggregate, screen, container or component it derives
from, the items it depends on and the terms these use, read from the check of the submission itself) and no accepted work has changed what the test ran (I7 `reaches`, the relation D58
gave a failure). A passing run then counts for the items its test names, whoever delivered it.

That last point holds on the canon, where every delivery answers for the items its tests name. Joined with
story-by-story delivery, only a delivery that answers for an item creates evidence for it, and a rerun by another
keeps what stood (note, section 5).
"""
import importlib.util
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

PASS = [(
    """def applicable(s,g,a):
    return same(s.basis,capture(ids_of(s.basis.items),g,a))

def linked(i,g,a):
    return [t for s in work().values() if s.verdict == "accept" and applicable(s,g,a)
            for t in s.tests if i.id in tags(t,"ears") and t in a.tests
            and any(r.test_id == t.id and r.outcome == "pass" for r in s.valid_runs)]
""",
    """def says(i,g):
    m = closure({i.id},lambda k: [p.id for p in g.values() if (p.kind == "term" and uses(g[k],p)) or (
        is_ears(g[k]) and (p.id in g[k].depends_on or p.id in g[k].derives_from
                           and p.kind in ("aggregate","screen","container","component")))])
    return [(g[k],[(p,uses(g[k],g[p])) for p in sorted(m) if g[p].kind == "term"]) for k in sorted(m)]

def shown(s,i,g):
    at = {k.id:k for k in next(c for c in lines() if c.id == s.change_id).checks[0].inputs}
    if i.id not in at or not equivalent(at[i.id],ref(i)): return False
    then = {k:revision_view(v) for k,v in at.items()}
    was,now = says(then[i.id],then),says(i,g)
    return len(was) == len(now) and all(equivalent(ref(a),ref(b)) and u == v for (a,u),(b,v) in zip(was,now))

def linked(i,g,a):
    code,held = code_snapshot([],[],[],[]),[]
    for s in work().values():
        if s.verdict != "accept": continue
        b = overlay(code,s)
        held = [t for t in held if not reaches(changed(code,b),t,g)]
        code = b
        mine = [t for t in s.tests if i.id in tags(t,"ears")
                and any(r.test_id == t.id and r.outcome == "pass" for r in s.valid_runs)]
        if mine and shown(s,i,g):
            held += mine
    return [t for t in held if t in a.tests and not reaches(changed(code,a),t,g)]
""",
)]


# The implementation's sentence above the functions
PROSE = [(
    "Evidence follows the whole submission basis. A failure follows less: its item and what was run. It counts where "
    "its own submission changed none of what was run, and it lasts until accepted work does or the item changes its "
    "meaning.",
    "A test's outcome follows its item and what was run. A pass counts for each item its test names while what the "
    "item says (`says`) stands as the check of its submission read it and no accepted work has reached the test "
    "(`reaches`). A failure counts where its own submission changed none of what was run, and it lasts until "
    "accepted work does or the item changes its meaning.",
)]

# The methodology, as it would read. Each pair applies to the canon of D59 and to the text of D60
METHODOLOGY = [(
    # M2, evidence inputs: which items a test's outcome compares
    "For a review these are the items it rests on, for other evidence the basis of its submission. |",
    "For a review these are the items it rests on, for a test's outcome the items that make up what its item says, "
    "as below. |",
), (
    # M2: a record explains. It ends a review that read it and no test
    "| Relevant decision records | Only the review’s own design justification may be added. |",
    "| Decision records relevant to a review | Only the review’s own design justification may be added. |",
), (
    # M2: the paragraph of D58, now for both outcomes
    "A confirmed failure rests on less: its item and what was run. A test runs its own file, the code it exercises "
    "and the code within the basis of the components that own that code. A runner runs the code under it that the "
    "basis of the failed submission owns. A failing outcome counts against accepted code where its submission changed "
    "none of this. It stays decisive until the item changes meaning or accepted work changes any of it.",
    "A test's outcome, passing or failing, rests on what its item says and on what was run. What an item says is its "
    "statement with what the statement refers to: the aggregate, screen, container or component it derives from, the "
    "items it depends on and the terms all these use. A dependency that is a statement brings what it says in turn. "
    "A test runs its own file, the code it exercises "
    "and the code within the basis of the components that own that code. A runner runs the code under it that the "
    "basis of the failed submission owns. A passing outcome counts for each item its test names until what that item "
    "says changes meaning or accepted work changes what was run. A failing outcome counts against accepted code where "
    "its submission changed none of what was run. It stays decisive until the item changes meaning or accepted work "
    "changes what was run.",
), (
    # M3: what a change of the model ends
    "A dependency belongs to the basis, so a change of meaning in a domain item ends the evidence of the items that "
    "depend on it and of everything below them (M2). Of the reviews it ends one step: the items that depend on it are "
    "reviewed again, and what lies below them stands until one of them is revised (M5).",
    "A dependency belongs to the basis and to what its dependent says, so a change of meaning in a domain item ends "
    "the test evidence of the statements that speak of it or depend on it (M2) and has the items that depend on it "
    "reviewed again. What lies below them stands until one of them is revised (M5).",
), (
    # M5, change classes: true of reviews since D59 and of tests with this rule
    "Children are re-derived. Evidence below becomes unverified.",
    "Children are re-derived. Evidence that rests on the item becomes unverified (M2).",
)]


def apply(text, pairs):
    for old, new in pairs:
        if text.count(old) != 1:
            raise SystemExit(f"expected one place, not {text.count(old)}, for: {old[:60]!r}")
        text = text.replace(old, new)
    return text


def write(source, out, methodology=None):
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    text = pathlib.Path(source).read_text(encoding="utf-8")
    (out / "test-evidence.md").write_text(apply(text, PASS + PROSE), encoding="utf-8")
    if methodology:
        text = pathlib.Path(methodology).read_text(encoding="utf-8")
        (out / "test-evidence-methodology.md").write_text(apply(text, METHODOLOGY), encoding="utf-8")


def states(paths):
    spec = importlib.util.spec_from_file_location("fixtures", HERE / "2026-12-25-d54-fixtures.py")
    fx = importlib.util.module_from_spec(spec)
    sys.modules["fixtures"] = fx
    spec.loader.exec_module(fx)
    code = "src/a/lib.rs"

    def build(text):
        e = fx.project(text)
        e.add("INT-004", "term", words=["contacts"])
        e.add("DOM-002", "aggregate", ["DOM-001"], "Changed as one unit.")
        e.add("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold at least one address.")
        e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves, the system shall confirm it.",
              depends_on=["DOM-003"])
        e.add("USM-004", "acceptance_criterion", ["USM-002"], "When a user opens it, the system shall show it.",
              depends_on=["DOM-002"])
        e.add("UX-003", "interaction", ["UX-001", "USM-002"], "When a user taps save, the screen shall close.")
        e.add("SYS-005", "system_requirement", ["SYS-002"], "The component shall answer within a second.")
        e.add("SYS-006", "system_requirement", ["SYS-001"], "The container shall start within two seconds.")
        e.submit({code: "v"}, tests={k: v + [("t2", [code], ["ears:USM-003"]), ("t3", [code], ["ears:DOM-003"]),
                                             ("t4", [code], ["ears:USM-004"]), ("t5", [code], ["ears:UX-003"]),
                                             ("t6", [code], ["ears:SYS-005"]), ("t7", [code], ["ears:SYS-006"])]
                                     for k, v in fx.verifies(code, "PRD-001").items()})
        return e

    def new_screen(e):
        e.write(e.item("UX-002", "screen", ["USM-002"]))
        e.change("SYS-001", None, parents=["PRD-001", "UX-002"])

    changes = [
        ("nothing", lambda e: None),
        ("a new screen becomes a parent of the container", new_screen),
        ("the story above the criterion changes meaning",
         lambda e: e.change("USM-002", "A user saves a contact and a note.")),
        ("the invariant the criterion depends on changes meaning",
         lambda e: e.change("DOM-003", "The aggregate shall hold at least two addresses.")),
        ("the aggregate the second criterion depends on changes meaning",
         lambda e: e.change("DOM-002", "Changed and deleted as one unit.")),
        ("the screen of the interaction changes meaning", lambda e: e.change("UX-001", "The search screen.")),
        ("the component of the system requirement changes meaning",
         lambda e: e.change("SYS-002", "Searches the contacts.")),
        ("the term the requirement uses changes meaning", lambda e: e.change("INT-004", "People a user wrote down.")),
        ("the requirement changes meaning", lambda e: e.change("PRD-001", "The system shall store contacts for a year.")),
    ]
    items = ("PRD-001", "USM-003", "DOM-003", "USM-004", "UX-003", "SYS-005", "SYS-006")
    print("evidence that stands for " + ", ".join(items))
    print(f"{'':58} | " + " | ".join(pathlib.Path(p).name for p in paths))
    for label, act in changes:
        row = []
        for path in paths:
            e = build(pathlib.Path(path).read_text(encoding="utf-8"))
            act(e)
            g, a = e.ns["live_graph"](), e.ns["accepted"]()
            row.append(" ".join("yes" if e.ns["linked"](g[k], g, a) else "no " for k in items).ljust(
                len(pathlib.Path(path).name)))
        print(f"{label:58} | " + " | ".join(row))


if __name__ == "__main__":
    if sys.argv[1] == "write":
        write(*sys.argv[2:])
    else:
        states(sys.argv[2:])
