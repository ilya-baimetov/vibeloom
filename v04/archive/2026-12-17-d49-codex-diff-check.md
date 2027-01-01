# Codex diff check of D49 (raw output)

Base f5e9664 · head 535dbf5 · subject: the diff of v04/vibeloom-methodology.md, v04/vibeloom-implementation.md and v04/archive/2026-12-17-d48-fixtures.py · model gpt-6.3-astra · reasoning effort xhigh · read-only sandbox · one call per lens · 2026-12-17

Lens files (BMad review skill, given verbatim): edge-case-hunter `references/lens-edge-case-hunter.md`; verification-gap `references/lens-verification-gap.md`.

Each section below is that lens's output, unedited.

---

## Lens: Edge-case hunter

```json
[
  {
    "location": "v04/vibeloom-implementation.md:945-948",
    "trigger_condition": "D49 §3 says recorded sources exclude every item the generation writes.",
    "guard_snippet": "basis(set(relatives(i)) - own,g) reintroduces a rewritten epic through an unchanged flow.",
    "potential_consequence": "Promoting the epic ends the story's inherited approval despite an unchanged generation slice.",
    "kind": "claim",
    "confidence": "high",
    "listed": "d49-report §3 choice 3",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:964-966",
    "trigger_condition": "An agreeing review replaces dissent without changing an outstanding alternative request's basis.",
    "guard_snippet": "if q.detail == 'reviewed alternative': return unresolved(latest_review(x),'dispute')",
    "potential_consequence": "The request remains outstanding while the only generation that can answer it aborts.",
    "listed": "d48-codex-analysis §6 defect 32",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:964-966",
    "trigger_condition": "A human overrules dissent and a subsequent round names the same revision.",
    "guard_snippet": "require(unresolved(r,'dispute'))",
    "potential_consequence": "The agent generates another alternative against dissent already resolved by a human.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-methodology.md:267",
    "trigger_condition": "A delegated plan newly covers an out-of-slice story whose epic was removed.",
    "guard_snippet": "if replan: relevant |= basis(planned(g,a,before) ^ planned(g,b,after),g)",
    "potential_consequence": "The submission passes despite an existing violation naming a story it affects.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:141-146",
    "trigger_condition": "An assertion lacks its target ID, producing the null target specified by I5.",
    "guard_snippet": "target_part = '' if z.target is None else z.target",
    "potential_consequence": "Subject construction fails or implementations encode different keys for the same missing target.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:91-92",
    "trigger_condition": "A component has empty required owns and depends_on arrays.",
    "guard_snippet": "if i.kind == 'component': yaml.update(owns=i.owns, depends_on=i.depends_on)",
    "potential_consequence": "I4's default omission can produce a component missing fields I3 requires.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:211-215",
    "trigger_condition": "A response separates two sentences with a tab, as in 'shall stop.\\tRestart.'",
    "guard_snippet": "Reject [.!?](?=\\s) inside phrases and responses.",
    "potential_consequence": "Two sentences pass the single-statement EARS check.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:166-168",
    "trigger_condition": "An EARS field contains a carriage return, Unicode line separator or paragraph separator.",
    "guard_snippet": "if len(text.splitlines()) != 1: return None",
    "potential_consequence": "The harness accepts multiline requirements and can apply invalid system-wide bindings.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:985-990",
    "trigger_condition": "D49 §2 defect 10 says a case pins the new EARS exclusions.",
    "guard_snippet": "Removing both the entity !? exclusion and the newline exclusion leaves all 65 cases passing.",
    "potential_consequence": "Both EARS regressions can return without failing a case.",
    "kind": "claim",
    "confidence": "high",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:117-119",
    "trigger_condition": "The previous array default supplied an iterable when runner_outcomes was omitted.",
    "guard_snippet": "default = list if is_list and (name == 'item' or not optional or field == 'runner_outcomes') else None",
    "potential_consequence": "I7 run raises TypeError before recording missing runner evidence.",
    "kind": "deletion",
    "confidence": "high",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:296-304",
    "trigger_condition": "An accepted plan resides under a component's owned path prefix.",
    "guard_snippet": "{v.ref for v in a.artifacts if v.role != 'plan' and inside(v.ref,owned)}",
    "potential_consequence": "A plan-only edit invalidates handoffs and inherited approvals contrary to M2.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:619-639",
    "trigger_condition": "The dependent story precedes its rewritten flow in the generation's output order.",
    "guard_snippet": "Repeat written_together with [story,flow] and assert cascade(s) only after promoting u.outputs[1].",
    "potential_consequence": "Checking only the first co-written output passes every case.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:842-849",
    "trigger_condition": "A secondary governing root changes meaning without appearing among the draft's relatives.",
    "guard_snippet": "e.change('INT-001','changed meaning'); assert not e.ns['cascade'](x)",
    "potential_consequence": "Replacing the entire generation-slice comparison with a trigger-only currency check passes every case.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:957-968",
    "trigger_condition": "An import derives from a pending root that already has a live base.",
    "guard_snippet": "assert root in x.sources.items and not e.ns['import_ready'](x)",
    "potential_consequence": "Using setdefault in revision_basis passes every case and prematurely releases the candidate.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:918-930",
    "trigger_condition": "Only the second of multiple import parents changes meaning after drafting.",
    "guard_snippet": "e.change('DOM-001','changed term'); assert not e.ns['import_ready'](b)",
    "potential_consequence": "Checking only the first parent passes every case and admits stale candidates.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:933-943",
    "trigger_condition": "A successful import supplies distinct evidence for each candidate.",
    "guard_snippet": "assert all(e.ns['state'](k).imported == ev[k.id] for k in u.outputs)",
    "potential_consequence": "Discarding every candidate's import evidence during creation passes every case.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:888-903",
    "trigger_condition": "An admitted revision explicitly departs from a readable default constraint.",
    "guard_snippet": "assert default_id in ids(e.ns['state'](u.outputs[0]).sources.items)",
    "potential_consequence": "Omitting departures specifically from revision_basis passes every case.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1126-1137",
    "trigger_condition": "Only the author's model or only the author's family differs from the generation.",
    "guard_snippet": "Test model_ref('astra','gemini') and model_ref('neon','gpt') separately, asserting not lineage(x).",
    "potential_consequence": "Comparing either author field alone passes every case.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1235-1254",
    "trigger_condition": "The latest review contains a gap, independently of whether it agrees.",
    "guard_snippet": "For agrees in (True,False), append a review with gap and assert refused(...) == agrees.",
    "potential_consequence": "Either admitting agreement with gaps or refusing dissent with gaps passes every case.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1235-1254",
    "trigger_condition": "A newer agreeing review supersedes an earlier dissent on identical inputs.",
    "guard_snippet": "Append agreement for u.outputs[0] on the same basis and assert refused(e,'round','intent',[u.outputs[0]]).",
    "potential_consequence": "Searching backward for any current dissent passes every case.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1257-1274",
    "trigger_condition": "A failed or timed-out draft retains otherwise complete handoff fields.",
    "guard_snippet": "Add draft(False,'astra','gpt',[],{},None,None,'goal',['why'],['inv']) to the refused drafts.",
    "potential_consequence": "Removing the handoff's z.ok check passes every case and publishes failed work.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1272-1274",
    "trigger_condition": "A complete handoff draft's goal, reasons or invariants are lost during construction.",
    "guard_snippet": "assert (h.goal,h.reasons,h.invariants) == ('goal',['why'],['inv'])",
    "potential_consequence": "Publishing a handoff with empty reasons and invariants passes every case.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1440-1442",
    "trigger_condition": "Overlapping operator patterns generate identical replacements at the same source position.",
    "guard_snippet": "Deduplicate sweep outputs by (line_number,changed_line) before execution and counting.",
    "potential_consequence": "The sweep counts 378 edits while exercising only 369 distinct modified texts.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1470-1477",
    "trigger_condition": "A named replacement matches once but produces syntactically invalid pseudo-code.",
    "guard_snippet": "if verdict is None: report_invalid(label); survivors += 1",
    "potential_consequence": "The report credits a case failure although no case ran, and exits successfully.",
    "listed": "new",
    "scope": "diff"
  }
]
```

Total findings: 24  
New: 22  
Scope diff: 24

---

## Lens: Verification gap

[
  {
    "location": "v04/vibeloom-implementation.md:1182",
    "trigger_condition": "A revision depends on a component or external system rewritten in the same generation.",
    "guard_snippet": "Derive a rewritten external system and a component depending on it from PRD-002. Assert cascade(component) is false while the external system is pending.",
    "potential_consequence": "Restricting the in-force check to derives_from lets the component inherit approval before its rewritten dependency is current. All 65 cases pass this edit.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:1219, approved",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:619–639 exercises a co-written parent. Lines 515–528 exercise a dependency that the generation leaves untouched.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:981–983",
    "trigger_condition": "A story relates to two rewritten flows, one appearing after the story in draft order.",
    "guard_snippet": "Generate [flow_a, story, flow_b]. Assert neither flow is in story.sources, cascade(story) remains false after promoting flow_a, and becomes true after promoting flow_b.",
    "potential_consequence": "Checking only the first relative or earlier outputs grants approval prematurely. Computing own from outputs accumulated so far instead records the later flow's old revision and prevents approval after promotion. All three edits pass.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:1182–1187, cascade",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:621–639 always puts the sole co-written relative first. Neither NAMED edit at lines 1371–1376 distinguishes these regressions.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:1163",
    "trigger_condition": "Several editorial revisions follow a co-written revision, or an editorial revision follows a substantive rewrite.",
    "guard_snippet": "Extend written_together with successive editorial, editorial, substantive and editorial changes after promotion. Assert cascade(story) yields [True, True, False, False].",
    "potential_consequence": "Checking only the latest revision's editorial flag resurrects approval after a substantive rewrite. Checking just one editorial hop loses valid approval. Both edits pass all cases.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:1182, cascade",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:634–639 stops immediately after the substantive change. Lines 1018–1035 check individual editorial classifications.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:1171–1172",
    "trigger_condition": "An import candidate has both a co-imported parent and a live parent, and either changes after readiness.",
    "guard_snippet": "Repeat case_import_candidate_waits_for_its_earlier_parent with independent changes to SYS-005 and DOM-001 after promoting SYS-005. Assert import_ready(b) becomes false in each run.",
    "potential_consequence": "Checking only the first parent, or accepting any current revision of a co-imported parent, permits a candidate based on an obsolete parent. Both edits pass all cases.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:1200–1201, holds",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:918–930 stops at initial readiness. Lines 699–713 change the only parent of a different candidate.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:938–948",
    "trigger_condition": "A multi-root derivation relates its output only to the trigger.",
    "guard_snippet": "Extend case_roots_keep_their_order with assertions that u.inputs contains both roots, x.sources contains only INT-002, and changing INT-001 ends cascade(x).",
    "potential_consequence": "Dropping secondary roots from generation_basis preserves approval after a governing input changes. Adding every root to revision_basis misstates the individual revision's sources. Both edits pass.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:1186–1187, cascade",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:842–849 checks root order, the trigger's decision and initial approval. Lines 1210–1220 exercise source isolation with one root.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:1185",
    "trigger_condition": "An editorial replacement of the derivation trigger carries a fresh human accept.",
    "guard_snippet": "Promote an editorial change to INT-001, assign its new state DEC-002, and assert the pending scenario still inherits DEC-001.",
    "potential_consequence": "Comparing x.approved_by against the current trigger's decision instead of the generating trigger's decision revokes valid inherited approval. All cases pass that substitution.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:1219, approved",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:387 always copies the old decision into the replacement. Lines 508–512 change an additional parent.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:943",
    "trigger_condition": "A non-removal derivation has a system-design descendant in its generation slice outside the output's own sources.",
    "guard_snippet": "Derive an epic from PRD-001. Assert SYS-004 is in u.inputs and absent from x.sources. Independently change SYS-004, its code hash and its decision records, asserting loss of cascade each time.",
    "potential_consequence": "Omitting design descendants from non-handoff generations, omitting slice records or code, or comparing the slice only for removals preserves stale approval. Each edit passes.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:1186, cascade",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:800–824 exercises revision-specific records and code. Lines 827–839 exercise handoff descendants. Only case_drafted_removal_inherits kills the NAMED slice-comparison deletion at lines 1365–1367.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:946–948",
    "trigger_condition": "An agent writes a child of a pending root that already has a live base.",
    "guard_snippet": "Create pending INT-001@2 over INT-001@1, then generate an agent scenario from that pending root. Assert x.sources.items == [rev(e, 'INT-001', 2)].",
    "potential_consequence": "Projecting only roots absent from the live graph records the old parent. Restricting source projection to imports has the same effect. Both edits pass.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:983, generate",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:957–968 checks the pending root in generation inputs while revising that root itself. Only lines 993–1003 kill the NAMED source-projection deletion, using a pending import root with no live base.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:983",
    "trigger_condition": "Repair, upward and round tasks successfully rewrite an item.",
    "guard_snippet": "For each task, rewrite PRD-001 with INT-001 as its sole parent. Assert the resulting revision's sources.items equals [rev(e, 'INT-001')].",
    "potential_consequence": "Using the entire generation slice as sources for these three task types passes all cases. The resulting trace attributes unrelated requirements and design items to the revision.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:267 is unrelated to storage. The concrete trace consumer is v04/vibeloom-implementation.md:1463, reconcile_pass assembling c.items.",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:888–903 checks failed and successful outcomes for these tasks without inspecting successful revision sources.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:948",
    "trigger_condition": "A product revision explicitly departs from an intent default.",
    "guard_snippet": "Add default INT-004 and derive PRD-003 from INT-001 with departs_from=['INT-004']. Assert x.sources.items contains exactly INT-001 and INT-004.",
    "potential_consequence": "Omitting departures from revision_basis loses the recorded default even though the generation slice still contains it. All 65 cases pass this edit.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:983, generate",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:892 tests an invalid departure. Lines 785–797 cover separates. Repository-wide searches found no successful departure case in another executable harness.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:948",
    "trigger_condition": "A revision records multiple source refs.",
    "guard_snippet": "In case_each_revision_has_its_own_inputs, compare the raw sources.items arrays against ordered item_rev values, including revision numbers.",
    "potential_consequence": "Reversing each revision's recorded source array passes all cases because recomputation repeats the reversal. The persisted snapshot violates I3 ordering.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:129, snapshot record contract",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:437–438 sorts IDs before comparison. Lines 1217–1218 check exact source membership through that helper.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:1347",
    "trigger_condition": "Reconcile ingests a human item edit.",
    "guard_snippet": "Supply edits returning [(None, edited_item)], invoke reconcile(set(), 'intent', None, [], [], []), and assert the new pending state's sources is None.",
    "potential_consequence": "Restoring the previous empty-list argument creates human revisions with the obsolete source representation. All cases pass that reversion.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:1463, reconcile_pass recording item states",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:372–373 constructs human states independently. The actual reconcile ingestion path is executable with the existing pass stub at line 217 and a supplied edits primitive.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:1005",
    "trigger_condition": "A rootless import proposes a trust boundary separating an unread live container.",
    "guard_snippet": "Import a new NFR under INT-003 followed by a trust boundary under that NFR separating SYS-001. Assert unread(e,u,p,'SYS-001'), u.outcome == 'failed' and u.outputs == [].",
    "potential_consequence": "Omitting separates specifically from the admission check admits both candidates. The NAMED global relatives edit still fails a different assertion, concealing this gap.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:979–985, generate",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:785–797 checks the source snapshot of an allowed separation. Lines 588–596 reject an unread dependency. The admission-only separation edit passes all cases.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:1005",
    "trigger_condition": "A repair, round or upward proposal names an existing but unread parent.",
    "guard_snippet": "Extend the task-specific admission case with a PRD-001 rewrite adding live INT-002. Verify INT-002 is unread and each task refuses the batch.",
    "potential_consequence": "Allowing these tasks to read every live ID still rejects the nonexistent ID in the current negative test. A repair using the unseen capability succeeds under that edit.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:979, generate",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:890–903 uses INT-099, which does not exist. Lines 874–885 exercise an existing unread parent only for derive and import. Expanding read to g.keys() for the other three tasks passes all cases.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:965",
    "trigger_condition": "Both supplied round roots have current dissenting reviews.",
    "guard_snippet": "Give both roots in case_round_answers_one_dissent independent dissenting reviews and assert refused(e, 'round', 'intent', [a,b]).",
    "potential_consequence": "Replacing the cardinality check with a requirement that all supplied roots dissent admits an ambiguous round. The existing two-root case still refuses it because its second review agrees.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:425, pack_for selecting one review",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:1243–1248 combines two roots with mixed review outcomes. The all-dissent admission edit passes all 65 cases.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:965–966",
    "trigger_condition": "An agreeing review follows dissent on the same revision and unchanged basis.",
    "guard_snippet": "Append dissent followed by agreement for the same root and basis. Assert refused(e, 'round', 'intent', [root]).",
    "potential_consequence": "Looking up the first current review or the latest dissent permits a round after agreement. The pack can then identify the agreeing review. Both admission edits pass.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:968–969, round pack and draft dispatch",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:975–982 gives the same root two dissents. Lines 1243–1248 place the agreeing review on another root.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:966",
    "trigger_condition": "A current revision's review includes a gap, with or without dissent.",
    "guard_snippet": "On a current root, assert agreement with a nonblank gap refuses a round, then assert dissent with that gap admits a round carrying the dissent's key.",
    "potential_consequence": "Treating a gap as sufficient for a round, refusing every review with a gap, or restricting rounds to pending revisions passes the existing suite.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:968–969, generate dispatching the author",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:761–769, 971–982 and 1235–1254 use pending round subjects and reviews without gaps. I3 separates gap from agreement at v04/vibeloom-implementation.md:121.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:952",
    "trigger_condition": "A handoff supplies an explicitly empty invariants array or several valid reasons and invariants.",
    "guard_snippet": "Add invariants=[] with otherwise valid fields to the refusal table. Use two distinct reasons and invariants in the successful case, asserting the exact stored goal and arrays.",
    "potential_consequence": "Accepting empty invariants, limiting either list to one element, and swapping reasons with invariants in the handoff constructor all pass.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:974–976, handoff construction and append_work",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:1263–1266 tests empty reasons, blank elements and absent invariants. Lines 1272–1274 check only outcome and work ID for a successful singleton draft.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/vibeloom-implementation.md:972",
    "trigger_condition": "The draft primitive reports failure while returning otherwise complete handoff fields.",
    "guard_snippet": "Queue draft_result(False, 'astra', 'gpt', [], {}, None, None, 'goal', ['why'], ['inv']). Assert failed outcome, no work ID and empty e.work.",
    "potential_consequence": "Dropping z.ok from the handoff branch publishes a failed attempt as delegated work. All cases pass the edit.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:976–978, append_work and match_answers",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:1261–1273 sets ok=True even for every malformed draft. Engine.result at line 398 also always supplies True.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:168–192",
    "trigger_condition": "An EARS entity contains ! or ?, or a lexical field contains an internal newline.",
    "guard_snippet": "Add a case asserting _ears returns None for 'Who? The system shall stop.', 'Go! The system shall stop.' and internal newlines in phrase, entity and response. Include a valid compound statement as a positive control.",
    "potential_consequence": "Reverting both D49 lexical exclusions in the executable parser passes all 65 cases. A malformed system requirement can enter the binding set.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/archive/2026-12-17-d48-fixtures.py:318–320, system_subject",
    "evidence": "Repository-wide search found _ears called only through system_subject. v04/archive/2026-12-17-d48-fixtures.py:985–990 and 1077–1085 use well-formed examples. The case claimed for defect 10 in d49-report §2 does not exercise the exclusions.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:168",
    "trigger_condition": "A response contains a carriage-return line break between sentences.",
    "guard_snippet": "Assert _ears('The system shall stop.\\rStart again.') is None and system_subject returns false for that requirement.",
    "potential_consequence": "The parser checks LF alone. I reproduced the result ('the system', False) for this two-sentence response, contrary to the line-break exclusion at v04/vibeloom-implementation.md:211.",
    "gap_shape": "other",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:299–308",
    "trigger_condition": "Only the content hash of a plan under an owned prefix changes.",
    "guard_snippet": "Put a plan at src/b/plan.md, create a handoff of SYS-004 and a derivation depending on SYS-004, then change only the plan hash. Assert slice_current and cascade both remain true.",
    "potential_consequence": "The new content fingerprints include the plan. I reproduced both predicates changing from true to false. M2 at v04/vibeloom-methodology.md:94 explicitly preserves slices across plan edits.",
    "gap_shape": "other",
    "consumer": "v04/vibeloom-implementation.md:355–357, capture",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:1185–1194 checks plan exclusion only through context, which selects its paths separately.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:816",
    "trigger_condition": "An unrelated component's accepted code changes.",
    "guard_snippet": "Replace src/z/lib.rs in case_code_of_a_relative_is_an_input with src/a/lib.rs, owned by SYS-002. Keep the assertion that only src/b/lib.rs enters sources and that changing src/a preserves approval.",
    "potential_consequence": "Collecting paths from every component in the graph passes the existing case and revokes approval for an unrelated component's change. The current negative control has no owner and cannot be valid accepted code under M3.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/archive/2026-12-17-d48-fixtures.py:298, paths_for",
    "evidence": "Lines 815–824 use an unowned path. I changed paths_for to collect ownership prefixes from the entire graph and all 65 cases passed.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:301–304",
    "trigger_condition": "Relevant paths are reached through an assertion link or a test exercising a dependency's code across ownership boundaries.",
    "guard_snippet": "Extend the SYS-004 dependency case with an assertion in src/a/lib.rs linked to PRD-001 and a test in src/a/test.rs exercising src/b/lib.rs. Assert both additional paths enter sources and independent hash changes end cascade.",
    "potential_consequence": "Dropping direct link traversal or exercising-test traversal omits relevant evidence and preserves stale approval. Both edits pass all cases.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:357, capture",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:812–824 uses owned artifacts alone. Lines 1188–1194 exercise links through context. Repository-wide search found no fixture populating e.code.tests.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:310",
    "trigger_condition": "A related component's declaration changes realization targets while its artifact path and hash remain fixed.",
    "guard_snippet": "Add a declaration to src/b/lib.rs in the dependency case, change its realizes list from UX-001 to SYS-003, and assert cascade(x) becomes false.",
    "potential_consequence": "Removing declaration data from fingerprints leaves the old approval intact. All cases pass this edit.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:1187, revision-source comparison",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:454–460 and 477–484 inspect declaration inclusion in packs. Lines 812–824 change only artifact hashes.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:119",
    "trigger_condition": "A submission omits optional runner_outcomes.",
    "guard_snippet": "Construct a submission with omitted runner_outcomes and assert runner_outcomes == [], while omitted runs and declared remain None.",
    "potential_consequence": "The new blanket default for non-item optional arrays contradicts I3 at v04/vibeloom-implementation.md:69. I reproduced TypeError when run iterated the omitted runner_outcomes at line 768. The same submission with [] completed.",
    "gap_shape": "other",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1400–1401",
    "trigger_condition": "A valid replacement handoff claims an outstanding request for a rejected submission.",
    "guard_snippet": "Supply in-memory work, attempts and handoff_for histories, generate a fresh replacement with answer_ids=['REQ-001'], and assert the answer has a valid locator and REQ-001 leaves outstanding(). Remove this excuse once covered.",
    "potential_consequence": "Deleting match_answers leaves the request open. The existing matcher can distinguish the edit with a small submission history. The harness also currently returns None for the handoff answer locator.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:978, generate matching the replacement handoff",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:289–294 locates only reviews and generations, and line 360 supplies empty work. I ran the real matches and match_answers with a rejected submission and replacement. The original closed REQ-001 with a null locator. The excused deletion left it outstanding.",
    "listed": "d49-report §4, excused handoff match_answers edit",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1474",
    "trigger_condition": "A named replacement matches its source exactly once but produces invalid pseudo-code.",
    "guard_snippet": "Exercise mutation_report with a synthetic named edit replacing 'return True' with 'return == True'. Assert a nonzero result and an explicit invalid-edit diagnostic.",
    "potential_consequence": "survives returns None on SyntaxError, which the named loop counts as a killed mutation. I reproduced a successful exit and '1 of 1 named edits fail a case' without a case executing.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/archive/2026-12-17-d48-fixtures.py:1477–1492, mutation summary and exit status",
    "evidence": "Lines 1456–1459 return None on compilation failure. The sweep handles that result explicitly at lines 1480–1482. All 26 current named edits compile, so this defect affects subsequent checks.",
    "listed": "new",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:1085",
    "trigger_condition": "The generation-binding case includes an unscoped product constraint among the required design inputs.",
    "guard_snippet": "Move the assertion requiring unscoped PRD-005 into a known_ case for defect 40. Exercise the intended binding rule with a genuinely applicable scoped constraint.",
    "potential_consequence": "The ordinary case pins a documented defect as correct behavior. Excluding unscoped constraints from generation_basis fails this case alone.",
    "gap_shape": "stale-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:940–943, generation_basis",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:1075 creates PRD-005 without container_layer and line 1085 requires it. Lines 14–16 reserve known_ for listed defects.",
    "listed": "d48-codex-analysis §6 defect 40",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:716–728",
    "trigger_condition": "A rootless import reuses the ID of an item in its read set.",
    "guard_snippet": "Import a conflicting INT-003 constraint with roots=[] and valid scan evidence. Assert refusal and no pending revision, then repeat with fresh INT-004 and assert admission.",
    "potential_consequence": "Conditioning the collision check on nonempty roots passes all cases while disabling it on the paths-only import operation.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:1000–1002, admissible",
    "evidence": "The revised collision test at v04/archive/2026-12-17-d48-fixtures.py:718–727 supplies a governing root in both attempts. It is the only case that kills the named ID-check deletion at lines 1308–1310. I1 at v04/vibeloom-implementation.md:16 exposes paths only.",
    "listed": "d48-codex-analysis §6 defect 26",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:369",
    "trigger_condition": "A competing human change supersedes a live flow while the co-written replacement is still pending.",
    "guard_snippet": "Call written_together, then e.change('USM-003', 'different') before promoting the generated flow. Assert the human ref differs from the generated ref, the generated item remains recoverable, and cascade(story) is false.",
    "potential_consequence": "Restoring old.revision + 1 overwrites the pending flow and makes its unpromoted ref appear current, granting the story inherited approval. All existing cases pass that reversion.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:1162–1163, in_force",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:634–639 promotes before changing the flow. Lines 1140–1145 create competing revisions through create, bypassing Engine.add's repaired allocator.",
    "listed": "d48-codex-analysis §4, harness revision-number fault",
    "scope": "diff"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:354–355",
    "trigger_condition": "A draft supplies a whitespace-only model name and a valid family.",
    "guard_snippet": "Queue an otherwise valid derivation with z.model=' ' and z.family='gpt'. Assert failed outcome, empty outputs and no pending revision.",
    "potential_consequence": "Checking only family in known admits unattributed revisions. All cases pass that edit.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:994, admissible",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:1267 exercises a whitespace-only family. Line 398 supplies a valid model for every item-generation helper call. The current mutation sweep operates on pseudo-code, outside this primitive.",
    "listed": "d48-codex-analysis §4, harness blank-name fault",
    "scope": "diff"
  }
]

Total findings: **32**  
New: **27**  
Scope diff: **32**

