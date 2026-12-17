# Codex diff check 4 of D49 (raw output): commit reviewed 75c8495, scope and brief as in 2026-12-17-d49-codex-diff-brief-4.md
Model gpt-6.3-astra, reasoning effort xhigh, read-only sandbox, one call per lens, 2026-12-17
Lens files (BMad review skill, given verbatim): `references/lens-edge-case-hunter.md`, `references/lens-verification-gap.md`

---

## Lens: Edge-case hunter

[
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:350-362",
    "trigger_condition": "The human creates INT-009 when the next unused intent number is four.",
    "guard_snippet": "if new_entity(i.id): require(i.id == next_unused_id(prefix(i.id)))",
    "potential_consequence": "The human-file fixture admits permanent identities that I2 would never allocate.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:374-377",
    "trigger_condition": "A component supplies owns='foo' instead of an array of path prefixes.",
    "guard_snippet": "require(isinstance(i.owns, list) and all(isinstance(p, str) and nonblank(p) for p in i.owns))",
    "potential_consequence": "The component becomes current and unexpectedly owns f/bar.rs through character iteration.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:379-384",
    "trigger_condition": "A pending component names a single missing intent parent.",
    "guard_snippet": "require(missing_parents_can_satisfy_all_required_parts(i, g))",
    "potential_consequence": "One missing parent excuses both required parent groups despite their incompatible kinds.",
    "listed": "listed",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:390-421",
    "trigger_condition": "An accepted plan cites USM-002 and the human subsequently removes that story.",
    "guard_snippet": "assert what in STANDING or (what == 'citation' and isinstance(f.detail, tuple) and removed(f.detail[1]))",
    "potential_consequence": "I9 promotes the removal, but lawful rejects the dangling plan citation M6 permits.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:415-418",
    "trigger_condition": "Every pending revision has a shape accepted by I5 valid_shape.",
    "guard_snippet": "fault = id in g and shape_fault(g[id], g, ns['TIERS'], ns['EARS_KINDS'])",
    "potential_consequence": "Pending removals bypass shape validation, including the parentless scenario and interface fixtures.",
    "kind": "claim",
    "confidence": "high",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:324-332 (afd5446), replaced at 419-421",
    "trigger_condition": "A missing relative, hosting fault or invalid link previously required evidence of removal.",
    "guard_snippet": "assert removal_explains(f, ns['history']('promoted'), ns['live_graph']())",
    "potential_consequence": "A story referencing never-allocated USM-404 passes lawful without any removal.",
    "kind": "deletion",
    "confidence": "high",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:481-482",
    "trigger_condition": "Engine.reconcile receives an unknown mode and I9 require aborts.",
    "guard_snippet": "for name in ('generate', 'check_submission', 'reconcile'): ns[name] = self.operation(ns[name])",
    "potential_consequence": "The aborted operation leaves its invalid change line and consumes a CHG ID.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:505-512",
    "trigger_condition": "A faulty submission supplies deletion and replacement rows for the same path.",
    "guard_snippet": "except Exception: restore_operation_snapshot(saved); raise",
    "potential_consequence": "Digest sorting raises TypeError and leaves an unevaluated change line behind.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:580-587",
    "trigger_condition": "A human edits an already-ingested file object in place.",
    "guard_snippet": "e.store[(i.id, revision)] = (copy.deepcopy(i), s)",
    "potential_consequence": "The stored revision changes without a new revision, and its digest becomes stale.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:630-640",
    "trigger_condition": "A scripted round reuses the review object previously logged for the initial dissent.",
    "guard_snippet": "return copy.deepcopy(e.replies.pop(0)) if e.replies else 'timeout'",
    "potential_consequence": "The dispute cites the initial review instead of the latest round's review.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:712-726",
    "trigger_condition": "An otherwise valid direct decision supplies an empty string as its attention ID.",
    "guard_snippet": "if d.entry_id is None: return given",
    "potential_consequence": "An invalid attention reference silently becomes an accepted direct decision.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:749-761",
    "trigger_condition": "A test named unit and runner unit both report invalid input digests.",
    "guard_snippet": "emit_with_distinct_position_and_outcome_kind(check, disposition, detail, xs)",
    "potential_consequence": "Both faults collapse into one finding with the identical W-1#unit subject.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:771-774",
    "trigger_condition": "A caller changes the returned submission's artifact revision before the first accepted fold.",
    "guard_snippet": "e.work.append(copy.deepcopy(w))",
    "potential_consequence": "Accepted code acquires an untested hash while its recorded passing run retains the original digest.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:835-837",
    "trigger_condition": "A plan contains the embedded text éUSM-002é without a standalone citation.",
    "guard_snippet": "return re.findall(rf'(?<![\\w-])(?:{ids})-[0-9]{{3,}}(?![\\w-])', entry.text)",
    "potential_consequence": "The accepted plan receives story coverage from an embedded identifier.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:859",
    "trigger_condition": "Declaration and extraction differ only by formatting, such as pub fn f() versus pub fn f ( ).",
    "guard_snippet": "normalized=lambda xs: {x.path: (x.artifact, normalize_rust_tokens(x.sig)) for x in xs}",
    "potential_consequence": "I7 rejects equivalent Rust signatures because the primitive preserves punctuation-adjacent whitespace.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:879-882",
    "trigger_condition": "The bare project in case_dev_mode_owns_the_design switches from pm through dev, ux, expert and vibe.",
    "guard_snippet": "return ns['open_change'](settings=copy.deepcopy(ns['config']), mode=ns['config'].mode, seed=ns['seed']('a CRM', []))",
    "potential_consequence": "The initialization line ends with mode pm and settings.mode vibe, rewriting historical settings.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:887-888",
    "trigger_condition": "A human supplies aliases or title through Engine.item or Engine.add.",
    "guard_snippet": "return self.ns['item'](id, kw.pop('aliases', []), kind, kw.pop('title', None), text, list(parents), **kw)",
    "potential_consequence": "Valid I3 item fields raise TypeError because positional arguments already supplied them.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:893-896",
    "trigger_condition": "A caller catches Abort from Engine.generate and submits a different scripted draft.",
    "guard_snippet": "except Abort: discard_this_unconsumed_draft(); raise",
    "potential_consequence": "The next successful generation consumes the refused operation's draft.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:913-918",
    "trigger_condition": "A caller supplies invalid reviews through a generator.",
    "guard_snippet": "reviews = list(reviews)",
    "potential_consequence": "Intake exhausts the generator, so the assertion checking refused reviews succeeds vacuously.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:915-918",
    "trigger_condition": "A caller resubmits a previously logged dispute decision after its entry closes.",
    "guard_snippet": "ns['reconcile'](set(), tier, mode, replies, [], copy.deepcopy(list(decisions)))",
    "potential_consequence": "The refused batch clears targets and cites on the previously accepted decision.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:941-944",
    "trigger_condition": "The brief says human decision records enter through reconcile.",
    "guard_snippet": "self.records.append(self.ns['decision_record'](id, list(about), list(supersedes), None, justifies, text))",
    "potential_consequence": "Records change review and approval inputs immediately while history('records') remains empty.",
    "kind": "claim",
    "confidence": "high",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:941-944",
    "trigger_condition": "A human supplies a PDR about SYS-001 or an ADR about no item.",
    "guard_snippet": "require(record_prefix_matches_scope(id, about))",
    "potential_consequence": "Both records survive lawful despite the I4 and M8 scope requirements.",
    "listed": "listed",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:967-972",
    "trigger_condition": "Reconciliation replaces the open human edit whose state attend already retrieved.",
    "guard_snippet": "assert x in ns['active']()",
    "potential_consequence": "continue_work sends an immediately inapplicable review request for the retired revision.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:991-999",
    "trigger_condition": "SYS-002 releases src/a while previously accepted SYS-005 and newly accepted SYS-006 compete for ownership.",
    "guard_snippet": "pool = [x for x in ns['active']() if x.lifecycle == 'pending' and x.id in affected_ids]",
    "potential_consequence": "The fixture promotes SYS-006. I9 promotes SYS-005 first and blocks SYS-006 for overlap.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1010-1015",
    "trigger_condition": "A wording-only change follows a revision carrying a title and external aliases.",
    "guard_snippet": "return self.write(ns['item'](**merged_item_fields_preserving_title_and_aliases), review=review)",
    "potential_consequence": "The editorial rewrite silently discards both the title and external identities.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1034-1044",
    "trigger_condition": "A developer resupplies an accepted test path and identical hash without repeating its tests.",
    "guard_snippet": "require(test_inventory_matches_content_hash(files, tests, a))",
    "potential_consequence": "The submission is accepted with zero runs and removes the previously accepted test.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1038-1039",
    "trigger_condition": "A component owns tests and supplies its test file at tests/t.rs.",
    "guard_snippet": "return 'test' if 'tests' in p.split('/')[:-1] else 'plan' if p.endswith('.md') else 'code'",
    "potential_consequence": "The helper labels the root-level test file as code, causing invalid_evidence.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1043-1044",
    "trigger_condition": "A submitted path traverses outside its apparent owner through src/a/../outside.rs.",
    "guard_snippet": "require(all(is_canonical_project_path(p) for p in files))",
    "potential_consequence": "The submission is accepted under SYS-002 despite escaping its owned prefix.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1048-1053",
    "trigger_condition": "A changed file supplies declarations while omitting its previously accepted assertions, or conversely.",
    "guard_snippet": "mine = merge_content_fields_independently(before, v.ref, declared, asserts, plan)",
    "potential_consequence": "Supplying declarations silently deletes assertions. Supplying assertions can spuriously erase extracted signatures.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1048-1059",
    "trigger_condition": "A developer declares the incomplete Rust signature pub fn f(.",
    "guard_snippet": "require(valid_rust_extraction(mine['signatures']))",
    "potential_consequence": "The helper copies malformed declarations into extraction and reports an accepted, CI-confirmed submission.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1057",
    "trigger_condition": "A developer explicitly supplies an empty work ID.",
    "guard_snippet": "work_id = ns['fresh_work_id']() if work is None else work",
    "potential_consequence": "The helper invents a valid identity before I7 can reject the blank one.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1063-1067",
    "trigger_condition": "Two configured test runners are scoped and one submitted test fails.",
    "guard_snippet": "runner_failed = any(run.runner == r.id and run.outcome == 'fail' for run in s.runs)",
    "potential_consequence": "The second runner reports failure without a matching failed test, creating invalid_evidence.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1063-1067",
    "trigger_condition": "The scripted failing list names a test absent from the resulting suite.",
    "guard_snippet": "assert set(failing) <= {t.id for t in suite}",
    "potential_consequence": "The specified failure disappears and the submission receives passing evidence.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1940-1946",
    "trigger_condition": "The derivation-answer case opens its own change line and calls need directly.",
    "guard_snippet": "assert any(ref(x) in c.promoted and q in c.requests for c in e.log)",
    "potential_consequence": "REQ-001 originates on a promotion-free line that hand_set never identifies.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1984-1986",
    "trigger_condition": "One decision accepts both the human edit and the generated removal.",
    "guard_snippet": "assert c.promoted == [edit, u.outputs[0]]",
    "potential_consequence": "The fixture leaves INT-005 approved and pending although I9 promotes both revisions immediately.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2124-2128",
    "trigger_condition": "The batch upholds INT-002's review while accepting its binding constraint's replacement.",
    "guard_snippet": "assert latest(y) is not None and not unresolved(latest(y), 'dispute')",
    "potential_consequence": "With I9 promotion, latest(y) becomes None and the ruling assertion succeeds vacuously.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2274-2275",
    "trigger_condition": "The fixture attributes refusal to the reviewer's shared model family.",
    "guard_snippet": "by=('astra', 'gpt')",
    "potential_consequence": "The identical model causes refusal. A different same-family model passes under the fixture configuration.",
    "kind": "claim",
    "confidence": "high",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:2299-2301",
    "trigger_condition": "A conforming allocator issues unused work IDs in a different order.",
    "guard_snippet": "assert len({w.work_id for w in e.work}) == len(e.work)",
    "potential_consequence": "The case rejects an allocation policy satisfying I5's freshness requirement.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:3425-3429",
    "trigger_condition": "DOM-002 cites src/b.rs while the scan summary lists only src/a.rs.",
    "guard_snippet": "assert set(proof['DOM-002'].evidence_refs) <= set(u.summary.files)",
    "potential_consequence": "The evidence-order case accepts a candidate whose sole supporting file was never reported inspected.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:3434-3439",
    "trigger_condition": "The second G25 import drafts USM-004 before PRD-004.",
    "guard_snippet": "assert draft_tier_ranks == sorted(draft_tier_ranks)",
    "potential_consequence": "The case requires successful admission of an import violating I8's stated tier order.",
    "listed": "listed",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:3541-3549",
    "trigger_condition": "Both the declaration and assertion produce signatures/target findings.",
    "guard_snippet": "assert {u.ref for f in findings if f.detail == 'target' for u in f.subjects} == expected_targets",
    "potential_consequence": "The dictionary overwrites one finding, so losing either offending relation still satisfies the assertion.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:3599-3601",
    "trigger_condition": "The initial dissent arrives one reconciliation before the scripted agreeing rounds.",
    "guard_snippet": "e.replies[:] = replies_before_dissent_intake",
    "potential_consequence": "I9 opens a dispute on timeout, so the later pass consumes neither scripted reply.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:3655-3664",
    "trigger_condition": "A case assigns s.artifacts[0].rev before the accepted snapshot is folded.",
    "guard_snippet": "fields = _TABLES | {f for cls in _RECORDS['made'].values() for f, _ in cls._spec}",
    "potential_consequence": "The scanner omits artifact fields, and lawful accepts the altered submission.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:3661-3677",
    "trigger_condition": "A case aliases a logged reviews list locally and calls clear on that alias.",
    "guard_snippet": "return field(f.value) or aliases_engine_field(f.value)",
    "potential_consequence": "The case can erase logged reviews without entering HAND_SET or failing lawful.",
    "listed": "new",
    "scope": "diff"
  }
]

---

## Lens: Verification gap

# D49 — Verification-gap review

**Commit `75c8495` · Read-only · `afd5446..HEAD`**

I found **51 additional mutations with demonstrated regressions that all 173 cases miss**, plus one defect reproduced on the unmodified harness.

The built-in mutation results reproduce exactly. The rebuilt fixtures substantially improve verification, especially around promotion and submission handling. They still leave gaps in review identity, import ordering, handoff completeness and the harness's own validation.

## 1. Results

| Additional mutation set | Tried | Survived | Survival rate | Demonstrated regressions |
|---|---:|---:|---:|---:|
| SWEPT pseudo-code | 66 | 26 | 39.4% | 26 |
| Harness | 34 | 27 | 79.4% | 25 |
| **Total** | **100** | **53** | **53%** | **51** |
| [Previous check](v04/archive/2026-12-17-d49-codex-diff-check-3.md#lens-verification-gap) | 100 | 78 | 78% | 71 |

The additional edits were independently selected. The lower survival rate is encouraging, although these are different mutation samples.

I repeated all 100 additional edits with `PYTHONHASHSEED=49`. Exactly the same 53 survived. For every mutation reported below, I also ran a distinguishing check that passed on the original and failed on the edited version.

### Built-in checks

| Check | Reproduced result |
|---|---|
| Cases | 173/173 |
| NAMED | 161/161 detected |
| Token sweep | 372 detected, 5 excused, 1 unpinned |
| Node sweep | 368 assertion failures, 29 errors, 10 excused |
| HARNESS | 116/116 detected |

### Intended-case verification

| Edits | Result |
|---|---|
| G2–G34 | 42 case assertions, 2 intended engine `require` failures |
| E45 | Intended case assertion |
| Additional trust-boundary edit beside G34 | Intended case assertion |
| E44 | Intended case assertion |
| V20.1 | `KeyError` at F:540, already listed |

I checked the 22 new cases and nine extensions against their corresponding edits individually. I found no new instance of an edit detected solely through an unrelated exception.

### Scope and evidence

- `F` = [v04/archive/2026-12-17-d48-fixtures.py](v04/archive/2026-12-17-d48-fixtures.py)
- `I` = [v04/vibeloom-implementation.md](v04/vibeloom-implementation.md)
- `M` = [v04/vibeloom-methodology.md](v04/vibeloom-methodology.md)

I compared the scoped diff, inspected the changed cases and their consumers, searched the repository for the harness, imports, affected functions and primitives, and checked the previous reports, analyses and mutation exceptions. I found no separate executable v04 suite covering the reported regressions.

All edits were executed in memory. The checkout remains clean.

## 2. Executed functions outside SWEPT

`listed: listed` · `scope: diff`

I applied the harness's token sweep to these functions, supplemented by three argument-removal edits to `inputs_digest`, which has no token-sweep sites. Counts exclude syntactically invalid edits.

| Function | Tried | Survived |
|---|---:|---:|
| `components` | 2 | 0 |
| `owners` | 1 | 0 |
| `hosts` | 7 | 6 |
| `structural` | 113 | 34 |
| `covered` | 8 | 3 |
| `tested` | 3 | 1 |
| `planned` | 12 | 10 |
| `guards` | 8 | 2 |
| `criteria` | 1 | 0 |
| `scope_paths` | 1 | 0 |
| `slice_current` | 10 | 0 |
| `touched_signatures` | 1 | 0 |
| `changed_paths` | 3 | 1 |
| `plan_changed` | 5 | 2 |
| `path_ids` | 10 | 4 |
| `impact` | 11 | 6 |
| `scope` | 69 | 34 |
| `tagged` | 8 | 2 |
| `coverage` | 10 | 0 |
| `inputs_digest` | 3 | 3 |
| `runners` | 6 | 2 |
| `invalid` | 1 | 0 |
| `run` | 138 | 63 |
| `replacements` | 7 | 5 |
| `merge` | 7 | 1 |
| `signatures` | 56 | 22 |
| `submission_findings` | 25 | 16 |
| `verdict` | 6 | 0 |
| `check_submission` | 22 | 12 |
| `reconcile` | 25 | 7 |
| `decide` | 38 | 9 |
| `approved` | 21 | 2 |
| `holds` | 46 | 21 |
| `promote` | 14 | 0 |
| `settle` | 34 | 6 |
| `continue_work` | 63 | 40 |
| **Total** | **795** | **314** |

## 3. Findings — SWEPT pseudo-code

Each `old` and `new` pair is an exact replacement fragment at the indicated line. Multiple edits in one finding were run independently.

The guard snippets use the harness's existing helpers. Where abbreviated, `N` means `e.ns`, `R(id)` means `rev(e,id)`, and `V(id)` means `e.ns["state"](rev(e,id))`.

### Reviews, basis and packs

```yaml
# G1
- location: I:1248
  trigger_condition: Two dissenting reviews occupy different positions on the same change line.
  guard_snippet: |
    r,s = e.reply(R("INT-001"),False), e.reply(R("INT-002"),False)
    e.reconcile("intent",reviews=[r,s])
    _,q = e.attend(R("INT-001"))
    e.decide(e.decision("accept",entry=q["dispute"]))
    assert not N["unresolved"](r,"dispute")
    assert N["unresolved"](s,"dispute")
  potential_consequence: One ruling resolves both dissents because their CHG IDs match.
  gap_shape: broken-verification-gap
  consumer: I:965 generate
  evidence:
    test: F:2956-2968 claims whole-key matching but tests identical positions on separate lines. The converse survives.
    edits:
      - {line: 1248, old: 'd.cites == key(r)', new: 'd.cites.split("/")[0] == key(r).split("/")[0]'}
  listed: new
  scope: diff

# G2
- location: I:326
  trigger_condition: A story loses its live epic, then an intent constraint changes.
  guard_snippet: |
    e.change("USM-001","gone",removed=True)
    dissent(e,R("USM-002"))
    assert N["latest_review"](V("USM-002"))
    e.change("INT-003","limit changed")
    assert N["latest_review"](V("USM-002")) is None
  potential_consequence: A review remains current after a binding constraint changes because an orphaned story loses the constraint from its basis.
  gap_shape: regression-gap
  consumer: I:371 context, I:451-453 latest_review
  evidence:
    test: F:1485-1486 checks PRD and intent. F:1875-1885 checks a component after removal. Neither isolates direct binding on the intervening tiers.
    edits:
      - {line: 326, old: 'tier(i.id) != "intent"', new: 'tier(i.id) in ("prd","system")'}
  listed: new
  scope: diff

# G3
- location: I:330
  trigger_condition: An upward product task has a component root whose container supplies its layer.
  guard_snippet: |
    e.add("PRD-005","product_constraint",["INT-003"],
          "The system shall run in one region.",container_layer="application")
    _,p = e.generate("upward","prd",[R("SYS-002")],[],reason="check constraints")
    assert "PRD-005" in ids(p.near)
  potential_consequence: The component's layer constraint disappears from the upward pack. The component has no container_layer field of its own.
  gap_shape: broken-verification-gap
  consumer: I:398 near, I:417 pack_for
  evidence:
    test: F:1465-1486 checks the transitive basis, where the container independently supplies the constraint. That masks the lost direct binding.
    edits:
      - {line: 330, old: 'p.container_layer == container_layer(i,g)', new: 'p.container_layer == i.container_layer'}
  listed: new
  scope: diff

# G4
- location: I:334,370
  trigger_condition: A trust boundary separates two containers and both directions of the relationship are inspected.
  guard_snippet: |
    # Reuse F:3330-3332 with separates=["SYS-005","SYS-001"].
    assert "SYS-001" in ids(N["context"](V("SYS-006")).items)
    assert "SYS-006" in ids(N["context"](V("SYS-005")).items)
  potential_consequence: Either the boundary loses its second container or the first container loses the boundary from its review inputs.
  gap_shape: broken-verification-gap
  consumer: I:337 basis_inputs, I:366-377 context
  evidence:
    test: F:3328-3337 investigates the second container only. F:1519-1531 and F:2030-2036 use single-container boundaries.
    edits:
      - {line: 334, old: 'i.separates', new: 'i.separates[:1]'}
      - {line: 370, old: 'i.id in j.separates', new: 'i.id in j.separates[-1:]'}
  listed: new
  scope: diff

# G5
- location: I:375
  trigger_condition: A reviewed component and a dependency have the same revision number. An ADR justifies the dependency.
  guard_snippet: |
    e.record("ADR-001",["SYS-004"],"a dependency",justifies=R("SYS-004"))
    assert N["context"](V("SYS-002")).records == ["ADR-001"]
  potential_consequence: A dependency's justification disappears from review inputs because only the revision number is compared.
  gap_shape: regression-gap
  consumer: I:451-453 latest_review
  evidence:
    test: F:3319-3325 distinguishes two revisions of one item. F:2041-2049 supplies a dependency record without a justifies ref.
    edits:
      - {line: 375, old: 'p.justifies == ref(x)', new: 'p.justifies and p.justifies.revision == x.revision'}
  listed: new
  scope: diff

# G6
- location: I:376
  trigger_condition: A review snapshot holds several item refs.
  guard_snippet: |
    b = N["context"](V("SYS-002"))
    assert len(b.items) > 1 and b.items == sorted(b.items)
  potential_consequence: Review snapshots violate I3's ID ordering and become incompatible with previously recorded snapshots.
  gap_shape: broken-verification-gap
  consumer: I:317-319 same, I:444-453 valid_review and latest_review
  evidence:
    test: F:2030-2053 checks membership through ids, which sorts its argument at F:1109-1110. F:3485-3489 checks pack ordering only.
    edits:
      - {line: 376, old: 'sorted(ref(g[k]) for k in ids)', new: 'sorted((ref(g[k]) for k in ids),reverse=True)'}
  listed: new
  scope: diff

# G7
- location: I:420,974
  trigger_condition: A handoff reaches a domain invariant through a component dependency.
  guard_snippet: |
    e.add("DOM-002","bounded_context",["USM-002"])
    e.add("DOM-003","aggregate",["DOM-002"])
    e.add("DOM-004","invariant",["DOM-003"],"The aggregate shall retain its owner.")
    e.change("SYS-004","uses aggregate",parents=["SYS-001","UX-001","DOM-004"])
    handoff(e,"SYS-002")
    h = e.work[-1]
    assert "DOM-004" in h.criteria and "DOM-004" in ids(h.pack.near)
  potential_consequence: A developer either receives no invariant in the pack or receives a handoff missing the invariant from its completion criteria.
  gap_shape: broken-verification-gap
  consumer: I:651-656 slice_current, I:973-975 generate
  evidence:
    test: F:3466-3473 describes every tier but exercises product and UX. F:3254-3259 adds system design. No domain invariant is asserted.
    edits:
      - {line: 420, old: 'criteria(b)', new: '{k for k in criteria(b) if tier(k) != "domain"}'}
      - {line: 974, old: 'sorted(criteria(b))', new: 'sorted(k for k in criteria(b) if tier(k) != "domain")'}
  listed: new
  scope: diff

# G8
- location: I:429
  trigger_condition: The reviewed item is the middle realization of a three-target declaration.
  guard_snippet: |
    e.add("UX-002","screen",["USM-002"])
    lib = "src/a/lib.rs"
    sig = N["sig"]("a::run",lib,"pub fn run()",["UX-001","SYS-003","UX-002"])
    e.submit({lib:"h1"},declared=[sig],tests=verifies(lib,"PRD-001"))
    assert N["review_pack"](V("SYS-003")).signatures == [sig]
  potential_consequence: The reviewer loses a declaration realizing its target.
  gap_shape: broken-verification-gap
  consumer: I:434-435 review_pack
  evidence:
    test: F:3476-3482 checks both positions of a two-element realizes array. Reading only the endpoints satisfies both assertions.
    edits:
      - {line: 429, old: 'set(d.realizes)', new: 'set(d.realizes[:1]+d.realizes[-1:])'}
  listed: new
  scope: diff

# G9
- location: I:432,966
  trigger_condition: An intent round answers dissent on a revision after revision one.
  guard_snippet: |
    t = e.change("INT-001","changed")
    k = dissent(e,t)
    u,p = e.generate("round","intent",[t],
                     [e.item(t.id,"capability",text="new")],reason="narrowed")
    assert p.review == k
    assert e.seeds[-1] == e.log[0].seed
  potential_consequence: The drafting agent loses the precise review it answers or the project's intent provenance.
  gap_shape: regression-gap
  consumer: I:968 draft
  evidence:
    test: F:1497-1503 and F:1720-1728 assert review keys on first revisions. F:1925-1934 checks seed forwarding without a round. F:3034-3041 checks the task and tier.
    edits:
      - {line: 432, old: 'key(r) if r else None', new: 'key(r) if r and r.target.revision == 1 else None'}
      - {line: 966, old: 't == "intent"', new: '(t == "intent" and task != "round")'}
  listed: new
  scope: diff
```

### Generation and admission

```yaml
# G10
- location: I:952
  trigger_condition: A handoff has three reasons with a whitespace-only middle reason.
  guard_snippet: |
    e.drafts.append(N["draft_result"](True,"astra","gpt",[],{},None,None,
                                    "goal",["a"," ","b"],["x"]))
    u = N["generate"]("handoff","system",[R("SYS-002")])
    assert u.outcome == "failed" and not e.work
  potential_consequence: An incomplete handoff is published despite the nonblank requirement.
  gap_shape: broken-verification-gap
  consumer: I:971-975 generate
  evidence:
    test: F:2328-2343 puts blanks at both ends of two-element lists. F:3458-3463 uses valid lists of at most two elements.
    edits:
      - {line: 952, old: 'for s in v', new: 'for s in v[:1]+v[-1:]'}
  listed: new
  scope: diff

# G11
- location: I:958
  trigger_condition: A superseded root occurs between two active roots.
  guard_snippet: |
    e.change("INT-002","new")
    assert refused(e,"agent","intent",[R("INT-001"),R("INT-002"),R("INT-003")])
  potential_consequence: An obsolete revision enters the generation's inputs and pack.
  gap_shape: broken-verification-gap
  consumer: I:959 generation_basis
  evidence:
    test: F:1904-1910 checks one and two roots. F:3112-3118 checks three roots with a duplicate, which the independent uniqueness check catches.
    edits:
      - {line: 958, old: 'for k in roots', new: 'for k in roots[:1]+roots[-1:]'}
  listed: new
  scope: diff

# G12
- location: I:963
  trigger_condition: A handoff combines a live root and a current removal.
  guard_snippet: |
    gone = e.change("SYS-003","gone",removed=True)
    z = N["draft_result"](True,"astra","gpt",[],{},None,None,"goal",["a"],["x"])
    assert refused(e,"handoff","system",[R("SYS-002"),gone],z)
  potential_consequence: One live root legitimizes a handoff containing a removed governing item.
  gap_shape: regression-gap
  consumer: I:973 handoff construction
  evidence:
    test: F:1915-1922 tests a removed root alone. F:1576-1579 tests two live roots together.
    edits:
      - {line: 963, old: 'ids <= g.keys()', new: 'bool(ids & g.keys())'}
  listed: new
  scope: diff

# G13
- location: I:968
  trigger_condition: An import supplies separate code and evidence paths.
  guard_snippet: |
    e.drafts.append(e.result([],summary=scan(e,0)))
    N["generate"]("import",None,[],paths=["src","evidence"])
    assert e.scopes[-1] == ["src","evidence"]
  potential_consequence: The import silently scans only the first path, excluding supplied evidence.
  gap_shape: broken-verification-gap
  consumer: F:618-622 draft
  evidence:
    test: F:3413-3418 asserts path forwarding through Engine.generate, which always supplies the single path "src" at F:895.
    edits:
      - {line: 968, old: 'seed_data,paths', new: 'seed_data,paths[:1]'}
  listed: new
  scope: diff

# G14
- location: I:969
  trigger_condition: An unsuccessful non-import draft supplies attribution and a diagnostic reason.
  guard_snippet: |
    # Immediately after F:3149.
    assert (u.model,u.family,u.reason) == ("astra","gpt","a scenario")
  potential_consequence: The generation log loses the author or reason for an unsuccessful ordinary drafting attempt.
  gap_shape: broken-verification-gap
  consumer: I:970 generation log, I:126 generation record contract
  evidence:
    test: F:3146-3149 checks outcome and row identity for agent failure. F:3150-3154 checks the metadata only for import failure.
    edits:
      - {line: 969, old: 'z.reason,None,z.summary', new: 'z.reason if z.ok or task == "import" else None,None,z.summary'}
      - {line: 969, old: 'z.model,z.family', new: 'z.model if z.ok or task == "import" else None,z.family if z.ok or task == "import" else None'}
  listed: new
  scope: diff

# G15
- location: I:988
  trigger_condition: A repair generation answers two outstanding requests concerning different roots.
  guard_snippet: |
    c = e.line("intent")
    for k in ["INT-001","INT-002"]:
        N["need"](c,V(k),"repair","replacement")
    qs = [q.id for q in N["outstanding"]()]
    assert len(qs) == 2
    items = [e.item(k,"capability",text="fixed") for k in ("INT-001","INT-002")]
    e.drafts.append(e.result(items,reason="fixed"))
    N["generate"]("repair","intent",[R("INT-001"),R("INT-002")],answer_ids=qs)
    assert [a.id for a in e.log[-1].answers] == qs
  potential_consequence: The second validated response is lost and its request remains outstanding.
  gap_shape: regression-gap
  consumer: I:1134-1144 match_answers
  evidence:
    test: F:1937-1946 supplies exactly one request. I8 accepts an answer_ids list. This check exercises that pseudo-code interface directly.
    edits:
      - {line: 988, old: 'match_answers(c,answer_ids,u)', new: 'match_answers(c,answer_ids[:1],u)'}
  listed: new
  scope: diff

# G16
- location: I:1000
  trigger_condition: An imported candidate reuses the ID of an item visible only through p.near.
  guard_snippet: |
    i = e.item("PRD-001","functional_requirement",["INT-001"],
               "The system shall import contacts.")
    u,p = e.generate("import",None,[R("INT-001")],[i],reason="scan",
                     summary=scan(e,1),evidence=evidence(e,i.id))
    assert i.id in ids(p.near) and i.id not in ids(p.common+p.targets+u.inputs.items)
    assert u.outcome == "failed" and not u.outputs
  potential_consequence: An import overwrites a readable existing identity while preserving the checks on targets and common items.
  gap_shape: regression-gap
  consumer: I:978-984 generate
  evidence:
    test: F:1420-1432 tests an ID in common. F:2621-2630 tests a rootless collision. Neither isolates a near-only collision. This uses the rooted I8 import interface already exercised by those cases, subject to listed build item 26.
    edits:
      - {line: 1000, old: 'drafted & read', new: 'drafted & ids_of(p.targets + p.common)'}
  listed: new
  scope: diff

# G17
- location: I:1004
  trigger_condition: The middle of three imported parents is drafted after its child.
  guard_snippet: |
    cs = [e.item(k,"capability") for k in ("INT-004","INT-005","INT-006")]
    items = [cs[0],cs[1],e.item("INT-007","scenario",
             ["INT-004","INT-006","INT-005"]),cs[2]]
    u,_ = e.generate("import",None,[],items,reason="scan",summary=scan(e,4),
                     evidence=evidence(e,*[i.id for i in items]))
    assert u.outcome == "failed" and not u.outputs
  potential_consequence: A forward parent reference survives admission and the whole import is accepted.
  gap_shape: broken-verification-gap
  consumer: I:978-984 generate
  evidence:
    test: F:3157-3164 checks both permutations of two parents. Checking the first and last parent covers both permutations.
    edits:
      - {line: 1004, old: 'set(i.derives_from)', new: 'set(i.derives_from[:1]+i.derives_from[-1:])'}
  listed: new
  scope: diff

# G18
- location: I:1007
  trigger_condition: Import evidence has confidence zero, evidence references and an empty uncertainty array.
  guard_snippet: |
    ev = N["import_evidence"](0.0,["src/a.rs"],[])
    u,_ = e.generate("import",None,[],[e.item("INT-004","capability")],
                     reason="scan",summary=scan(e,1),evidence={"INT-004":ev})
    assert u.outcome == "ok" and N["state"](u.outputs[0]).imported == ev
  potential_consequence: The engine imposes an additional uncertainty requirement on valid zero-confidence evidence.
  gap_shape: broken-verification-gap
  consumer: I:978-984 generate
  evidence:
    test: F:3421-3429 gives the zero-confidence candidate a nonempty uncertainty array. The I3 record permits an empty array.
    edits:
      - {line: 1007, old: 'not z.evidence.get(i.id)', new: 'not z.evidence.get(i.id) or (not z.evidence[i.id].confidence and not z.evidence[i.id].uncertainty)'}
  listed: new
  scope: diff

# G19
- location: I:1010
  trigger_condition: A repair, upward proposal or round writes a valid item of another tier.
  guard_snippet: |
    for task in ("repair","upward","round"):
        if task == "round":
            dissent(e,R("INT-001"))
        i = e.item("PRD-003","functional_requirement",["INT-001"],
                   "The system shall import contacts.")
        u,_ = e.generate(task,"intent",[R("INT-001")],[i],reason="fix")
        assert u.outcome == "failed" and not u.outputs
  potential_consequence: A task writes pending revisions outside its declared tier.
  gap_shape: regression-gap
  consumer: I:978-984 generate
  evidence:
    test: F:1303-1310 and F:1443-1445 test the tier restriction for derive and agent. F:1629-1643 tests the other tasks with their correct tiers.
    edits:
      - {line: 1010, old: 'elif tier(i.id)', new: 'elif u.task not in ("round","repair","upward") and tier(i.id)'}
  listed: new
  scope: diff
```

### Import readiness

```yaml
# G20
- location: I:1166-1168
  trigger_condition: An import has an independent epic and domain term beneath the same product requirement. The epic is accepted before promotion, then another generation intervenes.
  guard_snippet: |
    items = [
        e.item("INT-004","capability"),
        e.item("PRD-003","functional_requirement",["INT-004"],
               "The system shall import contacts."),
        e.item("USM-003","epic",["PRD-003"]),
        e.item("DOM-002","term",["PRD-003"])]
    u,_ = e.generate("import",None,[],items,reason="scan",summary=scan(e,4),
                     evidence=evidence(e,*[i.id for i in items]))
    a,b,c,d = u.outputs
    e.promote(a,accept=True)
    e.promote(b,accept=True)
    ready = lambda: N["import_ready"](N["state"](d))
    assert not ready()
    e.decide(e.decision("accept",[c]))
    assert not ready()
    e.generate("agent","intent",[R("INT-001")],[],reason="none")
    assert not ready()
    e.promote(c)
    assert ready()
  potential_consequence: A domain candidate advances before the story-map tier resolves, either because the tiers collapse, acceptance is mistaken for promotion or readiness consults an unrelated generation.
  gap_shape: regression-gap
  consumer: I:1199-1200 holds
  evidence:
    test: F:3198-3216 tests product through domain, UX and system without a story-map candidate. F:3432-3444 tests product and story map alone. Both promote directly and immediately.
    edits:
      - {line: 1166, old: 'usm=2', new: 'usm=3'}
      - {line: 1167, old: 'state(k).lifecycle == "pending"', new: 'state(k).lifecycle == "pending" and not direct(state(k))'}
      - {line: 1168, old: 'in u.outputs', new: 'in history("generations")[-1].outputs'}
  listed: new
  scope: diff
```

## 4. Findings — harness

### Shape and closing checks

```yaml
# G21
- location: F:333
  trigger_condition: An item number has four ASCII digits or contains non-ASCII decimal digits.
  guard_snippet: |
    # In case_parent_shapes, using its existing ok helper.
    assert ok("INT-1000","capability")
    assert not ok("INT-٠٠١","capability")
  potential_consequence: The fixture either rejects legitimate IDs once a prefix reaches 1000 or admits IDs outside the I2 grammar.
  gap_shape: regression-gap
  consumer: F:351-354 shape_fault
  evidence:
    test: F:2184-2187 checks short numbers, case, prefixes and trailing junk. I:30 requires at least three ASCII digits.
    edits:
      - {line: 333, old: '{3,}', new: '{3}'}
      - {line: 333, old: '[0-9]', new: '\d'}
  listed: new
  scope: diff

# G22
- location: F:359-361
  trigger_condition: A non-parent relation contains a malformed ID or repeats a dependency.
  guard_snippet: |
    assert fault("INT-004","scenario",["INT-001"],departs_from=["XYZ-005"])
    assert fault("SYS-005","component",["SYS-001","PRD-001"],
                 owns=["src/c"],depends_on=["SYS-004","SYS-004"])
  potential_consequence: The fixture accepts invalid relations on pending revisions that the I3 relation rule excludes.
  gap_shape: broken-verification-gap
  consumer: F:417 lawful, F:855 valid_shape
  evidence:
    test: F:2189-2190 checks duplication on derives_from and malformed IDs on depends_on. The remaining relation fields and dependency duplication escape.
    edits:
      - {line: 359, old: 'in RELATIONS', new: 'in RELATIONS[:2]'}
      - {line: 361, old: 'len(set(ks)) != len(ks)', new: '(field == "derives_from" and len(set(ks)) != len(ks))'}
  listed: new
  scope: diff

# G23
- location: F:365
  trigger_condition: A valid intent constraint has type mandate.
  guard_snippet: |
    assert ok("INT-004","constraint",constraint_type="mandate")
  potential_consequence: One of the three legal constraint types becomes unusable.
  gap_shape: regression-gap
  consumer: F:855 valid_shape, I:533 structural
  evidence:
    test: F:2195-2196 exercises default, missing and invalid types. The base project uses limit. I:92 also permits mandate.
    edits:
      - {line: 365, old: ', "mandate"', new: ''}
  listed: new
  scope: diff

# G24
- location: F:413,422
  trigger_condition: A superseded revision lacks promotion history, or an invalid state exists in the second auxiliary project.
  guard_snippet: |
    # Extend case_fixture_check inside its authorized negative fixtures.
    # Check an unpromoted state marked superseded.
    # Separately create two bare projects and put an unpromoted
    # current state in the second.
    assert refuses("no change line promoted it",superseded_by_hand)
    assert refuses("no change line promoted it",second_project_by_hand)
  potential_consequence: Impossible fixture histories pass the closing check.
  gap_shape: broken-verification-gap
  consumer: F:3695 run
  evidence:
    test: F:2278-2282 injects an unpromoted current revision into the primary project and one auxiliary project. Both mutations passed. I ran both additional negative fixtures.
    edits:
      - {line: 413, old: '("current", "superseded")', new: '("current",)'}
      - {line: 422, old: 'e.others', new: 'e.others[:1]'}
  listed: new
  scope: diff

# G25
- location: F:3655,3667,3669,3675
  trigger_condition: A case writes a change field, deletes a store row, assigns a state field through tuple unpacking or pops a log entry.
  guard_snippet: |
    # Run hand_set against a synthetic in-memory case section.
    for statement in ("c.promoted.append(t)", "del e.store[k]",
                      "x.origin, y = a, b", "e.log.pop()"):
        assert "case_probe" in detected_writers(statement)
  potential_consequence: The source scanner silently stops recognizing entire categories of forbidden writes.
  gap_shape: broken-verification-gap
  consumer: F:3682-3684 case_no_state_is_written_by_hand
  evidence:
    test: F:3684 compares the detected names with HAND_SET. The four present exceptions do not exercise these scanner branches. I supplied each synthetic function through an in-memory file reader and reset the scanner cache between probes.
    edits:
      - {line: 3655, old: '"change", ', new: ''}
      - {line: 3667, old: ', ast.Delete', new: ''}
      - {line: 3669, old: 'target.elts if isinstance(target, ast.Tuple) else [target]', new: '[target]'}
      - {line: 3675, old: 'f.attr in _MUTATORS', new: 'f.attr in ("append", "clear", "update")'}
  listed: new
  scope: diff
```

### Attention, records and findings

```yaml
# G26
- location: F:710
  trigger_condition: The same attention entry is put twice on one change line.
  guard_snippet: |
    dissent(e,R("INT-001"))
    _,q = e.attend(R("INT-001"))
    x = N["entry"](q["dispute"])
    c = e.line()
    N["put"](c,x)
    N["put"](c,x)
    assert c.attention == [x]
  potential_consequence: Duplicate versions of an ATT entry accumulate within a single change line.
  gap_shape: regression-gap
  consumer: I:1280 raise_entry
  evidence:
    test: F:3610-3618 tests updating an entry on a later line. It does not exercise I5 upsert twice on one line.
    edits:
      - {line: 710, old: 'c.attention[:] = [v for v in c.attention if v.id != q.id] + [q]', new: 'c.attention.append(q)'}
  listed: new
  scope: diff

# G27
- location: F:847
  trigger_condition: A consumer changes an entry obtained through entries().
  guard_snippet: |
    dissent(e,R("INT-002"))
    _,q = e.attend(R("INT-002"))
    N["entries"]()[0].options.clear()
    assert N["entry"](q["dispute"]).options == ["accept","reject","defer"]
  potential_consequence: A caller mutates the stored attention history through a returned list element.
  gap_shape: broken-verification-gap
  consumer: I:1274 raise_entry, I:1282-1283 waiting
  evidence:
    test: F:2302-2306 tests copy isolation for entry(id). F:3618 reads entries() without mutating its result. I:249 requires copies from both primitives.
    edits:
      - {line: 847, old: 'copy.deepcopy(q)', new: 'q'}
  listed: new
  scope: diff

# G28
- location: F:749
  trigger_condition: A run finding identifies the submission itself.
  guard_snippet: |
    lib = "src/a/lib.rs"
    s = e.submit({lib:"h1"},tests=verifies(lib,"PRD-001"),
                 ci_evidence=False,expect="reject")
    f = next(f for f in e.log[-1].checks[-1].findings
             if f.detail == "inactive assertions")
    assert f.subjects == [N["subject"]("submission",s.work_id,s.change_id)]
  potential_consequence: A finding loses the evaluating CHG ID required to distinguish submission attempts.
  gap_shape: regression-gap
  consumer: I:816 run, I:918 check_submission
  evidence:
    test: F:3536-3550 checks several subject types and separately checks s.change_id. It never checks the revision field of a submission subject.
    edits:
      - {line: 749, old: 'x.change_id', new: 'None'}
  listed: new
  scope: diff

# G29
- location: F:765
  trigger_condition: A finding names a different revision of the same item.
  guard_snippet: |
    x = V("INT-001")
    f = N["finding"]("graph",[N["subject"]("item",x.id,1)],"block","test")
    t = e.change(x.id,"new")
    assert N["names"](f,x)
    assert not N["names"](f,N["state"](t))
  potential_consequence: Findings can be attributed to the wrong revision, affecting guard and submission relevance.
  gap_shape: broken-verification-gap
  consumer: I:632 guards, I:876 submission_findings
  evidence:
    test: F:3533-3534 checks the same revision and a different ID. Comparing ID alone passes those assertions.
    edits:
      - {line: 765, old: 'ns["subject"]("item", x.id, x.revision) in f.subjects', new: 'any(u.ref == x.id for u in f.subjects)'}
  listed: new
  scope: diff

# G30
- location: F:943
  trigger_condition: A decision record concerns two items and only its second item is relevant to an existing derivation.
  guard_snippet: |
    u,x = derived_scenario(e,["INT-001","INT-002"])
    e.record("PDR-001",["PRD-001","INT-002"],"both")
    assert not N["cascade"](x)
  potential_consequence: A decision about a recorded source fails to end inherited approval.
  gap_shape: regression-gap
  consumer: F:679-681 record_ids, I:1186 cascade
  evidence:
    test: F:3352-3359 checks several records with one about ID each. F:1840-1848 also uses singleton about lists.
    edits:
      - {line: 943, old: 'list(about)', new: 'list(about[:1])'}
  listed: new
  scope: diff
```

### Promotion and attendance

```yaml
# G31
- location: F:952
  trigger_condition: A generated design revision has an earlier review whose basis has since changed.
  guard_snippet: |
    i = e.item("SYS-005","system_requirement",["PRD-001"],
               "The system shall export nightly.")
    u,_ = e.generate("agent","system",[R("PRD-001")],[i],reason="new")
    t = u.outputs[0]
    x = N["state"](t)
    e.review(t)
    e.change("PRD-001","The system shall store contacts daily.")
    assert N["latest_review"](x) is None
    e.promote(t,accept=True)
    assert N["latest_review"](x) is not None
  potential_consequence: The helper skips the replacement review because a historical review exists. I9 approved then refuses an otherwise promotable design revision.
  gap_shape: regression-gap
  consumer: F:954-957 Engine.promote
  evidence:
    test: F:3005-3031 verifies review invalidation. F:2905-2909 promotes a revision with an existing valid review. No case combines invalidation with subsequent promotion.
    edits:
      - {line: 952, old: 'ns["latest_review"](x) is None', new: 'not any(r.target == t for r in ns["history"]("reviews"))'}
  listed: new
  scope: diff

# G32
- location: F:953
  trigger_condition: A ready import candidate is passed to promote without an explicit accept.
  guard_snippet: |
    u,_ = e.generate("import",None,[],[e.item("INT-004","capability")],
                     reason="scan",summary=scan(e,1),evidence=evidence(e,"INT-004"))
    try:
        e.promote(u.outputs[0])
    except AssertionError as err:
        assert "no accept covers it" in str(err)
    else:
        assert False
  potential_consequence: The helper silently supplies human authorization that the case did not request.
  gap_shape: regression-gap
  consumer: F:954-957 Engine.promote
  evidence:
    test: F:1670, F:3211-3215 and F:3443 explicitly accept imports. F:2261 tests missing acceptance on a stale derivation.
    edits:
      - {line: 953, old: 'if accept else', new: 'if accept or x.origin == "import" else'}
  listed: new
  scope: diff

# G33
- location: F:971
  trigger_condition: The graph contains a missing-relative finding unrelated to the current revision being attended.
  guard_snippet: |
    e.change("INT-001","gone",removed=True)
    c,_ = e.attend(R("INT-002"))
    assert not [q for q in c.requests if q.kind=="repair"]
  potential_consequence: An unrelated current item receives a repair request for another item's structural defect.
  gap_shape: regression-gap
  consumer: I:1398-1404 continue_work
  evidence:
    test: F:3595-3607 checks round requests in a clean graph. F:3610-3618 introduces a missing parent on the revision being attended.
    edits:
      - {line: 971, old: 'if ns["names"](f, x)', new: ''}
  listed: new
  scope: diff

# G34
- location: F:994
  trigger_condition: A single write supplies two independently promotable items in descending ID order.
  guard_snippet: |
    e.write(e.item("INT-005","capability"),e.item("INT-004","capability"))
    c = e.log[-1]
    assert c.promoted == [R("INT-004"),R("INT-005")]
    assert len(c.decisions) == 1
  potential_consequence: Promotion order follows the caller's input order instead of I9's deterministic ordering.
  gap_shape: regression-gap
  consumer: F:995-999 Engine.write, I:1435-1438 promotion order
  evidence:
    test: F:1093-1106 constructs the base through a multi-item write but does not assert the promotion sequence. The existing cases all passed when the sort was removed.
    edits:
      - {line: 994, old: 'sorted(pool, key=lambda x: (x.id, -int(x.approved_by[4:])))', new: 'list(pool)'}
  listed: new
  scope: diff
```

### Submission primitives and accepted code

```yaml
# G35
- location: F:786
  trigger_condition: A Rust file is outside every component's owned paths.
  guard_snippet: |
    assert N["bound_path"]("src/a/lib.rs")
    assert not N["bound_path"]("lib/z.rs")
    s = e.submit({"lib/z.rs":"h1"},expect="reject")
    assert not s.ci_evidence
  potential_consequence: The developer helper fabricates assertion-preservation evidence for code outside the configured Rust binding.
  gap_shape: broken-verification-gap
  consumer: F:1068-1069 Engine.submit
  evidence:
    test: F:2248 and F:3544 reject unowned artifacts on ownership grounds. They never check whether the same file incorrectly triggers bound-code evidence.
    edits:
      - {line: 786, old: 'p.endswith(".rs") and bool(ns["owners"](p, live_graph()))', new: 'p.endswith(".rs")'}
  listed: new
  scope: diff

# G36
- location: F:806
  trigger_condition: A deleted declaration's former path is subsequently reassigned to a component with its own declaration. A later submission triggers replay.
  guard_snippet: |
    old,lib,b = "src/a/old.rs","src/a/lib.rs","src/b/b.rs"
    sig = N["sig"]("a::run",old,"pub fn run()",["SYS-003"])
    peer = N["sig"]("b::run",b,"pub fn run()",["UX-001"])
    e.submit({old:"h1",lib:"h1",b:"h1"},tests=verifies(lib,"PRD-001"),
             declared=[sig,peer])
    e.submit({old:None},declared=[])
    assert e.code.declared == [peer]
    e.change("SYS-002","narrower",owns=[lib,"src/a/tests"])
    e.change("SYS-004","wider",owns=["src/b",old])
    e.submit({lib:"h2"})
    assert e.code.declared == [peer]
  potential_consequence: Replaying the historical deletion under today's ownership erases the new owner's unrelated declaration.
  gap_shape: regression-gap
  consumer: F:814-816 accepted, I:831-836 merge
  evidence:
    test: F:3586-3592 checks deletion without declaration history or reassignment. F:2747-2765 changes declaration contents under stable ownership. I:273 requires the submission horizon.
    edits:
      - {line: 806, old: 'e.horizon.get(id(s)) or live_graph()', new: 'live_graph()'}
  listed: new
  scope: diff

# G37
- location: F:859
  trigger_condition: Two extracted signatures differ only in repeated formatting whitespace.
  guard_snippet: |
    ds = [N["extracted_sig"]("a::f","src/a/lib.rs",s)
          for s in ("pub fn f()","pub   fn f()")]
    assert N["normalized"](ds[:1]) == N["normalized"](ds[1:])
  potential_consequence: Formatting alone produces a signature mismatch, contrary to the I7 normalization contract.
  gap_shape: regression-gap
  consumer: I:860-862 signatures
  evidence:
    test: F:2761-2763 and F:2780-2782 change signature semantics or identity. They never compare formatting-equivalent signatures.
    edits:
      - {line: 859, old: '" ".join(x.sig.split())', new: 'x.sig'}
  listed: new
  scope: diff

# G38
- location: F:1056
  trigger_condition: A submission supplies different assertion positions under the same path and content hash.
  guard_snippet: |
    lib = "src/a/lib.rs"
    e.submit({lib:"h1"},tests=verifies(lib,"PRD-001"),
             asserts={lib:[(1,"PRD-001")]})
    try:
        e.submit({lib:"h1"},asserts={lib:[(2,"PRD-001")]})
    except AssertionError as err:
        assert "two contents" in str(err)
    else:
        assert False
  potential_consequence: The fixture accepts contradictory descriptions of immutable bytes and silently retains the earlier content.
  gap_shape: regression-gap
  consumer: F:789 held, F:804-805 overlay
  evidence:
    test: F:2761-2765 correctly changes the hash alongside changed declarations and assertions. No case verifies rejection of the contradictory input that the rebuilt helper prevents.
    edits:
      - {line: 1056, old: 'held == mine or not given', new: 'True'}
  listed: new
  scope: diff

# G39
- location: F:1059
  trigger_condition: A developer removes a declaration while the defining file still contains the public signature.
  guard_snippet: |
    lib = "src/a/lib.rs"
    sig = N["sig"]("a::run",lib,"pub fn run()",["SYS-003"])
    e.submit({lib:"h1"},tests=verifies(lib,"PRD-001"),declared=[sig])
    s = e.submit({lib:"h2"},declared=[],expect="reject")
    assert [z.path for z in s.extracted] == ["a::run"]
  potential_consequence: The helper reports declarations as independently extracted signatures. The engine still rejects this submission through its own extraction, masking the faulty developer report.
  gap_shape: broken-verification-gap
  consumer: I:855-862 signatures
  evidence:
    test: F:2231-2250 checks rejection diagnostics. F:3536-3550 checks finding subjects. Neither asserts what independent extraction reported when declarations disagree with file contents.
    edits:
      - {line: 1059, old: 'ns["extract"](b) or []', new: '[ns["extracted_sig"](d.path, d.artifact, d.sig) for d in b.declared]'}
  listed: new
  scope: diff
```

## 5. Defect encountered during verification

This reproduces **without any mutation**.

```yaml
# G40
- location: F:784-786,806-816
  trigger_condition: A declared Rust artifact is deleted, its former owner subsequently stops owning the path, and another accepted submission causes accepted code to be folded again.
  guard_snippet: |
    old,lib = "src/a/old.rs","src/a/lib.rs"
    sig = N["sig"]("a::run",old,"pub fn run()",["SYS-003"])
    e.submit({old:"h1",lib:"h1"},tests=verifies(lib,"PRD-001"),declared=[sig])
    e.submit({old:None},declared=[])
    assert not e.code.declared
    e.change("SYS-002","narrower",owns=[lib,"src/a/tests"])
    s = e.submit({lib:"h2"})
    assert s.verdict == "accept"
    assert not e.code.declared
    assert N["extract"](e.code) == []
  potential_consequence: A deleted public signature reappears in accepted code. There is no defining artifact and extraction finds no signatures. The closing check accepts the inconsistent snapshot.
  gap_shape: other
  consumer: F:814-816 accepted, I:825-836 replacements and merge
  evidence:
    test: F:3586-3592 verifies a deletion immediately, under unchanged ownership. The historical graph supplied to merge at F:806 is insufficient because replacements calls bound_path at I:826, and F:786 consults the current live graph.
    observed:
      verdict: accept
      declaration: "a::run"
      defining_artifact: "src/a/old.rs"
      accepted_artifacts: ["src/a/lib.rs","src/a/tests/lib.rs"]
      extracted: []
      lawful: passed
    edits: []
  listed: new
  scope: diff
```

The previous review listed declarations without defining artifacts in manually constructed fixtures. G40 reaches that inconsistency through the rebuilt helpers and accepted submissions alone. The replay mechanism is new.

## 6. Assessment

The most consequential result is G40. The harness's central premise is that exercising the canon's functions produces trustworthy fixtures. This example demonstrates a remaining failure of that premise.

My recommendation is to make the distinguishing cases above executable before another broad mutation pass. I would also add an independent accepted-code replay check covering deletion, changes of ownership and declaration replacement. The current self-checks provide limited protection against the harness and the engine deriving the same incorrect conclusion from shared primitives.

Two surviving harness mutations were excluded from the findings because I could not demonstrate a consequential difference on a reachable input. The existing exception tables and previously listed issues remain outside the new findings.

**No fixes applied. No repository files created, modified or deleted.**

