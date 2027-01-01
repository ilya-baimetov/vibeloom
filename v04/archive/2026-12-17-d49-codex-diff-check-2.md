# Codex diff check 2 of D49 (raw output): commit reviewed b8b74ac, scope the diff 535dbf5..b8b74ac of the methodology, the implementation and the d48 fixtures
Model gpt-6.3-astra, reasoning effort xhigh, read-only sandbox, one call per lens, 2026-12-17
Lens files (BMad review skill, given verbatim): `references/lens-edge-case-hunter.md`, `references/lens-verification-gap.md`

---

## Lens: Edge-case hunter

[
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1914-1917",
    "trigger_condition": "A human revision becomes current beside a pending revision of the same item.",
    "guard_snippet": "assert f.lifecycle == 'retired'  # M2 lifecycle, I9 promote",
    "potential_consequence": "The case requires pending status where the canon requires retirement.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1169",
    "trigger_condition": "The sibling calculation excludes the target itself.",
    "guard_snippet": "assert not set(ids(p.near)) & set(ids(p.targets + p.common))",
    "potential_consequence": "A canon-compatible sibling calculation fails this assertion despite producing identical packs.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1442-1458",
    "trigger_condition": "The fixture accepts a gap entry for a pending revision whose review contains no gap.",
    "guard_snippet": "assert e.ns['entry_open'](e.ns['entry']('ATT-002'))",
    "potential_consequence": "An impossible gap ruling is the sole detector of dropping the ruling-type filter.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1451-1459",
    "trigger_condition": "One decision batch repeatedly targets the revision and accepts a current item without an entry.",
    "guard_snippet": "assert all(valid(d) for d in ds) and unique([k for d in ds for k in d.targets])",
    "potential_consequence": "The fixture treats decisions that I9 would refuse together as effective rulings.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1365-1372",
    "trigger_condition": "Two architecture records justify the same revision.",
    "guard_snippet": "assert 'ADR-003' in b.records  # defect 30",
    "potential_consequence": "A passing case requires the listed exclusion of an additional justification.",
    "listed": "listed",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1145-1150",
    "trigger_condition": "The confirming review carries an empty snapshot instead of the revision's actual context.",
    "guard_snippet": "assert e.ns['valid_review'](c.reviews[-1], state(t))",
    "potential_consequence": "An invalid review establishes editorial equivalence in a passing case.",
    "listed": "listed",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:378-379",
    "trigger_condition": "A caller modifies the attention entry returned by entry(id).",
    "guard_snippet": "return copy.deepcopy(next((q for c in reversed(e.log) for q in reversed(c.attention) if q.id == id), None))",
    "potential_consequence": "The mutation changes logged history despite I5 requiring a copy.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:926-929",
    "trigger_condition": "The case publishes a second handoff in the same project.",
    "guard_snippet": "assert len({w.work_id for w in e.work}) == len(e.work)",
    "potential_consequence": "Both handoffs receive W-1, violating I5 work identity freshness.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:388",
    "trigger_condition": "Reconcile runs twice without another human file change.",
    "guard_snippet": "def edits(): rows, e.edits = e.edits, []; return rows",
    "potential_consequence": "The same human edit creates two pending revisions.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1875-1881",
    "trigger_condition": "Accepted declarations and tagged tests lack their corresponding I5 links.",
    "guard_snippet": "assert declaration_targets(a) | test_targets(a) <= {(z.path, z.target) for z in links(a)}",
    "potential_consequence": "Two harness edits fail solely because equivalent I5 link data is missing.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1876-1878",
    "trigger_condition": "The accepted snapshot contains an untagged test and a tagged test exercising nothing.",
    "guard_snippet": "assert all(t.exercises and tagged(t, g) for t in a.tests)",
    "potential_consequence": "The traversal case depends on tests that cannot pass I7 acceptance.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1891-1894",
    "trigger_condition": "A test occupies and exercises the same code-role artifact.",
    "guard_snippet": "assert artifact(t.artifact).role == 'test' and all(artifact(p).role == 'code' for p in t.exercises)",
    "potential_consequence": "The fingerprint case requires an artifact configuration rejected by I7.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:526-534",
    "trigger_condition": "Touched declarations realize a missing item, a story, or no item.",
    "guard_snippet": "assert all(d.realizes and all(k in g and g[k].kind in REALIZABLE for k in d.realizes) for d in a.declared)",
    "potential_consequence": "The handoff assertion requires declarations that violate M3 signature invariants.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1180-1184",
    "trigger_condition": "The review fixture uses signatures realizing a component and a container.",
    "guard_snippet": "assert all(g[k].kind in REALIZABLE for d in e.code.declared for k in d.realizes)",
    "potential_consequence": "The review-versus-generation distinction is tested entirely through forbidden signature targets.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1034-1036",
    "trigger_condition": "An import candidate's evidence value is null while the scripted draft reports success.",
    "guard_snippet": "if task == 'import' and any(not z.evidence.get(i.id) for i in z.items): z.ok = False",
    "potential_consequence": "The evidence-presence mutation survives when draft enforces its I5 result contract.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1820-1827",
    "trigger_condition": "A derivation rewrites an intent constraint as a capability's child.",
    "guard_snippet": "assert default.derives_from == []  # M3 requires an intent constraint to be a root",
    "potential_consequence": "The co-written departure case requires a derivation incompatible with the constraint's permitted parents.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1972-1977",
    "trigger_condition": "The generated scenario derives exclusively from two other scenarios.",
    "guard_snippet": "assert all(revision_view(k).kind in ('capability', 'trait') for k in (a,b))",
    "potential_consequence": "The later-root case requires a successful draft with forbidden M3 parent kinds.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:338-343",
    "trigger_condition": "A directly tagged test exercises code outside the initially owned or linked paths.",
    "guard_snippet": "tests = [t for t in a.tests if t.artifact in paths or set(t.exercises) & paths]",
    "potential_consequence": "The exercised code disappears from fingerprints and the item's eligible repair paths.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:444-451",
    "trigger_condition": "A generated revision is the first promotion of its tier.",
    "guard_snippet": "tier = ns['tier'](t.id); self.promotions[tier] = self.promotions.get(tier, 0) + 1",
    "potential_consequence": "Subsequent generations remain first-generation and incorrectly lose inherited approval.",
    "listed": "new",
    "scope": "older"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1402-1410",
    "trigger_condition": "Generate opens a change and then aborts through require.",
    "guard_snippet": "before = len(e.log); ...; assert len(e.log) == before  # after abort",
    "potential_consequence": "A refused operation leaves a phantom change visible to subsequent cases' operations.",
    "listed": "new",
    "scope": "older"
  },
  {
    "location": "v04/vibeloom-methodology.md:267",
    "trigger_condition": "A submission resupplies unchanged tests while omitting their governing items from its inputs.",
    "guard_snippet": "relevant = basis(changed_code_and_test_ids | ids_of(s.input_revisions), g)",
    "potential_consequence": "I7 includes pre-existing violations beyond the newly stated verdict scope.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2618-2619",
    "trigger_condition": "The import-seed mutation at I8 line 966 survives after its detecting assertion disappears.",
    "guard_snippet": "if verdict == 'survives' and (name, n, label) in EXCUSED_NODES: tally['excused'] += 1",
    "potential_consequence": "The entry-tier excuse for line 955 silently excuses a different, observable mutation.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2628",
    "trigger_condition": "Any named, token, or node edit survives.",
    "guard_snippet": "missed = harness_report(source); return int(bool(survivors or alive or left or missed))",
    "potential_consequence": "Short-circuit evaluation skips every harness self-check and conceals simultaneous survivors.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2497-2501",
    "trigger_condition": "A swept function contains a multiline return statement.",
    "guard_snippet": "elif isinstance(node, (ast.Expr, ast.Assign, ast.AugAssign, ast.Return)) and node.end_lineno > node.lineno: ...",
    "potential_consequence": "Thirteen multiline returns receive no statement-removal mutation.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1208-1229",
    "trigger_condition": "The former assertion excluded unscoped product constraints from handoff slices.",
    "guard_snippet": "assert 'PRD-005' not in start(e, 'handoff', 'system', 'SYS-003')  # with unscoped PRD-005",
    "potential_consequence": "Adding every unscoped product constraint to handoff slices passes all 102 cases.",
    "kind": "deletion",
    "confidence": "high",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2309-2310",
    "trigger_condition": "Removing component from binds is equivalent because its container supplies the same bindings.",
    "guard_snippet": "After removing SYS-001, the original basis of SYS-002 includes system-wide SYS-005. The excused variant omits it.",
    "potential_consequence": "The excused edit loses binding requirements during reconciliation of a dangling component.",
    "kind": "claim",
    "confidence": "high",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2546-2549",
    "trigger_condition": "The 21 crash-classified node edits only break code without failing case assertions.",
    "guard_snippet": "generate:981 first-only raises IndexError at fixture:630, then fails case_import_stores_each_candidates_evidence at fixture:1773.",
    "potential_consequence": "The report understates assertion coverage and overstates crash-only mutations.",
    "kind": "claim",
    "confidence": "high",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:200-203",
    "trigger_condition": "The repaired parser refuses every whitespace character except ASCII space.",
    "guard_snippet": "v = v.strip() precedes validation. _ears('The system shall stop\\t.') returns ('the system', False).",
    "potential_consequence": "Field-edge tabs and line breaks remain accepted despite the report's unconditional claim.",
    "kind": "claim",
    "confidence": "high",
    "listed": "new",
    "scope": "diff"
  }
]

Total rows **28**  
Rows marked `new` **26**  
Rows marked `diff` **26**

---

## Lens: Verification gap

The checkout and saved diff match `b8b74ac`. The full `--mutate` run exited successfully.

| Verification | Observed |
|---|---:|
| Baseline cases | 102/102 pass |
| Named edits | 71/71 detected |
| Token sweep | 372 detected, 5 excused, 1 unpinned |
| Node sweep | 362 assertion failures, 21 crashes, 11 excused |
| Harness edits | 25/25 detected |

The stated mutation claim holds. **The additional edits below each passed all 102 cases.** I also executed a distinguishing example for each edit against the original and mutated implementation.

I searched the repository for the swept symbols, harness references and imports. I found no additional executable v04 verification consumer. I excluded the previously listed findings. No repository files were changed.

For compactness, `I` denotes `v04/vibeloom-implementation.md` and `F` denotes `v04/archive/2026-12-17-d48-fixtures.py`. Line numbers refer to `b8b74ac`. Each `edits` entry contains the exact old and new text, applied independently at the indicated location.

```yaml
- location: I:965
  trigger_condition: A current dissent also names a gap, and a human accepts only the gap.
  guard_snippet: |
    # After accepting the gap entry alone
    assert e.ns["unresolved"](e.ns["latest_review"](x), "dispute")
    assert not refused(e, "round", "intent", [t])
  potential_consequence: A gap ruling suppresses an otherwise valid round. The original admitted the round and the edit refused it.
  gap_shape: broken-verification-gap
  consumer: I:967 generate, before constructing the round pack
  evidence:
    test: F:1457-1460 checks unresolved directly after the gap ruling. It calls generate only after the dispute ruling. F:1753-1762 supplies a real gap without a ruling.
    edits:
      - old: 'require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))'
        new: |-
          r = latest_review(state(roots[0])) if len(roots) == 1 else None
                  require(r and not r.agrees and not any(d.cites == key(r) and d.action == "accept" for d in history("decisions")))
  listed: new
  scope: diff

- location: I:965
  trigger_condition: A directly accepted current revision receives a new dissent.
  guard_snippet: |
    # Log the original direct accept and promotion before dissent(e,t)
    assert e.ns["direct"](e.ns["state"](t))
    assert not refused(e, "round", "intent", [t])
  potential_consequence: The engine treats an earlier approval as resolving subsequent dissent. The edited engine refused the new round.
  gap_shape: broken-verification-gap
  consumer: I:967 generate
  evidence:
    test: F:1755-1762 exercises a current revision. F:408-421 gives it an approved_by value without logging the corresponding decision, so direct returns false.
    edits:
      - old: 'require(len(roots) == 1 and'
        new: 'require(len(roots) == 1 and not direct(state(roots[0])) and'
  listed: new
  scope: diff

- location: I:1248
  trigger_condition: A human overrules a dissent, followed by a fresh dissent on the same revision.
  guard_snippet: |
    # Accept the dispute citing the first review, then append another
    fresh = dissent(e, t, "a different objection")
    assert e.ns["unresolved"](e.ns["latest_review"](x), "dispute")
    assert not refused(e, "round", "intent", [t])
  potential_consequence: One ruling permanently suppresses later dissent on that revision. The original admitted the fresh round and the edit refused it.
  gap_shape: regression-gap
  consumer: I:965 generate
  evidence:
    test: F:1442-1460 distinguishes two targets. F:1744-1750 distinguishes successive reviews without an intervening ruling. Neither combines these conditions.
    edits:
      - old: 'd.cites == key(r)'
        new: 'r.target in d.targets'
  listed: new
  scope: diff

- location: I:1248
  trigger_condition: Two dissenting reviews occupy index zero on separate changes. Their disputes are accepted in reverse order.
  guard_snippet: |
    # Create reviews A and B on separate lines, then accept B
    assert not refused(e, "round", "intent", [a])
    # Now accept A
    assert refused(e, "round", "intent", [b])
  potential_consequence: Comparing only the review index closes A incorrectly. Considering only the last ruling reopens B. Both regressions survived independently.
  gap_shape: broken-verification-gap
  consumer: I:965 generate
  evidence:
    test: F:1442-1453 uses indices zero and one on the same line. F:1459-1460 never rechecks the previously settled target.
    edits:
      - old: 'd.cites == key(r)'
        new: 'd.cites.split("/")[2] == key(r).split("/")[2]'
      - old: 'rulings(history("decisions"),k)'
        new: 'rulings(history("decisions"),k)[-1:]'
  listed: new
  scope: diff

- location: I:453
  trigger_condition: Two revisions of the same ID have editorially equivalent contexts. The older revision has the later logged dissent.
  guard_snippet: |
    # Confirm revision 2 as editorial, review revision 1 again,
    # then promote revision 2
    assert e.ns["latest_review"](x).target == rev(e,"INT-002",2)
    assert refused(e, "round", "intent", [rev(e,"INT-002",2)])
  potential_consequence: The round answers dissent belonging to revision 1. The edited engine selected revision 1 and admitted a round for revision 2.
  gap_shape: broken-verification-gap
  consumer: I:965 generate and I:425 pack_for
  evidence:
    test: F:1995-2003 claims revision isolation but compares INT-004 and INT-005. An ID-only comparison satisfies every assertion. I reproduced the regression with two valid reviews of INT-002.
    edits:
      - old: 'r.target == ref(x)'
        new: 'r.target.id == x.id'
  listed: new
  scope: diff

- location: I:452
  trigger_condition: Another item receives a review after the target's still-current dissent.
  guard_snippet: |
    key = dissent(e, rev(e,"PRD-001"))
    dissent(e, rev(e,"INT-002"))
    assert not refused(e, "round", "prd", [rev(e,"PRD-001")])
    assert e.packs[-1].review == key
  potential_consequence: Searching only the latest review-bearing change loses valid dissent on other items. The edited engine refused the round.
  gap_shape: regression-gap
  consumer: I:965 generate
  evidence:
    test: F:1067-1078 places all competing reviews on one change. F:1744-1750 puts successive reviews on separate changes for the same target.
    edits:
      - old: 'reversed(history("reviews"))'
        new: 'reversed(next((c.reviews for c in reversed(lines()) if c.reviews),[]))'
  listed: new
  scope: diff

- location: I:453
  trigger_condition: A parent receives an editorial revision after the target's dissent.
  guard_snippet: |
    t = rev(e,"PRD-001")
    key = dissent(e,t)
    e.change("INT-001","Capability INT-001.",editorial=True)
    assert not refused(e,"round","prd",[t])
    assert e.packs[-1].review == key
  potential_consequence: Exact snapshot equality invalidates dissent that remains current under editorial equivalence. The edited engine lost the review.
  gap_shape: regression-gap
  consumer: I:965 generate
  evidence:
    test: F:1432-1433 changes the parent's meaning. F:1567-1576 checks editorial equivalence through cascade, leaving latest_review's use of that equivalence unverified.
    edits:
      - old: 'same(r.basis,context(x))'
        new: 'r.basis == context(x)'
  listed: new
  scope: diff

- location: I:453
  trigger_condition: A relevant decision record changes while every item revision remains identical.
  guard_snippet: |
    t = rev(e,"PRD-001")
    dissent(e,t)
    e.records.append(e.ns["decision_record"](
        "PDR-001",["PRD-001"],[],None,None,"first"))
    assert refused(e,"round","prd",[t])
  potential_consequence: A stale review remains eligible for a round because the engine compares item references alone. The edited engine admitted the round.
  gap_shape: regression-gap
  consumer: I:965 generate
  evidence:
    test: F:1364-1373 inspects records in a context. F:1432-1433 tests review expiration through an item change. Neither tests record-only expiration at admission.
    edits:
      - old: 'same(r.basis,context(x))'
        new: 'r.basis.items == context(x).items'
  listed: new
  scope: diff

- location: I:369
  trigger_condition: A child at a different tier changes after the parent's review.
  guard_snippet: |
    t = rev(e,"INT-001")
    dissent(e,t)
    e.change("PRD-001","The system shall archive contacts.")
    assert refused(e,"round","intent",[t])
  potential_consequence: Cross-tier child changes disappear from the review context. The edited engine kept the obsolete dissent current.
  gap_shape: regression-gap
  consumer: I:453 latest_review
  evidence:
    test: F:1353-1356 checks system-tier children of a system container. F:1997-2000 checks an intent-tier child of an intent parent.
    edits:
      - old: '{j.id for j in children(i,g)}'
        new: '{j.id for j in children(i,g) if tier(j.id) == tier(i.id)}'
  listed: new
  scope: diff

- location: I:372
  trigger_condition: An assertion directly links a code artifact to a reviewed requirement, and that artifact subsequently changes.
  guard_snippet: |
    # Link src/a/lib.rs to PRD-001 with source "assertion"
    dissent(e, rev(e,"PRD-001"))
    e.code.artifacts[0] = e.ns["artifact"](
        "src/a/lib.rs","h2","code","astra","gpt")
    assert refused(e,"round","prd",[rev(e,"PRD-001")])
  potential_consequence: Reviews ignore changes to directly linked code contracts. The edited engine admitted a round on the old code.
  gap_shape: broken-verification-gap
  consumer: I:453 latest_review
  evidence:
    test: F:1361-1371 uses only links whose source is test. F:1875 and F:1894 exercise assertion links through generation sources, a different path.
    edits:
      - old: 'if z.target == i.id'
        new: 'if z.target == i.id and z.source == "test"'
  listed: new
  scope: diff

- location: I:969
  trigger_condition: A round produces a pending alternative that has the same origin as a repair.
  guard_snippet: |
    # In case_generation_records_its_task, inside origin()
    assert u.task == task
    assert e.ns["generation_of"](e.ns["state"](u.outputs[0])).task == task
  potential_consequence: A round is recorded as a repair. Its revision still has agent origin, but the engine loses the fact that it is a reviewed alternative.
  gap_shape: broken-verification-gap
  consumer: I:1364 settle, alternative classification
  evidence:
    test: F:1790-1804 checks reason, summary and revision origin. Both repair and round expect agent. I observed an otherwise successful round whose recorded task was repair.
    edits:
      - old: 'generation(task,t,roots'
        new: 'generation("repair" if task == "round" else task,t,roots'
  listed: new
  scope: diff

- location: I:364
  trigger_condition: A system-design grandchild has no dependency edge leading to it from a direct child.
  guard_snippet: |
    e.change("SYS-002","no dependency",depends_on=[])
    case_slice_outside_a_revisions_sources(e)
  potential_consequence: A shallow slice omits the grandchild, its records and its code. The existing case still passes because SYS-002 independently pulls SYS-004 into the basis.
  gap_shape: broken-verification-gap
  consumer: I:943 generation_basis and I:1185 cascade
  evidence:
    test: F:1621-1639 claims descendant coverage. F:475 supplies the alternative dependency path. I removed that edge in memory and reran the case. The original passed and the edit failed.
    edits:
      - old: 'design(ids,g)'
        new: 'set(ids) | {p.id for k in ids if k in g for p in children(g[k],g) if tier(p.id) == "system"}'
  listed: new
  scope: diff

- location: I:1181
  trigger_condition: A revision has two co-written relatives and the last matching relative is promoted first.
  guard_snippet: |
    # Repeat F:1538-1547 on a fresh project
    e.promote(u.outputs[2])
    assert not e.ns["cascade"](s)
    e.promote(u.outputs[0])
    assert e.ns["cascade"](s)
  potential_consequence: Inherited approval becomes available while the first relative remains pending. The edited engine returned true immediately after promoting the last flow.
  gap_shape: broken-verification-gap
  consumer: I:1218 approved, inherited-approval predicate
  evidence:
    test: F:1547-1551 promotes the first flow before the last. Checking only the last matching relative produces exactly the asserted sequence. F:1554-1564 has only one matching relative.
    edits:
      - old: 'for k in u.outputs if k.id in relatives(i)'
        new: 'for k in [k for k in u.outputs if k.id in relatives(i)][-1:]'
  listed: new
  scope: diff

- location: I:306
  trigger_condition: Two reviews before promotion agree with a revision but disagree about whether its meaning changed.
  guard_snippet: |
    # Append agreeing reviews with same_meaning=True then False
    # before promoting the same revision t
    assert not e.ns["editorial"](e.ns["state"](t))
    assert not e.ns["cascade"](dependent)
  potential_consequence: An earlier confirmation permanently wins over a later correction. The edited engine classified the revision as editorial and preserved inherited approval.
  gap_shape: regression-gap
  consumer: I:312 equivalent
  evidence:
    test: F:1131-1135 tests a contrary review after promotion. F:1145-1150 combines reviews of different targets. Neither tests contradictory confirmations before promotion.
    edits:
      - old: 'confirmed = r.agrees and r.same_meaning'
        new: 'confirmed = confirmed or (r.agrees and r.same_meaning)'
  listed: new
  scope: diff

- location: I:313
  trigger_condition: Revision 2 is retired without promotion and revision 3 is an editorial edit of revision 1.
  guard_snippet: |
    assert e.ns["state"](t3).base == 1
    assert e.ns["equivalent"](rev(e,"INT-002"),t3)
    assert e.ns["cascade"](dependent)
  potential_consequence: Walking consecutive revision numbers instead of actual bases invalidates an unchanged source. The edited engine ended inherited approval.
  gap_shape: regression-gap
  consumer: I:319 same and I:1186 cascade
  evidence:
    test: F:1567-1576 exercises consecutive editorial promotions. F:1911-1917 creates a numbering gap but uses a noneditorial replacement.
    edits:
      - old: 'state(b).base'
        new: 'b.revision - 1'
  listed: new
  scope: diff

- location: I:430
  trigger_condition: A reviewed revision has a retired intervening revision between it and its live base.
  guard_snippet: |
    # Revision 2 was retired, revision 3 was created from revision 1
    assert e.ns["review_pack"](e.ns["state"](t3)).bases == [
        rev(e,"INT-002",1)]
  potential_consequence: The reviewer receives the retired draft as the comparison base. I observed revision 2 in the edited pack instead of revision 1.
  gap_shape: regression-gap
  consumer: I:435 review_pack
  evidence:
    test: F:1185-1188 and F:1967-1977 only verify bases one revision number behind their targets.
    edits:
      - old: 'state(k).base)'
        new: 'state(k).revision - 1)'
  listed: new
  scope: diff

- location: I:317
  trigger_condition: A decision record about a recorded source is superseded one-for-one.
  guard_snippet: |
    # After F:885
    e.records.append(record("PDR-002",["INT-002"],
                            ["PDR-001"],None,None,"replacement"))
    assert not e.ns["cascade"](x)
  potential_consequence: Comparing record counts preserves approval despite replacing the governing rationale. The edited engine continued to approve the draft.
  gap_shape: regression-gap
  consumer: I:1186 cascade
  evidence:
    test: F:883-889 changes the number of relevant records. F:1194-1200 checks supersession when constructing a pack without comparing snapshots.
    edits:
      - old: 'old.records == new.records'
        new: 'len(old.records) == len(new.records)'
  listed: new
  scope: diff

- location: I:1174
  trigger_condition: A first-generation system revision is awaiting approval when project mode changes from pm to dev.
  guard_snippet: |
    # After F:1323
    e.ns["config"].mode = "dev"
    assert not cascade(z)
  potential_consequence: Hard-coding default ownership bypasses the newly required human approval. The edited engine continued returning true after the mode change.
  gap_shape: regression-gap
  consumer: I:1218 approved, inherited-approval predicate
  evidence:
    test: F:1312-1323 varies first-generation flags and tiers under the default pm mode. I:51-55 defines different ownership in dev.
    edits:
      - old: 'human_owned(tier(x.id))'
        new: 'tier(x.id) != "system"'
  listed: new
  scope: diff

- location: I:958
  trigger_condition: A task supplies the current and pending revisions of the same item as two roots.
  guard_snippet: |
    a = rev(e,"INT-001")
    u,_ = e.generate("agent","intent",[a],
        [e.item(a.id,"capability",text="revised")],reason="edit")
    assert refused(e,"agent","intent",[a,u.outputs[0]])
  potential_consequence: Distinct revision refs bypass the unique-ID requirement. One root overwrites the other in the projected graph while both remain in the task.
  gap_shape: broken-verification-gap
  consumer: I:936-938 generation_basis
  evidence:
    test: F:1235-1236 repeats the identical ref. F:1971-1977 uses pending roots with different IDs. I observed admission with two active revisions of INT-001.
    edits:
      - old: 'len(ids) == len(roots)'
        new: 'unique(roots)'
  listed: new
  scope: diff

- location: I:958
  trigger_condition: A root refers to an item revision that has never existed.
  guard_snippet: |
    assert refused(e,"agent","intent",[rev(e,"INT-099")])
  potential_consequence: Filtering missing lookups out of validation lets an unknown ref reach projection. I observed KeyError instead of the required operation refusal.
  gap_shape: broken-verification-gap
  consumer: I:937 generation_basis
  evidence:
    test: F:1233-1251 explicitly claims missing-root coverage. Its examples cover a repeated ref, superseded ref, empty list, pending revision and removed item. Every supplied ref exists.
    edits:
      - old: 'all(lookup(k) in active() for k in roots)'
        new: 'all(lookup(k) in active() for k in roots if lookup(k))'
  listed: new
  scope: diff

- location: I:995
  trigger_condition: Two drafted items share an ID but differ in text.
  guard_snippet: |
    items = [e.item("INT-004","scenario",["INT-001"],s)
             for s in ("one","two")]
    u,_ = e.generate("derive","intent",[rev(e,"INT-001")],items)
    assert u.outcome == "failed" and not e.ns["pending"]("INT-004")
  potential_consequence: Whole-record uniqueness admits duplicate item IDs. The edited engine produced two pending revisions from one draft.
  gap_shape: broken-verification-gap
  consumer: I:981-984 generate, revision creation
  evidence:
    test: F:784-786 supplies two completely equal records. Both ID uniqueness and record uniqueness reject that fixture.
    edits:
      - old: 'unique([i.id for i in z.items])'
        new: 'unique(z.items)'
  listed: new
  scope: diff

- location: I:993
  trigger_condition: A round submits an otherwise valid rewrite with a whitespace-only reason.
  guard_snippet: |
    t = rev(e,"INT-001")
    dissent(e,t)
    u,_ = e.generate("round","intent",[t],
        [e.item(t.id,"capability",text="revised")],reason=" ")
    assert u.outcome == "failed" and not e.ns["pending"](t.id)
  potential_consequence: A truthiness check or an accidental round exemption admits an unjustified revision. Each edit produced a pending revision in my probe.
  gap_shape: regression-gap
  consumer: I:978 generate
  evidence:
    test: F:787-788 and F:792-794 omit reasons for agent and import. F:1679 and F:1804 provide nonblank reasons for rounds.
    edits:
      - old: 'not nonblank(z.reason)'
        new: 'not z.reason'
      - old: 'u.task != "derive"'
        new: 'u.task not in ("derive","round")'
  listed: new
  scope: diff

- location: I:1014
  trigger_condition: A derivation rewrites an existing item that neither was nor becomes a child of its trigger.
  guard_snippet: |
    e.add("INT-004","scenario",["INT-002"])
    item = e.item("INT-004","scenario",["INT-002"],"changed")
    u,_ = e.generate("derive","intent",[rev(e,"INT-001")],[item])
    assert u.outcome == "failed" and u.outputs == []
  potential_consequence: Any existing readable item becomes eligible for an unrelated derivation. The edited engine created the unrelated revision.
  gap_shape: regression-gap
  consumer: I:978 generate
  evidence:
    test: F:1812-1815 covers adoption of an existing item. F:944-950 covers an existing child losing its trigger. The negative example there uses a new ID.
    edits:
      - old: 'u.roots[0].id not in parents'
        new: 'i.id not in g and u.roots[0].id not in parents'
  listed: new
  scope: diff

- location: I:970
  trigger_condition: The drafting attempt explicitly reports failure before admission.
  guard_snippet: |
    # Immediately after F:806
    assert e.log[-1].generations == [u]
  potential_consequence: Failed model attempts disappear from the generation history while the returned failure object remains correct. I observed an empty generations array.
  gap_shape: broken-verification-gap
  consumer: I:126 generation history contract
  evidence:
    test: F:803-806 checks the returned outcome, outputs and pending revisions. F:1050 checks the trace of an inadmissible batch whose draft reported success.
    edits:
      - old: 'c.generations.append(u)'
        new: 'if z.ok: c.generations.append(u)'
  listed: new
  scope: diff

- location: I:1004
  trigger_condition: An imported scenario has an earlier first parent and a later second parent in the same tier.
  guard_snippet: |
    items = [e.item("INT-004","capability"),
             e.item("INT-005","scenario",["INT-004","INT-006"]),
             e.item("INT-006","capability")]
    u,_ = e.generate("import",None,[],items,reason="scan",
        evidence=evidence(e,*[i.id for i in items]),summary=scan(e,3))
    assert u.outcome == "failed" and u.outputs == []
  potential_consequence: A later parent escapes the ordering rule because the broader relatives check permits co-written candidates. The edited engine admitted all three revisions.
  gap_shape: regression-gap
  consumer: I:978 generate, import admission
  evidence:
    test: F:623-635 tests a single later parent. F:1581-1596 tests multiple parents at readiness after a valid admission.
    edits:
      - old: 'set(i.derives_from)'
        new: 'set(i.derives_from[:1])'
  listed: new
  scope: diff

- location: I:999
  trigger_condition: A scan reports fewer candidates than the draft contains.
  guard_snippet: |
    u,_ = e.generate("import",None,[],[e.item("INT-004","capability")],
        reason="scan",evidence=evidence(e,"INT-004"),summary=scan(e,0))
    assert u.outcome == "failed" and u.outputs == []
  potential_consequence: An undercounted scan produces candidates absent from its declared count. The edited engine accepted one candidate against a zero-candidate summary.
  gap_shape: broken-verification-gap
  consumer: I:978 generate
  evidence:
    test: F:1031-1033 supplies a count of three for two items. A one-sided upper-bound check rejects this example.
    edits:
      - old: '!='
        new: '>'
  listed: new
  scope: diff

- location: I:969
  trigger_condition: An import completes successfully with zero candidates.
  guard_snippet: |
    summary = scan(e,0)
    u,_ = e.generate("import",None,[],[],reason="scan",summary=summary)
    assert u.outcome == "ok" and u.summary == summary
    v,_ = e.generate("import",None,[],[],reason="scan")
    assert v.outcome == "failed"
  potential_consequence: Empty scans can lose their summary, be refused despite valid results, or succeed without a summary. All three independent edits survived.
  gap_shape: broken-verification-gap
  consumer: I:26 import query projection
  evidence:
    test: F:1257 executes an empty import but F:1262-1263 checks only the seed and entry tier. F:1805-1807 checks summary retention for a nonempty import.
    edits:
      - at: I:969
        old: 'z.summary'
        new: 'z.summary if z.items else None'
      - at: I:978
        old: 'admissible(u,z,g,p)'
        new: '(task != "import" or z.items) and admissible(u,z,g,p)'
      - at: I:999
        old: 'u.task == "import"'
        new: 'u.task == "import" and z.items'
  listed: new
  scope: diff

- location: I:983
  trigger_condition: The import evidence map has a different iteration order from the drafted candidates.
  guard_snippet: |
    # In F:1769-1773, reverse the evidence map before generating
    ev = dict(reversed(list(ev.items())))
    # Retain the existing per-candidate evidence assertions
  potential_consequence: Positional assignment silently gives candidates one another's evidence. I observed confidence values 0.8 and 0.4 exchange owners.
  gap_shape: broken-verification-gap
  consumer: I:26 import query projection
  evidence:
    test: F:1769-1773 distinguishes evidence values but inserts them in exactly the candidate order. Positional assignment consequently passes.
    edits:
      - old: 'z.evidence.get(i.id)'
        new: 'list(z.evidence.values())[len(u.outputs)] if task == "import" else None'
  listed: new
  scope: diff

- location: I:1166
  trigger_condition: Domain and UX candidates share an earlier resolved product parent while an independent system candidate awaits both tiers.
  guard_snippet: |
    # Import a nonfunctional requirement, its term and UX constraint,
    # and a container derived from the existing DOM-001
    e.promote(u.outputs[0])
    assert [e.ns["import_ready"](e.ns["state"](k))
            for k in u.outputs[1:]] == [True,True,False]
  potential_consequence: Collapsing system into the preceding ranks releases it early. Moving UX below domain unnecessarily blocks it. The edited results were respectively [true,true,true] and [true,false,false].
  gap_shape: regression-gap
  consumer: I:1199 holds, import-readiness predicate
  evidence:
    test: F:1103-1124 checks intent before product. F:1581-1596 exercises system parents without independent pending domain or UX candidates in the import.
    edits:
      - old: 'system=4'
        new: 'system=3'
      - old: 'ux=3'
        new: 'ux=4'
  listed: new
  scope: diff

- location: I:1167
  trigger_condition: Earlier-tier candidates unrelated to a later candidate have been retired.
  guard_snippet: |
    # Give the later candidate a separate live parent
    for x in earlier_unrelated_candidates:
        x.lifecycle = "retired"
    assert e.ns["import_ready"](later)
  potential_consequence: Rejected candidates block the rest of the import indefinitely. The original released the later candidate and the edit kept it waiting.
  gap_shape: regression-gap
  consumer: I:1199 holds, import-readiness predicate
  evidence:
    test: F:1112-1124 clears earlier-tier waits exclusively by promotion. The cases do not distinguish resolution from successful promotion.
    edits:
      - old: '== "pending"'
        new: '!= "current"'
  listed: new
  scope: diff

- location: I:951
  trigger_condition: A successful handoff draft omits only its goal.
  guard_snippet: |
    # Add to the bad drafts in F:1485
    draft(True,"astra","gpt",[],{},None,None,None,["why"],["inv"])
  potential_consequence: The engine publishes a handoff without a goal. My probe changed from failed with zero work records to ok with one work record.
  gap_shape: broken-verification-gap
  consumer: I:971 generate
  evidence:
    test: F:1485 omits goal, reasons and invariants together. It still fails through the missing lists when the missing goal is accepted. F:1486 tests a present, blank goal.
    edits:
      - old: 'nonblank(z.goal)'
        new: '(z.goal is None or nonblank(z.goal))'
  listed: new
  scope: diff

- location: I:973
  trigger_condition: A pack includes a declaration realizing a target interface whose defining artifact lies outside the handoff write scope.
  guard_snippet: |
    # Add SYS-005 as an interface of SYS-004, realized in src/a/api.rs
    # Generate a handoff governed by SYS-004
    assert h.write_scope == ["src/b"]
    assert len(h.pack.signatures) == 1 and h.signatures == []
    assert e.ns["slice_current"](h,e.ns["live_graph"](),e.code)
  potential_consequence: Copying pack signatures into the handoff makes newly generated work immediately stale. I observed slice_current change from true to false.
  gap_shape: broken-verification-gap
  consumer: I:656 slice_current
  evidence:
    test: F:522-534 expects identical signature lists in the pack and handoff. Its out-of-scope declaration also realizes an unrelated item, so both selection rules exclude it.
    edits:
      - old: 'touched_signatures(a,b)'
        new: 'p.signatures'
  listed: new
  scope: diff

- location: I:974
  trigger_condition: A handoff slice contains two EARS requirements.
  guard_snippet: |
    # Before generating the SYS-002 handoff
    e.add("SYS-005","system_requirement",["SYS-002"],
          "The system shall export nightly.")
    # After generation
    assert h.criteria == ["PRD-001","SYS-005"]
    assert e.ns["slice_current"](h,e.ns["live_graph"](),e.code)
  potential_consequence: Truncating completion criteria drops an obligation and invalidates the handoff immediately. The edited result retained only PRD-001.
  gap_shape: regression-gap
  consumer: I:654 slice_current
  evidence:
    test: F:922 and F:1957 assert singleton criteria lists. No existing handoff assertion distinguishes the first criterion from the complete set.
    edits:
      - old: 'sorted(criteria(b))'
        new: 'sorted(criteria(b))[:1]'
  listed: new
  scope: diff

- location: I:423
  trigger_condition: A declaration realizes an interface held only in common, unrelated to the generation's targets or near items.
  guard_snippet: |
    # Add an independent SYS-005 component with interface SYS-006
    # and a declaration sig realizing SYS-006
    assert "SYS-006" in ids(p.common)
    assert "SYS-006" not in e.ns["near"](
        {"SYS-002"},"system",e.ns["live_graph"]())
    assert sig not in p.signatures
  potential_consequence: The pack acquires declarations from unrelated system components. I observed an empty signature list become a one-declaration list.
  gap_shape: broken-verification-gap
  consumer: I:429 pack_for, declaration selection
  evidence:
    test: F:498-505 calls SYS-003 a common item. It is also a direct child of SYS-002 at F:476 and therefore enters read before F's engine removes common items. The case cannot distinguish common membership from that additional relationship.
    edits:
      - old: 'else ids | read'
        new: 'else ids | read | common'
  listed: new
  scope: diff

- location: I:432
  trigger_condition: An agent task supplies roots in descending ID order.
  guard_snippet: |
    # After F:837
    assert p.roots == roots
    assert p.targets == sorted(roots)
  potential_consequence: The ordered root list leaks into target serialization, violating the distinct ordering contracts. The edited pack returned PRD-002 before PRD-001.
  gap_shape: broken-verification-gap
  consumer: I:219 pack rendering
  evidence:
    test: F:835-838 checks the unsorted roots but omits targets. F:1157-1167 checks targets through ids(), which sorts its input at F:481-482.
    edits:
      - old: 'sorted(ref(g[k]) for k in ids)'
        new: 'roots + sorted(ref(g[k]) for k in ids - ids_of(roots))'
  listed: new
  scope: diff

- location: I:400
  trigger_condition: A derivation targets a different tier from its root, which has a sibling at the root's own tier.
  guard_snippet: |
    e.add("PRD-003","functional_requirement",["INT-001"],
          "The system shall log events.")
    _,p = e.generate("derive","usm",[rev(e,"PRD-001")],[])
    assert "PRD-003" not in ids(p.near)
  potential_consequence: The engine exposes a sibling from the wrong tier and expands the set of permissible relations. The edited pack added PRD-003.
  gap_shape: regression-gap
  consumer: I:417 pack_for and I:997 admissible
  evidence:
    test: F:1337-1346 exercises siblings primarily with matching task and target tiers. F:1161-1164 exercises cross-tier derivation but checks targets alone.
    edits:
      - old: 'tier(j.id) == t'
        new: 'tier(j.id) == tier(i.id)'
  listed: new
  scope: diff

- location: I:435
  trigger_condition: A review is prepared for a pending rewrite with a live base.
  guard_snippet: |
    a = rev(e,"INT-001")
    u,_ = e.generate("agent","intent",[a],
        [e.item(a.id,"capability",text="new")],reason="rewrite")
    p = e.ns["review_pack"](e.ns["state"](u.outputs[0]))
    assert p.tiers == ["intent"] and p.bases == [a]
  potential_consequence: The review receives every tier's method text or loses the pending revision's comparison base. Both edits survived separately.
  gap_shape: broken-verification-gap
  consumer: I:289 send, review request pack
  evidence:
    test: F:1173-1188 checks review bases on current revisions and never checks the review tier. F:1974 checks pending bases on an agent task.
    edits:
      - at: I:435
        old: 'tier(x.id)'
        new: 'None'
      - at: I:431
        old: 'task == "review" or state(k).lifecycle == "pending"'
        new: 'state(k).lifecycle == ("current" if task == "review" else "pending")'
  listed: new
  scope: diff

- location: F:1463
  trigger_condition: Two sentences in an EARS response are separated by an ordinary ASCII space.
  guard_snippet: |
    assert _ears("The system shall stop. Restart.") is None
    assert _ears("The system shall stop! Restart.") is None
  potential_consequence: The parser accepts a second sentence and can turn malformed text into a system-wide binding requirement. I observed the edited parser return ("the system", False) and the requirement enter the component basis.
  gap_shape: broken-verification-gap
  consumer: F:357 system_subject and I:331 binds
  evidence:
    test: F:1467-1471 uses non-ASCII-space whitespace in every multi-sentence response example. The whitespace check alone rejects them. The examples with ordinary spaces fail in the subject. Removing the response punctuation rule therefore leaves all 102 cases passing.
    edits:
      - at: F:224
        old: 'r"\.$|[.!?] "'
        new: 'r"\.$"'
  listed: new
  scope: diff
```

**Total rows: 37**  
**Rows marked `new`: 37**  
**Rows marked `diff`: 37**

