# Codex diff check 3 of D49 (raw output): commit reviewed afd5446, scope the diff b8b74ac..afd5446 of the methodology, the implementation and the d48 fixtures
Model gpt-6.3-astra, reasoning effort xhigh, read-only sandbox, one call per lens, 2026-12-17
Lens files (BMad review skill, given verbatim): `references/lens-edge-case-hunter.md`, `references/lens-verification-gap.md`

---

## Lens: Edge-case hunter

```json
[
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:333-337",
    "trigger_condition": "Two pending revisions share an ID and only the earlier revision has forbidden parents.",
    "guard_snippet": "for i in pending_views: assert not shape_fault(i, projection_for(i))",
    "potential_consequence": "The later revision overwrites the earlier one before validation.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:335-337",
    "trigger_condition": "A pending flow uses an epic independently proposed for conversion into another flow.",
    "guard_snippet": "assert not shape_fault(i, live_graph_with_intended_parents(i))",
    "potential_consequence": "Two individually valid projections fail because lawful combines incompatible pending revisions.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:298-300",
    "trigger_condition": "A scenario retains a removed capability and an independently forbidden constraint parent.",
    "guard_snippet": "assert all(k in allowed for k in kinds)  # even with missing parents",
    "potential_consequence": "One absent parent suppresses validation of every remaining parent.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:329",
    "trigger_condition": "A newly promoted scenario references a capability removed before the scenario existed.",
    "guard_snippet": "assert edge_existed_before_removal(x, detail[1])",
    "potential_consequence": "The fixture admits a newly introduced violation that I7 guards would block.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:330",
    "trigger_condition": "An infrastructure component also names a removed product parent.",
    "guard_snippet": "assert hosting_valid_before_removal(x) and removal_changed_hosting(x)",
    "potential_consequence": "An unrelated removal excuses hosting that M3 forbids even with every parent present.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:331",
    "trigger_condition": "An assertion names a removed capability that was never an EARS item.",
    "guard_snippet": "assert previous_live_kind(x.target) in x.allowed and link_predates_removal(x)",
    "potential_consequence": "A removal excuses a code reference that could never have passed acceptance.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:297",
    "trigger_condition": "An item supplies a kind outside the closed M3 table.",
    "guard_snippet": "if i.kind not in PARENTS: return 'unknown kind'",
    "potential_consequence": "valid_shape raises KeyError instead of producing a graph finding.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:538",
    "trigger_condition": "PRD-003 is created as a capability with no parents.",
    "guard_snippet": "assert valid_id(i.id) and tier(i.id) == kind_tier(i.kind)",
    "potential_consequence": "lawful accepts an item whose identifier contradicts its tier.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:298-307",
    "trigger_condition": "A story repeats the same epic twice in derives_from.",
    "guard_snippet": "assert unique(i.derives_from)",
    "potential_consequence": "Repeated relation IDs satisfy the parent counts despite violating I3.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:538",
    "trigger_condition": "A trust boundary has valid parents and an empty separates list.",
    "guard_snippet": "assert i.kind != 'trust_boundary' or i.separates",
    "potential_consequence": "The graph check accepts a boundary separating no containers.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:538",
    "trigger_condition": "An intent capability declares a dependency on a live external system.",
    "guard_snippet": "assert not i.depends_on or component_or_infrastructure_container(i)",
    "potential_consequence": "A contract item acquires a downstream dependency forbidden by M3.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:322-337",
    "trigger_condition": "A current requirement departs from a default without any decision record about it.",
    "guard_snippet": "assert not i.departs_from or record_ids({i.id})",
    "potential_consequence": "lawful accepts an unexplained departure despite the M3 relation invariant.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:338",
    "trigger_condition": "Accepted artifacts contain duplicate paths or a deletion row with a null revision.",
    "guard_snippet": "assert unique([v.ref for v in artifacts]) and all(v.rev for v in artifacts)",
    "potential_consequence": "An ambiguous or deleted artifact can supply accepted test evidence.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:348-349",
    "trigger_condition": "Five passing cases declare signatures without any defining artifact in accepted code.",
    "guard_snippet": "assert d.artifact in made and made[d.artifact].role == 'code' and bound_path(d.artifact)",
    "potential_consequence": "Pack and handoff assertions depend on declarations I7 cannot accept.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:348-349",
    "trigger_condition": "Two accepted declarations share a qualified signature path and valid realization targets.",
    "guard_snippet": "assert unique([d.path for d in e.code.declared])",
    "potential_consequence": "Duplicate public signatures survive fixture validation despite I7's explicit block.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:350-352",
    "trigger_condition": "A stored assertion names an EARS item from a nonexistent code file.",
    "guard_snippet": "assert z.path in made and made[z.path].role == 'code'",
    "potential_consequence": "A fabricated source path enters review contexts and code fingerprints.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:339-347",
    "trigger_condition": "An accepted test has a whitespace-only ID or duplicates another test in its file.",
    "guard_snippet": "assert nonblank(t.id) and sum((u.artifact,u.id)==(t.artifact,t.id) for u in tests)==1",
    "potential_consequence": "The fixture accepts test identities that cannot pass I7 run validation.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:340-344",
    "trigger_condition": "A test has no reported family and its exercised code has a known family.",
    "guard_snippet": "assert all(ns['known'](v) for v in [at] + code)",
    "potential_consequence": "Missing attribution satisfies the family inequality and impersonates independent authorship.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:339-347",
    "trigger_condition": "All four fixtures containing accepted tests retain the default empty runner configuration.",
    "guard_snippet": "assert not e.code.tests or any(r.family == 'tests' for r in ns['config'].runners)",
    "potential_consequence": "No configured runner could have supplied the passing evidence required for acceptance.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1729",
    "trigger_condition": "The accepted negative test names PRD-001, whose statement has no unwanted condition.",
    "guard_snippet": "assert all(_ears(g[k].text)[1] for k in negative if k in g)",
    "potential_consequence": "The fixture claims to trigger an unwanted condition the requirement never states.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2470-2475",
    "trigger_condition": "V10 accepts and changes asserting code for PRD-001 without tests or an untestable reason.",
    "guard_snippet": "assert covered(g['PRD-001'], accepted_tests)",
    "potential_consequence": "The review-invalidation case relies on code changes that I7 coverage would reject.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2222-2230",
    "trigger_condition": "The fingerprint case temporarily changes t1's exercised artifact from code to test.",
    "guard_snippet": "lawful(e)  # immediately after substituting the artifact, before cascade(x)",
    "potential_consequence": "The sole detector of omitted fingerprint roles relies on an invalid exercised artifact.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2222-2232",
    "trigger_condition": "The fingerprint case temporarily changes the exercised code's family to its test's family.",
    "guard_snippet": "assert all(v.family != at.family for v in exercised_code)",
    "potential_consequence": "The authorship assertion evaluates a snapshot violating mandatory test independence.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2233-2236",
    "trigger_condition": "The declaration gains a parameter while its defining Rust artifact retains hash h1.",
    "guard_snippet": "assert normalized(extract(a)) == normalized(a.declared)",
    "potential_consequence": "An impossible declaration-only signature change supplies fingerprint coverage.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2240-2241",
    "trigger_condition": "An assertion changes position or embedded requirement ID without changing its source hash.",
    "guard_snippet": "assert assertion_links(artifact_bytes(z.path)) == stored_assertions(z.path)",
    "potential_consequence": "The link fingerprint assertion depends on contradictory reports of identical source bytes.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1311-1315",
    "trigger_condition": "The editorial case records dissent with same_meaning true and no explanatory note.",
    "guard_snippet": "assert e.ns['valid_review'](c.reviews[-1], state(t))",
    "potential_consequence": "The sole detector of ignoring reviewer agreement uses a review I6 refuses.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2365-2370",
    "trigger_condition": "V1 raises and accepts a gap entry while INT-005 remains pending.",
    "guard_snippet": "assert e.ns['state'](t).lifecycle == 'current'  # I9 continue_work",
    "potential_consequence": "The sole V1 detector depends on an entry reconciliation cannot raise.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1661-1669",
    "trigger_condition": "One decision batch repeats INT-005 and ATT-001 across deferral and acceptance.",
    "guard_snippet": "assert unique([k for d in c.decisions for k in d.targets])",
    "potential_consequence": "The case applies individually valid decisions that I9 refuses together.",
    "listed": "listed",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2368-2369",
    "trigger_condition": "A decision consumes a dispute or gap entry created on that same change line.",
    "guard_snippet": "assert any(q.id == d.entry_id for line in e.log[:-1] for q in line.attention)",
    "potential_consequence": "The fixture reverses I9's ordering of decision intake and attention creation.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2391-2393",
    "trigger_condition": "V3 promotes the accepted revision while approved_by still names DEC-001 instead of DEC-002.",
    "guard_snippet": "assert x.approved_by == 'DEC-002' and e.ns['direct'](x)",
    "potential_consequence": "The promoted revision retains upstream authority despite dissent requiring direct acceptance.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2644-2649",
    "trigger_condition": "V29 promotes three import candidates whose approved_by fields remain null.",
    "guard_snippet": "assert all(ns['direct'](ns['state'](t)) for t in promoted_imports)",
    "potential_consequence": "Later-tier readiness depends on current imports lacking mandatory human acceptance.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2548-2554",
    "trigger_condition": "V18 resets system promotions to zero despite four recorded system promotions.",
    "guard_snippet": "assert z.first_generation == (not any(tier(t.id)=='system' for t in prior_promotions))",
    "potential_consequence": "The sole mode-ownership detector manufactures an impossible first-generation classification.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:638",
    "trigger_condition": "The initial promotion list sorts DOM-001 before USM-002 and SYS-002 before SYS-004.",
    "guard_snippet": "assert all(set(relatives(i)) <= already_live for i in promotion_order)",
    "potential_consequence": "Replaying the recorded order introduces missing parents and dependencies during promotion.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:638",
    "trigger_condition": "The initialization line records thirteen promotions but contains no corresponding item states.",
    "guard_snippet": "assert all(any(ref(x)==t and x.lifecycle=='current' for x in c.items) for t in c.promoted)",
    "potential_consequence": "I4 verify_store rejects the shared project before an operation can run.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:571-594",
    "trigger_condition": "A non-editorial human change receives an agreeing same-meaning review after becoming current.",
    "guard_snippet": "assert ref(new_current) in history('promoted')",
    "potential_consequence": "The missing promotion boundary lets a later review retroactively establish editorial equivalence.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:473-474",
    "trigger_condition": "A tag starts with ears: but contains an empty or malformed identifier.",
    "guard_snippet": "return {v.split(':',1)[1] for v in t.tags if complete_i4_token(v,k)}",
    "potential_consequence": "The primitive returns IDs that I5 excludes from complete test tokens.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:551",
    "trigger_condition": "A previous hot-fix uses W-2 while the work history contains one row.",
    "guard_snippet": "return next(f'W-{n}' for n in count(1) if f'W-{n}' not in used_work_ids)",
    "potential_consequence": "The next handoff receives W-2 again, colliding with existing work.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:514-516",
    "trigger_condition": "edits is inspected twice before the first result creates an open human revision.",
    "guard_snippet": "return differences_between_files_and_open_or_current_items()",
    "potential_consequence": "The first inspection consumes a change that still differs from stored content.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:520-521",
    "trigger_condition": "A structural finding reaches a consumer expecting I3 subjects and finding fields.",
    "guard_snippet": "findings.append(ns['finding'](check, [subject_of(x) for x in xs], disposition, detail))",
    "potential_consequence": "Raw tuples cannot support canonical subject matching or finding attribute access.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:523-525",
    "trigger_condition": "An evaluation emits the same check, detail and offending subjects twice.",
    "guard_snippet": "return distinct_by_value(found)",
    "potential_consequence": "result returns duplicate findings despite I5 requiring distinct results.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:518-525",
    "trigger_condition": "A structural evaluation starts while an outer evaluation has accumulated findings.",
    "guard_snippet": "return evaluation_stack.pop().distinct_findings()",
    "potential_consequence": "The inner result consumes the outer evaluation's findings.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1608-1616",
    "trigger_condition": "A caller invokes generate directly and catches a failed require.",
    "guard_snippet": "abort_operation_restoring_log_and_counter()",
    "potential_consequence": "Only callers using refused receive rollback of the staged change.",
    "listed": "listed",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:359-364",
    "trigger_condition": "A story governs a handoff through a screen that parents a system component.",
    "guard_snippet": "return seeds | {k for k in all_descendants(seeds,g) if tier(k)=='system'}",
    "potential_consequence": "USM-002 loses SYS-004 through UX-001, producing an empty handoff write scope.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2146-2148",
    "trigger_condition": "A derivation rewrites an existing scenario into a root default alongside its departing sibling.",
    "guard_snippet": "assert not cascade(sibling)  # directly accept and promote the rewritten default, then assert cascade(sibling)",
    "potential_consequence": "Dropping co-written departures from cascade passes all 143 cases and grants premature inheritance.",
    "kind": "deletion",
    "confidence": "high",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1557-1575",
    "trigger_condition": "Two distinct test files directly verify the same reviewed EARS requirement.",
    "guard_snippet": "assert {'src/a/tests/store.rs','src/b/tests/store.rs'} <= {p[0] for p in context(x).code}",
    "potential_consequence": "Keeping only the first linked test passes all cases and omits relevant review evidence.",
    "kind": "deletion",
    "confidence": "high",
    "listed": "new",
    "scope": "diff"
  }
]
```

Total rows: 45  
Rows marked `new`: 43  
Rows marked `diff`: 45

---

## Lens: Verification gap

The stated harness results reproduce at `afd5446`. The additional mutation check found **44 engine edits and 27 harness edits with demonstrated regressions that all 143 cases missed**.

| Check | Tried | Survived | Demonstrated regressions |
|---|---:|---:|---:|
| Additional SWEPT edits | 66 | 49 | 44 |
| Additional harness edits | 34 | 29 | 27 |
| **Total** | **100** | **78** | **71** |

The raw survival rate was 74.2% for SWEPT and 85.3% for the harness. I excluded seven survivors for which I could not establish a reachable, consequential regression. The previous check reported 43 engine survivors and one harness survivor. These are independently selected mutations, so the rates are not directly comparable.

| Built-in check | Reproduced result |
|---|---|
| Cases | 143/143 |
| NAMED | 114/114 detected |
| Token sweep | 372 detected, 5 excused, 1 unpinned |
| Node sweep | 368 assertion failures, 29 errors, 10 excused |
| HARNESS | 59/59 detected |

I ran all 43 new named edits against their intended cases individually. Forty failed at case assertions, two at the intended engine `require`, and V20.1 raised `KeyError`. I also reproduced three fixture-validation problems on the unmodified checkout.

I searched the repository for the harness, its imports, the tested functions and the affected primitives. I found no separate executable v04 test suite covering these regressions. All custom edits were executed in memory. The checkout remains clean.

**Location keys** follow the earlier diff check.

- `I` = `v04/vibeloom-implementation.md`
- `F` = `v04/archive/2026-12-17-d48-fixtures.py`
- `M` = `v04/vibeloom-methodology.md`

Each `old` and `new` pair below is an exact replacement fragment at the indicated line. Every additional edit reported below passed all 143 existing cases.

## Findings

### New cases, reviews and inherited approval

```yaml
# 1
- location: F:2562
  trigger_condition: V20.1 permits a nonexistent root to reach projection.
  guard_snippet: |
    # Distinguish an operation refusal from a projection error.
    # Require the expected refusal before revision_view is called
    # with the nonexistent ref.
    assert refused(e, "agent", "intent", [rev(e,"INT-099")])
  potential_consequence: The named edit is counted as detected even though the intended assertion never evaluates.
  gap_shape: broken-verification-gap
  consumer: I:937 generation_basis
  evidence: |
    F:2562 raises KeyError ('INT-099', 1) through F:399.
    It was the only failing case for V20.1.
    The previous check's V20 already identified this error.
  listed: listed
  scope: diff

# 2
- location: F:2365-2370
  trigger_condition: A human accepts the gap of a current revision whose dissent remains open.
  guard_snippet: |
    # Promote t before dissent(e,t,...), then accept only the gap.
    assert x.lifecycle == "current"
    assert e.ns["unresolved"](e.ns["latest_review"](x),"dispute")
    assert narrower(e,t,key)
  potential_consequence: A current revision loses its legitimate round after a gap ruling. V1 exercises a pending revision, although I:1383-1398 raises gap entries only after the pending branch returns.
  gap_shape: broken-verification-gap
  consumer: I:965 generate
  evidence:
    test: F:2365-2370 leaves x pending throughout. The current-revision counterexample admitted the round on the original and refused it on the edit.
    edits:
      - old: 'len(roots) == 1 and unresolved'
        new: 'len(roots) == 1 and not (current(roots[0].id) == state(roots[0]) and any(d.action == "accept" and d.cites == key(latest_review(state(roots[0]))) for d in history("decisions") if d.cites and latest_review(state(roots[0])))) and unresolved'
  listed: new
  scope: diff

# 3
- location: F:2391-2396
  trigger_condition: An accept through a pending revision's dispute authorizes promotion and a fresh dissent subsequently arrives.
  guard_snippet: |
    # Set the effect of the logged accept before promotion.
    x.approved_by = "DEC-002"
    e.promote(t)
    assert e.ns["direct"](x)
    fresh = dissent(e,t,"a different objection")
    assert narrower(e,t,fresh)
  potential_consequence: A previous direct accept citing a review can suppress every later round. V3 omits the approval update that I:1328 performs, so the promoted revision is not directly accepted in the fixture.
  gap_shape: broken-verification-gap
  consumer: I:965 generate
  evidence:
    test: F:2391-2392 logs DEC-002 but retains DEC-001 in approved_by. I observed direct(x) == False. F:2379 correctly sets the field for V2, whose decision has no citation.
    edits:
      - old: 'len(roots) == 1 and unresolved'
        new: 'len(roots) == 1 and not (direct(state(roots[0])) and decision_for(state(roots[0])).cites) and unresolved'
  listed: new
  scope: diff

# 4
- location: I:1248
  trigger_condition: Two disputes are accepted on separate decision-bearing change lines.
  guard_snippet: |
    # Put each ruling on its own change line.
    assert refused(e,"round","intent",[a])
    assert refused(e,"round","intent",[b])
  potential_consequence: Reading only the latest decision-bearing line reopens an earlier resolved dispute.
  gap_shape: broken-verification-gap
  consumer: I:965 generate
  evidence:
    test: F:2407-2412 places both rulings on c. F:1649-1669 likewise accumulates its decisions on one line. With separate lines the edited engine admitted the earlier round.
    edits:
      - old: 'history("decisions")'
        new: 'next((c.decisions for c in reversed(lines()) if c.decisions),[])'
  listed: new
  scope: diff

# 5
- location: I:372
  trigger_condition: A defining artifact linked to a reviewed interface by a signature changes.
  guard_snippet: |
    # Declare a::run in src/a/lib.rs realizing SYS-003.
    t = rev(e,"SYS-003")
    dissent(e,t)
    # Replace the defining artifact's h1 with h2.
    assert refused(e,"round","system",[t])
  potential_consequence: A review remains current after its directly linked signature's code changes.
  gap_shape: regression-gap
  consumer: I:453 latest_review
  evidence:
    test: F:1563-1574 covers test and assertion paths. F:2467-2476 changes an assertion artifact. Neither checks signature-linked review currency. The edit admitted the stale round.
    edits:
      - old: 'if z.target == i.id'
        new: 'if z.target == i.id and z.source != "signature"'
  listed: new
  scope: diff

# 6
- location: I:375
  trigger_condition: A design revision has an accepted justification for an earlier revision of the same item.
  guard_snippet: |
    # ADR-001 justifies SYS-002@1.
    two = e.change("SYS-002","changed")
    assert e.ns["context"](e.ns["state"](two)).records == ["ADR-001"]
  potential_consequence: Comparing justification targets by item ID drops prior design rationale from a successor's review.
  gap_shape: regression-gap
  consumer: I:435 review_pack and I:453 latest_review
  evidence:
    test: F:1567-1576 and F:1414-1420 use justifications of the revision under review. The edited context returned [] for revision 2.
    edits:
      - old: 'p.justifies == ref(x)'
        new: 'p.justifies and p.justifies.id == x.id'
  listed: new
  scope: diff

# 7
- location: I:370
  trigger_condition: A reviewed container is the second container named by a trust boundary.
  guard_snippet: |
    # SYS-006 separates ["SYS-005","SYS-001"].
    t = rev(e,"SYS-001")
    dissent(e,t)
    e.change("SYS-006","broader")
    assert refused(e,"round","system",[t])
  potential_consequence: The boundary disappears from the second container's context and a stale dissent remains actionable.
  gap_shape: regression-gap
  consumer: I:453 latest_review
  evidence:
    test: F:1554-1556 and F:2262-2265 each use one separated container. The edited engine admitted the round after changing the boundary.
    edits:
      - old: 'i.id in j.separates'
        new: 'i.id in j.separates[:1]'
  listed: new
  scope: diff

# 8
- location: I:299
  trigger_condition: An intervening retired revision changes structural fields while the editorial successor retains its live base's fields.
  guard_snippet: |
    # PRD-001@2 adds INT-002 as a parent but never becomes current.
    three = e.change("PRD-001","The system shall record contacts.",editorial=True)
    assert e.ns["state"](three).base == 1
    assert e.ns["editorial"](e.ns["state"](three))
  potential_consequence: Comparing fields against the preceding revision instead of the base incorrectly ends editorial equivalence.
  gap_shape: broken-verification-gap
  consumer: I:312 equivalent
  evidence:
    test: F:2523-2533 changes only capability text in revision 2. F:496-497 excludes text from fields. The wrong structural comparator therefore passes V15/V16. My parent-changing counterexample returned False.
    edits:
      - old: 'x.base'
        new: 'x.revision - 1'
  listed: new
  scope: diff

# 9
- location: I:317
  trigger_condition: Two accepted records are inputs and only the second is superseded.
  guard_snippet: |
    # Start with records PDR-001 and PDR-002 about INT-002.
    u,x = derived_scenario(e,["INT-001","INT-002"])
    assert e.ns["cascade"](x)
    # Append PDR-003 superseding PDR-002.
    assert not e.ns["cascade"](x)
  potential_consequence: Comparing record counts and the first record preserves inherited approval after another recorded input changes.
  gap_shape: broken-verification-gap
  consumer: I:1185-1186 cascade
  evidence:
    test: F:2539-2543 supersedes the only recorded input. The additional test changed cascade from True to False on the original and left it True on the edit.
    edits:
      - old: 'old.records == new.records'
        new: 'len(old.records) == len(new.records) and old.records[:1] == new.records[:1]'
  listed: new
  scope: diff

# 10
- location: F:2548
  trigger_condition: The first system revision is drafted in a project that genuinely has no system promotions.
  guard_snippet: |
    # Start an Engine with intent and product only.
    assert not any(k.startswith("SYS-") for k in e.ns["live_graph"]())
    # Derive SYS-001 from PRD-001 in pm.
    assert z.first_generation and e.ns["cascade"](z)
    for mode in ("dev","expert"):
        e.ns["config"].mode = mode
        assert not e.ns["cascade"](z)
  potential_consequence: The case can miss both an engine that refuses inheritance on an actually empty tier and one that ignores expert ownership.
  gap_shape: broken-verification-gap
  consumer: I:1174 cascade
  evidence:
    test: F:634-638 logs four system promotions. F:2548 resets only the counter. The first edit refused the real empty-tier derivation in pm. The second allowed it in expert.
    edits:
      - old: 'x.first_generation and human_owned(tier(x.id))'
        new: 'x.first_generation and (human_owned(tier(x.id)) or not any(tier(k) == tier(x.id) for k in live_graph()))'
      - old: 'human_owned(tier(x.id))'
        new: 'config.mode in ("pm","dev") and human_owned(tier(x.id))'
  listed: new
  scope: diff

# 11
- location: I:1174
  trigger_condition: Dev mode is selected after the system tier's first promotion.
  guard_snippet: |
    # Use project() without resetting its promotion count.
    e.ns["config"].mode = "dev"
    # Derive another system requirement.
    assert not z.first_generation and e.ns["cascade"](z)
  potential_consequence: Every subsequent design derivation can start requiring a direct accept in dev mode.
  gap_shape: regression-gap
  consumer: I:1218 approved
  evidence:
    test: F:2548-2554 checks dev only with first_generation true. With an existing system tier the edit changed cascade from True to False.
    edits:
      - old: 'x.first_generation and human_owned(tier(x.id))'
        new: 'human_owned(tier(x.id)) and (x.first_generation or config.mode == "dev")'
  listed: new
  scope: diff

# 12
- location: I:1181
  trigger_condition: A generation's only co-written relative occupies an interior output position.
  guard_snippet: |
    # Draft [unrelated_story, rewritten_flow, dependent_story].
    s = e.ns["state"](u.outputs[2])
    assert not e.ns["cascade"](s)
    e.promote(u.outputs[1])
    assert e.ns["cascade"](s)
  potential_consequence: Considering only the first and last outputs grants inherited approval while the actual relative remains pending.
  gap_shape: broken-verification-gap
  consumer: I:1218 approved
  evidence:
    test: F:2499-2507 places the two relatives at the ends and the dependent story in the middle. The edited engine returned True before promoting the middle flow in my counterexample.
    edits:
      - old: 'for k in u.outputs'
        new: 'for k in u.outputs[:1] + u.outputs[-1:]'
  listed: new
  scope: diff
```

### Admission, generation and import

```yaml
# 13
- location: I:958
  trigger_condition: A root is retired, either beside a current revision or without any current revision.
  guard_snippet: |
    # Retire a pending rewrite by promoting a competing revision.
    assert refused(e,"agent","intent",[retired_rewrite])
    # Retire a proposed new item without promoting it.
    assert refused(e,"agent","intent",[retired_new_item])
  potential_consequence: A task can read and project a retired proposal as a governing revision.
  gap_shape: regression-gap
  consumer: I:936-937 generation_basis
  evidence:
    test: F:1433-1448 tests superseded and pending roots. F:2559-2562 adds a nonexistent ref. Neither tests retired roots. Each edit admitted its corresponding retired ref.
    edits:
      - old: 'lookup(k) in active()'
        new: 'lookup(k) and lookup(k).lifecycle != "superseded"'
      - old: 'lookup(k) in active()'
        new: 'lookup(k) in active() or current(k.id) is None and lookup(k) is not None'
  listed: new
  scope: diff

# 14
- location: I:958
  trigger_condition: A duplicate root ID is separated from its first occurrence.
  guard_snippet: |
    a,b = rev(e,"INT-001"),rev(e,"INT-002")
    assert refused(e,"agent","intent",[a,b,a])
  potential_consequence: An adjacent-only uniqueness check admits a duplicate governing item.
  gap_shape: regression-gap
  consumer: I:936-938 generation_basis
  evidence:
    test: F:1434 and F:2561 use adjacent duplicates. The edit admitted [a,b,a].
    edits:
      - old: 'len(ids) == len(roots)'
        new: 'all(a.id != b.id for a,b in zip(roots,roots[1:]))'
  listed: new
  scope: diff

# 15
- location: I:995
  trigger_condition: Three drafted items repeat the first ID in the third position.
  guard_snippet: |
    items = [e.item(k,"scenario",["INT-001"],text)
             for k,text in [("INT-004","a"),("INT-005","b"),("INT-004","c")]]
    u,_ = e.generate("derive","intent",[rev(e,"INT-001")],items)
    assert u.outcome == "failed" and u.outputs == []
  potential_consequence: Two revisions of one item are created from a supposedly ID-distinct draft.
  gap_shape: regression-gap
  consumer: I:981-984 generate
  evidence:
    test: F:956-958 and F:2567-2569 contain two adjacent duplicates. The edited generation returned ok for the three-item draft.
    edits:
      - old: 'unique([i.id for i in z.items])'
        new: 'all(a.id != b.id for a,b in zip(z.items,z.items[1:]))'
  listed: new
  scope: diff

# 16
- location: I:993
  trigger_condition: A repair or upward proposal supplies a whitespace-only reason.
  guard_snippet: |
    for task in ("repair","upward"):
        u,_ = e.generate(task,"intent",[rev(e,"INT-001")],
                         [e.item("INT-001","capability",text="changed")],reason=" ")
        assert u.outcome == "failed" and not u.outputs
  potential_consequence: Unjustified proposals are admitted even though every non-derive task owes a nonblank reason with its items.
  gap_shape: regression-gap
  consumer: I:978 generate
  evidence:
    test: F:2574-2577 covers a round. F:1154-1160 and F:2124-2125 give repairs and upward proposals valid reasons. Both edited attempts returned ok.
    edits:
      - old: 'u.task != "derive"'
        new: 'u.task not in ("derive","repair","upward")'
  listed: new
  scope: diff

# 17
- location: I:1014
  trigger_condition: An existing item is a child only of the secondary root and remains so after rewriting.
  guard_snippet: |
    e.add("INT-004","scenario",["INT-002"])
    roots = [rev(e,"INT-001"),rev(e,"INT-002")]
    item = e.item("INT-004","scenario",["INT-002"],"changed")
    u,_ = e.generate("derive","intent",roots,[item])
    assert u.outcome == "failed" and not u.outputs
  potential_consequence: A secondary root can authorize a rewrite that has no connection to the trigger.
  gap_shape: broken-verification-gap
  consumer: I:978 generate
  evidence:
    test: F:2582-2584 uses one root. F:1117-1121 tests a new child and a former child of the trigger. The edited engine admitted the existing secondary-only child.
    edits:
      - old: 'u.roots[0].id not in parents'
        new: 'u.roots[0].id not in parents and not (i.id in g and ids_of(u.roots) & set(g[i.id].derives_from))'
  listed: new
  scope: diff

# 18
- location: I:969
  trigger_condition: A failed drafting attempt supplies attribution, a reason and a partial scan.
  guard_snippet: |
    summary = scan(e,0)
    e.drafts.append(e.ns["draft_result"](False,"astra","gpt",[],{},"timeout",summary))
    u = e.ns["generate"]("import",None,[],paths=["src"])
    assert u.outcome == "failed" and e.log[-1].generations == [u]
    assert (u.model,u.family,u.reason,u.summary) == ("astra","gpt","timeout",summary)
  potential_consequence: A failed attempt remains in the trace while losing its author, diagnostic or inspected scope.
  gap_shape: broken-verification-gap
  consumer: I:26 import projection and M:407 trace
  evidence:
    test: F:2589-2592 compares the logged object with itself and checks only outcome. F:2120 checks metadata on successful generations. Each edit erased its corresponding field in the failed trace.
    edits:
      - old: 'None,z.summary'
        new: 'None,z.summary if z.ok else None'
      - old: 'z.reason'
        new: 'z.reason if z.ok else None'
      - old: 'z.model,z.family'
        new: 'z.model if z.ok else None,z.family if z.ok else None'
  listed: new
  scope: diff

# 19
- location: I:969
  trigger_condition: A repair generation is logged as an ordinary agent generation.
  guard_snippet: |
    u,_ = e.generate("repair","intent",[rev(e,"INT-001")],
                     [e.item("INT-001","capability",text="changed")],reason="tidy")
    assert u.task == "repair"
    assert e.ns["generation_of"](e.ns["state"](u.outputs[0])).task == "repair"
  potential_consequence: A repair can have the correct agent origin while losing the task identity used to match repair requests.
  gap_shape: regression-gap
  consumer: I:1112-1115 matches
  evidence:
    test: F:2118-2125 checks repair origin and reason. F:2485 checks generation task only for round. The edit returned agent for a repair.
    edits:
      - old: 'generation(task,t,roots'
        new: 'generation("agent" if task == "repair" else task,t,roots'
  listed: new
  scope: older

# 20
- location: I:426,955
  trigger_condition: The generation retains task round while its pack or change line loses the task context.
  guard_snippet: |
    # Extend V11 after generating the round.
    assert e.packs[-1].task == "round"
    assert e.log[-1].entry_tier == "intent"
  potential_consequence: The author can receive the wrong task instructions or the change line can lose its entry tier even though the generation record is correct.
  gap_shape: regression-gap
  consumer: I:968 draft and I:117 change
  evidence:
    test: F:2485 checks v.task and generation_of(...).task. F:1011 checks an agent pack. F:1461 omits rounds. The separate edits yielded agent and None respectively.
    edits:
      - line: 426
        old: 'pack(task,'
        new: 'pack("agent" if task == "round" else task,'
      - line: 955
        old: 'task in ("handoff","import")'
        new: 'task in ("handoff","import","round")'
  listed: new
  scope: older

# 21
- location: I:968
  trigger_condition: An import supplies code or evidence paths to draft.
  guard_snippet: |
    # Capture the paths received by the scripted draft primitive.
    e.generate("import",None,[],[],reason="scan",summary=scan(e,0))
    assert received_paths == [["src"]]
  potential_consequence: The scanner receives an empty scope while its scripted result still supplies a plausible summary.
  gap_shape: broken-verification-gap
  consumer: F:438-441 draft
  evidence:
    test: F:615 supplies ["src"]. F:438-441 records packs and seeds but discards paths. F:2614-2617 checks the supplied summary. I observed [["src"]] becoming [[]].
    edits:
      - old: 'seed_data,paths'
        new: 'seed_data,[]'
  listed: new
  scope: older

# 22
- location: I:1004
  trigger_condition: An imported item's first parent is drafted later and its last parent earlier.
  guard_snippet: |
    # Reverse V25's parent order, retaining its candidate order.
    items[1].derives_from = ["INT-006","INT-004"]
    u,_ = e.generate("import",None,[],items,reason="scan",
                     evidence=evidence(e,*[i.id for i in items]),summary=scan(e,3))
    assert u.outcome == "failed" and not u.outputs
  potential_consequence: Checking only the final parent permits forward references in earlier parent positions.
  gap_shape: broken-verification-gap
  consumer: I:978 generate
  evidence:
    test: F:2597-2601 puts the invalid parent last. F:803-807 has one parent. The edit admitted the reversed V25 draft.
    edits:
      - old: 'set(i.derives_from)'
        new: 'set(i.derives_from[-1:])'
  listed: new
  scope: diff

# 23
- location: I:993,999
  trigger_condition: An empty import reports a nonzero count or supplies no reason.
  guard_snippet: |
    u,_ = e.generate("import",None,[],[],reason="scan",summary=scan(e,1))
    assert u.outcome == "failed"
    v,_ = e.generate("import",None,[],[],summary=scan(e,0))
    assert v.outcome == "ok" and v.summary.candidates == 0
  potential_consequence: Empty imports can accept inconsistent scan counts or incorrectly require a reason despite having no items.
  gap_shape: broken-verification-gap
  consumer: I:978 generate
  evidence:
    test: F:2606-2608 checks a nonempty draft. F:2614-2617 always provides a reason and uses either a correct zero-count scan or no scan. Both additional outcomes were reversed by their edits.
    edits:
      - line: 999
        old: 'z.summary.candidates != len(z.items)'
        new: '(z.items and z.summary.candidates != len(z.items))'
      - line: 993
        old: 'z.items and u.task'
        new: '(z.items or u.task == "import") and u.task'
  listed: new
  scope: diff

# 24
- location: I:983,1007
  trigger_condition: Import candidate order differs from sorted ID order and one evidence record has zero confidence.
  guard_snippet: |
    # Draft PRD-003 followed by DOM-002 deriving from PRD-003.
    # Supply distinct evidence with confidences 0.8 and 0.0.
    assert u.outcome == "ok"
    assert [e.ns["state"](k).imported for k in u.outputs] == [
        proof["PRD-003"],proof["DOM-002"]]
  potential_consequence: Evidence can be reassigned by sorted key position. A valid zero-confidence candidate can also disappear.
  gap_shape: broken-verification-gap
  consumer: I:26 import projection
  evidence:
    test: F:2622-2628 reverses map insertion order but drafts SYS-005 before SYS-006, already sorted. The first edit swapped 0.8 and 0.4 in the cross-tier probe. The second rejected valid confidence 0, allowed by I:90.
    edits:
      - line: 983
        old: 'z.evidence.get(i.id)'
        new: 'z.evidence[sorted(z.evidence)[len(u.outputs)]] if task == "import" else None'
      - line: 1007
        old: 'not z.evidence.get(i.id)'
        new: 'not z.evidence.get(i.id) or not z.evidence[i.id].confidence'
  listed: new
  scope: diff

# 25
- location: I:1166-1168
  trigger_condition: An independent story-map candidate shares an import with a product candidate, in either draft order.
  guard_snippet: |
    # Product candidate PRD-003 derives from INT-003.
    # USM-003 is an epic deriving from live PRD-001.
    # Import under PRD-001 in both candidate orders.
    assert not e.ns["import_ready"](e.ns["state"](story_ref))
    e.promote(product_ref)
    assert e.ns["import_ready"](e.ns["state"](story_ref))
  potential_consequence: The story-map tier can become ready alongside product, or a later-listed product candidate can be ignored.
  gap_shape: regression-gap
  consumer: I:1199 holds
  evidence:
    test: F:1276-1295 checks intent before product. F:2633-2649 omits story map and places every earlier tier first. Each edit made the independent epic ready prematurely.
    edits:
      - line: 1166
        old: 'prd=1,usm=2'
        new: 'prd=1,usm=1'
      - line: 1167
        old: 'rank[tier(k.id)] < rank[tier(x.id)]'
        new: 'rank[tier(k.id)] < rank[tier(x.id)] and u.outputs.index(k) < u.outputs.index(ref(x))'
  listed: new
  scope: diff

# 26
- location: I:1171
  trigger_condition: A retired import candidate is an actual parent of a remaining candidate.
  guard_snippet: |
    # Import INT-004 capability followed by INT-005 scenario under it.
    e.ns["state"](u.outputs[0]).lifecycle = "retired"
    assert not e.ns["import_ready"](e.ns["state"](u.outputs[1]))
  potential_consequence: Rejecting a required parent can release the child instead of requiring a fresh candidate.
  gap_shape: broken-verification-gap
  consumer: I:1199 holds
  evidence:
    test: F:2654-2661 retires a candidate unrelated to the later container. The edited engine made a child of a rejected capability ready.
    edits:
      - old: 'in_force(intended[p])'
        new: '(state(intended[p]).lifecycle == "retired" or in_force(intended[p]))'
  listed: new
  scope: diff
```

### Handoffs and packs

```yaml
# 27
- location: I:951
  trigger_condition: An otherwise complete handoff has a blank model and a valid family.
  guard_snippet: |
    z = e.ns["draft_result"](True," ","gpt",[],{},None,None,"goal",["why"],["inv"])
    e.drafts.append(z)
    u = e.ns["generate"]("handoff","system",[rev(e,"SYS-002")])
    assert u.outcome == "failed" and not e.work
  potential_consequence: An unattributed handoff is published.
  gap_shape: regression-gap
  consumer: I:971-975 generate
  evidence:
    test: F:1804 supplies a blank family. F:2162-2169 checks blank models on derive, which uses admissible instead of briefed. The edited handoff succeeded.
    edits:
      - old: 'known(z)'
        new: 'nonblank(z.family)'
  listed: new
  scope: older

# 28
- location: I:951-952
  trigger_condition: Valid nonempty handoff reasons and invariants differ in length or contain repeated text.
  guard_snippet: |
    # Exercise both legal shapes.
    for reasons,inv in [(["a","b"],["x"]),(["a","a"],["x","y"])]:
        z = e.ns["draft_result"](True,"astra","gpt",[],{},None,None,"goal",reasons,inv)
        e.drafts.append(z)
        u = e.ns["generate"]("handoff","system",[rev(e,"SYS-002")])
        assert u.outcome == "ok"
        assert (e.work[-1].reasons,e.work[-1].invariants) == (reasons,inv)
  potential_consequence: An invented pairing or uniqueness requirement rejects handoffs permitted by I:127.
  gap_shape: regression-gap
  consumer: I:971 generate
  evidence:
    test: F:1809-1816 and F:2666 use equal-length arrays of distinct values on successful paths. Each edit rejected the corresponding valid shape.
    edits:
      - line: 951
        old: 'nonblank(z.goal)'
        new: 'nonblank(z.goal) and (not z.reasons or not z.invariants or len(z.reasons) == len(z.invariants))'
      - line: 952
        old: 'all(nonblank(s) for s in v)'
        new: 'all(nonblank(s) for s in v) and unique(v)'
  listed: new
  scope: older

# 29
- location: I:420,974
  trigger_condition: A handoff contains a UX EARS criterion reached through a dependency's basis.
  guard_snippet: |
    e.add("UX-002","ux_constraint",["USM-002"],
          "The user interface shall show progress.")
    e.change("SYS-004","updated",parents=["SYS-001","UX-002"])
    assert handoff(e,"SYS-002").outcome == "ok"
    h = e.work[-1]
    assert "UX-002" in h.criteria
    assert "UX-002" in ids(h.pack.near)
    assert e.ns["slice_current"](h,e.ns["live_graph"](),e.code)
  potential_consequence: A mandatory criterion can be absent from the work contract or invisible to the developer reading its pack.
  gap_shape: broken-verification-gap
  consumer: I:654 slice_current and I:718 scope
  evidence:
    test: F:2689-2692 uses product and system requirements. F:2291 checks a product criterion in near. The first edit dropped UX-002 from criteria. The second retained it there but dropped it from near.
    edits:
      - line: 974
        old: 'sorted(criteria(b))'
        new: 'sorted(k for k in criteria(b) if tier(k) in ("prd","system"))'
      - line: 420
        old: 'criteria(b)'
        new: '{k for k in criteria(b) if tier(k) == "prd"}'
  listed: new
  scope: diff

# 30
- location: I:429
  trigger_condition: A declaration realizes several items and the reviewed target is its second realization.
  guard_snippet: |
    # The defining code artifact is live.
    d = e.ns["sig"]("a::run","src/a/lib.rs","pub fn run()",["UX-001","SYS-003"])
    e.code.declared.append(d)
    p = e.ns["review_pack"](e.ns["state"](rev(e,"SYS-003")))
    assert p.signatures == [d]
  potential_consequence: The review omits a declaration realizing its target.
  gap_shape: regression-gap
  consumer: I:435 review_pack
  evidence:
    test: F:1354-1356 and F:2679-2683 use single-target declarations. The multi-target declaration at F:696 is already touched, bypassing this distinction. The edit returned zero signatures.
    edits:
      - old: 'set(d.realizes)'
        new: 'set(d.realizes[:1])'
  listed: new
  scope: diff

# 31
- location: I:427
  trigger_condition: Common and near references are emitted in reverse order.
  guard_snippet: |
    _,p = e.generate("agent","prd",[rev(e,"PRD-001")],[],reason="none")
    assert p.common == sorted(p.common)
    assert p.near == sorted(p.near)
  potential_consequence: The pack loses the canonical ID order required by I:125 and I:219 while membership checks still succeed.
  gap_shape: broken-verification-gap
  consumer: I:968 draft
  evidence:
    test: F:2708 compares target order only. F:642-643 sorts IDs before other membership comparisons. The edit reversed both nonempty arrays in the probe.
    edits:
      - old: 'sorted(ref(live[k]) for k in common),sorted(ref(g[k]) for k in read)'
        new: 'sorted((ref(live[k]) for k in common),reverse=True),sorted((ref(g[k]) for k in read),reverse=True)'
  listed: new
  scope: diff

# 32
- location: I:430
  trigger_condition: Two pending rewrites are supplied as roots in descending ID order.
  guard_snippet: |
    # Generate pending rewrites for INT-002 and INT-001 in that order.
    _,p = e.generate("agent","intent",u.outputs,[],reason="none")
    assert p.roots == u.outputs
    assert p.bases == [rev(e,"INT-001"),rev(e,"INT-002")]
  potential_consequence: Bases follow caller order rather than canonical ref order.
  gap_shape: regression-gap
  consumer: I:968 draft
  evidence:
    test: F:2305-2308 checks two bases already in ascending order. F:2706-2708 uses reversed roots with no bases. The edit emitted INT-002 before INT-001.
    edits:
      - old: 'sorted(item_rev'
        new: 'list(item_rev'
  listed: new
  scope: diff

# 33
- location: I:400,426
  trigger_condition: A cross-tier derivation has a sibling at the requested tier.
  guard_snippet: |
    e.add("INT-004","scenario",["INT-001"])
    _,p = e.generate("derive","prd",[rev(e,"INT-004")],[])
    assert p.tiers == ["prd"]
    assert "PRD-001" in ids(p.near)
  potential_consequence: The pack can hide a legitimate target-tier sibling or instruct the agent using the root's tier.
  gap_shape: broken-verification-gap
  consumer: I:417 pack_for and I:968 draft
  evidence:
    test: F:2713-2715 asserts only exclusion of a root-tier sibling. F:2723 reviews a same-tier target. The first edit omitted PRD-001. The second emitted the root tier for cross-tier work.
    edits:
      - line: 400
        old: 'tier(j.id) == t'
        new: 'tier(j.id) == t and tier(i.id) == t'
      - line: 426
        old: '[t],roots'
        new: '[tier(roots[0].id) if roots else t],roots'
  listed: new
  scope: diff

# 34
- location: I:361
  trigger_condition: A product requirement has an external-system design descendant that no dependency reaches.
  guard_snippet: |
    e.add("SYS-005","external_system",["PRD-001"])
    assert "SYS-005" in start(e,"derive","system","PRD-001")
  potential_consequence: Changes to external-system or trust-boundary descendants stop affecting the governing slice.
  gap_shape: regression-gap
  consumer: I:364 slice
  evidence:
    test: F:2490-2492 demonstrates descent through components. F:1089-1096 exercises interfaces. The edited slice omitted SYS-005.
    edits:
      - old: 'tier(p.id) == "system"'
        new: 'tier(p.id) == "system" and p.kind not in ("external_system","trust_boundary")'
  listed: new
  scope: diff
```

### Fixture validation and harness primitives

```yaml
# 35
- location: F:327-332
  trigger_condition: A component has both a removed container and a nonexistent dependency.
  guard_snippet: |
    e.change("SYS-001","gone",removed=True)
    e.change("SYS-002","changed",depends_on=["SYS-404"])
    assert refuses("blocks on missing")
  potential_consequence: A graph containing an unexplained fault passes lawful when the check examines only one finding, loses earlier findings, or treats any removal as explaining every missing edge.
  gap_shape: broken-verification-gap
  consumer: F:2734 run
  evidence:
    test: F:1744-1752 exercises one intended graph fault per fixture. My combined fixture was refused by the original and accepted by all four edits.
    edits:
      - line: 327
        old: 'ns["structural"](g, e.code)'
        new: 'ns["structural"](g, e.code)[:1]'
      - line: 329
        old: 'removed(detail[1])'
        new: 'any(removed(k) for k in ns["relatives"](x))'
      - line: 521
        old: 'findings.append'
        new: |-
          findings[:] = []
                      findings.append
      - line: 524
        old: 'list(findings)'
        new: 'list(findings[:1])'
  listed: new
  scope: diff

# 36
- location: F:334
  trigger_condition: A pending rewrite of an existing item has an illegal parent.
  guard_snippet: |
    bad = e.item("PRD-001","functional_requirement",["INT-001","INT-003"],
                 "The system shall store events.")
    u,_ = e.generate("agent","prd",[rev(e,"PRD-001")],[bad],reason="wider")
    assert u.outcome == "ok"
    assert refuses("may not derive from a constraint")
  potential_consequence: A fixture can claim approval behavior for an unpromotable rewrite.
  gap_shape: regression-gap
  consumer: F:336-337 lawful
  evidence:
    test: F:1753-1755 checks an invalid new item with no base. The edited harness accepted the invalid rewrite with a live base.
    edits:
      - old: 'if s.lifecycle == "pending"'
        new: 'if s.lifecycle == "pending" and s.base is None'
  listed: new
  scope: diff

# 37
- location: F:335
  trigger_condition: A pending import candidate has a prohibited parent that is itself a pending candidate.
  guard_snippet: |
    # Import INT-004 constraint and INT-005 scenario deriving from it.
    assert u.outcome == "ok"
    assert refuses("a scenario, has 0")
  potential_consequence: Checking pending shapes against only the live graph turns an available illegal parent into a missing parent and bypasses M3 validation.
  gap_shape: regression-gap
  consumer: F:337 lawful
  evidence:
    test: F:1753-1755 uses live parents. F:2597-2601 refuses its batch before pending states exist. The edit admitted the invalid co-imported parent fixture.
    edits:
      - old: 'dict(g, **drafts)'
        new: 'g'
  listed: new
  scope: diff

# 38
- location: F:344
  trigger_condition: A test exercises two code artifacts and shares its family only with the second.
  guard_snippet: |
    # Test family gemini, first code family gpt, second gemini.
    code.tests = [test("t1",at,["src/a/lib.rs","src/b/lib.rs"],tag)]
    assert refuses("the family of its code")
  potential_consequence: A non-independent test can be accepted because its first exercise is independent.
  gap_shape: regression-gap
  consumer: F:2734 run
  evidence:
    test: F:1722 uses one exercised path. F:2205 uses two paths with the same code family. The edited fixture passed despite the second family collision.
    edits:
      - old: 'for v in code'
        new: 'for v in code[:1]'
  listed: new
  scope: diff

# 39
- location: F:346
  trigger_condition: A test has one matched negative tag and one unmatched negative tag.
  guard_snippet: |
    code.tests = [test("t1",at,lib,["ears:PRD-001",
                                   "negative:PRD-001","negative:PRD-002"])]
    assert refuses("`tagged` refuses")
  potential_consequence: Partial overlap can replace the required subset relation, accepting a negative tag for an item the test does not verify.
  gap_shape: regression-gap
  consumer: F:2734 run
  evidence:
    test: F:1726 and F:1729 exercise wholly disjoint and wholly matched tag sets. The mixed set passed the edit and failed the original.
    edits:
      - old: 'negative <= ears'
        new: '(not negative or negative & ears)'
  listed: new
  scope: diff

# 40
- location: F:339
  trigger_condition: The first accepted test is valid and a subsequent test exercises nothing.
  guard_snippet: |
    code.tests = [test("t1",at,lib,tag),test("t2",at,[],tag)]
    assert refuses("no code file")
  potential_consequence: Invalid tests beyond the first escape fixture validation.
  gap_shape: regression-gap
  consumer: F:2734 run
  evidence:
    test: F:1727 replaces the entire list with one bad test each time. A valid first test followed by an invalid second passed the edit.
    edits:
      - old: 'e.code.tests'
        new: 'e.code.tests[:1]'
  listed: new
  scope: diff

# 41
- location: F:348
  trigger_condition: A second accepted declaration realizes no item.
  guard_snippet: |
    code.declared = [sig("a::f",lib[0],"pub fn f()",["SYS-003"]),
                     sig("a::g",lib[0],"pub fn g()",[])]
    assert refuses("realizes nothing")
  potential_consequence: A later empty declaration can be treated as accepted code.
  gap_shape: regression-gap
  consumer: F:2734 run
  evidence:
    test: F:1730-1732 supplies one declaration per negative check. The second empty declaration passed the edit.
    edits:
      - old: 'e.code.declared'
        new: 'e.code.declared[:1]'
  listed: new
  scope: diff

# 42
- location: F:350
  trigger_condition: An otherwise valid stored assertion is followed by a stored derived test link.
  guard_snippet: |
    code.links = [asserts(e,lib[0],1,"PRD-001"),
                  link("test",lib[0],2,"PRD-002",sorted(e.ns["EARS_KINDS"]))]
    assert refuses("no assertion")
  potential_consequence: A snapshot can store derived links after its first valid assertion.
  gap_shape: regression-gap
  consumer: F:483 links and F:2734 run
  evidence:
    test: F:1734-1738 replaces links with one bad element. The edited harness accepted the second stored test link.
    edits:
      - old: 'e.code.links'
        new: 'e.code.links[:1]'
  listed: new
  scope: diff

# 43
- location: F:286
  trigger_condition: A component has a container parent and no product, domain or UX parent.
  guard_snippet: |
    i = e.item("SYS-005","component",["SYS-001"],owns=["src/c"],depends_on=[])
    assert shape_fault(i,e.ns["live_graph"]())
  potential_consequence: The transcribed parents table can silently weaken the component's second mandatory parent group.
  gap_shape: regression-gap
  consumer: F:337 lawful and F:579 promoted
  evidence:
    test: F:1694-1700 checks simpler shapes. F:997 checks two containers through container_layer. The edit accepted a container-only component contrary to M:195.
    edits:
      - old: '(1, None, _BELOW)'
        new: '(0, None, _BELOW)'
  listed: new
  scope: diff

# 44
- location: F:281
  trigger_condition: An interaction derives from one screen and an acceptance criterion without a direct story parent.
  guard_snippet: |
    e.add("USM-003","acceptance_criterion",["USM-002"],
          "The system shall save the contact.")
    i = e.item("UX-002","interaction",["UX-001","USM-003"],
               "The screen shall update.")
    assert shape_fault(i,e.ns["live_graph"]()) is None
  potential_consequence: A valid M3 alternative parent is removed from the transcription and lawful fixtures are refused.
  gap_shape: regression-gap
  consumer: F:337 lawful and F:579 promoted
  evidence:
    test: F:1687-1700 has no interaction example. The original accepted this M:190 shape and the edit rejected it.
    edits:
      - old: '(1, None, {"story", "acceptance_criterion"})'
        new: '(1, None, {"story"})'
  listed: new
  scope: diff

# 45
- location: F:480
  trigger_condition: One test verifies two EARS items.
  guard_snippet: |
    code.tests = [test("t1",at,lib,["ears:PRD-001","ears:PRD-002"])]
    assert {z.target for z in e.ns["links"](code)
            if z.source == "test"} == {"PRD-001","PRD-002"}
  potential_consequence: The second verified item's code link disappears from review context, graph validation and recorded paths.
  gap_shape: regression-gap
  consumer: I:372 context and F:461 paths_for
  evidence:
    test: F:1719-1729 and F:2205-2206 use one ears tag per test. The edit returned only PRD-001.
    edits:
      - old: 'sorted(tags(t, "ears"))'
        new: 'sorted(tags(t, "ears"))[:1]'
  listed: new
  scope: diff

# 46
- location: F:482
  trigger_condition: A declaration has a valid first target and an invalid second target.
  guard_snippet: |
    code.declared = [sig("a::f",lib[0],"pub fn f()",["SYS-003","PRD-001"])]
    assert refuses("blocks on target (signatures)")
  potential_consequence: Later declaration targets escape graph validation and derived signature links.
  gap_shape: regression-gap
  consumer: I:585-587 structural
  evidence:
    test: F:1730-1733 checks single targets. F:696 has multiple targets but its second target is valid. The edited harness accepted the invalid second realization.
    edits:
      - old: 'd.realizes'
        new: 'd.realizes[:1]'
  listed: new
  scope: diff

# 47
- location: F:483
  trigger_condition: Two stored assertions exist and the second names a non-EARS item.
  guard_snippet: |
    code.links = [asserts(e,lib[0],1,"PRD-001"),
                  asserts(e,lib[0],2,"USM-001")]
    assert refuses("blocks on target (signatures)")
  potential_consequence: A stored assertion can pass its storage-shape check while disappearing from graph validation.
  gap_shape: regression-gap
  consumer: I:585-587 structural
  evidence:
    test: F:1734-1738 checks individual assertions. The edit accepted an invalid second assertion.
    edits:
      - old: 'for z in a.links'
        new: 'for z in a.links[:1]'
  listed: new
  scope: diff

# 48
- location: F:511
  trigger_condition: An attention entry is updated on a later change line under the same ATT ID.
  guard_snippet: |
    q = e.ns["entry"](att_id)
    q.reasons.append("new reason")
    e.ns["open_change"]().attention.append(q)
    assert e.ns["entry"](att_id).reasons == q.reasons
  potential_consequence: Decisions can consult a stale copy of an attention entry.
  gap_shape: broken-verification-gap
  consumer: I:1288-1289 valid and I:1240 rulings
  evidence:
    test: F:1770-1772 establishes copy isolation using one row. The edited lookup returned the earlier reasons after a second row was appended.
    edits:
      - old: 'reversed(e.log)'
        new: 'e.log'
  listed: new
  scope: diff

# 49
- location: F:515
  trigger_condition: Reconcile receives two distinct human item edits together.
  guard_snippet: |
    e.edits.extend([(None,e.item("INT-004","capability")),
                    (None,e.item("INT-005","trait"))])
    e.ns["reconcile"](set(),"intent",None,[],[],[])
    assert [len(e.ns["pending"](k)) for k in ("INT-004","INT-005")] == [1,1]
  potential_consequence: Only the first edit becomes pending and the rest are silently discarded.
  gap_shape: regression-gap
  consumer: I:1342-1346 reconcile
  evidence:
    test: F:2025-2029 supplies one edit. The original produced [1,1] pending counts and the edit produced [1,0].
    edits:
      - old: 'found, e.edits = e.edits, []'
        new: 'found, e.edits = e.edits[:1], []'
  listed: new
  scope: diff

# 50
- location: F:515
  trigger_condition: Reconcile runs twice without another file edit.
  guard_snippet: |
    e.edits.append((None,e.item("INT-004","capability")))
    for _ in range(2):
        e.ns["reconcile"](set(),"intent",None,[],[],[])
    assert len(e.ns["pending"]("INT-004")) == 1
  potential_consequence: The earlier E9 behavior can return without detection.
  gap_shape: regression-gap
  consumer: I:1342-1346 reconcile
  evidence:
    test: F:2026 calls reconcile once. The repeated-read edit survived all cases and doubled the pending count in my probe.
    edits:
      - old: 'found, e.edits = e.edits, []'
        new: 'found = e.edits'
  listed: listed
  scope: diff

# 51
- location: F:537
  trigger_condition: An accepted decision record refers to an item subsequently removed.
  guard_snippet: |
    e.records.append(e.ns["decision_record"]("PDR-001",["INT-002"],[],None,None,"why"))
    e.change("INT-002","gone",removed=True)
    lawful(e)
  potential_consequence: A valid historical decision record is rejected because the item's identity is confused with its current presence.
  gap_shape: regression-gap
  consumer: I:573 structural
  evidence:
    test: F:1703-1762 has no record about a removed item. The original accepted this fixture. The edit raised a record block despite I:236 retaining all allocated IDs.
    edits:
      - old: '{k for k, _ in e.store}'
        new: 'set(live_graph())'
  listed: new
  scope: diff

# 52
- location: F:551
  trigger_condition: A project publishes a third handoff.
  guard_snippet: |
    for k in ("SYS-004","SYS-002","SYS-001"):
        assert handoff(e,k).outcome == "ok"
    assert len({w.work_id for w in e.work}) == 3
  potential_consequence: A later handoff can reuse an earlier work identity.
  gap_shape: regression-gap
  consumer: I:972-976 generate
  evidence:
    test: F:1767-1768 stops at two work IDs. The edited allocator returned W-1, W-2, W-1.
    edits:
      - old: '1 + len(e.work)'
        new: '1 + len(e.work) % 2'
  listed: new
  scope: diff

# 53
- location: F:535
  trigger_condition: A live requirement contains shall but violates the whole-statement grammar.
  guard_snippet: |
    e.add("PRD-003","functional_requirement",["INT-001"],
          "The system shall stop. Restart.")
    assert refuses("blocks on syntax")
  potential_consequence: The parser's unit checks continue to pass while the graph check accepts malformed EARS requirements.
  gap_shape: missing-adoption-gap
  consumer: I:551-552 structural
  evidence:
    test: F:1672-1684 directly tests _ears. F:1747 checks graph adoption using text without shall. The weakened parsed primitive accepted the two-sentence requirement.
    edits:
      - old: '_ears(i.text) is not None'
        new: '"shall" in i.text.lower()'
  listed: new
  scope: diff

# 54
- location: F:224
  trigger_condition: An EARS condition contains an exclamation mark or question mark followed by a space and lowercase text.
  guard_snippet: |
    for mark in ("!","?"):
        assert _ears(f"When ready{mark} set, the system shall stop.") is None
  potential_consequence: The condition parser can lose two lexical exclusions or incorrectly depend on capitalization.
  gap_shape: broken-verification-gap
  consumer: F:232 _ears
  evidence:
    test: F:1681 covers all three marks in the response. F:1682-1683 uses only periods in conditions. Both edits accepted "When ready! set, the system shall stop." The original refused it.
    edits:
      - old: '[.!?] '
        new: '[.] '
      - old: '[.!?] '
        new: '[.!?] +[A-Z]'
  listed: new
  scope: diff

# 55
- location: F:577
  trigger_condition: A tier's first promotion is agent-authored and another revision is subsequently generated at that tier.
  guard_snippet: |
    # Begin with no system promotions.
    assert first.first_generation
    e.promote(e.ns["ref"](first))
    assert not second_draft().first_generation
  potential_consequence: The promotion-count behavior identified in E19 can regress for agent-authored promotions.
  gap_shape: regression-gap
  consumer: F:426 create
  evidence:
    test: F:1510-1517 and F:2548 assign promotion counts manually. The edited counter yielded (True,True) instead of (True,False) across an actual first promotion.
    edits:
      - old: '+ 1'
        new: '+ int(self.ns["current"](id).origin == "human")'
  listed: listed
  scope: diff

# 56
- location: F:538
  trigger_condition: A previously valid live child becomes structurally invalid after its parent's kind changes.
  guard_snippet: |
    # PRD-001 originally derives from the capability INT-001.
    e.add("INT-001","constraint",constraint_type="limit")
    assert refuses("blocks on shape")
  potential_consequence: A live child's parent-shape fault escapes lawful when valid_shape stops using shape_fault. Checking each newly current item alone does not catch effects on existing children.
  gap_shape: missing-adoption-gap
  consumer: I:533 structural and F:327 lawful
  evidence:
    test: F:1753-1762 checks a pending fault and an invalid item at promotion. Neither invalidates an existing child. The original reported a shape block and the edit accepted the fixture.
    edits:
      - old: 'shape_fault(i, g) is None'
        new: 'True'
  listed: new
  scope: diff

# 57
- location: F:481
  trigger_condition: A declaration realizes a permitted domain aggregate.
  guard_snippet: |
    e.add("DOM-002","bounded_context",["USM-002"])
    e.add("DOM-003","aggregate",["DOM-002"])
    # Add a live code artifact and a declaration realizing DOM-003.
    lawful(e)
  potential_consequence: Derived signature links can reject valid domain realizations while continuing to accept the screens and interfaces used by the fixtures.
  gap_shape: regression-gap
  consumer: I:585-587 structural
  evidence:
    test: F:1730-1733 distinguishes a product requirement from an interface. The other positive declarations use screens or interfaces. The edit refused the legal aggregate in M:223.
    edits:
      - old: 'sorted(ns["REALIZABLE"])'
        new: '["screen","interface"]'
  listed: new
  scope: diff
```

### Defects encountered while tracing fixture validation

These reproduce without any mutation.

```yaml
# 58
- location: F:333-337
  trigger_condition: Two revisions of the same item remain pending and the earlier revision has illegal parents.
  guard_snippet: |
    for parents in (["INT-001","INT-003"],["INT-001"]):
        item = e.item("INT-004","scenario",parents)
        e.generate("derive","intent",[rev(e,"INT-001")],[item])
    assert len(e.ns["pending"]("INT-004")) == 2
    assert refuses("may not derive from a constraint")
  potential_consequence: The drafts dictionary overwrites earlier revisions by ID. An invalid pending revision can survive the final fixture check whenever a later valid draft shares its ID.
  gap_shape: other
  consumer: F:2734 run
  evidence: |
    Both generations returned ok. shape_fault reported the illegal
    constraint on revision 1 and no fault on revision 2.
    The unmodified lawful(e) returned normally.
    F:1493-1498 already demonstrates that competing pending
    revisions are a reachable state.
  listed: new
  scope: diff

# 59
- location: F:330
  trigger_condition: An infrastructure-hosted component loses an unrelated product parent while its infrastructure container remains live.
  guard_snippet: |
    e.add("SYS-005","container",["PRD-001"],container_layer="infrastructure")
    e.add("SYS-006","component",["SYS-005","PRD-002","PRD-001"],
          owns=["src/c"],depends_on=[])
    e.change("PRD-002","gone",removed=True)
    assert refuses("blocks on hosting")
  potential_consequence: Any removed parent excuses the hosting fault. The removed product requirement cannot explain why the live container is infrastructure, which M:208 forbids from hosting components.
  gap_shape: other
  consumer: F:332 lawful
  evidence: |
    I:553-557 emitted both ("missing","PRD-002") and "hosting".
    The unmodified lawful(e) accepted both findings.
    F:1746 tests infrastructure hosting without a removal,
    and F:1408 tests removal of the actual container.
  listed: new
  scope: diff

# 60
- location: F:2679-2680,2699
  trigger_condition: V32 and V34 construct accepted declarations without their defining code artifacts.
  guard_snippet: |
    # In V32 add the code artifact at src/a/api.rs.
    # In V34 add the code artifact at src/c/api.rs.
    for d in e.code.declared:
        assert any(v.ref == d.artifact and v.role == "code" and v.rev
                   for v in e.code.artifacts)
  potential_consequence: Both cases demonstrate signature filtering using accepted snapshots that lack the declared defining code. The fixture checker validates realization targets but permits orphan declarations, weakening the stated lawfulness guarantee.
  gap_shape: other
  consumer: F:348-349 lawful and I:429 pack_for
  evidence: |
    Both unmodified cases finished with one declaration and zero
    artifacts. Both passed lawful. I:169 and I:840-844 require
    a defining live code artifact. I reran both cases in memory
    with their respective artifacts supplied. Their intended
    signature assertions and lawful checks still passed.
  listed: new
  scope: diff
```

**Assessment.** The built-in mutation claim holds. The broader claim that every passing fixture is lawful does not. I would address the pending-revision overwrite and removal attribution before relying on further mutation counts. For the next verification cycle, I would use a fixed mutation corpus and measure detection against it. Independently selected survivor counts provide useful counterexamples but a poor measure of improvement over time.

**Total rows: 60**  
**Rows marked `new`: 57**  
**Rows marked `diff`: 55**

