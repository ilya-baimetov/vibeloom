"""The cases of the joined trial `evidence-and-delivery.md`, and its named edits. A part of a harness, not run by itself.

`2026-12-26-evidence-and-delivery-trial.py` puts the cases of `2026-12-25-d57-story-delivery-cases.py` into a copy of
`2026-12-25-d54-fixtures.py`, then these, and writes `evidence-and-delivery-fixtures.py`. Names and lists work as in
the first file. Nine cases stated that evidence ends with the whole slice of a delivery, or that a bare rerun by a
direct fix is evidence. They are restated here: evidence ends with what its item says and with what was run, and only
a delivery that answers for an item creates it.
"""

INSTEAD = {
    "case_cross_submission": "case_a_change_of_meaning_leaves_the_other_tests_of_the_submission",
    "case_a_criterion_and_an_invariant_delivered_together_stand_together":
        "case_a_criterion_and_an_invariant_delivered_together_stand_alone",
    "case_evidence_outlives_code_and_ends_with_meaning": "case_evidence_outlives_code_and_ends_with_its_items_meaning",
    "case_evidence_stands_for_the_test_file_it_listed":
        "case_evidence_ends_where_a_new_dependency_reaches_code_that_changed",
    "case_a_direct_fix_answers_for_what_it_tests_of_its_own_accord":
        "case_a_direct_fix_answers_for_the_tests_it_writes",
}


# ------------------------------------------------------------------ restated


def case_a_change_of_meaning_leaves_the_other_tests_of_the_submission(e):
    """1, for the evidence rule. Two requirements have a test each in one accepted submission. One changes its meaning:
    its test is no evidence any more, and the other requirement stays `ok` and owes nothing."""
    ns, a, b = e.ns, "src/a/lib.rs", "src/b/lib.rs"
    e.submit({a: "1", b: "1"}, tests={**verifies(a, "PRD-001"), **verifies(b, "PRD-002", id="two")})
    e.review(rev(e, "PRD-001"))
    x = ns["current"]("PRD-001")
    assert ns["status"](x, ns["findings_about"](x)) == "ok" and _evidence(e, "PRD-002") == ["two"]
    e.change("PRD-002", "The system shall export names.")
    full_pass(e, ["PRD-001", "PRD-002"])
    assert ns["status"](x, ns["findings_about"](x)) == "ok" and _evidence(e, "PRD-002") == []
    asked = {q.subjects[0].ref for q in ns["outstanding"]() if q.kind == "evidence"}
    assert "PRD-002" in asked and "PRD-001" not in asked


def case_editorial_design_promotion_leaves_readers_current(e):
    "52, R1. An agent's reworded design item leaves a reader's inherited accept, standing review and passing tests."
    ns = e.ns
    lib = "src/a/lib.rs"
    e.submit({lib: "h1"}, tests=verifies(lib, "PRD-001"))
    u, _ = e.generate("derive", "system", [rev(e, "SYS-002")],
                      [e.item("SYS-005", "system_requirement", ["SYS-002"], "The system shall export nightly.")])
    x = ns["state"](u.outputs[0])
    r = e.review(u.outputs[0], True, note="fine")
    assert ns["cascade"](x) and ns["latest_review"](x) == r and ns["approved"](x)
    for k in ("SYS-002", "SYS-004"):
        old = View(*e.store[(k, ns["current"](k).revision)])
        again = e.item(k, "component", old.derives_from, f"Component {k}, reworded.", owns=old.owns,
                       depends_on=old.depends_on)
        v, _ = e.generate("agent", "system", [rev(e, k)], [again], reason="wording")
        said = e.review(v.outputs[0], True, True, note="the wording alone")
        e.promote(v.outputs[0], accept=True)
        w, = [w for w in e.log[-1].checks if w.kind == "review"]
        assert (w.target, w.scope, w.inputs) == (v.outputs[0], [ns["key"](said)], said.basis.items)
        assert (w.checks, w.findings) == (["review"], [])
        assert ns["editorial"](ns["state"](v.outputs[0])) and e.log[-1].records and e.records[-1].automatic
    assert ns["cascade"](x) and ns["latest_review"](x) == r and ns["approved"](x)
    assert _evidence(e, "PRD-001") == ["t1"]


def case_a_term_ends_executable_evidence_too(e):
    """D54 (Neon's review, section 4): a requirement with accepted code and a passing test is `ok`. When a term
    arrives for a word it uses, it is `unverified` and owes a review and its evidence again. The review and the
    old code and test, run again under a handoff of the requirement, make it `ok`."""
    ns, lib = e.ns, "src/a/lib.rs"
    e.submit({lib: "h1"}, tests=verifies(lib, "PRD-001"))
    e.review(rev(e, "PRD-001"))
    full_pass(e, ["PRD-001"])
    status = lambda: ns["status"](ns["current"]("PRD-001"), ns["findings_about"](ns["current"]("PRD-001")))
    owed = lambda: sorted({q.kind for q in ns["outstanding"]() if q.subjects[0].ref == "PRD-001"})
    assert status() == "ok" and owed() == []
    use_pass(e)
    e.files["INT-004"] = e.item("INT-004", "term", text="A person the user keeps details of.", words=["contact", "contacts"])
    full_pass(e, decisions=[e.decision("accept", ["INT-004"])])
    assert status() == "unverified" and owed() == ["evidence", "review"]
    full_pass(e, replies=[(e.reply(rev(e, "PRD-001")), [])])
    assert status() == "unverified" and owed() == ["evidence"]
    e.submit({}, under=_hand(e, "PRD-001"))
    assert status() == "ok" and owed() == []


def case_a_use_that_changes_ends_executable_evidence_too(e):
    """D54 (Neon's second review, section 4): evidence follows the words of its item too. A requirement with accepted
    code and a passing test is `ok`. Its term drops the word the requirement says and keeps another, a
    confirmed rewording, and the requirement is `unverified` and owes a review and its evidence again. The
    review and the old code and test, run again under a handoff of the requirement, make it `ok`."""
    ns, lib, text = e.ns, "src/a/lib.rs", "A person the user keeps details of."
    e.add("INT-004", "term", text=text, words=["contact", "contacts"])
    e.submit({lib: "h1"}, tests=verifies(lib, "PRD-001"))
    e.review(rev(e, "PRD-001"))
    full_pass(e, ["PRD-001"])
    status = lambda: ns["status"](ns["current"]("PRD-001"), ns["findings_about"](ns["current"]("PRD-001")))
    owed = lambda: sorted({q.kind for q in ns["outstanding"]() if q.subjects[0].ref == "PRD-001"})
    assert status() == "ok" and owed() == [] and _evidence(e, "PRD-001") == ["t1"]
    t = e.change("INT-004", text, editorial=True, words=["contact"])
    assert ns["editorial"](ns["state"](t)) and _evidence(e, "PRD-001") == [], "the requirement said `contacts`"
    full_pass(e, ["PRD-001"])
    assert status() == "unverified" and owed() == ["evidence", "review"]
    use_pass(e)
    full_pass(e, replies=[(e.reply(rev(e, "PRD-001")), [])])
    assert status() == "unverified" and owed() == ["evidence"]
    e.submit({}, under=_hand(e, "PRD-001"))
    assert status() == "ok" and owed() == []


def case_a_criterion_and_an_invariant_delivered_together_stand_alone(e):
    """D54, for the joined trial: a story's criterion and an invariant of the model that it does not depend on are
    delivered under one handoff. The invariant changes its meaning, and the criterion keeps its evidence. It keeps it
    through a delivery of the model alone, which has to run the criterion's test again and pass it."""
    ns = e.ns
    b, d, tb, td = "src/b/lib.rs", "src/d/lib.rs", "src/b/tests/lib.rs", "src/d/tests/lib.rs"
    model, both = ("DOM-001", "DOM-002", "DOM-003"), ("USM-002", "USM-003", "DOM-001", "DOM-002", "DOM-003")
    e.add("SYS-005", "container", ["PRD-001"], container_layer="domain")
    e.add("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/d"], depends_on=[])
    e.add("USM-003", "acceptance_criterion", ["USM-002"],
          "When a user merges two contacts, the system shall keep both addresses.")
    e.add("DOM-002", "aggregate", ["DOM-001"])
    e.add("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold at least one address.")

    def status(k):
        return ns["status"](ns["current"](k), ns["findings_about"](ns["current"](k)))
    rule = lambda id: {td: [(id, [d], ["ears:DOM-003"])]}
    e.submit({b: "h1", d: "h1"}, under=_hand(e, *both),
             tests={tb: [("t_criterion", [b, d], ["ears:USM-003"])], **rule("t_invariant")})
    for k in both:
        e.review(rev(e, k))
    full_pass(e, both)
    assert status("USM-003") == "ok" and status("DOM-003") == "ok"
    e.change("DOM-003", "The aggregate shall hold exactly one address.")
    full_pass(e, both)
    assert status("USM-003") == "ok" and _evidence(e, "DOM-003") == []
    e.submit({d: "h2"}, under=_hand(e, *model), tests=rule("t_invariant2"), failing=("t_criterion",), expect="reject")
    assert _refused(e) == ["test failed"], "the criterion's test runs on the code the model items change"
    e.submit({d: "h2"}, under=_hand(e, *model), tests=rule("t_invariant2"))
    assert _evidence(e, "DOM-003") == ["t_invariant2"] and _evidence(e, "USM-003") == ["t_criterion"]
    assert status("USM-003") == "ok"


def case_a_neighbours_rerun_gives_no_evidence(e):
    """The simulation thread's state, and the reason for the two lines of `linked`. A criterion changes its meaning,
    and the story next door is delivered first. Its code reaches the criterion's old test, so it runs that test again
    and the test passes. The criterion stays without evidence until it is delivered itself."""
    _two_stories(e)
    e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    s = e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO)
    assert [(r.test_id, r.outcome) for r in s.valid_runs] == [("t_two", "pass"), ("t_one", "pass")]
    assert _evidence(e, "USM-003") == [] and _evidence(e, "USM-005") == ["t_two"]
    e.submit({_LIB: "three"}, under=_hand(e, "USM-002"), tests={_ONE: [("t_first", [_LIB], ["ears:USM-003"])]})
    assert _evidence(e, "USM-003") == ["t_first"] and _evidence(e, "USM-005") == ["t_two"]


def case_evidence_outlives_code_and_ends_with_its_items_meaning(e):
    """Joined trial: a criterion keeps its evidence while neighbours change the code under its test, one after the
    other, and while the items around it change their meaning: its story, the epic, the requirement above, the
    component and the criterion next door. It ends when the criterion changes its own."""
    _two_stories(e, two=True)
    e.submit({_LIB: "three", "src/b/more.rs": "1"})
    assert _evidence(e, "USM-003") == ["t_one"]
    for id, text in (("USM-002", "A changed story"), ("USM-001", "A changed epic"), ("SYS-004", "a changed component"),
                     ("PRD-001", "The system shall store contacts for good."),
                     ("USM-005", "When a user deletes a contact, the system shall ask twice.")):
        e.change(id, text)
        assert _evidence(e, "USM-003") == ["t_one"], id
    e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    assert _evidence(e, "USM-003") == []


def case_evidence_ends_where_a_new_dependency_reaches_code_that_changed(e):
    """Joined trial: code of a component changes and a test of another one does not run on it. Then the component under
    the test takes on a dependency on the first. The test has never run on the code it now reaches, so its item owes
    evidence again. Where that code has not changed since the test ran, the evidence stands."""
    for changed in (True, False):
        o = project(e.source)
        e.others.append(o)
        _two_stories(o)
        o.change("SYS-002", "alone", depends_on=[])
        if changed:
            assert o.submit({"src/a/lib.rs": "1"}, rerun=[]).tests == []
        assert _evidence(o, "USM-003") == ["t_one"]
        o.change("SYS-004", "relies on the other one", depends_on=["SYS-002"])
        assert _evidence(o, "USM-003") == ([] if changed else ["t_one"])


def case_a_direct_fix_answers_for_the_tests_it_writes(e):
    """Joined trial: a direct fix answers for the EARS items named by the tests it writes, and rests on the slice of
    what it touched. The accepted tests it runs beside them, whether it has to or runs the whole suite, keep evidence
    and create none: a criterion that has changed its meaning stays open."""
    _two_stories(e, two=True)
    s = e.submit({_LIB: "three"}, tests={_REQ: [("t_req", [_LIB], ["ears:PRD-001"])]})
    assert s.criteria == ["PRD-001"] and {"PRD-001", "SYS-004"} <= set(ids(s.basis.items))
    e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    for files in ({"src/b/other.rs": "1"}, {"src/a/lib.rs": "1"}, {}):
        s = e.submit(files)
        assert ids(s.tests) == ["t_one", "t_req", "t_two"] and s.criteria == [], files
        assert _evidence(e, "USM-003") == [] and _evidence(e, "USM-005") == ["t_two"], files


# ------------------------------------------------------------------ what a statement says


_SAID = {"USM-003": "t_criterion", "USM-006": "t_whole", "DOM-003": "t_rule", "UX-002": "t_screen", "SYS-005": "t_part",
         "SYS-006": "t_container", "PRD-001": "t_req"}


def _statements(e):
    """The standard project with a model and a test for each of seven statements, all delivered at once: a criterion
    that depends on the invariant, one that depends on the aggregate, the invariant, an interaction of a screen, a
    system requirement of a component and one of the container, and the product requirement."""
    _modelled(e)
    e.add("USM-006", "acceptance_criterion", ["USM-002"], "When a user opens the list, the system shall sort it.",
          depends_on=["DOM-002"])
    e.add("UX-002", "interaction", ["UX-001", "USM-002"], "When a user taps save, the screen shall close.")
    e.add("SYS-005", "system_requirement", ["SYS-004"], "The component shall answer within a second.")
    e.add("SYS-006", "system_requirement", ["SYS-001"], "The container shall start within a minute.")
    e.submit({_LIB: "1"}, tests={_REQ: [(t, [_LIB], [f"ears:{k}"]) for k, t in _SAID.items()]})
    assert _ended(e) == set()


def _ended(e):
    return {k for k, t in _SAID.items() if _evidence(e, k) != [t]}


def _after(e, *change, **kw):
    "The statements whose evidence a change ends, on a project of its own."
    o = project(e.source)
    e.others.append(o)
    _statements(o)
    o.change(*change, **kw)
    return _ended(o)


def case_what_a_statement_speaks_of_is_part_of_what_it_says(e):
    """Evidence rule: an invariant speaks of its aggregate, an interaction of its screen, a system requirement of its
    component or container. When that parent changes its meaning, the evidence of the statement ends, and that of
    the statements that do not speak of it stands."""
    assert _after(e, "UX-001", "The search screen") == {"UX-002"}
    assert _after(e, "SYS-004", "The search over all contacts") == {"SYS-005"}
    assert _after(e, "SYS-001", "A background job") == {"SYS-006"}
    assert "DOM-003" in _after(e, "DOM-002", "A household with its addresses.")


def case_what_a_statement_depends_on_is_part_of_what_it_says(e):
    """Evidence rule: a dependency is part of what a criterion says, and one that is a statement brings what it says in
    turn. So a change of the invariant ends its own evidence and that of the criterion that depends on it, and a
    change of the aggregate ends both of these and that of the criterion that depends on the aggregate."""
    assert _after(e, "DOM-003", "The aggregate shall hold two addresses.") == {"DOM-003", "USM-003"}
    assert _after(e, "DOM-002", "A household with its addresses.") == {"DOM-003", "USM-003", "USM-006"}


def case_the_reach_of_a_statement_stops_at_what_it_speaks_of(e):
    """Evidence rule: only a statement brings what it refers to. A screen that becomes a parent of the container ends
    the evidence of the container's requirement, and not that of a component in it. The story above a criterion, the
    context of an aggregate and the component a component depends on end nothing."""
    o = project(e.source)
    e.others.append(o)
    _statements(o)
    o.add("UX-003", "screen", ["USM-002"], "The list.")
    assert _ended(o) == set()
    o.change("SYS-001", "The program", parents=["PRD-001", "UX-003"])
    assert _ended(o) == {"SYS-006"}
    for id, text in (("USM-002", "Another story"), ("DOM-001", "Another context"), ("SYS-002", "Another component")):
        assert _after(e, id, text) == set(), id


def case_the_words_of_a_statement_and_of_what_it_speaks_of_are_part_of_it(e):
    """Evidence rule: a term is part of what an item says where the item uses its word, or the thing that the item
    speaks of does. A term that arrives for such a word, changes its meaning or goes ends the evidence. A term whose
    word stands elsewhere ends nothing."""
    unit = {"DOM-003", "USM-003", "USM-006"}                    # the aggregate is `changed as one unit`
    arrives, goes = project(e.source), project(e.source)
    e.others += [arrives, goes]
    _statements(arrives)
    arrives.add("INT-005", "term", text="Seven days.", words=["week"])
    assert _ended(arrives) == set()
    arrives.add("INT-004", "term", text="One kept together.", words=["unit"])
    assert _ended(arrives) == unit
    arrives.submit({}, under=_hand(arrives, "PRD-001", "DOM-001", "SYS-001"))
    assert _ended(arrives) == set()
    arrives.change("INT-004", "One written together.")
    assert _ended(arrives) == unit
    goes.add("INT-004", "term", text="One kept together.", words=["unit"])
    _statements(goes)
    goes.change("INT-004", "gone", removed=True)
    assert _ended(goes) == unit


def case_a_term_that_came_and_went_leaves_the_evidence_of_before(e):
    """Evidence rule: a term arrives for a word of the aggregate and is removed again. The statements that speak of
    the aggregate say again what they said when their tests passed, and no code has changed, so the evidence that the
    term ended stands again."""
    _statements(e)
    e.add("INT-004", "term", text="One kept together.", words=["unit"])
    assert _ended(e) == {"DOM-003", "USM-003", "USM-006"}
    e.change("INT-004", "gone", removed=True)
    assert _ended(e) == set()


def case_a_term_that_gains_a_word_asks_for_a_delivery_of_what_says_it(e):
    """Joined trial: a term gains a word that a requirement says, a confirmed rewording. The evidence of that
    requirement ends and no other. A direct fix that runs the test again does not renew it. Work under a handoff of
    the requirement does, with the old code and the old test."""
    ns = e.ns
    e.add("INT-004", "term", text="A person the user keeps details of.", words=["contact"])
    _statements(e)
    assert ns["uses"](ns["live_graph"]()["PRD-001"], ns["live_graph"]()["INT-004"]) == []
    t = e.change("INT-004", "A person the user keeps details of.", editorial=True, words=["contact", "contacts"])
    assert ns["editorial"](ns["state"](t)) and _ended(e) == {"PRD-001"}
    full_pass(e, sorted(_SAID))
    assert "PRD-001" in {q.subjects[0].ref for q in ns["outstanding"]() if q.kind == "evidence"}
    e.submit({})
    assert _ended(e) == {"PRD-001"}
    e.submit({}, under=_hand(e, "PRD-001"))
    assert _ended(e) == set()


def case_each_word_of_a_term_that_a_statement_uses_is_part_of_it(e):
    """Evidence rule: a requirement and an invariant use one word of a term and say another that the term does not hold
    yet. The term gains it, a confirmed rewording. Both now use the term twice, so their evidence ends, and with it
    that of the criterion that depends on the invariant."""
    e.add("INT-004", "term", text="A person the user keeps details of.", words=["contact"])
    e.change("PRD-001", "The system shall store contacts by the name of the contact.")
    _statements(e)
    e.change("DOM-003", "The aggregate shall hold contacts under the name of the contact.")
    e.submit({}, under=_hand(e, "USM-003"))
    assert _ended(e) == set()
    e.change("INT-004", "A person the user keeps details of.", editorial=True, words=["contact", "contacts"])
    assert _ended(e) == {"PRD-001", "DOM-003", "USM-003"}


def case_a_term_counts_where_it_is_the_first_item_of_the_project(e):
    """Evidence rule: the project begins with a term, which a requirement uses. A confirmed rewording of the term leaves
    the evidence of the requirement, and a new meaning ends it."""
    o = Engine(e.source)
    e.others.append(o)
    o.start()
    o.add("INT-001", "term", text="A person the user knows.", words=["contact"])
    o.add("INT-002", "capability")
    o.add("PRD-001", "functional_requirement", ["INT-002"], "The system shall store each contact.")
    o.add("SYS-001", "container", ["PRD-001"], container_layer="application")
    o.add("SYS-002", "component", ["SYS-001", "PRD-001"], owns=["src/a"])
    o.submit({"src/a/lib.rs": "1"}, tests=verifies("src/a/lib.rs", "PRD-001"))
    assert next(iter(o.ns["live_graph"]())) == "INT-001" and _evidence(o, "PRD-001") == ["t1"]
    o.change("INT-001", "Somebody the user knows.", editorial=True)
    assert _evidence(o, "PRD-001") == ["t1"]
    o.change("INT-001", "A person or a company.")
    assert _evidence(o, "PRD-001") == []


def case_evidence_ends_when_what_a_statement_speaks_of_is_gone(e):
    """Evidence rule: the aggregate that an invariant speaks of is removed, and the evidence of the invariant ends with
    it, though the invariant itself stands as it was."""
    _modelled(e)
    e.add("DOM-005", "invariant", ["DOM-002"], "The entry shall hold one number.")
    e.add("DOM-006", "aggregate", ["DOM-001"])
    e.change("DOM-005", "The entry shall hold one number.", parents=["DOM-006"])
    e.submit({_LIB: "1"}, tests={_REQ: [("t_rule", [_LIB], ["ears:DOM-005"])]})
    assert _evidence(e, "DOM-005") == ["t_rule"]
    e.change("DOM-006", "gone", removed=True)
    assert "DOM-005" in e.ns["live_graph"]() and _evidence(e, "DOM-005") == []


def case_a_rewording_leaves_evidence(e):
    """Evidence rule: a confirmed rewording of a statement, of what it speaks of or of what it depends on leaves its
    evidence, one after the other. A change of meaning after them ends it."""
    o = project(e.source)
    e.others.append(o)
    _statements(o)
    for id, text in (("USM-003", "When a user saves, the system shall say so."), ("DOM-002", "Changed as a unit."),
                     ("DOM-003", "The aggregate shall have at least one address."),
                     ("USM-003", "When a user saves, the system shall tell the user.")):
        o.change(id, text, editorial=True)
        assert _ended(o) == set(), id
    o.change("DOM-002", "A household with its addresses.")
    assert _ended(o) == {"DOM-003", "USM-003", "USM-006"}


def case_the_relations_of_a_statement_are_part_of_what_it_says(e):
    """Evidence rule: a criterion that takes on a dependency, or drops one, says something else, so its evidence ends,
    and that of the criterion beside it stands."""
    assert _after(e, "USM-006", "When a user opens the list, the system shall sort it.",
                  depends_on=["DOM-002", "DOM-004"]) == {"USM-006"}
    assert _after(e, "USM-003", "When a user saves, the system shall confirm it.", depends_on=[]) == {"USM-003"}


def case_evidence_is_what_passed_and_names_the_item(e):
    """Joined trial: a delivery gives evidence of an item by its tests that name the item. A test of another item in the
    same delivery is none of it, and a test that the delivery answers with a failure is refused with it."""
    _two_stories(e, one=False)
    h = _hand(e, "USM-001")
    both = {_ONE: [("t_one", [_LIB], ["ears:USM-003"]), ("t_too", [_LIB], ["ears:USM-003"])], **_T_TWO}
    e.submit({_LIB: "one"}, under=h, tests=both, failing=("t_too",), expect="reject")
    assert _evidence(e, "USM-003") == _evidence(e, "USM-005") == []
    e.submit({_LIB: "one"}, under=_hand(e, "USM-001"), tests=both)
    assert _evidence(e, "USM-003") == ["t_one", "t_too"] and _evidence(e, "USM-005") == ["t_two"]


def case_work_that_leaves_out_a_test_it_reaches_is_not_run(e):
    """Joined trial: work answers for a criterion that has evidence, changes the code under its test and leaves the test
    out. The criterion counts as covered by the old pass, and the work is refused all the same, since that test was
    not run. This holds for work under a handoff and for a direct fix."""
    _two_stories(e)
    e.submit({_LIB: "two"}, under=_hand(e, "USM-001"), tests=_T_TWO, rerun=[], expect="reject")
    assert _refused(e) == ["not run"] and e.work[-1].criteria == ["USM-003", "USM-005"]
    e.submit({_LIB: "three"}, asserts={_LIB: [(3, "USM-003")]}, rerun=[], expect="reject")
    assert _refused(e) == ["not run"] and e.work[-1].criteria == ["USM-003"]
    e.submit({_LIB: "three"}, asserts={_LIB: [(3, "USM-003")]})
    assert _evidence(e, "USM-003") == ["t_one"]


def case_the_test_of_a_removed_criterion_has_to_go_first(e):
    """Joined trial: a criterion is removed and its test stands. Every delivery is refused until the test is gone. The
    story next door may delete the test where it has the file to itself. Where the file also holds a test of a live
    criterion next door, that criterion's story or a direct fix rewrites the file."""
    six = ("t_six", [_LIB], ["ears:USM-006"])
    for shared in (False, True):
        o = project(e.source)
        e.others.append(o)
        _two_stories(o, one=False)
        o.add("USM-006", "acceptance_criterion", ["USM-002"], "When a user saves twice, the system shall keep one.")
        apart = {} if shared else {"src/b/tests/six.rs": [six]}
        o.submit({_LIB: "1"}, under=_hand(o, "USM-002"), tests={_ONE: _T_ONE[_ONE] + [six] * shared, **apart})
        o.change("USM-003", "gone", removed=True)
        o.submit({_LIB: "2"}, under=_hand(o, "USM-004"), tests=_T_TWO, expect="reject")
        assert _refused(o) == ["target"]
        o.submit({"src/a/lib.rs": "1"}, rerun=[], expect="reject")
        assert _refused(o) == ["target"]
        if shared:
            o.submit({_LIB: "2"}, under=_hand(o, "USM-004"), tests={_ONE: [six], **_T_TWO}, expect="reject")
            assert _refused(o) == ["refresh"]
            o.submit({}, tests={_ONE: [six]})
            o.submit({_LIB: "2"}, under=_hand(o, "USM-004"), tests=_T_TWO)
        else:
            o.submit({_LIB: "2", _ONE: None}, under=_hand(o, "USM-004"), tests=_T_TWO)
        assert _evidence(o, "USM-006") == ["t_six"] and _evidence(o, "USM-005") == ["t_two"]


def case_evidence_stands_while_a_later_delivery_lists_its_code_unchanged(e):
    """Joined trial: a delivery elsewhere tests its own code together with the code under a criterion's test, which it
    lists as it stands. It need not run the criterion's test again, and the evidence stands."""
    _two_stories(e)
    s = e.submit({"src/a/lib.rs": "1"}, rerun=[],
                 tests={"src/a/tests/a.rs": [("t_a", ["src/a/lib.rs", _LIB], ["ears:PRD-001"])]})
    assert _LIB in [v.ref for v in s.artifacts] and ids(s.tests) == ["t_a"] and _evidence(e, "USM-003") == ["t_one"]


def case_a_broken_criterion_holds_up_its_own_story_and_not_the_one_next_door(e):
    """Joined trial: a criterion loses the rule it depends on, so the graph check blocks it. The story next door, whose
    code reaches the criterion's test, runs that test again and is accepted. The criterion's own story and a direct fix
    to the code under its test are refused with the finding, and a direct fix elsewhere or a change of the plan is not."""
    broken = ("missing", "DOM-003")
    for tag, files, governing, refused in (("the story next door", {_LIB: "2"}, "USM-002", False),
                                           ("its own story", {_LIB: "2"}, "USM-004", True),
                                           ("its own story, with nothing changed", {}, "USM-004", True),
                                           ("a direct fix", {_LIB: "2"}, None, True),
                                           ("a direct fix elsewhere", {"src/a/lib.rs": "1"}, None, False),
                                           ("a change of the plan", {"plan.md": "1"}, None, False)):
        o = project(e.source)
        e.others.append(o)
        _two_stories(o, two=True)
        o.add("DOM-002", "aggregate", ["DOM-001"])
        o.add("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold one address.")
        o.change("USM-005", "When a user deletes a contact, the system shall ask once.", depends_on=["DOM-003"])
        o.change("DOM-003", "gone", removed=True)
        o.submit(files, under=governing and _hand(o, governing), rerun=[] if files and _LIB not in files else None,
                 plan={"plan.md": ["Deliver USM-001"]} if "plan.md" in files else None,
                 expect="reject" if refused else "accept")
        assert (broken in [f.detail for f in o.log[-1].checks[0].findings]) is refused, tag
    for listed, met in ((o.ns["item_rev"]("USM-999", 1), False), (_now(o, "USM-005"), True)):
        o.submit({"src/a/lib.rs": "2"}, input_revisions=[listed], expect="reject")
        found = [f.detail for f in o.log[-1].checks[0].findings]
        assert "governing revisions" in found and (broken in found) is met, "work meets it where it says it rests on it"


def case_a_broken_item_in_the_slice_holds_up_the_story(e):
    """I7 `submission_findings`, in the canon as well: work is refused for a finding that stood before it, where the
    finding names an item the work rests on, though the work neither touches the item nor answers for it."""
    e.add("DOM-002", "aggregate", ["DOM-001"])
    e.change("USM-001", "An epic on the aggregate", depends_on=["DOM-002"])
    e.change("DOM-002", "gone", removed=True)
    e.submit({}, under=_hand(e, "USM-002"), expect="reject")
    assert ("missing", "DOM-002") in [f.detail for f in e.log[-1].checks[0].findings]
    e.submit({}, under=_hand(e, "DOM-001"))


def case_a_repair_is_answered_by_work_on_the_code_it_is_about(e):
    """D53, cut 11, for the joined trial: a ruling asks for a repair of the requirement's code. Work under a handoff of
    the requirement that changes another component alone answers for the requirement and passes its test, and the
    repair stays owed. The same work on the requirement's code answers it."""
    lib = "src/a/lib.rs"
    e.submit({lib: "1"}, tests=verifies(lib, "PRD-001"))
    t = rev(e, "PRD-001")
    dissent(e, t)
    _, entries = e.attend(t)
    e.decide(e.decision("accept", entry=entries["dispute"], redirect=[t.id]))
    c, _ = e.attend(t)
    q, = [q for q in c.requests if q.kind == "code"]
    s = e.submit({"src/b/x.rs": "1"}, under=_hand(e, "PRD-001"), answers=[q.id])
    assert s.criteria == ["PRD-001"] and ids(s.tests) == ["t1"]
    assert e.log[-1].answers == [] and q in e.ns["outstanding"]()
    e.submit({lib: "2"}, under=_hand(e, "PRD-001"), answers=[q.id])
    assert [a.id for a in e.log[-1].answers] == [q.id]


def case_a_supplement_gives_evidence_of_what_stood_when_it_came(e):
    """Joined trial: a delivery that waits for its runs gives no evidence. The supplement that brings them does, and the
    evidence holds for what the item said at the supplement."""
    _two_stories(e, one=False)
    h = _hand(e, "USM-002")
    s = e.submit({_LIB: "one"}, under=h, tests=_T_ONE, runs=None, runner_outcomes=[], expect=None)
    assert _evidence(e, "USM-003") == []
    e.supply(h.work_id, runs=[e.ns["run_outcome"]("t_one", "pass", "unit", e.ns["inputs_digest"](s))],
             runner_outcomes=[e.ns["runner_outcome"]("unit", "pass", e.ns["inputs_digest"](s))])
    assert _evidence(e, "USM-003") == ["t_one"]
    e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    assert _evidence(e, "USM-003") == []


def case_a_delivery_that_answers_for_a_changed_criterion_may_prove_it_with_the_old_test(e):
    """Build item 54, as ruled on 19 December: a delivery that has the changed criterion among its own may run the old
    test again, and that is evidence. The developer was asked for the criterion in its new wording, and the
    independent review is the gate. The handoff names the criterion, or the epic above it."""
    for roots in (("USM-004", "USM-003"), ("USM-001",)):
        o = project(e.source)
        e.others.append(o)
        _two_stories(o)
        o.change("USM-003", "When a user saves a contact, the system shall show it first.")
        s = o.submit({_LIB: "two"}, under=_hand(o, *roots), tests=_T_TWO)
        assert s.criteria == ["USM-003", "USM-005"] and _evidence(o, "USM-003") == ["t_one"], roots


# ------------------------------------------------------------------ older lines of the submission check


def case_a_plan_that_says_nothing_is_refused(e):
    """I7 `scope`, in the canon as well: a submission that changes the plan has to leave a plan with entries."""
    e.submit({"plan.md": "p"}, plan={"plan.md": []}, expect="reject")
    assert ("graph", "plan") in [(f.check, f.detail) for f in e.log[-1].checks[0].findings]
    e.submit({"plan.md": "q"}, plan={"plan.md": ["Deliver USM-002"]})


def case_an_accepted_file_keeps_its_role(e):
    """I7 `scope`, in the canon as well: a path accepted as code cannot come back as a test file."""
    lib = "src/a/lib.rs"
    e.submit({lib: "1"}, tests=verifies(lib, "PRD-001"))
    row = e.ns["artifact"](lib, "2", "test", "opus", "claude")
    e.submit({lib: "2"}, artifacts=[row] + [v for v in e.code.artifacts if v.role == "test"], expect="reject")
    assert "changed role" in _refused(e)


def case_every_accepted_file_of_the_work_keeps_its_role(e):
    """I7 `scope`, in the canon as well: work that lists two accepted files and changes the role of one is refused,
    whichever it is."""
    a, b = "src/a/lib.rs", "src/a/more.rs"
    e.submit({a: "1", b: "1"})
    row = lambda p, role: e.ns["artifact"](p, "2", role, "opus", "claude")
    for roles in (("test", "code"), ("code", "test")):
        e.submit({a: "2", b: "2"}, artifacts=[row(p, role) for p, role in zip((a, b), roles)], expect="reject")
        assert "changed role" in _refused(e), roles


def case_a_plan_counts_only_in_work_that_changes_it(e):
    """I7 `scope`, in the canon as well: the plan cites a story that no component serves yet. Work on another story and
    a direct fix, which leave the plan as it stands, do not list that story among their governing items."""
    _two_stories(e, one=False)
    e.add("USM-006", "story", ["USM-001"])
    e.submit({"plan.md": "p"}, plan={"plan.md": ["Deliver USM-002", "Deliver USM-006"]})
    for work in (dict(under=_hand(e, "USM-002"), tests=_T_ONE), {}):
        s = e.submit({_LIB: "one" if work else "fix"}, **work)
        assert "USM-006" not in {k.id for k in s.input_revisions}


def case_a_plan_entry_lists_every_item_it_cites(e):
    """I7 `scope`, in the canon as well: an entry cites two stories. Work under the handoff of the first cannot write it,
    and a direct fix that writes it lists both stories."""
    _two_stories(e, one=False)
    e.add("USM-006", "story", ["USM-001"])
    given = dict(plan={"plan.md": ["Deliver USM-002 and USM-006"]})
    e.submit({"plan.md": "p"}, under=_hand(e, "USM-002"), expect="reject", **given)
    assert "refresh" in _refused(e)
    s = e.submit({"plan.md": "p"}, **given)
    assert {"USM-002", "USM-006"} <= {k.id for k in s.input_revisions}


def case_what_is_wrong_with_the_work_as_such_blocks_as_a_fault_of_the_graph(e):
    """I7 `scope`, in the canon as well: an empty plan, a file listed twice, a role that changed, a file outside the
    handoff, a second name for the work, an item that the handoff does not show and a false list of governing items
    are each a finding of the check `graph` that blocks."""
    lib = "src/a/lib.rs"
    _two_stories(e, one=False)
    e.submit({lib: "1"}, tests=verifies(lib, "PRD-001"))
    check, live = e.log[-1].checks[0], e.ns["live_graph"]()
    assert check.checks == ["graph", "ears-form", "coverage", "run", "signatures"]
    assert check.inputs == sorted(map(e.ns["ref"], live.values())) and len(live) > 2
    row = lambda role, rev="2": e.ns["artifact"](lib, rev, role, "astra", "gpt")
    for detail, files, work in (
            ("plan", {"plan.md": "p"}, dict(plan={"plan.md": []})),
            ("inventory", {}, dict(artifacts=[row("code"), row("code", None)])),
            ("changed role", {}, dict(artifacts=[row("test")])),
            (("write scope", lib), {lib: "2"}, dict(under=_hand(e, "UX-002"))),
            ("work identity", {lib: "2"}, dict(work=" ")),
            ("refresh", {_LIB: "2"}, dict(under=_hand(e, "USM-002"), tests=_T_TWO)),
            ("governing revisions", {lib: "2"}, dict(input_revisions=[])),
            ("governing revisions", {lib: "2"}, dict(input_revisions=[e.ns["item_rev"]("USM-999", 1)]))):
        e.submit(files, expect="reject", **work)
        found = {(f.check, f.disposition) for f in e.log[-1].checks[0].findings if f.detail == detail}
        assert found == {("graph", "block")}, (detail, found)


def case_an_aggregate_is_delivered_with_the_code_that_realizes_it(e):
    """Joined trial: work under the handoff of an aggregate realizes it in the component that serves it."""
    e.add("DOM-000", "aggregate", ["DOM-001"])
    e.change("SYS-002", "serves the aggregate", parents=["SYS-001", "PRD-001", "DOM-000"])
    h = _hand(e, "DOM-000")
    assert h.slice.items[0].id == "DOM-000" and "DOM-000" not in {k.id for k in h.pack.near}
    path = "src/a/entry.rs"
    e.submit({path: "1"}, under=h, declared=[e.ns["sig"]("a::Entry", path, "pub struct Entry", ["DOM-000"])])


def case_a_component_is_delivered_with_the_interface_it_exposes(e):
    """Joined trial: the handoff of a component holds its interface, and the work's signatures may realize it. The code of
    a story in another component, which does not depend on this one, may not, though the pack shows the whole design."""
    e.add("SYS-005", "interface", ["SYS-002"])
    path = "src/a/list.rs"
    h = _hand(e, "USM-002")
    assert "SYS-005" in {k.id for k in h.pack.common} - {k.id for k in h.slice.items}
    e.submit({_LIB: "1"}, under=h, expect="reject",
             declared=[e.ns["sig"]("b::list", _LIB, "pub fn list()", ["SYS-005"])])
    assert "refresh" in _refused(e)
    e.submit({path: "1"}, under=_hand(e, "SYS-002"),
             declared=[e.ns["sig"]("a::list", path, "pub fn list()", ["SYS-005"])])


def case_a_supplement_answers_the_request_of_its_work_among_others(e):
    """I7 `scope`, in the canon as well: two works wait for their runs. The supplement of the later one names the request
    of its own work, which is not the first that is outstanding."""
    works = [e.submit({p: "1"}, runs=None, expect=None) for p in ("src/a/lib.rs", "src/b/lib.rs")]
    assert [q.subjects[0].ref for q in e.ns["outstanding"]()] == [s.work_id for s in works]
    e.supply(works[1].work_id, runs=[])


def case_a_direct_fix_answers_for_every_item_its_test_names(e):
    """Joined trial: a direct fix writes one test of two criteria and answers for both. So does one that rewrites the
    test under the same tags."""
    _two_stories(e, one=False)
    for n in "12":
        s = e.submit({_LIB: "1", _REQ: n}, tests={_REQ: [("t_both", [_LIB], ["ears:USM-003", "ears:USM-005"])]})
        assert s.criteria == ["USM-003", "USM-005"]


def case_a_submission_says_which_work_it_is(e):
    """I7 `scope`, in the canon as well: work is a direct fix or has a handoff, and it names its work ID. A direct fix
    under the ID of a handoff, delegated work without one and a blank ID are each refused, and no request for a repair
    follows, whatever else is wrong with them."""
    lib = "src/a/lib.rs"
    h = _hand(e, "PRD-001")
    for work, over in ((None, dict(hotfix=False)), (" ", {}), (h.work_id, {})):
        e.submit({lib: "1"}, tests=verifies(lib, "PRD-001"), work=work, expect="reject", **over)
        assert "work identity" in _refused(e), (work, over)
        e.submit({lib: "1", "plan.md": "p"}, plan={"plan.md": []}, work=work, expect="reject", **{**over, "runs": None})
        assert e.log[-1].checks[0].findings[0].detail == "plan"
        assert not [q for c in e.log for q in c.requests if q.subjects[0].type == "submission"]
    e.submit({lib: "1"}, tests=verifies(lib, "PRD-001"))


def case_work_that_cannot_be_judged_rests_on_nothing(e):
    """I7 `scope`, in the canon as well: work with a wrong ID, work under a handoff that is no longer current and work
    that names other revisions than it had to read are refused, and none of them has a basis. So a test that fails
    in them counts against nothing."""
    lib = "src/a/lib.rs"
    e.submit({lib: "1"}, tests=verifies(lib, "PRD-001"))
    h = _hand(e, "PRD-001")
    e.change("INT-003", "Nothing is stored for more than a year.")
    for found, over in (("work identity", dict(work=" ")), ("refresh", dict(under=h)),
                        ("governing revisions", dict(input_revisions=[])),
                        ("governing revisions", dict(under=_hand(e, "PRD-001"), input_revisions=[rev(e, "PRD-001")]))):
        s = e.submit({}, failing=("t1",), expect="reject", **over)
        assert found in _refused(e) and s.basis is None, found
        assert e.ns["failures"](e.ns["current"]("PRD-001")) == [], found
        assert bool(e.log[-1].requests) is (found != "work identity"), "work that nobody can name is asked for nothing"


_INVALID = ("block", "invalid_evidence")

_FAILED = ("block", "test failed")


def _but(row, **fields):
    "A copy of a record with other fields."
    out = copy.copy(row)
    vars(out).update(fields)
    return out


def _with(field, change):
    "A fault in one list of the work: `change` gives the new list."
    return lambda s: {field: change(getattr(s, field))}


def case_a_plan_that_cites_a_removed_item_holds_up_a_change_of_the_plan_alone(e):
    """I7 `submission_findings`, in the canon as well: a story that the accepted plan cites is removed. Work on code is
    accepted all the same. A new plan that still cites the story is refused, and one that does not is accepted."""
    e.add("USM-004", "story", ["USM-001"])
    e.submit({"plan.md": "1"}, plan={"plan.md": ["Deliver USM-004"]})
    e.change("USM-004", "gone", removed=True)
    e.submit({"src/a/lib.rs": "1"})
    e.submit({"plan.md": "2"}, plan={"plan.md": ["Deliver USM-004", "Deliver USM-002"]}, expect="reject")
    assert "citation" in _refused(e)
    e.submit({"plan.md": "3"}, plan={"plan.md": ["Deliver USM-002"]})


def case_a_refused_direct_fix_is_answered_by_one_that_covers_it(e):
    """I8 `matches`, in the canon as well: a direct fix is refused, and evidence is asked for the work. Work under a
    handoff does not answer that, nor does a direct fix that lists fewer files, nor one that rests on fewer items.
    A direct fix that lists the same files and rests on the same items does."""
    ns, more = e.ns, "src/b/more.rs"
    _two_stories(e)
    said = {_LIB: [(3, "USM-005")]}
    e.submit({_LIB: "2", more: "1"}, asserts=said, expect="reject")
    q, = e.log[-1].requests
    assert (q.kind, q.subjects[0].type) == ("evidence", "submission") and "USM-005" in ids(q.basis.items)
    for tag, files, over in (("fewer items", {_LIB: "3", more: "2"}, {}),
                             ("a handoff", {_LIB: "4", more: "3"}, dict(tests=_T_TWO, asserts=said)),
                             ("fewer files", {_LIB: "5"}, {})):
        over = dict(over, under=_hand(e, "USM-004")) if tag == "a handoff" else over
        assert not ns["matches"](q, e.submit(files, **over)), tag
    assert ns["matches"](q, e.submit({_LIB: "6", more: "4"}))


def case_a_stale_citation_is_repaired_by_the_plan(e):
    """I8 `matches`, in the canon as well: the pass asks for a repair of a plan entry that cites a removed story. Work on
    code does not answer it, nor does a new plan that is refused or still cites the story. A new plan without the
    citation does."""
    ns = e.ns
    e.add("USM-004", "story", ["USM-001"])
    e.submit({"plan.md": "1"}, plan={"plan.md": ["Deliver USM-004"]})
    e.change("USM-004", "gone", removed=True)
    full_pass(e, ["USM-001"])
    q, = [q for q in ns["outstanding"]() if q.kind == "repair"]
    assert q.subjects[0].type == "plan_entry"
    for work in (dict(files={"src/a/lib.rs": "1"}),
                 dict(files={"plan.md": "2"}, plan={"plan.md": ["Deliver USM-004"]}, expect="reject"),
                 dict(files={"plan.md": "3"}, plan={"plan.md": ["Deliver USM-002"]}, input_revisions=[], expect="reject")):
        assert not ns["matches"](q, e.submit(**work)) and q in ns["outstanding"](), work
    s = e.submit({"plan.md": "4"}, plan={"plan.md": ["Deliver USM-002"]}, answers=[q.id])
    assert [a.id for a in e.log[-1].answers] == [q.id] and q not in ns["outstanding"](), s


def case_a_request_is_answered_by_accepted_work_and_by_the_review_it_names(e):
    """I8 `matches`, in the canon as well: a request for evidence stays open after work that is refused, though that work
    answers for the item and tests it. A request for a review stays open after a review of another item."""
    ns, lib = e.ns, "src/a/lib.rs"
    use_pass(e)
    full_pass(e, ["PRD-001", "PRD-002"])
    asked = lambda kind: {q.subjects[0].ref: q for q in ns["outstanding"]() if q.kind == kind}
    q, tests = asked("evidence")["PRD-001"], verifies(lib, "PRD-001")
    s = e.submit({lib: "1"}, tests=tests, ci_evidence=False, answers=[q.id], expect="reject")
    assert "PRD-001" in s.criteria and e.log[-1].answers == [] and asked("evidence")["PRD-001"] == q
    e.submit({lib: "1"}, tests=tests, answers=[q.id])
    assert [a.id for a in e.log[-1].answers] == [q.id]
    q = asked("review")["PRD-001"]
    full_pass(e, replies=[(e.reply(rev(e, "PRD-002")), [q.id])])
    assert e.log[-1].answers == [] and asked("review")["PRD-001"] == q
    full_pass(e, replies=[(e.reply(rev(e, "PRD-001")), [q.id])])
    assert [a.id for a in e.log[-1].answers] == [q.id]


def case_a_plan_that_no_longer_counts_is_answered_by_a_new_plan(e):
    """I8 `matches`, in the canon as well: the plan cites a story that stands and one that is removed, so it counts for
    neither, and the pass asks for the entry of the story that stands. Work on code leaves that open, though the plan
    still names the story. A plan without the removed story answers it."""
    ns = e.ns
    e.add("USM-004", "story", ["USM-001"])
    e.submit({"plan.md": "1"}, plan={"plan.md": ["Deliver USM-002", "Deliver USM-004"]})
    e.change("USM-004", "gone", removed=True)
    full_pass(e, ["USM-002"])
    q, = [q for q in ns["outstanding"]() if q.subjects[0].ref == "USM-002" and getattr(q.detail, "detail", "") == "plan"]
    accepted = ns["accepted"]
    for files, answers in (({"src/a/lib.rs": "1"}, False), ({"plan.md": "2"}, True)):
        before = accepted()
        s = e.submit(files, plan={"plan.md": ["Deliver USM-002"]} if answers else None)
        ns["accepted"] = lambda: before                     # an answer is judged before the work counts as accepted
        assert ns["matches"](q, s) is answers, files
        ns["accepted"] = accepted


def case_a_story_out_of_the_plan_is_answered_by_a_plan_that_names_it(e):
    """I8 `matches`, in the canon as well: the pass asks for the plan entry of a story. A plan that names another story
    does not answer it, nor does the story's delivery, and a plan that names the story does."""
    ns = e.ns
    _two_stories(e, one=False)
    full_pass(e, ["USM-002", "USM-004"])
    q, = [q for q in ns["outstanding"]() if q.subjects[0].ref == "USM-004" and getattr(q.detail, "detail", "") == "plan"]
    assert not ns["matches"](q, e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO))
    for n, stories in enumerate((["USM-002"], ["USM-002", "USM-004"])):
        e.submit({"plan.md": str(n)}, plan={"plan.md": [f"Deliver {k}" for k in stories]}, answers=[q.id])
        assert [a.id for a in e.log[-1].answers] == [q.id] * n


def case_a_realization_is_answered_by_a_derivation_from_its_item(e):
    """I8 `matches`, in the canon as well: a requirement asks for an epic. A derivation that writes an epic of it
    answers, whatever else it writes. A story of the requirement alone or an epic of another requirement does not, nor
    would the same draft if it had failed, had another governing item or had been a repair, nor work on code."""
    ns = e.ns
    e.add("PRD-005", "functional_requirement", ["INT-001"], "The system shall print contacts.")
    full_pass(e, ["PRD-005"])
    q, = [q for q in ns["outstanding"]() if q.subjects[0].ref == "PRD-005" and q.kind == "realization"]
    s = e.submit({"src/a/lib.rs": "1"})
    t, other = rev(e, "PRD-005"), rev(e, "PRD-001")
    epic = lambda parent: e.item("USM-new", "epic", [parent])
    story = e.item("USM-two", "story", ["USM-001", "PRD-005"], "A user prints a contact.")
    ran = lambda roots, *items: e.generate("derive", "usm", roots, items)[0]
    u = ran([t], epic("PRD-005"))
    for v, answers in ((u, True), (ran([t, other], epic("PRD-005"), story), True), (ran([t, other], story), False),
                       (ran([t, other], story, epic("PRD-005")), True), (ran([other, t], epic("PRD-001")), False)):
        assert v.outcome == "ok" and ns["matches"](q, v) is answers
    for v in (_but(u, outcome="failed"), _but(u, roots=[other]), _but(u, task="repair"), s):
        assert not ns["matches"](q, v)


def case_a_derivation_is_answered_by_one_that_writes_every_child_anew(e):
    """I8 `matches`, in the canon as well: a capability changes its meaning, and a derivation of its requirements is
    asked for. A derivation from it into that tier that writes its child again, and nothing that the graph check
    refuses, answers. One that failed, leaves the child out, names the capability second or goes elsewhere does not."""
    ns = e.ns
    c = _accepted(e, e.item("INT-001", "capability", text="Store everything"))
    q, = [q for q in c.requests if q.kind == "derive" and q.detail == "prd"]
    t = _now(e, "INT-001")
    child = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store everything.")
    more = e.item("PRD-new", "functional_requirement", ["INT-001"], "No EARS here.")
    u, _ = e.generate("derive", "prd", [t], [child])
    assert u.outcome == "ok" and ns["matches"](q, u)
    for tag, v in {"failed": _but(u, outcome="failed"), "nothing": _but(u, outputs=[]), "a repair": _but(u, task="repair"),
                   "another tier": _but(u, tier="usm"), "second": _but(u, roots=[rev(e, "INT-002"), t]),
                   "first of two": _but(u, roots=[t, rev(e, "INT-002")])}.items():
        assert ns["matches"](q, v) is (tag == "first of two"), tag
    v, _ = e.generate("derive", "prd", [t], [child, more])
    assert v.outcome == "ok" and len(v.outputs) == 2 and not ns["matches"](q, v), "one of them is no EARS statement"


def case_a_derivation_into_one_tier_owes_every_child_there_and_no_other(e):
    """I8 `matches`, in the canon as well: a requirement with two epics, a context and components changes its meaning. The
    derivation of its epics is answered by one that writes both, and not by one that leaves out either."""
    ns = e.ns
    e.add("USM-004", "epic", ["PRD-001"])
    c = _accepted(e, e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store everything."))
    q, = [q for q in c.requests if q.kind == "derive" and q.detail == "usm"]
    epic = lambda id: e.item(id, "epic", ["PRD-001"], "Everything anew.")
    for written, answers in ((["USM-001"], False), (["USM-004"], False), (["USM-001", "USM-004"], True)):
        u, _ = e.generate("derive", "usm", [_now(e, "PRD-001")], [epic(k) for k in written])
        assert u.outcome == "ok" and ns["matches"](q, u) is answers, written


def case_a_refused_delivery_is_answered_by_a_new_handoff_that_governs_its_items(e):
    """I8 `matches`, in the canon as well: the request that follows a refused delivery is answered by a new handoff that
    governs its story, alone or with others. The old handoff, one of a requirement above the story, one whose slice
    has changed since and work do not answer it. A change of the story's criterion ends the request."""
    ns = e.ns
    _two_stories(e, one=False)
    old = _hand(e, "USM-002")
    s = e.submit({_LIB: "1"}, under=old, tests=_T_ONE, failing=("t_one",), expect="reject")
    q, = e.log[-1].requests
    assert q.kind == "handoff" and q in ns["outstanding"]()
    other = e.submit({"src/a/lib.rs": "1"})
    new, both = _hand(e, "USM-002"), _hand(e, "USM-002", "USM-004")
    for v, answers in ((new, True), (both, True), (old, False), (_hand(e, "PRD-001"), False), (_hand(e, "USM-004"), False),
                       (s, False), (other, False)):
        assert ns["matches"](q, v) is answers
    e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    assert not ns["matches"](q, new) and ns["matches"](q, _hand(e, "USM-002")) and q not in ns["outstanding"]()


def case_missing_runs_are_answered_by_a_supplement_alone(e):
    """I8 `matches`, in the canon as well: the request for the runs of a waiting delivery is not answered by a handoff or
    by another work."""
    ns = e.ns
    _two_stories(e, one=False)
    e.submit({_LIB: "1"}, under=_hand(e, "USM-002"), tests=_T_ONE, runs=None, expect=None)
    q, = e.log[-1].requests
    assert not ns["matches"](q, _hand(e, "USM-002")) and not ns["matches"](q, e.submit({"src/a/lib.rs": "1"}))


def case_a_refused_direct_fix_is_answered_by_another_that_covers_it(e):
    """I8 `matches`, in the canon as well: the request that follows a refused direct fix is answered by an accepted direct
    fix, another work, that rests on the same items and lists the same files. Nothing less answers."""
    ns, lib = e.ns, "src/a/lib.rs"
    given = dict(tests=verifies(lib, "PRD-001"))
    old = e.submit({lib: "1"}, failing=("t1",), expect="reject", **given)
    q, = e.log[-1].requests
    s = e.submit({lib: "2"}, **given)
    assert q.kind == "evidence" and ns["matches"](q, s)
    fewer = _but(s.basis, items=[k for k in s.basis.items if k.id != "PRD-001"])
    for tag, fields in {"under a handoff": dict(hotfix=False), "refused": dict(verdict="reject"),
                        "waiting": dict(verdict=None), "the same work": dict(work_id=old.work_id),
                        "fewer files": dict(artifacts=s.artifacts[1:]), "fewer items": dict(basis=fewer)}.items():
        assert not ns["matches"](q, _but(s, **fields)), tag


def case_a_request_for_code_is_answered_by_work_that_rests_on_the_item(e):
    """I8 `matches`, in the canon as well: code is asked for an aggregate. The work that first realizes it answers. After
    that, a story's work that changes the file and does not rest on the aggregate leaves such a request open, and a
    direct fix to the file answers it. No work answers a request for a review."""
    ns = e.ns
    _two_stories(e, one=False)
    e.add("DOM-002", "aggregate", ["DOM-001"])
    line = e.line()
    for kind, detail in (("code", "asked for"), ("review", "independent judgment")):
        ns["need"](line, ns["current"]("DOM-002"), kind, detail)
    code, review = line.requests
    accepted = ns["accepted"]
    for n, work, answers in (("1", dict(declared=[ns["sig"]("b::Entry", _LIB, "pub struct Entry", ["DOM-002"])]), True),
                             ("2", dict(tests=_T_ONE), False), ("3", {}, True)):
        before = accepted()
        s = e.submit({_LIB: n}, under=None if answers else _hand(e, "USM-002"), **work)
        ns["accepted"] = lambda: before                     # an answer is judged before the work counts as accepted
        assert ("DOM-002" in {k.id for k in s.basis.items}) is answers
        assert bool(ns["matches"](code, s)) is answers and not ns["matches"](review, s)
        ns["accepted"] = accepted


def case_a_request_for_code_is_answered_by_work_that_runs_the_items_tests(e):
    """I8 `matches`, in the canon as well: a requirement has an assertion in one component and its test in another. Work
    under its handoff that changes the asserting code without that test is accepted, since the test stands, and leaves a
    request for the requirement's code open. The same work with the test answers it."""
    ns, a = e.ns, "src/a/lib.rs"
    given = dict(asserts={a: [(3, "PRD-001")]})
    e.submit({a: "1", _LIB: "1"}, tests=verifies(_LIB, "PRD-001"), **given)
    line = e.line()
    ns["need"](line, ns["current"]("PRD-001"), "code", "asked again")
    q, = line.requests
    accepted = ns["accepted"]
    for n, rerun in (("2", []), ("3", ["t1"])):
        before = accepted()
        s = e.submit({a: n}, under=_hand(e, "PRD-001"), rerun=rerun, **given)
        ns["accepted"] = lambda: before                     # an answer is judged before the work counts as accepted
        assert s.criteria == ["PRD-001"] and bool(ns["matches"](q, s)) is bool(rerun)
        ns["accepted"] = accepted


def case_a_replacement_is_answered_by_a_repair_that_writes_the_item(e):
    """I8 `matches`, in the canon as well: a human turns a requirement down and asks for it anew. A repair that writes
    the requirement answers. One that writes another item, or a derivation that writes the requirement, does not."""
    ns = e.ns
    use_pass(e)
    t = rev(e, "PRD-002")
    e.replies[:] = [e.reply(t, False, note="still wrong") for _ in range(3)]
    full_pass(e, replies=[(e.reply(t, False, note="wrong"), [])])
    d, = [q for q in ns["entries"]() if ns["entry_open"](q) and q.type == "dispute"]
    full_pass(e, decisions=[e.decision("reject", entry=d.id, redirect=[t.id], reason="write it anew")])
    q, = [q for q in ns["outstanding"]() if q.subjects[0].ref == t.id and q.kind == "repair"]
    e.drafts.append(e.result([e.item("PRD-002", "functional_requirement", ["INT-002"], "The system shall export names.")],
                             reason="written anew"))
    u = ns["generate"]("repair", "prd", [t])
    assert u.outcome == "ok" and ns["matches"](q, u)
    for v in (_but(u, outputs=[]), _but(u, outputs=[rev(e, "PRD-001")]), _but(u, task="derive"), _but(u, task="round")):
        assert not ns["matches"](q, v)
    alternative = _but(q, detail="reviewed alternative")
    assert ns["matches"](alternative, _but(u, task="round")) and not ns["matches"](alternative, u), "that is a round's"


def case_an_accepted_test_runs_again_where_its_component_depends_on_the_changed_one(e):
    """Story delivery: a test runs again when a component changes that its own component depends on, at any distance,
    though it names no file of it. It does not when a component changes that depends on its own."""
    a, b, c = "src/a/lib.rs", "src/b/lib.rs", "src/c/lib.rs"
    e.add("SYS-005", "component", ["SYS-001", "PRD-001"], owns=["src/c"], depends_on=["SYS-002"])
    e.submit({a: "1", b: "1", c: "1"}, tests={"src/a/tests/a.rs": [("t_a", [a], ["ears:PRD-001"])],
                                              "src/b/tests/b.rs": [("t_b", [b], ["ears:PRD-001"])],
                                              "src/c/tests/c.rs": [("t_c", [c], ["ears:PRD-001"])]})
    owed = lambda e: [u.ref for f in e.log[-1].checks[0].findings if f.detail == "not run" for u in f.subjects]
    for path, reached in ((b, ["t_a", "t_b", "t_c"]), (a, ["t_a", "t_c"]), (c, ["t_c"])):
        e.submit({path: "2"}, rerun=[], expect="reject")
        assert sorted(owed(e)) == reached and _refused(e) == ["not run"], path
        assert {f.check for f in e.log[-1].checks[0].findings if f.detail == "not run"} == {"run"}
    e.submit({b: "3"}, rerun=["t_a", "t_b"], expect="reject")
    assert owed(e) == ["t_c"]


def case_the_runs_of_work_that_does_not_say_what_it_is_count_for_nothing(e):
    """I7 `run`, in the canon as well: work with a false list of governing items or a file listed twice is refused, and
    none of its runs is valid. A test whose tags name no item has no valid run either. So none of them fails a test."""
    more = "src/a/more.rs"
    listed = lambda s: dict(input_revisions=[])
    twice = _with("artifacts", lambda vs: [_but(v, rev=None) for v in vs if v.ref == more] + vs)
    untold = _with("tests", lambda ts: [ts[0], _but(ts[1], tags=[])])
    for spoil, runs, found, left in ((lambda s: {}, "accept", set(), ["t1", "t2"]), (listed, "reject", set(), []),
                                     (twice, "reject", {_INVALID}, []), (untold, "reject", set(), ["t1"])):
        assert _spoiled(e, spoil, runs, more=(more,)) == found
        assert [r.test_id for r in e.others[-1].work[-1].valid_runs] == left
        fails = {_FAILED} if runs == "accept" else set()
        assert _spoiled(e, spoil, failing=("t2",), more=(more,)) == found | fails


def case_a_kept_test_has_to_pass_though_its_tags_no_longer_fit(e):
    """Joined trial: a criterion loses its unwanted condition, which its test still names. The story next door has to run
    the test again: it is refused while the test fails and accepted when it passes."""
    _two_stories(e, one=False)
    e.change("USM-003", "If saving fails, then the system shall say so.")
    e.submit({_LIB: "one"}, under=_hand(e, "USM-002"), tests={
        _ONE: [("t_one", [_LIB], ["ears:USM-003", "negative:USM-003"])]})
    e.change("USM-003", "The system shall save.")
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO, failing=("t_one",), expect="reject")
    assert _refused(e) == ["test failed"]
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO)


def case_outcomes_rest_on_what_the_submission_check_read(e):
    """Joined trial and D58: the pass that follows a submission may bring a rewording into force, and its line then also
    holds the check of that review, which read the few items the review rests on. The evidence of an accepted
    delivery and the failure of a refused one stand on what the submission check read."""
    ns = e.ns
    _two_stories(e)
    lines, now = ns["lines"], lambda: (_evidence(e, "USM-003"), len(ns["failures"](ns["current"]("USM-003"))))
    later = ns["evaluation"]("review", rev(e, "INT-001"), ["reviews/0"], [rev(e, "INT-001")], ["review"], [])
    ns["lines"] = lambda: [_but(c, checks=c.checks + [later]) if c.entry_tier == "code" else c for c in lines()]
    assert len(ns["lines"]()[-1].checks) == 2 and now() == (["t_one"], 0)
    ns["lines"] = lines
    e.submit({}, failing=("t_one",), expect="reject")
    before = now()
    ns["lines"] = lambda: [_but(c, checks=c.checks + [later]) if c.entry_tier == "code" else c for c in lines()]
    assert before[1] == 1 and now() == before


def case_a_failure_counts_for_the_first_item_of_the_project(e):
    """D58, in the canon as well: the invariant with the lowest ID of the project fails its test in work that changes
    nothing, and the failure counts."""
    ns = e.ns
    e.add("DOM-002", "aggregate", ["DOM-001"])
    e.add("DOM-000", "invariant", ["DOM-002"], "The aggregate shall hold one address.")
    e.submit({_LIB: "1"}, tests={_REQ: [("t_rule", [_LIB], ["ears:DOM-000"])]})
    e.submit({}, failing=("t_rule",), expect="reject")
    assert e.log[-1].checks[0].inputs[0].id == "DOM-000" and len(ns["failures"](ns["current"]("DOM-000"))) == 1


def case_a_criterion_written_after_a_delivery_begins_without_evidence(e):
    """Joined trial: a test cannot name a criterion that is not written yet, whoever delivers it. Once it is written, the
    earlier deliveries say nothing of it, and its evidence begins with a delivery of its own."""
    _two_stories(e)
    early = {_REQ: [("t_early", [_LIB], ["ears:USM-007"])]}
    for under in (None, _hand(e, "USM-004")):
        e.submit({_LIB: "two"}, under=under, tests={**early, **_T_TWO}, expect="reject")
        assert {"tags", "target"} <= set(_refused(e))
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO)
    e.add("USM-007", "acceptance_criterion", ["USM-004"], "When a user closes a contact, the system shall keep it.")
    assert _evidence(e, "USM-007") == [] and _evidence(e, "USM-005") == ["t_two"]
    e.submit({_LIB: "three"}, under=_hand(e, "USM-004"), tests=early)
    assert _evidence(e, "USM-007") == ["t_early"]


def case_every_test_of_an_item_is_its_evidence(e):
    """Joined trial: a criterion has two tests. A later delivery that reaches neither leaves both as its evidence, and
    so does one that runs both again."""
    _two_stories(e, one=False)
    both = _T_ONE[_ONE] + [("t_more", [_LIB], ["ears:USM-003"])]
    e.submit({_LIB: "one"}, under=_hand(e, "USM-002"), tests={_ONE: both})
    assert e.log[-1].requests == [], "accepted work is asked for nothing"
    for files, rerun in (({"src/a/lib.rs": "1"}, []), ({_LIB: "two"}, ["t_one", "t_more"])):
        e.submit(files, rerun=rerun)
        assert _evidence(e, "USM-003") == ["t_more", "t_one"], files


def case_refused_work_is_asked_for_a_handoff_of_what_it_governed_wrote_and_changed(e):
    """Joined trial: work under the handoff of a story that no component serves changes the code of a component and writes
    a neighbour's test in another, which does not depend on the first. The request for a new handoff names the story,
    the neighbour's criterion and both components."""
    _two_stories(e, one=False)
    e.add("USM-006", "story", ["USM-001"])
    e.add("SYS-005", "component", ["SYS-001", "PRD-001"], owns=["src/c"])
    e.submit({_LIB: "1"}, under=_hand(e, "USM-006"), tests={"src/c/tests/two.rs": _T_TWO[_TWO]}, expect="reject")
    q, = e.log[-1].requests
    assert q.kind == "handoff" and {"USM-006", "USM-005", "SYS-004", "SYS-005"} <= {k.id for k in q.basis.items}


def case_work_that_waits_is_asked_on_all_it_rests_on(e):
    """I8 `check_submission`, in the canon as well: the request for the missing runs of a delivery rests on the slice of
    its handoff, also on a criterion that no test can cover, and that of a changed plan on the items the plan cites, also
    on a story that no component serves."""
    _two_stories(e, one=False)
    e.add("USM-007", "acceptance_criterion", ["USM-002"], "The system shall please.", untestable_reason="taste")
    e.add("USM-006", "story", ["USM-001"])
    waits = dict(runs=None, runner_outcomes=[], expect=None)
    works = [e.submit({_LIB: "one"}, under=_hand(e, "USM-002"), tests=_T_ONE, **waits),
             e.submit({"src/a/lib.rs": "1", "plan.md": "1"}, plan={"plan.md": ["Deliver USM-006"]}, **waits)]
    for s, c in zip(works, e.log[-2:]):
        q, = c.requests
        assert q.basis.items == s.basis.items and c.entry_tier == "code"
    assert "USM-007" in {k.id for k in works[0].basis.items} and "USM-006" in {k.id for k in works[1].basis.items}


def case_a_failed_runner_marks_what_its_work_rests_on(e):
    """I7 `submission_findings`, in the canon as well: work that changes nothing runs a check that fails. The pass looks
    at every item the work rests on, so the component is in drift at once. Work that changes nothing and only waits
    for its build has the pass look at none, and work that rests on nothing marks nothing."""
    o, work = _linted(e, "lint")
    use_pass(o)
    good = work("SYS-002", "src/a/x.rs", None, lint="pass")
    assert o.log[-1].items == [] and "SYS-002" in ids(good.basis.items)
    bad = work("SYS-002", "src/a/x.rs", "reject", lint="fail")
    assert {f.detail for f in o.log[-1].checks[0].findings} == {"runner failed", "build"}
    assert set(ids(bad.basis.items)) <= set(ids(o.log[-1].items)) and o.ns["current"]("SYS-002").status == "drift"
    worse = work("SYS-002", "src/a/x.rs", "reject", other="pass", lint="fail")
    assert [f.detail for f in o.log[-1].checks[0].findings][:2] == ["invalid_evidence", "runner failed"]
    assert set(ids(worse.basis.items)) <= set(ids(o.log[-1].items)), "whatever else is wrong with it"
    named = dict(artifacts=bad.artifacts, input_revisions=bad.input_revisions)
    digest = o.ns["inputs_digest"](o.ns["submission"]("0.4.0", " ", True, **named))
    s = o.submit({}, work=" ", expect="reject", **named, runner_outcomes=[
        o.ns["runner_outcome"](k, v, digest) for k, v in (("lint", "fail"), ("unit", "pass"))])
    assert s.basis is None and {"runner failed", "work identity"} <= {f.detail for f in o.log[-1].checks[0].findings}
    assert o.log[-1].items == []


def case_a_changed_plan_has_the_pass_look_at_the_stories_it_names_or_drops(e):
    """I7 `submission_findings`, in the canon as well: a plan that takes a story in or leaves one out has the pass look
    at that story, and at no story that stays in or out. A plan that is refused has it look at none."""
    e.add("USM-004", "story", ["USM-001"])
    e.add("USM-005", "story", ["USM-001"])
    use_pass(e)

    def looked(n, *entries, **over):
        e.submit({"plan.md": str(n)}, plan={"plan.md": [f"Deliver {k}" for k in entries]}, **over)
        return {k for k in ids(e.log[-1].items) if k in ("USM-002", "USM-004", "USM-005")}
    assert looked(1, "USM-002", "USM-004") == {"USM-002", "USM-004"}
    assert looked(2, "USM-004", "USM-002") == set()
    assert looked(3, "USM-005", "USM-002", "PRD-999", expect="reject") == set()
    assert looked(4, "USM-005", "USM-002") == {"USM-004", "USM-005"}


def _spoiled(e, spoil=lambda s: {}, verdict="reject", lint=False, more=(), **work):
    """What the submission check says of the run of a direct fix with one fault, as pairs of disposition and detail.
    `spoil` gives the fields of the finished work that are at fault, and the runs that named what went in name it as
    it is with them. The first test also runs the files in `more`. `lint` adds a runner, of that family where it names one."""
    o = project(e.source)
    e.others.append(o)
    ns, lib = o.ns, "src/a/lib.rs"
    if lint:
        ns["config"] = type(ns["config"])("0.4.0", runners=[
            ns["runner"]("lint", "lint" if lint is True else lint, "src"), ns["runner"]("unit", "tests", "workspace")])
    check = ns["check_submission"]

    def judged(s):
        bad = _but(s, **spoil(s))
        then, now = ns["inputs_digest"](s), ns["inputs_digest"](bad)
        renewed = lambda rows: rows and [_but(r, inputs=now) if r.inputs == then else r for r in rows]
        return check(_but(bad, runs=renewed(bad.runs), runner_outcomes=renewed(bad.runner_outcomes)))
    ns["check_submission"] = judged
    given = dict(tests={"src/a/tests/lib.rs": [("t1", [lib, *more], ["ears:PRD-001"]), ("t2", [lib], ["ears:PRD-001"])]})
    o.submit({p: "1" for p in (lib, *more)}, expect=verdict, **{**given, **work})
    return {(f.disposition, f.detail) for f in o.log[-1].checks[0].findings if f.check == "run"}


def case_a_runner_reports_once_on_what_was_submitted(e):
    """I7 `run`, in the canon as well: each configured runner in scope reports one outcome, pass or fail, on exactly
    what was submitted, and the tests' runner says what its tests say. Anything else is invalid evidence, a report
    that is missing is waited for, and a runner of another kind that fails refuses the work."""
    reports = lambda change: _with("runner_outcomes", change)
    assert _spoiled(e, verdict="accept") == _spoiled(e, verdict="accept", lint=True) == set()
    assert _spoiled(e, failing=("t2",)) == {_FAILED}
    assert _spoiled(e, reports(lambda rs: []), None) == {("incomplete", "runner")}
    assert _spoiled(e, reports(lambda rs: rs[1:]), None, lint=True) == {("incomplete", "runner")}
    for tag, change in {
            "a runner that nobody configured": lambda rs: rs + [_but(rs[0], runner="other")],
            "such a runner before the others": lambda rs: [_but(rs[0], runner="other")] + rs,
            "two reports of one runner": lambda rs: rs + rs,
            "two reports, the second on something else": lambda rs: rs + [_but(rs[0], inputs="0")],
            "a report on something else": lambda rs: [_but(rs[0], inputs="0")],
            "neither pass nor fail": lambda rs: [_but(rs[0], outcome="skipped")],
            "it fails and no test does": lambda rs: [_but(rs[0], outcome="fail")]}.items():
        assert _spoiled(e, reports(change)) == {_INVALID}, tag
    assert _spoiled(e, reports(lambda rs: [_but(rs[0], outcome="pass")]), failing=("t2",)) == {_INVALID}
    second = reports(lambda rs: [rs[0], _but(rs[1], outcome="pass")])
    assert _spoiled(e, second, failing=("t2",), lint="tests") == {_FAILED}, "each of two test runners says what its own do"
    first = lambda **fields: reports(lambda rs: [_but(rs[0], **fields)] + rs[1:])
    assert _spoiled(e, first(outcome="fail"), lint=True) == {("block", "runner failed")}
    assert _spoiled(e, first(outcome="skipped"), lint=True) == {_INVALID}
    assert _spoiled(e, first(outcome="fail", inputs="0"), lint=True) == {_INVALID}


def case_a_run_belongs_to_a_test_and_to_what_was_submitted(e):
    """I7 `run`, in the canon as well: a run names a submitted test, what was submitted and the tests' runner, and it
    passed or failed. Every submitted test has one run. Anything else is invalid evidence, and work without runs
    waits for them, unless it changes a plan alone."""
    runs = lambda change: _with("runs", change)
    for tag, change in {
            "a test that was not submitted": lambda rs: rs + [_but(rs[0], test_id="t9")],
            "a run of something else": lambda rs: [_but(rs[0], inputs="0"), rs[1]],
            "neither pass nor fail": lambda rs: [rs[0], _but(rs[1], outcome="skipped")],
            "a runner that nobody configured": lambda rs: [_but(rs[0], runner="other"), rs[1]],
            "a test without a run": lambda rs: rs[:1],
            "a test with two": lambda rs: rs + rs[:1]}.items():
        assert _spoiled(e, runs(change)) == {_INVALID}, tag
    assert _spoiled(e, runs(lambda rs: [_but(rs[0], runner="lint"), rs[1]]), lint=True) == {_INVALID}
    waiting = {("incomplete", "runs")}
    assert _spoiled(e, runs(lambda rs: None), None) == _spoiled(e, runs(lambda rs: None), None, tests={}) == waiting
    bare = lambda s: dict(artifacts=[], runs=None)
    assert _spoiled(e, bare) == {_INVALID} | waiting, "tests alone wait for their runs, and name files that are not there"
    e.submit({"plan.md": "p"}, plan={"plan.md": ["Deliver USM-002"]}, runs=None)
    e.submit({"plan.md": "q", "src/a/lib.rs": "1"}, plan={"plan.md": ["Deliver USM-002 first"]}, runs=None, expect=None)


def case_a_test_names_itself_its_file_and_the_code_it_runs(e):
    """I7 `run`, in the canon as well: a test has an ID of its own, a file submitted as a test and at least one file
    submitted as code that it runs, written by another model family. Anything else is invalid evidence."""
    lib, at = "src/a/lib.rs", "src/a/tests/lib.rs"

    def tests(**fields):
        return _with("tests", lambda ts: [_but(ts[0], **fields)] + ts[1:])

    def rows(role=None, drop=None):
        return _with("artifacts", lambda vs: [_but(v, role=role[1]) if role and v.ref == role[0] else v
                                              for v in vs if v.ref != drop])
    for tag, spoil in {
            "a test without code": tests(exercises=[]),
            "code that was not submitted": tests(exercises=[lib, "src/a/more.rs"]),
            "code that was not submitted, named first": tests(exercises=["src/a/more.rs", lib]),
            "a test that runs a test file": tests(exercises=[lib, at]),
            "a test file that was not submitted": tests(artifact="src/a/tests/more.rs"),
            "a test file submitted as code": rows(role=(at, "code"))}.items():
        assert _INVALID in _spoiled(e, spoil), tag

    more = "src/a/tests/more.rs"
    other = _with("artifacts", lambda vs: [_but(v, model="astra", family="gpt") if v.ref == more else v for v in vs])
    assert _spoiled(e, other, more=(more,)) == {_INVALID}, "a test that runs a test file of another family"

    def named(id):
        return lambda s: dict(tests=[_but(s.tests[0], id=id), s.tests[1]], runs=[_but(s.runs[0], test_id=id), s.runs[1]])
    assert _spoiled(e, named(" ")) == _spoiled(e, named("t2")) == {_INVALID}
    twice = lambda s: {**named("t2")(s), "runs": None}
    assert _spoiled(e, twice) == {_INVALID, ("incomplete", "runs")}, "also before they have run"
    assert _spoiled(e, tester=("astra", "gpt")) == {_INVALID}
    assert _spoiled(e, tester=("astra", "claude"), verdict="accept") == set()
    other = "src/a/more.rs"
    same = _with("artifacts", lambda vs: [_but(v, family="claude") if v.ref == other else v for v in vs])
    assert _spoiled(e, verdict="accept", more=[other]) == set()
    assert _spoiled(e, same, more=[other]) == {_INVALID}, "one file of two by the family that wrote the test"


def case_work_by_an_unknown_author_waits_for_the_name(e):
    """I7 `run`, in the canon as well: work waits for the model and family of each file's author, and a test for those
    of its own file and of the code it runs."""
    names, authors = ("incomplete", "attribution"), ("incomplete", "authorship")
    assert _spoiled(e, verdict=None, tests={}, by=(None, "gpt")) == {names}
    assert _spoiled(e, verdict=None, by=("astra", None)) == {names, authors}
    assert _spoiled(e, verdict=None, tester=("opus", " ")) == {names, authors}


def case_code_waits_for_its_build(e):
    """I7 `run`, in the canon as well: work that lists code of a component needs a build that ran the assertions. Without
    the report it waits, and a build that left them out refuses it. A file that is deleted, a test file and a plan need
    none."""
    lib, build = "src/a/lib.rs", ("incomplete", "build")
    assert _spoiled(e, verdict=None, ci_evidence=None) == _spoiled(e, verdict=None, tests={}, ci_evidence=None) == {build}
    assert _spoiled(e, ci_evidence=False) == {("block", "inactive assertions")}
    e.submit({lib: "1"}, tests={})
    e.submit({"src/a/notes.txt": "1", lib: "2"}, ci_evidence=None, expect=None)
    e.submit({lib: None}, ci_evidence=None)
    e.submit({"src/a/tests/lib.rs": "1"}, ci_evidence=None)
    e.submit({"plan.md": "p"}, plan={"plan.md": ["Deliver USM-002"]}, ci_evidence=None)


def case_a_changed_build_file_waits_for_a_build_of_the_code_beside_it(e):
    """I7 `run`, in the canon as well: work that changes a build file, alone or with another file, waits for a build
    where the accepted work holds code of the binding, whatever else it holds. Where it holds none, no build is asked.
    A build file that goes is a change like one that comes."""
    for n, (held, waits) in enumerate(((["src/a/lib.rs"], True), (["src/a/lib.rs", "src/a/notes.txt"], True),
                        (["src/a/notes.txt", "src/a/lib.rs"], True), (["src/a/notes.txt"], False),
                        (["src/a/tests/lib.rs"], False))):
        for more in ({}, {f"src/a/other{n}{k}.txt": "1" for k in range(9)}):
            o = project(e.source)
            e.others.append(o)
            o.submit({p: "1" for p in held})
            o.submit({"src/a/Cargo.toml": "1", **more}, ci_evidence=None, expect=None if waits else "accept")
            assert ("build" in [f.detail for f in o.log[-1].checks[0].findings]) is waits, (held, more)
    e.submit({"src/a/lib.rs": "1"})
    for name in ("Cargo.toml", "Cargo.lock", ".cargo/config.toml", "build.rs"):
        e.submit({f"src/a/{name}": "1"}, ci_evidence=None, expect=None)
        e.submit({f"src/a/{name}": "1"}, ci_evidence=True)
        e.submit({f"src/a/{name}": None}, ci_evidence=None, expect=None)


SWEPT = ("says", "shown", "scope", "run", "submission_findings", "matches", "check_submission")

DROPPED = (
    "story delivery: a handoff proves its governing items alone",
    "story delivery: a story may realize what its slice holds and not what its pack shows",
    "story delivery: a handoff proves one step down",
    "story delivery: a kept test may stay away",
    "story delivery: every accepted test has to run again",
    "story delivery: a direct fix answers for what it writes and not for what it runs",
    "story delivery: a direct fix may add an assertion without a test",
    "story delivery, repair 6: a direct fix answers for what it has to run again",
    "story delivery: work under a handoff answers for what its tests name as well",
    "story delivery: evidence ends with the code, as today",
    "story delivery: a rerun is evidence, as today",
    "story delivery, repair 4: evidence stands for a test file that was rewritten",
)

EXCUSED_NODES = {
}

# label -> (text in the trial, replacement)
NAMED = {
    "joined trial: a direct fix answers for every test it runs": (
        "{k for k in mine if is_ears(g[k])}", "{k for t in s.tests for k in tags(t,\"ears\") if k in g}"),
    "joined trial: work under a handoff answers for what it writes as well": (
        "    need = set(h.criteria) & g.keys() if h else {k for k in mine if is_ears(g[k])}\n",
        "    need = {k for k in mine if is_ears(g[k])} | (set(h.criteria) & g.keys() if h else set())\n"),
    "joined trial: a story may realize what its slice holds and not what its pack shows": (
        "for t in expected + h.pack.near if in_force([t])", "for t in expected if in_force([t])"),
    "joined trial: a handoff proves its governing items alone": (
        "    below = closure(ids,realizing)\n", "    below = set(ids)\n"),
    "joined trial: a handoff proves one step down": (
        "    below = closure(ids,realizing)\n", "    below = set(ids)\n    below |= {j for k in below for j in realizing(k)}\n"),
    "joined trial: a test that the work reaches may stay away": (
        "            emit(\"run\",\"block\",\"not run\",t)\n", "            emit(\"run\",\"incomplete\",\"not run\",t)\n"),
    "joined trial: every accepted test has to run again": (
        "        if t not in s.tests and reaches(changed(a,b),t,g):\n", "        if t not in s.tests:\n"),
    "joined trial: any run of a test is evidence": (
        "[t for t in mine if i.id in s.criteria or t in stood]", "mine"),
    "joined trial: a run by another ends the evidence": (
        "[t for t in mine if i.id in s.criteria or t in stood]", "[t for t in mine if i.id in s.criteria]"),
    "joined trial: evidence begins with a test that stood": (
        "if i.id in s.criteria or t in stood]", "if t in stood]"),
    "joined trial: a run by another renews evidence whatever the item says now": (
        "        if mine and shown(s,i,g):\n", "        if mine:\n"),
    "joined trial: evidence outlives the code it ran on": (
        "[t for t in held if not reaches(changed(code,b),t,g)]", "list(held)"),
    "joined trial: evidence holds for a test that is gone": (
        "    return [t for t in held if t in a.tests]\n", "    return held\n"),
    "joined trial: a statement says its own words alone": (
        "    m = closure({i.id},lambda k: [p.id for p in g.values() if uses(g[k],p) or (\n",
        "    m = closure({i.id},lambda k: [p.id for p in g.values() if False and (\n"),
    "joined trial: a statement brings every parent": (
        "p.id in g[k].derives_from\n                           and p.kind in (\"aggregate\",\"screen\",\"container\",\"component\"))",
        "p.id in g[k].derives_from)"),
    "joined trial: whatever a statement refers to brings its own in turn": (
        "        is_ears(g[k]) and (p.id in", "        (p.id in"),
    "joined trial: a statement leaves out what it depends on": (
        "p.id in g[k].depends_on or p.id in g[k].derives_from\n", "p.id in g[k].derives_from\n"),
    "joined trial: a statement leaves out what it speaks of": (
        "p.id in g[k].depends_on or p.id in g[k].derives_from\n", "p.id in g[k].depends_on and p.id in g[k].depends_on\n"),
    "joined trial: a word that no term defines any more goes unseen": (
        "all(equivalent(ref(a),ref(b)) and u == v for", "all(equivalent(ref(a),ref(b)) for"),
}
