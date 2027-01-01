"""D57 trials: the cases of the trial `direct-review.md`, and its named edits. A part of a harness, not run by itself.

`2026-12-25-d57-trials.py` puts them into a copy of `2026-12-25-d54-fixtures.py` and writes it as
`direct-review-fixtures.py`. A function that bears the name of a case of the harness stands in its place, INSTEAD
names the cases whose restatement needed another name, and the others are new. DROPPED names the harness's edits of
lines that the trial rewrites, NAMED holds the edits of the lines it writes.

Ten cases of the harness state the canon's rule, that a review rests on the whole basis of its item. They are
restated here for the rule of the trial, that it rests on what its reviewer reads.
"""

INSTEAD = {
    "case_a_change_of_meaning_in_a_term_ends_the_reviews_below_it":
        "case_a_change_of_meaning_in_a_term_ends_the_reviews_that_read_its_word",
    "case_a_new_term_ends_the_reviews_of_the_items_already_using_its_word":
        "case_a_new_term_ends_the_reviews_that_read_its_word",
    "case_a_screen_inherits_a_dependency_and_not_its_children":
        "case_a_screen_inherits_a_dependency_in_its_basis_and_not_in_its_review",
}


# ------------------------------------------------------------------ restated


def case_review_pack(e):
    """Closed 4, for the direct review: a review reads what it rests on, nothing two steps up, and its base once it
    has one."""
    review_pack, state = e.ns["review_pack"], e.ns["state"]
    p = review_pack(state(rev(e, "SYS-002")))
    assert (p.task, ids(p.targets), p.bases) == ("review", ["SYS-002"], [])
    assert {"PRD-001", "SYS-001", "SYS-003", "SYS-004"} <= set(ids(p.near)) | set(ids(p.common))
    assert not {"INT-001", "PRD-002"} & set(ids(p.near + p.common)), "neither a grandparent nor a stranger"
    e.add("SYS-005", "interface", ["SYS-002"])
    own = e.ns["sig"]("a::run", "src/a/run.rs", "pub fn run()", ["SYS-003"])
    e.submit({"src/a/list.rs": "h1", "src/a/run.rs": "h1"}, tests=verifies("src/a/run.rs", "PRD-001"),
             declared=[e.ns["sig"]("a::list", "src/a/list.rs", "pub fn list()", ["SYS-005"]), own])
    assert review_pack(state(rev(e, "SYS-003"))).signatures == [own], "a review reads its target's declarations"
    u, p = e.generate("agent", "system", [rev(e, "SYS-003")], [], reason="none")
    assert len(p.signatures) == 2, "a generation reads those of what its pack shows as well"
    t = e.change("SYS-002", "a different component")
    assert review_pack(state(t)).bases == [rev(e, "SYS-002")]
    u, p = e.generate("agent", "system", [t], [], reason="none")
    assert p.bases == [], "a generation names a base only for a pending root"


def case_review_context(e):
    """Edge, for the direct review: a review's inputs are the revision, its parents, its children and boundaries as
    written, and the records and code of these. What a boundary or a child rests on is no input."""
    context, state = e.ns["context"], e.ns["state"]
    e.add("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    e.add("SYS-007", "trust_boundary", ["PRD-007"], separates=["SYS-001"])
    e.add("SYS-012", "component", ["SYS-001", "PRD-002"], owns=["src/e"], depends_on=[])  # no relative leads to it
    assert set(ids(context(state(rev(e, "SYS-001"))).items)) == {
        "SYS-001", "PRD-001", "INT-003", "SYS-002", "SYS-004", "SYS-007", "SYS-012"}
    e.submit({"src/a/lib.rs": "h1", "src/a/plan.md": "p1", "src/b/lib.rs": "h1", "src/a/util.rs": "h1"},
             tests={"src/a/tests/store.rs": [("t1", ["src/a/lib.rs"], ["ears:PRD-001"])],
                    "src/b/tests/export.rs": [("t2", ["src/b/lib.rs"], ["ears:PRD-002"])]},
             asserts={"src/b/lib.rs": [(3, "PRD-001")]}, plan={"src/a/plan.md": ["Store contacts for USM-002."]})
    e.record("ADR-001", ["SYS-002"], "why this revision", justifies=rev(e, "SYS-002"))
    e.record("ADR-002", ["SYS-002"], "a later thought")
    e.record("ADR-004", ["SYS-004"], "about its dependency")
    e.record("PDR-001", ["INT-001"], "about its grandparent")
    b = context(state(rev(e, "SYS-002")))
    assert [f[0] for f in b.code] == ["src/a/lib.rs", "src/a/tests/store.rs", "src/a/util.rs"], \
        "a component's own paths, without the plan"
    assert [f[0] for f in context(state(rev(e, "PRD-001"))).code] == ["src/a/tests/store.rs", "src/b/lib.rs"], \
        "a requirement's tests and assertions, and not the code they exercise"
    assert b.records == ["ADR-002", "ADR-004"], "neither the record of this very revision nor one two steps up"
    assert context(state(rev(e, "SYS-004"))).records == ["ADR-004"]
    gone = e.item("SYS-003", "interface", [], removed=True)
    u, p = e.generate("agent", "system", [rev(e, "SYS-003")], [gone], reason="unused")
    assert u.outputs[0] in context(state(u.outputs[0])).items, "a pending removal is among its own inputs"


def case_a_change_of_meaning_in_a_term_ends_the_reviews_that_read_its_word(e):
    """D54, for the direct review: when a term changes its meaning, the review ends of every item that uses the word
    and of each parent and child of such an item. What lies further below keeps its review, although the term
    stands in its basis. A rewording that an independent review confirms ends none."""
    ns = e.ns
    e.add("INT-004", "term", text="A person the user keeps details of.", words=["contact", "contacts"])
    e.add("PRD-003", "functional_requirement", ["INT-002"], "The system shall sign users in.")
    everything = _review_all(e)
    assert everything == set(ns["live_graph"]())
    e.change("INT-004", "A person whose details the user keeps.", editorial=True)
    assert _reviewed(e) == everything, "an editorial revision of a term ends no review"
    e.change("INT-004", "A person. An organisation is an account.")
    kept = {"INT-003", "PRD-003", "USM-002", "UX-001", "SYS-003", "SYS-004"}
    assert _reviewed(e) == kept, sorted(_reviewed(e))
    assert ns["affected"]({"INT-004"}) == set(ns["live_graph"]()) - kept
    assert all("INT-004" in ns["basis"]({k}, ns["live_graph"]()) for k in kept - {"INT-003", "PRD-003"})


def case_a_pass_asks_for_the_reviews_a_term_ended(e):
    """D54, for the direct review: the pass that makes a term's new meaning current asks for a fresh review of each
    item whose review reads its word and of no other, and asks the term itself for its review alone: a term has
    nothing to derive."""
    ns = e.ns
    e.add("INT-004", "term", text="A person the user keeps details of.", words=["contact", "contacts"])
    e.add("PRD-003", "functional_requirement", ["INT-002"], "The system shall sign users in.")
    _review_all(e)
    e.files["INT-004"] = e.item("INT-004", "term", text="A person. An organisation is an account.",
                                words=["contact", "contacts"])
    c = full_pass(e, decisions=[e.decision("accept", ["INT-004"])])
    asked = {(q.kind, q.subjects[0].ref) for q in c.requests}
    assert [k for k, ref in asked if ref == "INT-004"] == ["review"]
    assert {ref for k, ref in asked if k == "review"} == set(ns["live_graph"]()) - {
        "INT-003", "PRD-003", "USM-002", "UX-001", "SYS-003", "SYS-004"}
    assert not [k for k, ref in asked if k == "derive"], "a change of meaning in a word re-derives nothing by itself"


def case_a_new_term_ends_the_reviews_that_read_its_word(e):
    """D54, for the direct review: a term that arrives late binds the items that already use its word, so the reviews
    of these items, their parents and their children end as each gains an item to read. One step further below,
    and for a word that nothing uses yet, none ends."""
    ns = e.ns
    read = ("INT-001", "PRD-001", "PRD-002", "USM-001", "USM-002")
    for k in read:
        e.review(rev(e, k))
    e.add("INT-004", "term", words=["ledger"])
    assert all(ns["latest_review"](ns["current"](k)) for k in read)
    e.add("INT-005", "term", words=["contacts"])
    assert [k for k in read if ns["latest_review"](ns["current"](k))] == ["USM-002"]


def case_the_model_and_the_story_map_leave_each_other_alone(e):
    """D54, kept under D55 and for the direct review: a story-map item that depends on no model item stands apart from
    the model. A change of meaning in a story ends no review in the domain tier and asks nothing of it, and a
    change in the model ends no review of such a story. A change in the requirement above them reaches the first
    item below it on both sides, and no further while that one stands as written."""
    ns = e.ns
    e.add("DOM-002", "aggregate", ["DOM-001"])
    _review_all(e)
    domain = {"DOM-001", "DOM-002"}
    e.files["USM-002"] = e.item("USM-002", "story", ["USM-001"], "A user merges two entries of the address book.")
    c = full_pass(e, decisions=[e.decision("accept", ["USM-002"])])
    assert domain <= _reviewed(e) and not domain & ns["affected"]({"USM-002"})
    assert not [q for q in c.requests if q.subjects[0].ref in domain or (q.kind, q.detail) == ("derive", "domain")]
    assert ("derive", "ux") in {(q.kind, q.detail) for q in c.requests}, "the screen below the story is derived again"
    _review_all(e)
    e.change("DOM-001", "A wider context.")
    assert {"USM-001", "USM-002"} <= _reviewed(e) and not {"USM-001", "USM-002"} & ns["affected"]({"DOM-001"})
    _review_all(e)
    e.change("PRD-001", "The system shall keep contacts.")
    assert (domain | {"USM-001", "USM-002"}) & _reviewed(e) == {"DOM-002", "USM-002"}


def case_story_map_and_ux_work_rest_on_the_model_they_depend_on(e):
    """D55, for the direct review: the domain tier stands above the story map, and UX below it. A story-map or UX item
    depends on the model items it relies on. The dependency stands in its basis and in that of everything below
    it. Its own review reads the dependency with its domain children and ends when one of them arrives or changes
    meaning. No review below it reads them, and none there ends. Every bounded context is a common item of
    story-map and UX work, and no other model item is. The model reads no story, and a story's change reaches no
    model item."""
    ns = e.ns
    e.add("DOM-002", "aggregate", ["DOM-001"], "Changed as one unit.")
    e.add("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold at least one address.")
    e.add("DOM-004", "entity", ["DOM-002"], "Identified by its number.")
    e.add("DOM-005", "value_object", ["DOM-002"], "A postal address.")
    e.add("DOM-006", "bounded_context", ["PRD-002"], "Another part of the business.")
    e.add("DOM-007", "aggregate", ["DOM-006"], "Changed apart from the first.")
    e.add("USM-002", "story", ["USM-001"], "A user saves a contact.", depends_on=["DOM-002"])
    e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves, the system shall confirm it.",
          depends_on=["DOM-003"])
    e.add("UX-002", "interaction", ["UX-001", "USM-003"], "When a user saves, the screen shall show the address.",
          depends_on=["DOM-005"])
    g, a = ns["live_graph"](), ns["accepted"]()
    assert not [f for f in ns["structural"](g, a) if f.disposition == "block"], "the graph takes these dependencies"
    read = lambda p: {r.id for r in p.common + p.near + p.targets}
    pack = lambda k: ns["review_pack"](ns["current"](k))
    common = lambda k: {r.id for r in pack(k).common}
    model = lambda ks: {k for k in ks if ns["tier"](k) == "domain"}
    basis = lambda k: ns["basis"]({k}, g)
    # the basis: what an item depends on, and no more of the model
    assert model(basis("USM-002")) == {"DOM-001", "DOM-002"} and model(basis("USM-003")) == {"DOM-001", "DOM-002", "DOM-003"}
    assert model(basis("UX-001")) == {"DOM-001", "DOM-002"}, "a screen inherits what its story depends on"
    assert model(basis("UX-002")) == {"DOM-001", "DOM-002", "DOM-003", "DOM-005"}
    assert not {k for k in basis("DOM-002") | basis("DOM-003") if ns["tier"](k) in ("usm", "ux")}
    # the reading of a review: contexts for all, then the item's own dependencies with their domain children
    contexts = {"DOM-001", "DOM-006"}
    for k in ("USM-001", "USM-002", "USM-003", "UX-001", "UX-002"):
        assert model(common(k)) == contexts, k
    for k in ("PRD-001", "DOM-002", "INT-001"):
        assert not model(common(k)), k
    assert model(read(pack("USM-002"))) == contexts | {"DOM-002", "DOM-003", "DOM-004", "DOM-005"}
    assert model(read(pack("USM-003"))) == contexts | {"DOM-003"}, "neither its story's aggregate nor the interaction's part"
    assert model(read(pack("UX-001"))) == contexts and model(read(pack("UX-002"))) == contexts | {"DOM-005"}
    assert "DOM-004" in ns["exposed"](g["USM-002"], g) and not ns["exposed"](g["USM-003"], g), "a rule has no children"
    for t in ("usm", "ux"):
        derive = ns["pack_for"]("derive", t, [rev(e, "USM-002", 2)], ns["capture"]({"USM-002"}, g, a), g, a)
        assert model(read(derive)) >= {"DOM-002", "DOM-003", "DOM-004", "DOM-005"}, "what is derived below the story"
        assert "DOM-007" not in read(derive)
    for k in ("DOM-002", "DOM-003"):
        assert not {j for j in read(pack(k)) if ns["tier"](j) in ("usm", "ux")}, "the model reads no story"
    # the reach
    below = {"USM-001", "USM-002", "USM-003", "UX-001", "UX-002"}
    assert below | {"DOM-002", "DOM-003"} <= _review_all(e)
    e.change("DOM-003", "The aggregate shall hold at least two addresses.")
    assert below - _reviewed(e) == {"USM-002", "USM-003"}, "what depends on the rule or on its aggregate"
    _review_all(e)
    e.change("DOM-003", "The aggregate shall hold two addresses or more.", editorial=True)
    assert below <= _reviewed(e), "a rewording reopens nothing"
    e.add("DOM-008", "invariant", ["DOM-002"], "The aggregate shall hold at most ten addresses.")
    assert below - _reviewed(e) == {"USM-002"}, "a new rule reopens what depends on its aggregate, and that alone"
    assert "DOM-002" not in _reviewed(e), "and the aggregate, as its parent"
    assert "USM-002" in ns["affected"]({"DOM-008"}) and not {"USM-003", "UX-001", "UX-002"} & ns["affected"]({"DOM-008"})
    assert "DOM-008" in read(pack("USM-002")), "and the review that follows reads it"
    _review_all(e)
    e.add("DOM-009", "aggregate", ["DOM-006"], "A third unit.")
    assert below <= _reviewed(e), "nothing here depends on that context"
    _review_all(e)
    e.add("USM-002", "story", ["USM-001"], "A user saves a contact and its address.", depends_on=["DOM-002"])
    assert model(ns["live_graph"]()) <= _reviewed(e) and not model(ns["affected"]({"USM-002"})), "a story reaches no model item"


def case_a_screen_inherits_a_dependency_in_its_basis_and_not_in_its_review(e):
    """D55, for the direct review: a screen has its story's dependency in its basis, and its review does not rest on
    it. A change of meaning in the aggregate ends the reviews of the aggregate's parent and children and of the
    story, and the screen's stands. A new child of the aggregate ends the story's review and not the screen's,
    unless the screen depends on the aggregate itself."""
    ns = e.ns
    _modelled(e)
    part = lambda n: lambda: e.add(f"DOM-00{n}", "value_object", ["DOM-002"], "A postal address.")
    assert "DOM-002" in ns["basis"]({"UX-001"}, ns["live_graph"]()) and not ns["live_graph"]()["UX-001"].depends_on
    assert _lost(e, part(5)) == {"DOM-002", "USM-002"}
    assert _lost(e, lambda: e.change("DOM-002", "Changed and deleted as one unit.")) == {
        "DOM-001", "DOM-002", "DOM-003", "DOM-004", "DOM-005", "USM-002"}
    e.add("UX-001", "screen", ["USM-002"], "The contact form.", depends_on=["DOM-002"])
    assert _lost(e, part(6)) == {"DOM-002", "USM-002", "UX-001"}


def case_a_pass_asks_for_the_reviews_a_new_rule_ends(e):
    """D55, M5 Propagation, for the direct review: after a new invariant arrives, the pass reaches it, its parents and
    each item that depends on its aggregate, asks for their reviews and derives nothing. It reaches nothing below
    those items and no parent of theirs. When a requirement behind a covered invariant changes its meaning, the
    pass asks for the reviews of the requirement, its parent and the invariant. The dependents of the aggregate
    follow once the invariant is written anew."""
    _modelled(e)
    e.add("USM-004", "story", ["USM-001"], "A user deletes a contact.")
    e.add("UX-002", "interaction", ["UX-001", "USM-003"], "When a user saves, the screen shall show the address.",
          depends_on=["DOM-002"])
    reached = {"DOM-005", "DOM-002", "PRD-002", "USM-002", "UX-002"}
    asked = lambda c, kind: {q.subjects[0].ref for q in c.requests if q.kind == kind}
    rule = lambda n: e.item("DOM-005", "invariant", ["DOM-002", "PRD-002"], f"The aggregate shall hold {n} addresses.")
    _review_all(e)
    e.files["DOM-005"] = rule("ten")
    c = full_pass(e, decisions=[e.decision("accept", ["DOM-005"])])
    assert asked(c, "review") == reached == set(ids(c.items)) and not asked(c, "derive")
    _review_all(e)
    e.files["PRD-002"] = e.item("PRD-002", "functional_requirement", ["INT-002"], "The system shall export names.")
    c = full_pass(e, decisions=[e.decision("accept", ["PRD-002"])])
    assert asked(c, "review") == {"PRD-002", "INT-002", "DOM-005"}
    _review_all(e)
    e.files["DOM-005"] = rule("twenty")
    c = full_pass(e, decisions=[e.decision("accept", ["DOM-005"])])
    assert asked(c, "review") == reached


def case_a_design_item_brings_its_requirements_as_written(e):
    """D57 with M2 Basis, for the direct review: each system-design item in a basis brings its child interfaces and
    system requirements, as written, and each one a review reads as a parent or dependency does the same. When the
    product requirement behind such a system requirement changes its meaning, the review of the system requirement
    ends and that of a component that depends on its component stands. That one ends once the system requirement is
    written anew, and the review of its own interface stands. A delivery to the dependent component answers for the
    system requirement, which is EARS, and not for the product requirement behind it."""
    ns = e.ns
    e.add("SYS-005", "system_requirement", ["SYS-004", "PRD-002"], "The component shall export contacts nightly.")
    basis = lambda k: ns["basis"]({k}, ns["live_graph"]())
    assert {"SYS-005", "SYS-003"} <= basis("SYS-002") and not {"PRD-002", "INT-002"} & basis("SYS-002")
    assert {"PRD-002", "INT-002", "SYS-004"} <= basis("SYS-005") and "SYS-002" not in basis("SYS-004")
    assert {k for k in basis("SYS-002") if ns["is_ears"](ns["live_graph"]()[k])} == {"PRD-001", "SYS-005"}
    lost = _lost(e, lambda: e.change("PRD-002", "The system shall export contacts and notes."))
    assert lost == {"PRD-002", "INT-002", "SYS-005"}, lost
    lost = _lost(e, lambda: e.change("SYS-005", "The component shall export contacts and notes nightly."))
    assert lost == {"SYS-005", "SYS-004", "PRD-002", "SYS-002"}, lost


# ------------------------------------------------------------------ new


def case_a_term_reaches_the_reviews_that_read_its_word_wherever_it_stands(e):
    """Direct review, D54: a change of meaning in a term reaches the reviews that read its word. A word that no item
    uses ends the term's own review alone. In a requirement it ends the reviews of the requirement, its parent and
    its children, in a constraint those of all that the constraint binds. In the definition of a second term it
    ends that one's review and those that read the second word."""
    at_requirement = {"INT-001", "PRD-001", "USM-001", "DOM-001", "SYS-001", "SYS-002"}
    for place, expected in (("nowhere", set()), ("requirement", at_requirement),
                            ("constraint", {"INT-003"} | set(e.ns["live_graph"]()) - {"INT-001", "INT-002"}),
                            ("second term", at_requirement | {"INT-004"})):
        o = project(e.source)
        k, text = "INT-004", "What names a living person, and the pictures of one."
        if place == "constraint":
            o.add("INT-003", "constraint", text="Personal data stays on the device.", constraint_type="limit")
        if place in ("requirement", "second term"):
            o.add("PRD-001", "functional_requirement", ["INT-001"], "The system shall store personal data of contacts.")
        o.add("INT-004", "term", text="What names a living person.", words=["personal data"])
        if place == "second term":
            o.add("INT-005", "term", text="A human being alive today.", words=["living person"])
            k, text = "INT-005", "A human being, alive or dead."
        lost = _lost(o, lambda: o.change(k, text))
        assert lost == expected | {k}, (place, sorted(lost))


def case_a_term_reaches_a_review_through_every_item_it_reads(e):
    """Direct review, D54: whatever a review reads, it reads with the terms that item uses. So a change of meaning in a
    term ends the review of the parent of an item that uses the word, of its child, of an item that depends on the
    aggregate of an invariant that uses it, and of a component that depends on one whose system requirement uses
    it. An item two steps away keeps its review."""
    _modelled(e)
    e.add("USM-004", "story", ["USM-001"], "A user prints a ledger.")
    e.add("UX-002", "screen", ["USM-004"], "The print view.")
    e.add("INT-004", "term", text="A list of all entries.", words=["ledger"])
    lost = _lost(e, lambda: e.change("INT-004", "A list of all entries by date."))
    assert lost == {"INT-004", "USM-004", "USM-001", "UX-002"}, "its parent and its child"
    e.add("DOM-005", "invariant", ["DOM-002"], "The aggregate shall appear in one tariff.")
    e.add("INT-005", "term", text="A table of prices.", words=["tariff"])
    lost = _lost(e, lambda: e.change("INT-005", "A table of prices by date."))
    assert lost == {"INT-005", "DOM-005", "DOM-002", "USM-002"}, "its aggregate and the story that depends on it"
    e.add("SYS-005", "system_requirement", ["SYS-004", "PRD-002"], "The component shall answer within a tick.")
    e.add("INT-006", "term", text="A tenth of a second.", words=["tick"])
    lost = _lost(e, lambda: e.change("INT-006", "A hundredth of a second."))
    assert lost == {"INT-006", "SYS-005", "SYS-004", "PRD-002", "SYS-002"}, "and the component that depends on its component"
    o = bare(e, e.item("INT-001", "term", text="A list of all entries.", words=["ledger"]),
             e.item("INT-002", "capability", text="A user prints a ledger."),
             e.item("PRD-001", "functional_requirement", ["INT-002"], "The system shall print."))
    assert next(iter(o.ns["live_graph"]())) == "INT-001"
    assert ids(o.ns["context"](o.ns["current"]("PRD-001")).items) == ["INT-001", "INT-002", "PRD-001"], \
        "a term is found wherever it stands among the items"


def case_a_review_below_a_component_reads_its_interfaces_and_requirements(e):
    """Direct review with M2 Basis: a component that a review reads as a parent brings its child interfaces and system
    requirements. So a change of meaning in one interface ends the review of the component's other interface and of
    its system requirement, and a change in that requirement ends the reviews of both interfaces. A component beside
    it, which depends on neither, keeps its review. Nothing else binds these items here."""
    e.change("INT-003", "gone", removed=True)
    e.add("SYS-005", "interface", ["SYS-002"], "Saves a contact.")
    e.add("SYS-006", "system_requirement", ["SYS-002"], "The component shall answer within a second.")
    lost = _lost(e, lambda: e.change("SYS-005", "Saves a contact and its notes."))
    assert lost == {"SYS-005", "SYS-002", "SYS-003", "SYS-006"}, lost
    lost = _lost(e, lambda: e.change("SYS-006", "The component shall answer within a minute."))
    assert lost == {"SYS-006", "SYS-002", "SYS-003", "SYS-005"}, lost


def case_a_change_waits_at_the_item_between(e):
    """Direct review, M5 Propagation: when a requirement changes its meaning, the review of the epic below it ends and
    that of the story below the epic stands. It still stands once the epic is reviewed again and confirmed as
    written. It ends when the epic is revised, and the review of the screen below the story stands."""
    chain = {"PRD-001", "USM-001", "USM-002", "UX-001"}
    assert chain <= _review_all(e)
    e.change("PRD-001", "The system shall store contacts and notes.")
    assert chain & _reviewed(e) == {"USM-002", "UX-001"}
    e.review(rev(e, "USM-001"))
    assert chain & _reviewed(e) == {"USM-001", "USM-002", "UX-001"}, "the epic is confirmed as written"
    e.change("USM-001", "Keeping contacts and notes.")
    assert chain & _reviewed(e) == {"UX-001"}, "the epic is written anew, so its story is read again"


def case_a_pass_asks_for_exactly_the_reviews_that_ended(e):
    """Direct review, M5 Propagation: whichever item a human rewrites and accepts, the pass asks for the review of each
    live item whose review no longer stands, and for no other."""
    for k in ("INT-001", "INT-003", "PRD-001", "DOM-002", "DOM-003", "USM-002", "USM-003", "SYS-002", "SYS-004"):
        o = project(e.source)
        _modelled(o)
        _review_all(o)
        ns = o.ns
        old = ns["live_graph"]()[k]
        rest = {f: getattr(old, f) for f in ("depends_on", "owns", "container_layer", "constraint_type")}
        o.files[k] = o.item(k, old.kind, old.derives_from, old.text.rstrip(".") + " anew.", **rest)
        c = full_pass(o, decisions=[o.decision("accept", [k])])
        asked = {q.subjects[0].ref for q in c.requests if q.kind == "review"}
        ended = set(ns["live_graph"]()) - _reviewed(o)
        assert k in ended and asked == ended, (k, sorted(asked ^ ended))


def case_a_removal_reaches_the_other_parents_of_its_children(e):
    """Direct review, M5 Propagation: a component stands on its container and on the context it hosts. When one of the
    two is removed, the component has no lawful place, so it no longer realizes the other. The pass takes the
    status of the other one back and asks for its realization, although its review stands. A change of any kind
    reaches the other parents of its children."""
    for gone, other in (("DOM-001", "SYS-005"), ("SYS-005", "DOM-001")):
        o = project(e.source)
        o.add("SYS-005", "container", ["PRD-002"], container_layer="domain")
        o.add("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/d"], depends_on=[])
        o.add("DOM-002", "aggregate", ["DOM-001"], "Changed as one unit.")
        _review_all(o)
        full_pass(o, changed=set(o.ns["live_graph"]()))
        assert o.ns["current"](other).status == "ok", other
        o.files[gone] = None
        c = full_pass(o, decisions=[o.decision("accept", [gone])])
        assert gone not in o.ns["live_graph"]() and other in _reviewed(o)
        assert o.ns["current"](other).status == "unverified", other
        assert ("realization", other) in {(q.kind, q.subjects[0].ref) for q in c.requests}
    o = bare(e, e.item("DOM-001", "bounded_context", ["PRD-001", "PRD-002"]), e.item("INT-001", "capability"),
             e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts."),
             e.item("PRD-002", "functional_requirement", ["INT-001"], "The system shall export contacts."))
    g = o.ns["live_graph"]()
    assert next(iter(g)) == "DOM-001" and "PRD-001" not in o.ns["rests"](g["PRD-002"], g)
    assert o.ns["walk"]({"PRD-001"}) == {"PRD-001", "DOM-001", "INT-001", "PRD-002"}


# ------------------------------------------------------------------ named edits

# edits of the harness whose lines the trial rewrites
DROPPED = (
    "D55: a review covers no child of a dependency",
    "D55: a review covers what the items below it are exposed to",
    "D55: a pass misses what depends on the parent of a changed item",
    "D55: a pass sees only a covered child that itself changed",
    "D55: a pass reaches the parents of what covers a changed item",
    "D55: a pass reaches the parents of the changed items alone",
    "D55: a pass reaches no parent",
    "D55: a pass reaches no container that a boundary separates",
    "a review's context leaves out children at other tiers (V9.1)",
    "a boundary is read with the first container it separates alone (G7.1)",
)

# (function, start of the edited line, label) -> why no case can tell the edit from the original
EXCUSED_NODES = {
    ("rests", "return closure(read,", "without `p.kind == 'term'`"):
        "only a term carries words, so `uses` finds none in another item",
}

# label -> (text in the trial, replacement)
NAMED = {
    "direct review: a review rests on the whole basis of what it reads": (
        "    members = set(ids) if target else basis(ids,g)\n", "    members = basis(ids,g)\n"),
    "direct review: a generation rests on its roots alone": (
        "    members = set(ids) if target else basis(ids,g)\n", "    members = set(ids)\n"),
    "direct review: a review reads nothing its item relates to": (
        "    near = {i.id} | inputs(i,g)\n", "    near = {i.id}\n"),
    "direct review: a review reads its item's relations and not what binds it": (
        "    near = {i.id} | inputs(i,g)\n", "    near = {i.id} | (set(relatives(i)) & g.keys())\n"),
    "direct review: a review reads what binds its item and not its relations": (
        "    near = {i.id} | inputs(i,g)\n", "    near = {i.id} | binders(tier(i.id),g,i)\n"),
    "direct review: a review covers no child of a dependency": (
        "    read = near | exposed(i,g) | {", "    read = near | {"),
    "direct review: a review reads no child": (
        "if i.id in j.derives_from + j.separates} | {", "if i.id in j.separates} | {"),
    "direct review: a review reads no boundary": (
        "if i.id in j.derives_from + j.separates} | {", "if i.id in j.derives_from} | {"),
    "direct review: a review leaves out children at other tiers (V9.1)": (
        "if i.id in j.derives_from + j.separates} | {",
        "if (i.id in j.derives_from and tier(i.id) == tier(j.id)) or i.id in j.separates} | {"),
    "direct review: a boundary is read with the first container it separates alone (G7.1)": (
        "if i.id in j.derives_from + j.separates} | {", "if i.id in j.derives_from + j.separates[:1]} | {"),
    "direct review: no design item brings its interfaces and system requirements": (
        '        j.id for k in near if tier(k) == "system" for j in children(g[k],g)\n',
        '        j.id for k in near if tier(k) == "none" for j in children(g[k],g)\n'),
    "direct review: every item brings the interfaces and system requirements below it": (
        '        j.id for k in near if tier(k) == "system" for j in children(g[k],g)\n',
        '        j.id for k in near for j in children(g[k],g)\n'),
    "direct review: a design item brings its interfaces alone": (
        '        if j.kind in ("interface","system_requirement")}\n    return closure(read,',
        '        if j.kind in ("interface",)}\n    return closure(read,'),
    "direct review: a design item brings its system requirements alone": (
        '        if j.kind in ("interface","system_requirement")}\n    return closure(read,',
        '        if j.kind in ("system_requirement",)}\n    return closure(read,'),
    "direct review: a design item brings every child": (
        '        if j.kind in ("interface","system_requirement")}\n    return closure(read,',
        '        }\n    return closure(read,'),
    "direct review: only the reviewed item brings its terms (the first form)": (
        "    return closure(read,lambda k: [p.id for p in g.values() if p.kind == \"term\" and uses(g[k],p)])\n",
        "    return read\n"),
    "direct review: a child or a covered item brings no term (the second form)": (
        "    return closure(read,lambda k:", "    return read | closure(near,lambda k:"),
    "direct review: a term behind a term is not read": (
        "    return closure(read,lambda k: [p.id for p in g.values() if p.kind == \"term\" and uses(g[k],p)])\n",
        "    return read | {p.id for k in read for p in g.values() if p.kind == \"term\" and uses(g[k],p)}\n"),
    "direct review: every item read brings what it relates to": (
        "    return closure(read,lambda k: [p.id for p in g.values() if p.kind == \"term\" and uses(g[k],p)])\n",
        "    return closure(read,lambda k: inputs(g[k],g))\n"),
    "direct review: a pass reaches what a change sits above and not what reads it": (
        "        out.update(i.id for i in g.values() if rests(i,g) & ids)\n",
        "        out.update(i.id for i in g.values() if inputs(i,g) & ids)\n"),
    "direct review: a pass reaches the whole cone below a change": (
        "        out.update(i.id for i in g.values() if rests(i,g) & ids)\n",
        "        out.update(i.id for i in g.values() if (rests(i,g) | basis({i.id},g)) & ids)\n"),
    "direct review: a pass misses the other parents of a changed item's children": (
        "        out.update(k for i in g.values() if ids.intersection(i.derives_from) for k in i.derives_from)\n", ""),
    "direct review: a pass reaches the parents of all it reaches": (
        "        out.update(k for i in g.values() if ids.intersection(i.derives_from) for k in i.derives_from)\n",
        "        out.update(k for i in g.values() if rests(i,g) & ids for k in i.derives_from)\n"),
}
