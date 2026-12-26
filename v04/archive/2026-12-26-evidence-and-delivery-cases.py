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
    """Evidence rule: a requirement uses one word of a term and says another that the term does not hold yet. The term
    gains it, a confirmed rewording. The requirement now uses the term twice, so its evidence ends."""
    e.add("INT-004", "term", text="A person the user keeps details of.", words=["contact"])
    e.change("PRD-001", "The system shall store contacts by the name of the contact.")
    _statements(e)
    e.change("INT-004", "A person the user keeps details of.", editorial=True, words=["contact", "contacts"])
    assert _ended(e) == {"PRD-001"}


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
        if shared:
            o.submit({_LIB: "2"}, under=_hand(o, "USM-004"), tests={_ONE: [six], **_T_TWO}, expect="reject")
            assert _refused(o) == ["refresh"]
            o.submit({}, tests={_ONE: [six]})
            o.submit({_LIB: "2"}, under=_hand(o, "USM-004"), tests=_T_TWO)
        else:
            o.submit({_LIB: "2", _ONE: None}, under=_hand(o, "USM-004"), tests=_T_TWO)
        assert _evidence(o, "USM-006") == ["t_six"] and _evidence(o, "USM-005") == ["t_two"]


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


def case_a_submission_says_which_work_it_is(e):
    """I7 `scope`, in the canon as well: work is a direct fix or has a handoff, and it names its work ID. A direct fix
    under the ID of a handoff, delegated work without one and a blank ID are each refused."""
    lib = "src/a/lib.rs"
    h = _hand(e, "PRD-001")
    for work, over in ((None, dict(hotfix=False)), (" ", {}), (h.work_id, {})):
        e.submit({lib: "1"}, tests=verifies(lib, "PRD-001"), work=work, expect="reject", **over)
        assert "work identity" in _refused(e), (work, over)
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


def _spoiled(e, spoil=lambda s: {}, verdict="reject", lint=False, **work):
    """What the submission check says of the run of a direct fix with one fault, as pairs of disposition and detail.
    `spoil` gives the fields of the finished work that are at fault, and the runs that named what went in name it as
    it is with them."""
    o = project(e.source)
    e.others.append(o)
    ns, lib = o.ns, "src/a/lib.rs"
    if lint:
        ns["config"] = type(ns["config"])("0.4.0", runners=[
            ns["runner"]("lint", "lint", "src"), ns["runner"]("unit", "tests", "workspace")])
    check = ns["check_submission"]

    def judged(s):
        bad = _but(s, **spoil(s))
        then, now = ns["inputs_digest"](s), ns["inputs_digest"](bad)
        renewed = lambda rows: rows and [_but(r, inputs=now) if r.inputs == then else r for r in rows]
        return check(_but(bad, runs=renewed(bad.runs), runner_outcomes=renewed(bad.runner_outcomes)))
    ns["check_submission"] = judged
    given = dict(tests={"src/a/tests/lib.rs": [("t1", [lib], ["ears:PRD-001"]), ("t2", [lib], ["ears:PRD-001"])]})
    o.submit({lib: "1"}, expect=verdict, **{**given, **work})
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
            "two reports of one runner": lambda rs: rs + rs,
            "two reports, the second on something else": lambda rs: rs + [_but(rs[0], inputs="0")],
            "a report on something else": lambda rs: [_but(rs[0], inputs="0")],
            "neither pass nor fail": lambda rs: [_but(rs[0], outcome="skipped")],
            "it fails and no test does": lambda rs: [_but(rs[0], outcome="fail")]}.items():
        assert _spoiled(e, reports(change)) == {_INVALID}, tag
    assert _spoiled(e, reports(lambda rs: [_but(rs[0], outcome="pass")]), failing=("t2",)) == {_INVALID}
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
    e.submit({"plan.md": "p"}, plan={"plan.md": ["Deliver USM-002"]}, runs=None)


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
            "a test that runs a test file": tests(exercises=[lib, at]),
            "a test file that was not submitted": tests(artifact="src/a/tests/more.rs"),
            "a test file submitted as code": rows(role=(at, "code"))}.items():
        assert _INVALID in _spoiled(e, spoil), tag

    def named(id):
        return lambda s: dict(tests=[_but(s.tests[0], id=id), s.tests[1]], runs=[_but(s.runs[0], test_id=id), s.runs[1]])
    assert _spoiled(e, named(" ")) == _spoiled(e, named("t2")) == {_INVALID}
    assert _spoiled(e, tester=("astra", "gpt")) == {_INVALID}
    assert _spoiled(e, tester=("astra", "claude"), verdict="accept") == set()


def case_work_by_an_unknown_author_waits_for_the_name(e):
    """I7 `run`, in the canon as well: work waits for the model and family of each file's author, and a test for those
    of its own file and of the code it runs."""
    names, authors = ("incomplete", "attribution"), ("incomplete", "authorship")
    assert _spoiled(e, verdict=None, tests={}, by=(None, "gpt")) == {names}
    assert _spoiled(e, verdict=None, by=("astra", None)) == {names, authors}
    assert _spoiled(e, verdict=None, tester=("opus", " ")) == {names, authors}


def case_code_waits_for_its_build(e):
    """I7 `run`, in the canon as well: work that lists code of a component, or changes a build file beside such code,
    needs a build that ran the assertions. Without the report it waits, and a build that left them out refuses it.
    A deleted file, a plan and code of no component need none."""
    lib = "src/a/lib.rs"
    assert _spoiled(e, verdict=None, ci_evidence=None) == {("incomplete", "build")}
    assert _spoiled(e, ci_evidence=False) == {("block", "inactive assertions")}
    e.submit({lib: "1"}, tests={})
    e.submit({lib: None}, ci_evidence=None)
    e.submit({"plan.md": "p"}, plan={"plan.md": ["Deliver USM-002"]}, ci_evidence=None)


SWEPT = ("says", "shown", "scope", "run", "submission_findings", "matches", "check_submission")

DROPPED = (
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
        "    m = closure({i.id},lambda k: [p.id for p in g.values() if (p.kind == \"term\" and uses(g[k],p)) or (\n",
        "    m = {i.id} and closure({i.id},lambda k: [p.id for p in g.values() if False and (\n"),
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
    "joined trial: a statement that says more is taken for the same": (
        "    return len(was) == len(now) and all(", "    return all("),
}
