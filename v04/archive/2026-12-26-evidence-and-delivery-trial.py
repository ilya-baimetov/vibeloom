"""The change that D61 took (decision register): test evidence that rests on what an item says, and stories delivered
alone, as one change. The canon of D61 and its harness are what this script writes from the files of D60 (commit e75da65),
followed by `2026-12-26-d61-moved-interface.py`, a repair found after D61 went in.

    python3 -B v04/archive/2026-12-26-evidence-and-delivery-trial.py {v04} {out}
    python3 -B {out}/evidence-and-delivery-fixtures.py {out}/evidence-and-delivery.md
    python3 -B v04/archive/2026-12-26-evidence-and-delivery-trial.py neighbour {out}

The first writes `evidence-and-delivery.md` (the implementation), `evidence-and-delivery-methodology.md`,
`evidence-and-delivery-fixtures.py` (the harness with the cases of `2026-12-25-d57-story-delivery-cases.py`, which state
the delivery trial as it stood alone, and with those of `2026-12-26-evidence-and-delivery-cases.py`, which restate
nine of them and add the evidence rule) and `joined-as-written.md` (the two trials without `KEEP`). The last builds the
state that `KEEP` is for, on both texts.

The two trials it joins:
- `2026-12-25-d59-test-evidence-trial.py`: a test's outcome rests on what its item says and on what was run.
- `2026-12-25-d58-story-delivery-trial.py`: a delivery answers for what it governs, what realizes that and what those
  depend on, and runs again every accepted test that runs on the code it changes.

What the join changes in each. The delivery trial tied evidence to the delivery that answered for an item and let it
stand on the meaning of that delivery's whole slice (its pairs on `applicable` and `linked`). Those two pairs give way
to the evidence rule. The evidence trial let a passing run count for every item its test names. That holds on the
canon, where a delivery answers for all of them. Here a story next door runs an old test again, and that would prove
an item in a meaning nobody delivered (the simulation thread's state on Studio). So only a delivery that answers for
an item creates evidence for it, and a run by another keeps what stood (`KEEP`, the simulation thread's two lines).

Note: `2026-12-25-d59-test-evidence-trial.md`, section 5.
"""
import importlib.util
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


delivery = load("2026-12-25-d58-story-delivery-trial")
evidence = load("2026-12-25-d59-test-evidence-trial")

# The evidence rule replaces what the delivery trial changes in `applicable` and `linked`
REPLACED = [old for old, _ in delivery.DELIVERY if any(old in was for was, _ in evidence.PASS)]

# I7 `linked`: a run by a delivery that does not answer for the item keeps evidence that stood and creates none
KEEP = [(
    "        held = [t for t in held if not reaches(changed(code,b),t,g)]\n        code = b\n",
    "        stood,held = held,[t for t in held if not reaches(changed(code,b),t,g)]\n        code = b\n",
), (
    "            held += mine\n",
    "            held += [t for t in mine if i.id in s.criteria or t in stood]\n",
)]

# I7 `scope`: a direct fix answers for the tests it writes or changes. In the delivery trial it answered as well for
# accepted tests that it ran without having to, so a fix elsewhere that ran the whole suite proved a changed item
DIRECT = [(
    "    told = mine | {k for t in s.tests if t not in kept(a,b,g) for k in tags(t,\"ears\") if k in g}\n", "",
), (
    "if h else {k for k in told if is_ears(g[k])}\n", "if h else {k for k in mine if is_ears(g[k])}\n",
)]

# Conditions that decide nothing here. I7 `linked`, the last line: a test that accepted work reaches is run again by
# that work or the work is refused (`run`), and one that the work drops is gone from its tests
CUT = [(
    # `says`: only a term has words that an item can use
    "[p.id for p in g.values() if (p.kind == \"term\" and uses(g[k],p)) or (\n",
    "[p.id for p in g.values() if uses(g[k],p) or (\n",
), (
    # `says`: the comparison below goes item by item, and an item without words has none that is used
    "    return [(g[k],[(p,uses(g[k],g[p])) for p in sorted(m) if g[p].kind == \"term\"]) for k in sorted(m)]\n",
    "    return [(g[k],[uses(g[k],g[p]) for p in sorted(m)]) for k in sorted(m)]\n",
), (
    "    return [t for t in held if t in a.tests and not reaches(changed(code,a),t,g)]\n",
    "    return [t for t in held if t in a.tests]\n",
), (
    # `shown`: what an item says begins with the item itself, so its own revision is compared below, and a test counts
    # in accepted work only where the items it names were live
    "    at = {k.id:k for k in next(c for c in lines() if c.id == s.change_id).checks[0].inputs}\n"
    "    if i.id not in at or not equivalent(at[i.id],ref(i)): return False\n"
    "    then = {k:revision_view(v) for k,v in at.items()}\n",
    "    c = next(c for c in lines() if c.id == s.change_id)\n"
    "    then = {k.id:revision_view(k) for k in c.checks[0].inputs}\n",
), (
    # Each row of `says` has one entry for every item it holds, so rows of a statement that says more or less differ
    "    return len(was) == len(now) and all(equivalent(", "    return all(equivalent(",
), (
    # `linked`: every test of accepted work has one run, and it passed (`run`)
    "        mine = [t for t in s.tests if i.id in tags(t,\"ears\")\n"
    "                and any(r.test_id == t.id and r.outcome == \"pass\" for r in s.valid_runs)]\n",
    "        mine = [t for t in s.tests if i.id in tags(t,\"ears\")]\n",
), (
    # `kept`: where a submission changes a test file, the accepted tests of that file are the submission's own (`overlay`)
    "def kept(a,b,g):\n"
    "    paths = changed(a,b)\n"
    "    return [t for t in b.tests if t.artifact not in paths and reaches(paths,t,g)]\n\n", "",
), (
    "    for t in kept(a,b,g):\n        if t not in s.tests:\n",
    "    for t in b.tests:\n        if t not in s.tests and reaches(changed(a,b),t,g):\n",
), (
    # `proves`: every caller asks for items of the graph
    "    below = closure(set(ids) & g.keys(),realizing)\n",
    "    below = closure(ids,realizing)\n",
), (
    # `scope`: the items that a handoff's pack targets are in its slice (`generation_basis`). Of what the pack holds in
    # common a signature can realize only interfaces, and one outside the slice is of a component the work has nothing
    # to do with. So this cut refuses a link that the text before it took
    "        shown = h.pack.near + h.pack.common + h.pack.targets\n"
    "        allowed = need | {t.id for t in expected + shown if",
    "        allowed = need | {t.id for t in expected + h.pack.near if",
)]

# I7 `submission_findings`: a finding that stood before the work counts against it where it names an item of the slice,
# and no longer where it names a neighbour's item whose test the work has to run again. A direct fix has the slice of
# what it touched, so nothing changes for it
OWN = [(
    "    relevant = basis(ids | ids_of(s.input_revisions) | need,g)\n",
    "    relevant = ids_of(s.input_revisions) & g.keys()\n",
), (
    # An accepted file without exactly one owner is always the work's own doing: no item change may leave one (`guards`)
    "any(u.type in (\"relation\",\"artifact\") or (replan", "any(u.type == \"relation\" or (replan",
), (
    # I8 `matches`: what is captured now holds no item that is gone, so it differs from the basis of the request
    "            return (attempts(u.ref)[-1] == old and ids <= g.keys() and same(q.basis,capture(ids,g,a)))\n",
    "            return attempts(u.ref)[-1] == old and same(q.basis,capture(ids,g,a))\n",
), (
    # A handoff is asked for work that had one: delegated work without a handoff is asked for nothing (`check_submission`)
    "            return (isinstance(v,handoff) and v.work_id != u.ref and h is not None\n",
    "            return (isinstance(v,handoff) and v.work_id != u.ref\n",
)]

# The implementation's sentence above the functions
PROSE = [(
    evidence.PROSE[0][0],
    "A test's outcome follows its item and what was run. A pass counts for an item its test names where the "
    "submission answered for the item (`criteria`), while what the item says (`says`) stands as the check of that "
    "submission read it and no accepted work has reached the test (`reaches`). Accepted work that reaches the test "
    "keeps the pass by running the test again. A failure counts where its own submission changed none of what was "
    "run, and it lasts until accepted work does or the item changes its meaning.",
)]

# The methodology, as complete pairs against the canon of D60
METHODOLOGY = [(
    # M2, the evidence inputs: what a passing test rests on, and decision records no longer end a pass
    "For a review these are the items it rests on, for other evidence the basis of its submission. |\n"
    "| Relevant decision records | Only the review\u2019s own design justification may be added. |",
    "For a review these are the items it rests on, for a passing test the items that make up what its item says, "
    "as below. |\n"
    "| Decision records relevant to a review | Only the review\u2019s own design justification may be added. |",
), (
    # M2: the paragraph below the table, for both outcomes
    "A confirmed failure rests on less: its item and what was run. A test runs its own file, the code it exercises "
    "and the code within the basis of the components that own that code. A runner runs the code under it that the "
    "basis of the failed submission owns. A failing outcome counts against accepted code where its submission "
    "changed none of this. It stays decisive until the item changes meaning or accepted work changes any of it.",
    "A test's outcome rests on its item and on what was run. A test runs its own file, the code it exercises and "
    "the code within the basis of the components that own that code. A runner runs the code under it that the basis "
    "of the failed submission owns.\n\n"
    "A passing outcome rests as well on what its item says: its statement with what the statement refers to, which "
    "is the aggregate, screen, container or component it derives from, the items it depends on and the terms all "
    "these use. A dependency that is a statement brings what it says in turn. A pass counts for an item its test "
    "names where that item is a completion criterion of the submission (M7). It counts while what the item says "
    "differs only as the table allows and until accepted work changes what was run. Work that changes what was run "
    "keeps the pass by running the test again.\n\n"
    "A failing outcome counts against accepted code where its submission changed none of what was run. It stays "
    "decisive until the item changes meaning or accepted work changes what was run.",
), (
    # M2: what a handoff's slice holds
    "A generation's slice adds the items that bind what it writes.",
    "A generation's slice adds the items that bind what it writes. A handoff's slice adds the items that realize its "
    "governing items and the items those depend on.",
), (
    # M2: what a handoff's pack shows near its targets
    "A handoff adds its completion criteria and the items that the signatures in its write scope realize.",
    "A handoff adds the items that realize its governing items, the items those depend on and the items that the "
    "signatures in its write scope realize.",
), (
    # M3: what a change of meaning in a domain item ends
    "A dependency belongs to the basis, so a change of meaning in a domain item ends the evidence of the items that "
    "depend on it and of everything below them (M2). Of the reviews it ends one step: the items that depend on it "
    "are reviewed again, and what lies below them stands until one of them is revised (M5).",
    "A dependency belongs to the basis and, for a statement, to what it says. So a change of meaning in a domain "
    "item ends the test evidence of the statements that refer to it (M2) and has the items that depend on it "
    "reviewed again. What lies below them stands until one of them is revised (M5).",
), (
    # M4: which standing violations count against a submission
    "every violation that it introduces or that names an item in the basis of the items whose code or tests it "
    "changes, whose tests it submits or that it cites as inputs, and every violation in the code references, the "
    "artifacts and, where it changes the plan, the plan entries of the code as it would stand.",
    "every violation that it introduces or that names an item it cites as input, and every violation in the code "
    "references and, where it changes the plan, the plan entries of the code as it would stand.",
), (
    # M7: what the work may link
    "The work changes files, authorship, declarations and tests on these paths alone. |",
    "The work changes files, authorship, declarations and tests on these paths alone. Its links name items of the "
    "slice or its near items (M2). |",
), (
    # M7: what the work answers for, and what it keeps
    "| Completion criteria | Every EARS item in the slice. Verification also covers requirements affected by the "
    "actual changes, including removed links. |",
    "| Completion criteria | The EARS items among the governing items, the items that realize them and the items "
    "those depend on. A hot-fix has the EARS items whose tests or links it changes. The work also runs again, as it "
    "stands, every accepted test that runs on the code it changes, and it changes the tests and links of no other "
    "EARS item. |",
)]


def apply(text, pairs):
    for old, new in pairs:
        if text.count(old) != 1:
            raise SystemExit(f"expected one place, not {text.count(old)}, for: {old[:70]!r}")
        text = text.replace(old, new)
    return text


def methodology(text):
    return apply(text, METHODOLOGY)


def implementation(text, keep=True):
    pairs = [p for p in delivery.DELIVERY if p[0] not in REPLACED]
    return apply(text, pairs + evidence.PASS + (KEEP if keep else []) + DIRECT + CUT + OWN + PROSE)


def main(v04, out):
    v04, out = pathlib.Path(v04), pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    read = lambda path: path.read_text(encoding="utf-8")
    text = read(v04 / "vibeloom-implementation.md")
    (out / "evidence-and-delivery.md").write_text(implementation(text), encoding="utf-8")
    (out / "joined-as-written.md").write_text(implementation(text, keep=False), encoding="utf-8")
    (out / "evidence-and-delivery-methodology.md").write_text(
        methodology(read(v04 / "vibeloom-methodology.md")), encoding="utf-8")
    harness = read(HERE / "2026-12-25-d54-fixtures.py")
    for name in ("2026-12-25-d57-story-delivery-cases.py", "2026-12-26-evidence-and-delivery-cases.py"):
        harness = delivery.with_cases(harness, read(HERE / name))
    (out / "evidence-and-delivery-fixtures.py").write_text(harness, encoding="utf-8")


def neighbour(out):
    """A criterion changes its meaning, then the story next door is delivered and runs the criterion's old test again.
    And without the change of meaning: the neighbour's code reaches the test, and its run keeps the evidence."""
    out = pathlib.Path(out)
    spec = importlib.util.spec_from_file_location("fixtures", out / "evidence-and-delivery-fixtures.py")
    fx = importlib.util.module_from_spec(spec)
    sys.modules["fixtures"] = fx
    spec.loader.exec_module(fx)
    for name in ("joined-as-written.md", "evidence-and-delivery.md"):
        source = (out / name).read_text(encoding="utf-8")
        e = fx.project(source)
        fx._two_stories(e)
        e.change("USM-003", "When a user saves a contact, the system shall show it first.")
        e.submit({fx._LIB: "two"}, under=fx._hand(e, "USM-004"), tests=fx._T_TWO, rerun=["t_one"])
        o = fx.project(source)
        fx._two_stories(o, two=True)
        print(f"{name:26} evidence of the changed criterion after the neighbour's delivery: "
              f"{fx._evidence(e, 'USM-003')}, of the unchanged one: {fx._evidence(o, 'USM-003')}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    if sys.argv[1] == "neighbour":
        neighbour(sys.argv[2])
    else:
        main(sys.argv[1], sys.argv[2])
