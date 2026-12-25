"""D57 trials: the cases of the trial `story-delivery.md`, and its named edits. A part of a harness, not run by itself.

`2026-12-25-d57-trials.py` puts them into a copy of `2026-12-25-d54-fixtures.py` and writes it as
`story-delivery-fixtures.py`. A function that bears the name of a case of the harness stands in its place, and the
others are new. EDITS changes single lines of the harness, DROPPED names its edits of lines that the trial rewrites,
NAMED holds the edits of the lines the trial writes.

Eleven cases of the harness state the canon's rule: a handoff answers for every EARS item in its slice, and a
submission for every one that its files touch. They are restated here for the rule of the trial: a handoff answers
for what realizes its governing items, and a submission runs the accepted tests of the others again.
"""

INSTEAD = {
    "case_handoff_carries_a_domain_invariant": "case_handoff_reads_a_domain_invariant_no_governing_item_depends_on",
    "case_unseen_parent_of_a_realized_item": "case_a_delivery_rests_on_its_slice_and_not_on_what_its_code_realizes",
}

EDITS = [(
    "by=(\"astra\", \"gpt\"), tester=(\"opus\", \"claude\"), failing=(), work=None, under=None, **over):",
    "by=(\"astra\", \"gpt\"), tester=(\"opus\", \"claude\"), failing=(), work=None, under=None,\n"
    "               rerun=None, **over):",
), (
    "        gives them. It reports that extraction, runs the accepted tests again beside the new ones under\n"
    "        the configured runners (`failing` names the tests that fail) and names the revisions I7 `scope`\n",
    "        gives them. It reports that extraction, runs the accepted tests again beside the new ones under\n"
    "        the configured runners (`rerun` names those it runs where it leaves some out, `failing` the tests\n"
    "        that fail) and names the revisions I7 `scope`\n",
), (
    "        suite += [t for t in a.tests if t.artifact not in files]\n",
    "        suite += [t for t in a.tests if t.artifact not in files and (rerun is None or t.id in rerun)]\n",
), (
    "            (\"('coverage', 'tests')\", dict(tests={})),\n",
    "            (\"('coverage', 'tests')\", dict(tests={}, asserts={lib: [(3, \"PRD-001\")]})),\n",
)]


# ------------------------------------------------------------------ restated


def case_handoff_of_a_container(e):
    """Closed 3, for the story delivery: a handoff reaches every system-design descendant, its slice keeps it current,
    and it asks for none of the requirements above."""
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    root = rev(e, "SYS-001")
    u = e.ns["generate"]("handoff", "system", [root])
    h = e.work[-1]
    assert u.outcome == "ok" and h.governing == h.pack.roots == [root]
    assert ids(h.pack.targets) == ["SYS-001", "SYS-002", "SYS-003", "SYS-004"]
    assert set(ids(h.pack.targets)) <= set(ids(h.slice.items))
    assert h.write_scope == ["src/a", "src/b"]
    assert h.criteria == [] and "PRD-001" in ids(h.slice.items), "the requirement above is read"
    assert e.ns["slice_current"](h, e.ns["live_graph"](), e.code)
    e.change("SYS-003", "a different interface")      # two steps below the root
    assert not e.ns["slice_current"](h, e.ns["live_graph"](), e.code)
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    roots = [rev(e, "SYS-004"), rev(e, "SYS-002")]
    e.ns["generate"]("handoff", "system", list(roots))
    assert e.work[-1].governing == e.work[-1].pack.roots == roots, "the governing items keep the task's order"


def case_handoff_of_an_interface(e):
    """For the story delivery: a handoff of an interface asks for no criterion, reads the requirement two steps above,
    and is stale once its governing item is removed."""
    h = _hand(e, "SYS-003")
    assert h.criteria == [] and "PRD-001" in ids(h.slice.items)
    assert e.ns["slice_current"](h, e.ns["live_graph"](), e.code)
    e.change("SYS-003", "gone", removed=True)
    assert not e.ns["slice_current"](h, e.ns["live_graph"](), e.code)


def case_handoff_keeps_every_criterion(e):
    "Codex 2, V33, for the story delivery: a handoff carries every EARS item that realizes what it governs, in order."
    e.add("SYS-006", "system_requirement", ["SYS-002"], "The service shall export nightly.")
    e.add("SYS-005", "system_requirement", ["SYS-002"], "The service shall log every export.")
    h = _hand(e, "SYS-002")
    assert h.criteria == ["SYS-005", "SYS-006"] and e.ns["slice_current"](h, e.ns["live_graph"](), e.code)


def case_handoff_criteria_at_every_tier(e):
    """Codex 3, G29, for the story delivery: a handoff's criteria are the EARS items below its governing items at every
    tier, itself included, and its pack shows each."""
    _modelled(e)
    e.add("UX-002", "ux_constraint", ["USM-002"], "The user interface shall show progress.")
    e.add("UX-003", "interaction", ["UX-001", "USM-003"], "When a user saves, the screen shall show the address.")
    h = _hand(e, "PRD-001")
    assert h.criteria == ["DOM-003", "PRD-001", "USM-003", "UX-002", "UX-003"]
    assert set(h.criteria) <= set(ids(h.pack.near + h.pack.targets)) and set(h.criteria) <= set(ids(h.slice.items))
    assert e.ns["slice_current"](h, e.ns["live_graph"](), e.code)


def case_external_signature(e):
    """8, for the story delivery: a declaration in write scope can realize a live item beyond the slice that the pack
    shows. The submission does not rest on that item, and no later change of it makes the handoff stale. A
    declaration that realizes an item the handoff did not show is sent back for a refreshed one."""
    e.add("UX-002", "screen", ["USM-002"])
    path, sig = "src/b/lib.rs", e.ns["sig"]
    draw = sig("b::draw", path, "pub fn draw()", ["UX-002"])
    e.submit({path: "1"}, declared=[draw], tests=verifies(path, "PRD-001"))
    h = _hand(e, "SYS-004")
    assert "UX-002" in ids(h.pack.near) and "UX-002" not in ids(h.slice.items)
    s = e.submit({path: "2"}, declared=[draw], under=h)
    assert "UX-002" not in ids(s.basis.items)
    h = _hand(e, "SYS-004")
    e.change("UX-002", "A changed screen")
    e.submit({path: "3"}, declared=[draw], under=h)
    e.add("USM-004", "story", ["USM-001"])
    e.add("UX-003", "screen", ["USM-004"])
    h = _hand(e, "SYS-004")
    assert "UX-003" not in ids(h.pack.near + h.pack.common + h.pack.targets + h.slice.items)
    e.submit({path: "4"}, declared=[draw, sig("b::list", path, "pub fn list()", ["UX-003"])], under=h, expect="reject")
    assert _refused(e) == ["refresh"]


def case_handoff_reads_a_domain_invariant_no_governing_item_depends_on(e):
    """Codex 4, G7, for the story delivery: an invariant that a component in the slice derives from is read and is no
    criterion. It is one once an item below the governing ones depends on it."""
    e.add("DOM-002", "bounded_context", ["PRD-001"])
    e.add("DOM-003", "aggregate", ["DOM-002"])
    e.add("DOM-004", "invariant", ["DOM-003"], "The aggregate shall retain its owner.")
    e.change("SYS-004", "uses aggregate", parents=["SYS-001", "UX-001", "DOM-004"])
    h = _hand(e, "USM-002")
    assert h.criteria == [] and "DOM-004" in ids(h.slice.items)
    e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves, the system shall confirm it.",
          depends_on=["DOM-004"])
    h = _hand(e, "USM-002")
    assert h.criteria == ["DOM-004", "USM-003"] and "DOM-004" in ids(h.pack.near)


def case_a_delivery_rests_on_its_slice_and_not_on_what_its_code_realizes(e):
    """Codex 5, E3, ruled (R2), for the story delivery: a return is accepted after an unseen parent of an item its
    declarations realize changed its meaning, and it rests neither on that item nor on its parent."""
    e.add("USM-003", "story", ["USM-001"])
    e.add("UX-002", "screen", ["USM-003"])
    path = "src/b/lib.rs"
    sig = e.ns["sig"]("b::draw", path, "pub fn draw()", ["UX-002"])
    e.submit({path: "1"}, declared=[sig], tests=verifies(path, "PRD-001"))
    h = _hand(e, "SYS-004")
    assert "USM-003" not in ids(h.pack.near + h.pack.common + h.pack.targets + h.slice.items)
    e.change("USM-003", "A changed story")
    s = e.submit({path: "2"}, declared=[sig], under=h)
    assert s.basis.items == h.slice.items and not {"USM-003", "UX-002"} & set(ids(s.basis.items))


def case_a_handoff_reaches_the_model_through_its_governing_items(e):
    """D54, for the story delivery: a story has no component of the domain layer below it, so a handoff governed by
    the story writes the code below its screens and answers for the story's own criterion. Governed by the story and
    a bounded context, it also writes the code of the component that hosts the context."""
    e.add("SYS-005", "container", ["PRD-001"], container_layer="domain")
    e.add("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/d"], depends_on=[])
    e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves a contact, the system shall confirm it.")

    def scope(*roots):
        h = _hand(e, *roots)
        return h.write_scope, h.criteria
    assert scope("USM-002") == (["src/b"], ["USM-003"]), "the component below the story's screen, and its criterion"
    assert scope("USM-002", "USM-003") == scope("USM-002"), "naming the criterion as well adds nothing"
    assert scope("USM-002", "DOM-001") == (["src/b", "src/d"], ["USM-003"])
    assert scope("DOM-001") == (["src/d"], [])


def case_a_criterion_and_an_invariant_delivered_together_stand_together(e):
    """D54, for the story delivery: a story's criterion and an invariant of the model stand in no basis of each other.
    A handoff that names both delivers them, and from then on their evidence stands together: when the invariant
    changes its meaning the criterion owes its evidence again. Work under a handoff of the model items alone runs the
    criterion's test and gives it no evidence. Work under a handoff that names both does."""
    ns = e.ns
    b, d, tb, td = "src/b/lib.rs", "src/d/lib.rs", "src/b/tests/lib.rs", "src/d/tests/lib.rs"
    model, both = ("DOM-001", "DOM-002", "DOM-003"), ("USM-002", "USM-003", "DOM-001", "DOM-002", "DOM-003")
    e.add("SYS-005", "container", ["PRD-001"], container_layer="domain")
    e.add("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/d"], depends_on=[])
    e.add("USM-003", "acceptance_criterion", ["USM-002"],
          "When a user merges two contacts, the system shall keep both addresses.")
    e.add("DOM-002", "aggregate", ["DOM-001"])
    e.add("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold at least one address.")
    g = ns["live_graph"]()
    assert "USM-003" not in ns["basis"]({"DOM-003"}, g) and "DOM-003" not in ns["basis"]({"USM-003"}, g)

    def status(k):
        return ns["status"](ns["current"](k), ns["findings_about"](ns["current"](k)))

    def owed(k):
        return sorted({q.kind for q in ns["outstanding"]() if q.subjects[0].ref == k})
    rule = lambda id: {td: [(id, [d], ["ears:DOM-003"])]}
    e.submit({b: "h1", d: "h1"}, under=_hand(e, *both),
             tests={tb: [("t_criterion", [b, d], ["ears:USM-003"])], **rule("t_invariant")})
    for k in both:
        e.review(rev(e, k))
    full_pass(e, both)
    assert status("USM-003") == "ok" and status("DOM-003") == "ok"
    e.files["DOM-003"] = e.item("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold exactly one address.")
    full_pass(e, decisions=[e.decision("accept", ["DOM-003"])])
    assert status("USM-003") == "unverified" and owed("USM-003") == ["evidence"], "the criterion's evidence went with it"
    e.submit({d: "h2"}, under=_hand(e, *model), tests=rule("t_invariant2"), failing=("t_criterion",), expect="reject")
    assert _refused(e) == ["test failed"], "the criterion's test runs on the code the model items change"
    e.submit({d: "h2"}, under=_hand(e, *model), tests=rule("t_invariant2"))
    assert _evidence(e, "DOM-003") == ["t_invariant2"] and _evidence(e, "USM-003") == []
    e.submit({}, under=_hand(e, *both))
    assert status("USM-003") == "ok" and owed("USM-003") == []


def case_a_handoff_holds_the_work_to_the_rules_its_governing_items_depend_on(e):
    """D55 with M7, for the story delivery: a handoff governed by a story whose criterion depends on an invariant has
    the invariant among its completion criteria. A submission that leaves the invariant without a test is rejected,
    and one with a test naming it is accepted. An invariant that is only covered, as a child of the aggregate the
    story depends on, is read and is no completion criterion."""
    lib = "src/b/lib.rs"
    _modelled(e)
    e.add("DOM-005", "invariant", ["DOM-002"], "The aggregate shall have one owner.")
    h = _hand(e, "USM-002")
    assert h.criteria == ["DOM-003", "USM-003"] and h.write_scope == ["src/b"]
    assert "DOM-005" in ids(h.pack.near) and "DOM-005" not in ids(h.slice.items), "covered, and read"
    e.submit({lib: "h1"}, under=h, tests=verifies(lib, "USM-003"), expect="reject")
    assert [(f.detail, [u.ref for u in f.subjects]) for f in e.log[-1].checks[0].findings] == [("tests", ["DOM-003"])]
    e.submit({lib: "h1"}, under=_hand(e, "USM-002"), tests=verifies(lib, "USM-003", "DOM-003"))


def case_expired_runner_failure_is_recomputed(e):
    """Codex 5, E5, with repair 2: a failed runner keeps its component in drift when an unrelated item changes that the
    submission's handoff governed. An accepted change to a file under that runner ends it, and the pass of that
    submission revisits the component."""
    case_runner_drift(e)
    o = e.others[0]
    ns, path = o.ns, "src/lib.rs"
    sig = ns["sig"]("a::run", path, "pub fn run()", ["SYS-004"])
    o.write(o.item("INT-002", "capability"))
    o.submit({path: "b"}, declared=[sig])
    h = _hand(o, "SYS-002", "INT-002")
    w = ns["submission"]("0.4.0", h.work_id, False, input_revisions=h.slice.items, artifacts=o.code.artifacts)
    outcomes = [ns["runner_outcome"](k, v, ns["inputs_digest"](w)) for k, v in (("lint", "fail"), ("unit", "pass"))]
    o.submit({path: "b"}, declared=[sig], under=h, runner_outcomes=outcomes, expect="reject")
    full_pass(o, replies=[(o.reply(rev(o, "SYS-002")), [])])
    x = ns["current"]("SYS-002")
    assert x.status == "drift" and ns["failures"](x)
    o.files["INT-002"] = o.item("INT-002", "capability", text="A changed capability")
    full_pass(o, decisions=[o.decision("accept", ["INT-002"])])
    assert ns["failures"](x) and x.status == "drift"
    before = ns["accepted"]()
    s = o.submit({path: "c"}, declared=[sig])
    assert not ns["failures"](x)
    c = full_pass(o, ns["impact"](s, before, ns["accepted"](), ns["live_graph"]()))
    assert "SYS-002" in ids(c.items) and x.status == ns["status"](x, []) != "drift"


# ------------------------------------------------------------------ new

_LIB, _ONE, _TWO, _REQ = "src/b/lib.rs", "src/b/tests/one.rs", "src/b/tests/two.rs", "src/b/tests/req.rs"
_T_ONE = {_ONE: [("t_one", [_LIB], ["ears:USM-003"])]}
_T_TWO = {_TWO: [("t_two", [_LIB], ["ears:USM-005"])]}


def _two_stories(e, one=True, two=False):
    """Two stories of one epic, each with a criterion and a screen of its own, both served by the component in `src/b`.
    `one` and `two`: the story is delivered, alone, with a test of its criterion in a file of its own."""
    e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves a contact, the system shall show it.")
    e.add("USM-004", "story", ["USM-001"])
    e.add("USM-005", "acceptance_criterion", ["USM-004"], "When a user deletes a contact, the system shall ask once.")
    e.add("UX-002", "screen", ["USM-004"])
    e.change("SYS-004", "serves both stories", parents=["SYS-001", "UX-001", "UX-002"])
    if one:
        e.submit({_LIB: "one"}, under=_hand(e, "USM-002"), tests=_T_ONE)
    if two:
        e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO)


def _refused(e):
    "What blocked the last submission, without the findings that no submission can settle here."
    return sorted({f.detail if isinstance(f.detail, str) else f.detail[0]
                   for f in e.log[-1].checks[0].findings if f.disposition == "block"} - {"uncovered", "plan"})


def _evidence(e, id):
    "The tests whose runs count as evidence of the item."
    ns = e.ns
    g = ns["live_graph"]()
    return sorted({t.id for t in ns["linked"](g[id], g, ns["accepted"]())})


def _state_of(e, id):
    "The item's status once every live item has its review."
    _review_all(e)
    x = e.ns["current"](id)
    return e.ns["status"](x, e.ns["findings_about"](x))


def case_a_story_is_delivered_alone(e):
    """Story delivery: a handoff governed by a story alone answers for the story's criterion and not for the one of a
    story that shares its component. Its work is accepted, and both criteria keep their evidence."""
    _two_stories(e)
    h = _hand(e, "USM-004")
    assert h.criteria == ["USM-005"] and "USM-003" not in ids(h.slice.items)
    s = e.submit({_LIB: "two"}, under=h, tests=_T_TWO)
    assert s.criteria == ["USM-005"] and s.basis.items == h.slice.items
    assert _evidence(e, "USM-003") == ["t_one"] and _evidence(e, "USM-005") == ["t_two"]


def case_a_handoff_proves_what_realizes_its_items_and_what_that_depends_on(e):
    """Story delivery: the criteria of a handoff are the EARS items among its governing items, what realizes them in
    every part and at any depth, and every live rule that one of these depends on."""
    _modelled(e)
    e.add("DOM-005", "invariant", ["DOM-002"], "The aggregate shall have one owner.")
    e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves, the system shall confirm it at once.",
          depends_on=["DOM-003", "DOM-005"])
    e.add("SYS-005", "container", ["PRD-001"], container_layer="domain")
    e.add("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/d"], depends_on=[])
    e.add("SYS-007", "system_requirement", ["SYS-006"], "The service shall log every write.")
    criteria = lambda id: _hand(e, id).criteria
    assert criteria("USM-003") == criteria("USM-002") == ["DOM-003", "DOM-005", "USM-003"]
    assert criteria("DOM-001") == ["DOM-003", "DOM-005", "SYS-007"], "its aggregate's rules and its component's requirement"
    e.change("DOM-005", "gone", removed=True)
    assert criteria("USM-002") == ["DOM-003", "USM-003"]


def case_an_accepted_test_on_changed_code_has_to_run_again(e):
    """Story delivery: a submission that changes code an accepted test runs on, and does not list that test, is
    refused. One that lists it is refused when it fails and accepted when it passes."""
    _two_stories(e)
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO, rerun=[], expect="reject")
    assert _refused(e) == ["not run"]
    assert [[u.ref for u in f.subjects] for f in e.log[-1].checks[0].findings if f.detail == "not run"] == [["t_one"]]
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO, failing=("t_one",), expect="reject")
    assert _refused(e) == ["test failed"]
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO, rerun=["t_one"])


def case_an_accepted_test_runs_again_where_its_component_depends_on_the_changed_one(e):
    """Story delivery: a test runs again when a component changes that its own component depends on, at any distance,
    though it names no file of it. It does not when a component changes that depends on its own."""
    a, b, c = "src/a/lib.rs", "src/b/lib.rs", "src/c/lib.rs"
    e.add("SYS-005", "component", ["SYS-001", "PRD-001"], owns=["src/c"], depends_on=["SYS-002"])
    e.submit({a: "1", b: "1", c: "1"}, tests={"src/a/tests/a.rs": [("t_a", [a], ["ears:PRD-001"])],
                                              "src/b/tests/b.rs": [("t_b", [b], ["ears:PRD-001"])],
                                              "src/c/tests/c.rs": [("t_c", [c], ["ears:PRD-001"])]})
    ns = e.ns
    now, g = ns["accepted"](), ns["live_graph"]()

    def kept(path):
        then = copy.deepcopy(now)
        next(v for v in then.artifacts if v.ref == path).rev = "0"
        return sorted(t.id for t in ns["kept"](then, now, g))
    assert kept(b) == ["t_a", "t_b", "t_c"] and kept(a) == ["t_a", "t_c"] and kept(c) == ["t_c"]
    e.submit({b: "2"}, rerun=["t_a", "t_b"], expect="reject")
    assert _refused(e) == ["not run"]
    assert [u.ref for f in e.log[-1].checks[0].findings if f.detail == "not run" for u in f.subjects] == ["t_c"]


def case_a_neighbours_rerun_gives_no_evidence(e):
    """Story delivery: a delivery that runs the test of another story's criterion again answers for its own criteria
    alone. So once that criterion changes its meaning, the rerun leaves it without evidence."""
    _two_stories(e, two=True)
    s = e.work[-1]
    assert [(r.test_id, r.outcome) for r in s.valid_runs] == [("t_two", "pass"), ("t_one", "pass")]
    e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    assert e.ns["applicable"](s, e.ns["live_graph"](), e.ns["accepted"]()), "the neighbour's delivery did not rest on it"
    assert _evidence(e, "USM-003") == [] and _evidence(e, "USM-005") == ["t_two"]


def case_evidence_outlives_code_and_ends_with_meaning(e):
    """Story delivery: evidence stands while the code changes under its delivery. It ends when an item of that
    delivery's slice changes its meaning, wherever it stands in it, and not when an item outside it does."""
    _two_stories(e, two=True)
    e.submit({_LIB: "three", "src/b/more.rs": "1"})
    assert _evidence(e, "USM-003") == ["t_one"]
    e.change("USM-005", "When a user deletes a contact, the system shall ask twice.")
    assert _evidence(e, "USM-003") == ["t_one"], "outside the slice"
    for id, text in (("USM-001", "A changed epic"), ("SYS-004", "a changed component")):
        o = project(e.source)
        _two_stories(o)
        o.change(id, text)
        assert _evidence(o, "USM-003") == [], id


def case_a_test_file_is_rewritten_only_by_a_delivery_that_answers_for_its_items(e):
    """Story delivery: a delivery that rewrites the test file of an item it does not answer for is sent back for a
    refreshed handoff, whether the test changes, only the file's bytes do, or a test joins it. A delivery that answers
    for the item may."""
    _two_stories(e)
    two = _T_TWO[_TWO][0]
    for files, tests in (({_LIB: "two"}, {_ONE: [("t_one", [_LIB], ["ears:USM-005"])]}),
                         ({_LIB: "two", _ONE: "rewritten"}, {**_T_ONE, **_T_TWO}),
                         ({_LIB: "two"}, {_ONE: _T_ONE[_ONE] + [two]})):
        e.submit(files, under=_hand(e, "USM-004"), tests=tests, expect="reject")
        assert "refresh" in _refused(e), tests
    e.submit({_LIB: "two", _ONE: "rewritten"}, under=_hand(e, "USM-002"), tests=_T_ONE)
    both = ("t_both", [_LIB], ["ears:USM-005", "ears:USM-003"])
    for n, rows in enumerate(([two] + _T_ONE[_ONE], [both])):       # one file, or one test, that serves both stories
        e.submit({_LIB: f"three{n}"}, under=_hand(e, "USM-004", "USM-002"), tests={_ONE: rows})
        e.submit({_ONE: f"rewritten{n}"}, under=_hand(e, "USM-004"), tests={_ONE: rows}, expect="reject")
        assert _refused(e) == ["refresh"], rows


def case_an_accepted_test_is_deleted_only_by_a_delivery_that_answers_for_its_items(e):
    """Story delivery: deleting an accepted test, with its file or out of it, is a change to the tests of its items. A
    neighbour's delivery that does it is sent back. The item's own delivery has to leave it another test."""
    _two_stories(e)
    e.submit({_LIB: "two", _ONE: None}, under=_hand(e, "USM-004"), tests=_T_TWO, expect="reject")
    assert _refused(e) == ["refresh"]
    e.submit({_LIB: "two"}, under=_hand(e, "USM-002"), tests={_ONE: _T_ONE[_ONE] + [("t_more", [_LIB], ["ears:USM-003"])]})
    e.submit({_LIB: "three", _ONE: "two"}, under=_hand(e, "USM-004"), tests={_ONE: _T_ONE[_ONE], **_T_TWO}, expect="reject")
    assert "refresh" in _refused(e), "one of the two tests in the file is left out"
    e.submit({_ONE: None}, under=_hand(e, "USM-002"), expect="reject")
    assert _refused(e) == ["tests"]
    e.submit({_ONE: None}, under=_hand(e, "USM-002"), tests={_TWO: [("t_new", [_LIB], ["ears:USM-003"])]})
    assert _evidence(e, "USM-003") == ["t_new"]


def case_a_story_writes_tests_for_its_criteria_and_code_for_all_it_reads(e):
    """Story delivery: a story's delivery that tests the requirement above or a neighbour's criterion, in a file of its
    own, is sent back, though it reads the requirement. Its code may realize any structured item it reads, in its
    slice or beside it."""
    _two_stories(e)
    h = _hand(e, "USM-004")
    assert "PRD-001" in ids(h.slice.items)
    for id in ("PRD-001", "USM-003"):
        e.submit({_LIB: "two"}, under=_hand(e, "USM-004"),
                 tests={**_T_TWO, _REQ: [("t_req", [_LIB], ["ears:" + id])]}, expect="reject")
        assert _refused(e) == ["refresh"], id
    e.submit({_LIB: "three"}, under=_hand(e, "USM-004"), tests=_T_TWO,
             declared=[e.ns["sig"]("b::ask", _LIB, "pub fn ask()", ["UX-002"])])
    o = project(e.source)
    _modelled(o)
    h = _hand(o, "USM-002")
    assert "DOM-004" in ids(h.pack.near) and "DOM-004" not in ids(h.slice.items)
    o.submit({_LIB: "one"}, under=h, tests=verifies(_LIB, "USM-003", "DOM-003"),
             declared=[o.ns["sig"]("b::Entity", _LIB, "pub struct Entity", ["DOM-004"])])


def case_an_assertion_is_dropped_only_by_a_delivery_that_answers_for_its_item(e):
    """Story delivery: a delivery that drops an assertion naming another story's criterion is sent back, also when a
    second assertion of that criterion stays in the file. One that moves them within the file is accepted."""
    _two_stories(e, one=False)
    named = lambda *lines: {_LIB: [(n, "USM-003") for n in lines]}
    e.submit({_LIB: "one"}, under=_hand(e, "USM-002"), tests=_T_ONE, asserts=named(3, 9))
    for n, left in enumerate((named(), named(3), named(9))):
        e.submit({_LIB: f"two{n}"}, under=_hand(e, "USM-004"), tests=_T_TWO, asserts=left, expect="reject")
        assert _refused(e) == ["refresh"], left
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO, asserts=named(4, 12))


def case_a_requirement_is_delivered_once_everything_below_it_is_proven(e):
    """Story delivery: a handoff governed by a requirement answers for the requirement and for every criterion below
    it. A criterion below that has evidence needs no new test, one without refuses the work. No delivery of a story
    is evidence of the requirement."""
    _two_stories(e)
    req = {_REQ: [("t_req", [_LIB], ["ears:PRD-001"])]}
    h = _hand(e, "PRD-001")
    assert h.criteria == ["PRD-001", "USM-003", "USM-005"]
    e.submit({}, under=h, tests=req, expect="reject")
    assert [(f.detail, [u.ref for u in f.subjects]) for f in e.log[-1].checks[0].findings
            if f.detail == "tests"] == [("tests", ["USM-005"])]
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO)
    assert _evidence(e, "PRD-001") == []
    s = e.submit({}, under=_hand(e, "PRD-001"), tests=req)
    assert s.criteria == ["PRD-001", "USM-003", "USM-005"] and _evidence(e, "PRD-001") == ["t_req"]


def case_a_direct_fix_answers_for_what_it_tests_of_its_own_accord(e):
    """Story delivery, with repair 6: a direct fix answers for the EARS items named by the tests it wrote and by those
    it runs again without having to, and rests on the slice of what it touched. A test that it has to run again, since
    it changes the code, has to pass and is no evidence: its item may have changed its meaning since."""
    _two_stories(e, two=True)
    s = e.submit({_LIB: "three"}, tests={_REQ: [("t_req", [_LIB], ["ears:PRD-001"])]})
    assert s.criteria == ["PRD-001"] and {"PRD-001", "SYS-004"} <= set(ids(s.basis.items))
    e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    s = e.submit({"src/b/other.rs": "1"})
    assert "t_one" in ids(s.tests) and s.criteria == [] and _evidence(e, "USM-003") == []
    s = e.submit({}, rerun=["t_one"])
    assert s.criteria == ["USM-003"] and _evidence(e, "USM-003") == ["t_one"], "a rerun that changes nothing"


def case_a_direct_fix_that_names_no_test_proves_nothing(e):
    """Story delivery: a direct fix with code and no test, where no accepted test runs on the code, is accepted and
    answers for nothing. An assertion it adds asks for a test of its item."""
    _two_stories(e, one=False)
    e.submit({_LIB: "one"}, asserts={_LIB: [(3, "USM-003")]}, expect="reject")
    assert _refused(e) == ["tests"]
    s = e.submit({_LIB: "two"})
    assert s.criteria == [] and _evidence(e, "USM-003") == []


def case_a_request_for_evidence_wants_a_delivery_that_answers_for_the_item(e):
    """Story delivery: a request for evidence of a requirement is not answered by the delivery of a story below it,
    though that delivery rests on the requirement and runs its test again. It is by one that answers for it."""
    ns = e.ns
    _two_stories(e, two=True)
    e.submit({}, under=_hand(e, "PRD-001"), tests={_REQ: [("t_req", [_LIB], ["ears:PRD-001"])]})
    e.change("PRD-001", "The system shall store contacts for good.")
    _review_all(e)
    full_pass(e, ["PRD-001"])
    q, = (q for q in ns["outstanding"]() if q.kind == "evidence" and q.subjects[0].ref == "PRD-001")
    s = e.submit({_LIB: "three"}, under=_hand(e, "USM-004"))
    assert "PRD-001" in ids(s.basis.items) and "t_req" in ids(s.tests) and not ns["matches"](q, s)
    e.submit({}, under=_hand(e, "USM-002"))
    assert ns["matches"](q, e.submit({}, under=_hand(e, "PRD-001")))


# ------------------------------------------------------------------ the defects found on the way


def case_a_criterion_removed_after_the_handoff_sends_the_work_back(e):
    """Repair 1, in the canon as well: work under a handoff whose criterion has been removed since is sent back for a
    refreshed handoff."""
    _two_stories(e, one=False)
    h = _hand(e, "USM-002")
    e.change("USM-003", "gone", removed=True)
    e.submit({_LIB: "one"}, under=h, expect="reject")
    assert _refused(e) == ["refresh"]


def case_a_failure_outlasts_a_change_elsewhere(e):
    """Repair 2, in the canon as well: a test that failed on accepted code keeps its item in drift when an unrelated
    item changes its meaning, though that item stood in the basis of the submission that failed."""
    _two_stories(e, two=True)
    assert _state_of(e, "USM-003") == "ok"
    s = e.submit({}, failing=("t_one",), expect="reject")
    assert "USM-005" in ids(s.basis.items) and _state_of(e, "USM-003") == "drift"
    e.change("USM-005", "When a user deletes a contact, the system shall ask twice.")
    assert _evidence(e, "USM-003") == ["t_one"], "the earlier delivery's evidence still stands"
    assert _state_of(e, "USM-003") == "drift"


def case_a_failure_ends_with_the_code_its_test_reaches(e):
    """Repair 2, in the canon as well: a failure ends when an accepted submission changes code that the test reaches,
    also through a component dependency, or the test's own file, and not when it changes other code."""
    a, b, d = "src/a/lib.rs", "src/b/lib.rs", "src/d/lib.rs"
    e.add("SYS-005", "component", ["SYS-001", "PRD-002"], owns=["src/d"], depends_on=[])
    e.submit({a: "1", b: "1", d: "1"}, tests={"src/a/tests/a.rs": [("t_a", [a], ["ears:PRD-001"])]})
    e.submit({}, failing=("t_a",), expect="reject")
    failures = lambda: [k for _, k in e.ns["failures"](e.ns["current"]("PRD-001"))]
    assert failures() == ["t_a"]
    e.submit({d: "2"}, rerun=[])
    assert failures() == ["t_a"], "a component that the test's own does not depend on"
    e.submit({b: "2"})
    assert failures() == [], "a component that it does depend on, and the test had to pass again"
    far = {"src/a/tests/far.rs": [("t_far", [d], ["ears:PRD-002"])]}       # a test of another component's code
    e.submit({}, tests=far)
    e.submit({}, failing=("t_far",), expect="reject")
    failures = lambda: [k for _, k in e.ns["failures"](e.ns["current"]("PRD-002"))]
    assert failures() == ["t_far"]
    e.submit({"src/a/tests/far.rs": "rewritten"}, tests=far)
    assert failures() == []


def case_a_failure_under_a_neighbours_handoff_is_the_items_own(e):
    """Repair 2: a test that fails on accepted code under the handoff of another story marks its own item, though the
    submission does not rest on it. It ends when that item changes its meaning."""
    _two_stories(e, two=True)
    s = e.submit({}, under=_hand(e, "USM-004"), failing=("t_one",), expect="reject")
    assert "USM-003" not in ids(s.basis.items)
    assert _state_of(e, "USM-003") == "drift" and _state_of(e, "USM-005") == "ok"
    e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    assert not e.ns["failures"](e.ns["current"]("USM-003")) and _state_of(e, "USM-003") == "unverified"


def case_a_failure_counts_only_on_accepted_code(e):
    """Repair 2: a refused submission in which a test fails on code that the submission changed says nothing about the
    accepted code. One in which it fails beside a change that the test does not reach does."""
    d = "src/d/lib.rs"
    _two_stories(e)
    e.add("SYS-005", "component", ["SYS-001", "PRD-002"], owns=["src/d"], depends_on=[])
    failures = lambda: [k for _, k in e.ns["failures"](e.ns["current"]("USM-003"))]
    e.submit({_LIB: "two"}, failing=("t_one",), expect="reject")
    assert failures() == []
    e.submit({d: "1"}, failing=("t_one",), expect="reject")
    assert failures() == ["t_one"]


def case_a_refused_story_is_answered_by_a_handoff_of_the_story(e):
    """Repair 3: a story's work that a neighbour's test refuses asks for a new handoff, and one governed by the story
    alone answers. Work refused for a rewritten test of the neighbour is answered by one that governs the neighbour's
    criterion too."""
    ns = e.ns
    _two_stories(e)

    def answered(files, tests, failing, *roots):
        h = _hand(e, "USM-004")
        e.submit(files, under=h, tests=tests, failing=failing, expect="reject")
        q = next(q for q in ns["outstanding"]() if q.subjects[0].ref == h.work_id)
        e.drafts.append(ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
        assert ns["generate"]("handoff", "system", [_now(e, k) for k in roots], [q.id]).outcome == "ok"
        return q not in ns["outstanding"]()
    assert answered({_LIB: "two"}, _T_TWO, ("t_one",), "USM-004")
    rewritten = {_ONE: [("t_one", [_LIB], ["ears:USM-005"])]}
    assert not answered({_LIB: "three"}, rewritten, (), "USM-004")
    assert answered({_LIB: "three"}, rewritten, (), "USM-004", "USM-002")


def case_evidence_stands_for_the_test_file_it_listed(e):
    """Repair 4: a delivery's evidence of an item ends when a later delivery rewrites the test file, and does not come
    back when the graph returns to the state the first delivery rested on."""
    _two_stories(e)
    e.add("SYS-005", "system_requirement", ["SYS-004"], "The service shall log every write.")
    assert _evidence(e, "USM-003") == []
    e.submit({_LIB: "two", _ONE: "rewritten"}, under=_hand(e, "USM-002"), tests=_T_ONE)
    assert _evidence(e, "USM-003") == ["t_one"]
    e.change("SYS-005", "gone", removed=True)
    assert _evidence(e, "USM-003") == []


def case_a_test_that_is_only_kept_has_to_pass_and_no_more(e):
    """Repair 5: a neighbour's test that a delivery only runs again counts whoever wrote it and whatever became of its
    tag, and refuses the work when it fails. The same test is refused where the delivery answers for its item, and so
    is a new one that names no item."""
    _two_stories(e, one=False)
    e.change("USM-003", "If saving fails, then the system shall say so.")
    e.submit({_LIB: "one"}, under=_hand(e, "USM-002"), tests={
        _ONE: [("t_one", [_LIB], ["ears:USM-003", "negative:USM-003"])]})
    claude = dict(by=("opus", "claude"), tester=("neon", "gemini"))
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO, failing=("t_one",), expect="reject", **claude)
    assert _refused(e) == ["test failed"]
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004", "USM-002"), tests=_T_TWO, expect="reject", **claude)
    assert _refused(e) == ["invalid_evidence"], "written by the family that writes the code"
    e.change("USM-003", "The system shall save.")
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004", "USM-002"), tests=_T_TWO, expect="reject")
    assert "tags" in _refused(e), "its item has no unwanted condition any more"
    idle = {_TWO: _T_TWO[_TWO] + [("t_idle", [_LIB], [])]}
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=idle, expect="reject")
    assert _refused(e) == ["tags"]
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO, **claude)


# ------------------------------------------------------------------ edits

DROPPED = (
    "a handoff stores reasons and invariants swapped",
    "a handoff keeps one criterion (V33.1)",
    "a handoff keeps product and design criteria alone (G29.1)",
    "a handoff pack shows product criteria alone (G29.2)",
    "a failed runner counts against every item of the basis (D53, cut 18)",
    "Codex 5, V12: a decision record clears a confirmed failure",
)

# (function, start of the edited line, label) -> why no case can tell the edit from the original
EXCUSED_NODES = {
}

# label -> (text in the trial, replacement)
NAMED = {
    "story delivery: a handoff stores reasons and invariants swapped": (
        "z.goal,z.reasons,sorted(criteria(ids_of(roots),g)),scope,z.invariants",
        "z.goal,z.invariants,sorted(criteria(ids_of(roots),g)),scope,z.reasons"),
    "story delivery: a handoff keeps one criterion (V33.1)": (
        "sorted(criteria(ids_of(roots),g)),scope", "sorted(criteria(ids_of(roots),g))[:1],scope"),
    "story delivery: a handoff keeps product and design criteria alone (G29.1)": (
        "sorted(criteria(ids_of(roots),g)),scope",
        "sorted(k for k in criteria(ids_of(roots),g) if tier(k) in (\"prd\",\"system\")),scope"),
    "story delivery: a handoff's criteria keep no order": (
        "sorted(criteria(ids_of(roots),g)),scope", "sorted(criteria(ids_of(roots),g),reverse=True),scope"),
    "story delivery: a handoff pack shows product criteria alone (G29.2)": (
        "around |= proves(ids_of(roots),g) | ", "around |= {k for k in proves(ids_of(roots),g) if tier(k) == \"prd\"} | "),
    "story delivery: a handoff's pack leaves out what it proves": (
        "around |= proves(ids_of(roots),g) | ", "around |= "),
    "story delivery: a handoff's slice leaves out what it proves": (
        "    if task == \"handoff\":\n        ids |= proves(ids_of(roots),g)\n", ""),
    "story delivery: every generation's basis holds what lies below its roots": (
        "    if task == \"handoff\":\n        ids |= proves(ids_of(roots),g)\n", "    ids |= proves(ids_of(roots),g)\n"),
    "story delivery: a handoff proves its governing items alone": (
        "    below = closure(set(ids) & g.keys(),realizing)\n", "    below = set(ids) & g.keys()\n"),
    "story delivery: a handoff proves one step down": (
        "    below = closure(set(ids) & g.keys(),realizing)\n",
        "    below = set(ids) & g.keys()\n    below |= {j for k in below for j in realizing(k)}\n"),
    "story delivery: every child realizes its parent": (
        "for j in children(g[k],g) if j.kind in kinds or is_ears(j)]", "for j in children(g[k],g)]"),
    "story delivery: only an EARS child realizes its parent": (
        "for j in children(g[k],g) if j.kind in kinds or is_ears(j)]", "for j in children(g[k],g) if is_ears(j)]"),
    "story delivery: only a child of a kind that M3 names realizes its parent": (
        "for j in children(g[k],g) if j.kind in kinds or is_ears(j)]", "for j in children(g[k],g) if j.kind in kinds]"),
    "story delivery: a handoff does not prove the rules that its items depend on": (
        "    return below | {d for k in below for d in g[k].depends_on if d in g}\n", "    return below\n"),
    "story delivery: a handoff proves the rules that its governing items depend on alone": (
        "    return below | {d for k in below for d in g[k].depends_on if d in g}\n",
        "    return below | {d for k in set(ids) & g.keys() for d in g[k].depends_on if d in g}\n"),
    "story delivery: what lies below a dependency is proven too": (
        "    return below | {d for k in below for d in g[k].depends_on if d in g}\n",
        "    return below | closure({d for k in below for d in g[k].depends_on if d in g},realizing)\n"),
    "story delivery: a handoff's criteria hold items that are no EARS statement": (
        "    return {k for k in proves(ids,g) if is_ears(g[k])}\n", "    return proves(ids,g)\n"),
    "story delivery: a handoff's criteria are those of its slice, as today": (
        "    return {k for k in proves(ids,g) if is_ears(g[k])}\n",
        "    return {k for k in basis(proves(ids,g),g) if is_ears(g[k])}\n"),
    "story delivery: rewriting a test file writes no test": (
        "        k for t in b.tests if t.artifact in paths for k in tags(t,\"ears\")}\n",
        "        k for t in () for k in tags(t,\"ears\")}\n"),
    "story delivery: every accepted test counts as written": (
        "        k for t in b.tests if t.artifact in paths for k in tags(t,\"ears\")}\n",
        "        k for t in b.tests for k in tags(t,\"ears\")}\n"),
    "story delivery: a dropped assertion goes unseen while another stays": (
        "if before.count(z) != after.count(z)}", "if (z in before) != (z in after)}"),
    "story delivery: a dropped link goes unseen": (
        "for z in before + after if before.count(z) != after.count(z)}", "for z in after if before.count(z) != after.count(z)}"),
    "story delivery: a new link goes unseen": (
        "for z in before + after if before.count(z) != after.count(z)}", "for z in before if before.count(z) != after.count(z)}"),
    "story delivery: a test reaches the files it names alone": (
        "    return bool(paths.intersection([t.artifact] + t.exercises)\n"
        "                or hit & basis({c.id for p in t.exercises for c in owners(p,g)},g))\n",
        "    return bool(paths.intersection([t.artifact] + t.exercises))\n"),
    "story delivery: a test reaches its own component and none that this depends on": (
        "                or hit & basis({c.id for p in t.exercises for c in owners(p,g)},g))\n",
        "                or hit & {c.id for p in t.exercises for c in owners(p,g)})\n"),
    "story delivery: a test does not reach its own file": (
        "paths.intersection([t.artifact] + t.exercises)", "paths.intersection(t.exercises)"),
    "story delivery: a kept test may stay away": (
        "        if t not in s.tests:\n            emit(\"run\",\"block\",\"not run\",t)\n",
        "        if t not in s.tests:\n            emit(\"run\",\"incomplete\",\"not run\",t)\n"),
    "story delivery: every accepted test has to run again": (
        "    return [t for t in b.tests if t.artifact not in paths and reaches(paths,t,g)]\n",
        "    return [t for t in b.tests if t.artifact not in paths]\n"),
    "story delivery: a story may write a neighbour's tests": (
        " or not mine <= allowed:\n", ":\n"),
    "story delivery: a story may write the tests of all it reads": (
        "if in_force([t]) and not is_ears(g[t.id])}", "if in_force([t])}"),
    "story delivery: a story may link its code to its criteria alone": (
        "        allowed = need | {", "        allowed = need or {"),
    "story delivery: a story may realize what its slice holds and not what its pack shows": (
        "for t in expected + shown if in_force([t])", "for t in expected if in_force([t])"),
    "story delivery: a direct fix answers for what it writes and not for what it runs": (
        "    told = mine | {k for t in s.tests if t not in kept(a,b,g) for k in tags(t,\"ears\") if k in g}\n",
        "    told = mine\n"),
    "story delivery: a direct fix may add an assertion without a test": (
        "    told = mine | {k for t in s.tests if t not in kept(a,b,g) for k in tags(t,\"ears\") if k in g}\n",
        "    told = {k for t in s.tests if t not in kept(a,b,g) for k in tags(t,\"ears\") if k in g}\n"),
    "story delivery, repair 6: a direct fix answers for what it has to run again": (
        "    told = mine | {k for t in s.tests if t not in kept(a,b,g) for", "    told = mine | {k for t in s.tests for"),
    "story delivery: work under a handoff answers for what its tests name as well": (
        "    need = set(h.criteria) & g.keys() if h else {k for k in told if is_ears(g[k])}\n",
        "    need = {k for k in told if is_ears(g[k])} | (set(h.criteria) & g.keys() if h else set())\n"),
    "story delivery: a delivery rests on all it touched, as today": (
        "    return ids,need,capture(ids_of(expected),g,b)\n",
        "    return ids,need,capture(ids_of(expected) | (basis(ids,g) & g.keys()),g,b)\n"),
    "story delivery: the record of a delivery's criteria keeps no order": (
        "    s.criteria = sorted(need)\n", "    s.criteria = sorted(need,reverse=True)\n"),
    "story delivery: evidence ends with the code, as today": (
        "    b.code = s.basis.code\n    return same(s.basis,b)\n", "    return same(s.basis,b)\n"),
    "story delivery: a rerun is evidence, as today": (
        "s.verdict == \"accept\" and i.id in s.criteria and applicable(s,g,a)", "s.verdict == \"accept\" and applicable(s,g,a)"),
    "story delivery: a rerun answers a request for evidence": (
        "(t.id in v.criteria and covered(i,v.tests))", "covered(i,v.tests)"),
    "story delivery, repair 1: a removed criterion is looked up": (
        "    need = set(h.criteria) & g.keys() if h else", "    need = set(h.criteria) if h else"),
    "story delivery, repair 2: a failure ends when anything in the submission's basis changes, as today": (
        "        elif s.basis and any(equivalent(i,ref(x)) for i in c.checks[0].inputs if i.id == x.id):\n",
        "        elif applicable(s,g,a) and any(equivalent(i,ref(x)) for i in c.checks[0].inputs if i.id == x.id):\n"),
    "story delivery, repair 2: a failure never ends": (
        "            failed = [(p,t,r,k) for p,t,r,k in failed if not again(p,t,r)]\n", ""),
    "story delivery, repair 2: a failure outlasts a change of its item": (
        "        elif s.basis and any(equivalent(i,ref(x)) for i in c.checks[0].inputs if i.id == x.id):\n",
        "        elif s.basis:\n"),
    "story delivery, repair 2: a failure marks only items in the submission's basis": (
        "if t.id == r.test_id and x.id in tags(t,\"ears\") and not again(s,t,None))",
        "if t.id == r.test_id and x.id in tags(t,\"ears\") and x.id in ids_of(s.basis.items) and not again(s,t,None))"),
    "story delivery, repair 2: a failure on changed code counts": (
        "x.id in tags(t,\"ears\") and not again(s,t,None))", "x.id in tags(t,\"ears\"))"),
    "story delivery, repair 2: a failed runner counts against every item of the basis (D53, cut 18)": (
        "                          and covers(r,revision_view(x).owns) and not again(s,None,r))\n",
        "                          and not again(s,None,r))\n"),
    "story delivery, repair 3: a refused story's request holds the neighbours it ran, as today": (
        "                 ids_of(h.governing) | wrote(a,b) | {i.id for p in changed(a,b) for i in owners(p,g)})\n",
        "                 impact(s,a,b,g))\n"),
    "story delivery, repair 3: a refused story's request leaves out what it wrote": (
        "                 ids_of(h.governing) | wrote(a,b) | {", "                 ids_of(h.governing) | {"),
    "story delivery, repair 4: evidence stands for a test file that was rewritten": (
        "            and live_artifact(s,t.artifact) in a.artifacts\n", ""),
    "story delivery, repair 5: every test is held to the checks of a proof": (
        "    return not s.hotfix and t in a.tests and not tags(t,\"ears\").intersection(s.criteria)\n",
        "    return False\n"),
    "story delivery, repair 5: a test of a criterion is let off as well": (
        "    return not s.hotfix and t in a.tests and not tags(t,\"ears\").intersection(s.criteria)\n",
        "    return not s.hotfix and t in a.tests\n"),
    "story delivery, repair 5: a new test is let off as well": (
        "    return not s.hotfix and t in a.tests and not", "    return not s.hotfix and not"),
    "story delivery, repair 5: a direct fix is let off as well": (
        "    return not s.hotfix and t in a.tests and not", "    return t in a.tests and not"),
}
