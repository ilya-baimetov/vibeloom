# Codex final review of the v04 canon at f5e9664 (raw output)

Head f5e9664 · model gpt-6.3-astra · reasoning effort xhigh · read-only sandbox · one call per lens · 2026-12-17

Lens files (BMad review skill, given verbatim): adversarial `~/.agents/skills/bmad-review/references/lens-adversarial.md`; edge-case-hunter `~/.agents/skills/bmad-review/references/lens-edge-case-hunter.md`; verification-gap `~/.agents/skills/bmad-review/references/lens-verification-gap.md`; structure `~/.agents/skills/bmad-review/references/lens-structure.md` with `~/.agents/skills/bmad-review/references/editorial-common.md` and `~/.agents/skills/bmad-review/references/structure-models.md`.

Each section below is that lens's output, unedited.

---

## Lens: Adversarial

| location | trigger_condition | guard_snippet | potential_consequence | listed |
|---|---|---|---|---|
| `v04/vibeloom-implementation.md:366–367,1174–1182` | A generation rewrites flow F and story S. F is promoted, then independently rewritten again. `cascade(S)` remains true because exclusion uses F's ID forever. | Exempt only F's original base and the exact sibling output, allowing editorial successors. Require renewed approval for any other head. | A fresh review can promote S under inherited approval despite an unrelated change of meaning to F. | `new` |
| `v04/vibeloom-implementation.md:359–367,1180–1182` | Promoting one system-design output adds it to `design()` when recomputing its sibling's slice. | Compare against the generation's original graph with its own promoted outputs and their justification records accounted for explicitly. | Promotion order determines which sibling retains upstream approval. | d48-report §6, defect 21 |
| `v04/vibeloom-implementation.md:343–353,971–975,1412–1428` | Two drafts share a generation. Only the second relates to B. Changing B invalidates both approvals, but `walk({B})` reaches only the second draft. | Include active generation outputs in propagation whenever their recorded generation inputs are affected. | The first draft loses inherited approval without receiving its required approval entry in that pass. | `new` |
| `v04/vibeloom-implementation.md:406–435,953–960,993–1001` | A story can cite an objective present transitively in its epic's slice but absent from every item section of its pack. | Make the eligible relation targets visible in the pack, or restrict admission to displayed items and permitted import candidates. | An agent can invent a valid ID reference without seeing the obligation it claims to refine. | `new` |
| `v04/vibeloom-implementation.md:1008–1011,1174–1176` | A derived removal claims the trigger as a new parent while reusing the ID of an unrelated live item. Admission and `cascade` both succeed. | For removals require an existing live child whose original parents include the trigger. Reserve fresh IDs separately. | Upstream approval can authorize deletion of an unrelated item. | d47-analysis §3 row 2 |
| `v04/vibeloom-implementation.md:359–361,414–415` | A governing story reaches a component through a domain or UX item. `design()` traverses only system-tier children. | Traverse derivation through intermediate contract tiers, then select the governing roots and reachable system-design items. | A legitimate story handoff can have an empty implementation scope. | d47-analysis §3 row 4 |
| `v04/vibeloom-implementation.md:938–946,971` | An import with `t=None` creates an application container. Its applicable layer-scoped product constraint is absent from `generation.inputs`, even after drafting. | Compute binding inputs against the written items' prospective graph, using each output's actual tier and container layer. | The trace omits a contract obligation governing the imported design. | `new` |
| `v04/vibeloom-implementation.md:994–1005,1157–1167,1188–1196,1429–1434` | Two imported components depend on each other. Both pass admission and parent readiness, but each individual promotion projects a missing dependency. | Support atomic validation and promotion of mutually dependent accepted candidates, or require a realizable staged representation of those links. | A structurally valid final design can remain permanently held. | `new` |
| `v04/vibeloom-implementation.md:429,935,988–1006,1159` | Import admission accepts an intent capability, its product requirement, then another intent item. The pack also lists tiers alphabetically. | Define one tier-rank mapping and use it for pack ordering, import admission and readiness. Require nondecreasing output ranks. | A successful import can violate the prescribed tier order. | `new` |
| `v04/vibeloom-implementation.md:16–17,948–960`; `v04/archive/2026-12-17-d48-fixtures.py:457–463` | The fixture supplies governing roots and scan paths together. Neither documented operation exposes both inputs for an import. | Give `import` an explicit optional ordered `roots[]` parameter and define its mapping to `generate`. | A passing regression case cannot be reproduced through the documented interface. | `new` |
| `v04/vibeloom-methodology.md:415`; `v04/vibeloom-implementation.md:107–108,958–962` | Two imports scan different empty directories and produce identical empty file inventories. Neither generation retains the supplied paths. | Record the requested code and evidence paths alongside the inspected-file inventory, including failed and empty scans. | The trace cannot reconstruct which locations an empty import examined. | `new` |
| `v04/vibeloom-implementation.md:90,111,127,975,988–1005` | A non-import draft supplies an evidence map keyed by its output ID. `create` receives that import evidence unchanged. | Set `imported` only for import candidates. Define the non-import evidence payload as an empty map and require exact candidate keys on imports. | A downward derivation can acquire fabricated import provenance. | `new` |
| `v04/vibeloom-implementation.md:428–435,948–960,1102–1111` | A round answering dissent on B supplies roots `[A,B]`. The pack selects A's review or none, while `matches` accepts an alternative for B. | Require the reviewed revision as the first root and bind the round to the exact outstanding review key before dispatch. | An alternative can satisfy a repair request without receiving the dissent it answers. | `new` |
| `v04/vibeloom-implementation.md:105–106,219,287–289,948–960` | `generate` receives request IDs, but `draft` receives neither the requests nor their details. A realization request can contain a specific gap and human redirect. | Include the applicable request IDs, obligations, review keys and redirects in `# Task` before drafting. | Two requests with identical roots and different required corrections produce indistinguishable author contexts. | `new` |
| `v04/vibeloom-methodology.md:321`; `v04/vibeloom-implementation.md:960–981,1130–1139,1390–1394` | A draft answering a gap times out. The generation has zero outputs, the request remains open, and its round count stays zero. | On a failed gap response, revisit the request's target and raise its keyed gap entry immediately. | Repeated failed responses can continue indefinitely despite M5's immediate escalation rule. | `new` |
| `v04/vibeloom-implementation.md:122,1287–1290` | I3 requires every rejection to redirect. `valid` requires a report rejection to have no redirect. | State that revision rejections require redirects and report decisions carry an empty redirect list. | An agent following I3 literally submits an invalid report rejection and can invalidate the entire decision batch. | `new` |
| `v04/vibeloom-implementation.md:139–146,929,1031,1051` | The subject table describes composite keys joined by `#`, including ID and revision, while engine lookups store those values in separate fields. | Specify exact `(type,ref,revision)` tuples for every subject variant, including outcome identifiers and delimiter escaping. | Independently implemented producers and consumers can serialize incompatible subjects and lose request matches. | `new` |
| `v04/vibeloom-implementation.md:378–380,574–580`; `v04/vibeloom-methodology.md:93` | A second manually appended ADR names an already promoted revision in `justifies`. `context` excludes every matching ADR. | Exempt only the exact justification record generated by that promotion. Track its record ID in the promotion history. | A later substantive architectural decision can leave an earlier review current. | `new` |
| `v04/vibeloom-implementation.md:111,127,197,948–982,1224–1225` | I4 says agents append decision records through `generate`, but the draft result and generation logic provide no record payload or append operation. | Define a decision-record result and its validation and append path, or assign standalone record authorship explicitly to humans. | Agents cannot record independent stack choices or departure rationales through the promised interface. | `new` |
| `v04/vibeloom-methodology.md:343`; `v04/vibeloom-implementation.md:25` | M6 promises contributor counts. The status projection counts distinct decision makers. | Establish one metric and its identity source in both files. If broader participation matters, define how contributors are identified. | A project with one approver and many contributors can appear to have a single participant. | `new` |
| `v04/vibeloom-implementation.md:199–216` | The revised EARS exclusions still allow `Who? The system shall stop.` because `entity` permits `?`. A newline after a period also bypasses the ASCII-space exclusion. | Apply sentence-boundary exclusions consistently to all lexical fields and define paragraph whitespace normalization before parsing. | The decidable one-sentence check accepts multiple sentences. | `new` |
| `v04/archive/2026-12-17-d48-fixtures.py:593–598` | Removing `drafted & read` from `admissible` leaves all 28 cases passing. The ID-reuse fixture independently fails because `USM-002` is unread. | Supply `USM-002` as a governing root so the candidate's parent is eligible. Assert that changing only the candidate ID makes admission succeed. | The suite cannot detect removal of D48's import ID collision check. | `new` |
| `v04/archive/2026-12-17-d48-fixtures.py:464–469,579–590`; `v04/vibeloom-methodology.md:183–185` | Both pack-only import-parent cases construct an aggregate whose parent is a term. M3 requires exactly one bounded context. | Use a valid parent-child pair, such as a container deriving from the existing domain term, and exercise structural validation alongside readiness. | The fixtures demonstrate admission and readiness on candidates that cannot become current. | `new` |
| `v04/archive/2026-12-17-d48-fixtures.py:234–237,264–267` | The harness always returns empty decision records and fingerprints only path names. Changing a related component's artifact hash at the same path leaves `cascade` true. | Supply mutable accepted records and content-sensitive fingerprints covering roles, authorship and links. Add independent record-only and code-only invalidation cases. | The suite cannot verify D48's stated inclusion of complete record and code inputs in inherited approval. | `new` |
| `v04/archive/2026-12-17-d48-fixtures.py:621–636`; `v04/vibeloom-implementation.md:219` | Both format cases inspect in-memory pack fields. Neither exercises the Markdown document, ordered YAML roots, item revision annotations or dissent paragraphs. | Add golden rendered packs for a multi-root task and a round, with exact section order and byte-stability assertions. | The documented agent-facing format can regress while both format cases remain green. | `new` |

**Total findings: 25 · Marked `new`: 22**

---

## Lens: Edge-case hunter

[
  {
    "location": "v04/vibeloom-implementation.md:366-367",
    "trigger_condition": "A co-written flow is promoted, then replaced independently before its story is promoted.",
    "guard_snippet": "require(all(current_peer_is_original_or_generated(k,u) for k in related(written) & ids_of(u.outputs)))",
    "potential_consequence": "The story inherits approval despite a subsequent meaning change to its parent.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:1415-1422",
    "trigger_condition": "One draft's exclusive parent changes after a generation writes two unrelated siblings.",
    "guard_snippet": "ids |= {x.id for x in active() if generation_inputs_changed(x)}",
    "potential_consequence": "The other sibling loses inherited approval without receiving a direct approval entry.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:938-946",
    "trigger_condition": "An import creates a container under new candidates while existing design bindings apply.",
    "guard_snippet": "ids |= {p.id for p in g.values() if any(binds(p,i,projected) for i in written)}",
    "potential_consequence": "The import's recorded inputs omit applicable product constraints and system requirements.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:1008-1011",
    "trigger_condition": "A derivation reuses an unrelated live ID and adds the trigger to its removal.",
    "guard_snippet": "if i.id in g and u.roots[0].id not in g[i.id].derives_from: return False",
    "potential_consequence": "An unrelated item can be deleted under another item's upstream approval.",
    "listed": "d47-analysis §3 row 2"
  },
  {
    "location": "v04/vibeloom-implementation.md:994-997",
    "trigger_condition": "An import candidate takes a reserved ID outside its pack and slice.",
    "guard_snippet": "if u.task == 'import' and drafted & known_ids(): return False",
    "potential_consequence": "An import silently becomes a replacement revision of an existing item.",
    "listed": "d47-analysis §3 row 2"
  },
  {
    "location": "v04/vibeloom-implementation.md:359-361",
    "trigger_condition": "A governing story reaches a component through an intervening UX or domain item.",
    "guard_snippet": "return set(ids) | {k for k in closure(ids,all_children) if tier(k) == 'system'}",
    "potential_consequence": "The handoff omits governing components, their code paths and completion criteria.",
    "listed": "d47-analysis §3 row 4"
  },
  {
    "location": "v04/vibeloom-implementation.md:1180-1182",
    "trigger_condition": "The first of two jointly derived system requirements becomes current.",
    "guard_snippet": "b = generation_basis_at_external_changes_only(u,roots,accepted())",
    "potential_consequence": "The second requirement loses inherited approval solely because its sibling was promoted.",
    "listed": "d48-report §6 defect 21"
  },
  {
    "location": "v04/vibeloom-implementation.md:410-419",
    "trigger_condition": "A multi-tier import needs existing capabilities, bounded contexts or system-design items.",
    "guard_snippet": "common = union(common_items(t,live) for t in TIERS.values()) if task == 'import' else common_items(t,live)",
    "potential_consequence": "The import cannot reference otherwise available parents and dependencies.",
    "listed": "d47-analysis §3 row 18"
  },
  {
    "location": "v04/vibeloom-implementation.md:998-1007",
    "trigger_condition": "An import places an independent product candidate before an intent candidate.",
    "guard_snippet": "if u.task == 'import' and not nondecreasing([rank[tier(i.id)] for i in z.items]): return False",
    "potential_consequence": "Admission accepts an import that violates the required tier order.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:1000-1005",
    "trigger_condition": "Two new imported components depend on each other.",
    "guard_snippet": "validate_and_promote_mutually_dependent_candidates_as_one_approved_projection()",
    "potential_consequence": "Each candidate permanently blocks the other's promotion through a missing dependency.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:107-108",
    "trigger_condition": "An import scans an empty directory or supplied paths containing no inspectable files.",
    "guard_snippet": "scan(scope_paths[],files[],languages[],tests[],candidates)",
    "potential_consequence": "The trace cannot distinguish different requested scan scopes with identical empty results.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:993-1001",
    "trigger_condition": "D48 §5 claims generated revisions never relate to items the task did not read.",
    "guard_snippet": "read includes u.inputs.items, although draft receives only p and an item may occur exclusively in u.inputs.items",
    "potential_consequence": "An agent can name an unseen transitive dependency and pass admission.",
    "kind": "claim",
    "confidence": "high",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:963-969",
    "trigger_condition": "An attributed handoff draft returns items, empty reasons or blank invariant strings.",
    "guard_snippet": "require(not z.items and nonblank(z.goal) and z.reasons and z.invariants and all(map(nonblank,z.reasons+z.invariants)))",
    "potential_consequence": "The engine publishes a handoff violating its draft-result contract.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:973-975",
    "trigger_condition": "A non-import draft supplies evidence under an output item's ID.",
    "guard_snippet": "imported = z.evidence[i.id] if origin == 'import' else None",
    "potential_consequence": "A downward derivation or proposal acquires import-only provenance.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:428-435",
    "trigger_condition": "A round has no roots or its first root lacks a current review.",
    "guard_snippet": "if task == 'round': require(roots and r is not None and (not r.agrees or r.gap))",
    "potential_consequence": "A round succeeds without the review its mandatory task header must identify.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:1102-1111",
    "trigger_condition": "A reviewed-alternative response places the requested revision second among its roots.",
    "guard_snippet": "if task == 'round': require(v.roots[0] == t and answered_review(v) == requested_review(q))",
    "potential_consequence": "The request closes although the author received another revision's review.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:1046-1048",
    "trigger_condition": "A later review agrees after an alternative was requested on unchanged inputs.",
    "guard_snippet": "if is_alternative(q): return unresolved(latest_review(x),'dispute') and key(latest_review(x)) == q.review",
    "potential_consequence": "An obsolete alternative request survives agreement and keeps the revision unverified.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:960-981",
    "trigger_condition": "D48 §7 says failed or timed-out replies immediately reach a human.",
    "guard_snippet": "A failed generation answering a gap records no output, matches no request and reconciles an empty output set.",
    "potential_consequence": "Repeated failed gap replies consume no rounds and never raise human attention.",
    "kind": "claim",
    "confidence": "high",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:1343-1347",
    "trigger_condition": "A valid incoming review answers an outstanding review request.",
    "guard_snippet": "stage_review_and_locator(c,r) before match_answers(c,answers,r), rolling back both on failure",
    "potential_consequence": "The answer records a missing locator because the review has not been staged.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:1319-1320",
    "trigger_condition": "A human defers a pending revision and redirects to another item.",
    "guard_snippet": "raise_entry(c,'deferral',x,[d.reason],d.redirect or [])",
    "potential_consequence": "Later passes affecting only the redirected item fail to resurface the deferral.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:1287-1290",
    "trigger_condition": "D48 §7 claims the I3 redirect rule matches valid.",
    "guard_snippet": "I3 requires every rejection to redirect, while valid accepts report rejection only without a redirect.",
    "potential_consequence": "A report rejection following the record contract invalidates the decision batch.",
    "kind": "claim",
    "confidence": "high",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:219",
    "trigger_condition": "A round's agreeing review reports a gap but has no note.",
    "guard_snippet": "render_named_optional_paragraphs(note=r.note,gap=r.gap)",
    "potential_consequence": "The sole paragraph cannot be distinguished from a review note.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:141-146",
    "trigger_condition": "An artifact subject identifies a deletion whose revision hash is null.",
    "guard_snippet": "artifact_key = encode_parts([v.ref,v.rev],null_token='null')",
    "potential_consequence": "Subject conversion lacks a reproducible string representation for deleted artifacts.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:210-215",
    "trigger_condition": "An EARS entity contains an exclamation or question mark followed by another sentence.",
    "guard_snippet": "exclude_sentence_boundaries(entity,phrase,response,whitespace=True)",
    "potential_consequence": "Multiple sentences can pass the single-statement grammar through the subject field.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:876-881",
    "trigger_condition": "D48 §7 says verdicts count only findings the submission answers for.",
    "guard_snippet": "The relation and artifact subject branch includes unchanged violations outside the submission's relevant IDs and paths.",
    "potential_consequence": "An unrelated dangling code link rejects otherwise valid work.",
    "kind": "claim",
    "confidence": "high",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:378-380",
    "trigger_condition": "A later human ADR names an already-promoted revision in justifies.",
    "guard_snippet": "skip = {promotion_justification_id(ref(x))} if has_promotion_justification(x) else set()",
    "potential_consequence": "Additional design records escape review invalidation by claiming the same justified revision.",
    "listed": "new"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:593-598",
    "trigger_condition": "D48 §5 claims the import-ID case pins the expanded collision check.",
    "guard_snippet": "USM-002 is also unread. Restoring the slice-only collision check still passes all 28 cases.",
    "potential_consequence": "The collision guard can regress without changing the fixture result.",
    "kind": "claim",
    "confidence": "high",
    "listed": "new"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:579-590",
    "trigger_condition": "The import-readiness fixture derives an aggregate from a domain term.",
    "guard_snippet": "cand = e.item('SYS-005','container',['DOM-001'],container_layer='application')",
    "potential_consequence": "The fixture demonstrates readiness using a candidate that cannot pass structural promotion.",
    "listed": "new"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:234-237",
    "trigger_condition": "D48 §2 says unsupported harness paths fail loudly.",
    "guard_snippet": "paths_for silently omits exercised paths and test links, while fingerprints returns only sorted path names.",
    "potential_consequence": "Code-content and test-link changes can leave inherited approval apparently valid in fixtures.",
    "kind": "claim",
    "confidence": "high",
    "listed": "new"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:272",
    "trigger_condition": "A system-wide requirement has a valid Where, While, When or If prefix.",
    "guard_snippet": "system_subject=lambda i: parsed(i) and parsed_subject(i).casefold() == 'the system'",
    "potential_consequence": "The fixture omits a system-wide binding from the basis and generation inputs.",
    "listed": "new"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:103-113",
    "trigger_condition": "A submission constructor omits runs or declared.",
    "guard_snippet": "default = None if optional and field in ('runs','declared') else list if is_list else None",
    "potential_consequence": "Missing evidence becomes an explicit empty array, selecting a different engine branch.",
    "listed": "new"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:271",
    "trigger_condition": "A model or family name consists entirely of whitespace.",
    "guard_snippet": "known=lambda a: a is not None and nonblank(a.model) and nonblank(a.family)",
    "potential_consequence": "The harness accepts attribution that the engine's known primitive rejects.",
    "listed": "new"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:283-290",
    "trigger_condition": "The helper changes a current item that already has a later pending revision.",
    "guard_snippet": "revision = 1 + max((r for k,r in self.store if k == id),default=0)",
    "potential_consequence": "The helper overwrites pending history and changes the meaning of existing revision handles.",
    "listed": "new"
  },
  {
    "location": "v04/archive/2026-12-17-d48-fixtures.py:651-664",
    "trigger_condition": "The fixture runner executes with Python assertions disabled.",
    "guard_snippet": "if not __debug__: raise RuntimeError('Fixture assertions require normal Python execution')",
    "potential_consequence": "The summary reports passing cases without evaluating their assertions.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:664-666",
    "trigger_condition": "A submission changes reported authorship while retaining path, content hash and role.",
    "guard_snippet": "require(all(same_authorship(v,u) for v,u in unchanged_artifact_pairs(s,a)))",
    "potential_consequence": "Authorship can change without triggering write-scope or impact checks.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:756-759",
    "trigger_condition": "A declaration-only change alters realizations without changing artifact bytes or submitting tests.",
    "guard_snippet": "ids |= replacements(s,a,g)",
    "potential_consequence": "The affected component's configured runners are omitted from evaluation.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:817-821",
    "trigger_condition": "A manifest-only change disables assertions in unchanged bound code.",
    "guard_snippet": "if affects_bound_build(s,a,g): require_assertion_preservation_evidence(s)",
    "potential_consequence": "The submission can disable required assertions without providing build evidence.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:72-86",
    "trigger_condition": "Initialization omits test runners or requires a component that has no allocated ID.",
    "guard_snippet": "allow_logged_runner_configuration_with_scope_validation_after_component_creation()",
    "potential_consequence": "Valid test evidence or component-specific execution remains unavailable.",
    "listed": "d47-analysis §3 row 3"
  },
  {
    "location": "v04/vibeloom-implementation.md:719-724",
    "trigger_condition": "An in-scope file declares a signature realizing an item outside the handoff slice.",
    "guard_snippet": "expand_handoff_slice_with_write_scope_link_targets_and_their_basis()",
    "potential_consequence": "Editing an explicitly permitted file rejects the submission with refresh.",
    "listed": "d47-analysis §3 row 8"
  },
  {
    "location": "v04/vibeloom-implementation.md:465-477",
    "trigger_condition": "A shared accepted submission covers unrelated items and one changes meaning.",
    "guard_snippet": "affected |= all_items_losing_applicable_submission_evidence(old_horizon,new_horizon)",
    "potential_consequence": "Other items retain stored ok status after losing their executable evidence.",
    "listed": "d47-analysis §3 row 1"
  },
  {
    "location": "v04/vibeloom-implementation.md:343-353",
    "trigger_condition": "A component changes its dependency from one component to another.",
    "guard_snippet": "out.update(changed_relation_endpoints(entry_graph,current_graph,ids))",
    "potential_consequence": "Neither the previous nor the new dependency necessarily enters reconciliation.",
    "listed": "d47-analysis §3 row 5"
  },
  {
    "location": "v04/vibeloom-implementation.md:1088-1090",
    "trigger_condition": "A malformed decision record produces a repair request.",
    "guard_snippet": "if u.type == 'record': return valid_superseding_record_response(q,v)",
    "potential_consequence": "No supported response can satisfy the record repair request.",
    "listed": "d47-analysis §3 row 6"
  },
  {
    "location": "v04/vibeloom-implementation.md:1436-1440",
    "trigger_condition": "A child's edit invalidates an outstanding derivation request before its answer arrives.",
    "guard_snippet": "reissue_unfulfilled_derivations_for_changed_contexts(c,affected)",
    "potential_consequence": "Required re-derivation disappears until another qualifying promotion occurs.",
    "listed": "d47-analysis §3 row 7"
  },
  {
    "location": "v04/vibeloom-implementation.md:701-705",
    "trigger_condition": "A delegated plan change cites a story outside its governing slice.",
    "guard_snippet": "if replan: roots |= {k for e in plan(b) for k in citations(e)}",
    "potential_consequence": "Delegated work can reorder unrelated stories without governing those items.",
    "listed": "d47-analysis §3 row 9"
  },
  {
    "location": "v04/vibeloom-implementation.md:479-492",
    "trigger_condition": "A non-test runner fails on unchanged accepted code.",
    "guard_snippet": "failed.extend(valid_applicable_runner_failures(s,x,g,a))",
    "potential_consequence": "The affected items retain ok status despite a confirmed mechanical failure.",
    "listed": "d47-analysis §3 row 10"
  },
  {
    "location": "v04/vibeloom-implementation.md:734-737",
    "trigger_condition": "A negative test tag names an EARS statement without an unwanted condition.",
    "guard_snippet": "return valid_tags and all(unwanted(g[k]) for k in neg)",
    "potential_consequence": "The engine accepts a negative-test claim with no corresponding unwanted condition.",
    "listed": "d47-analysis §3 row 12"
  },
  {
    "location": "v04/vibeloom-implementation.md:693-696",
    "trigger_condition": "An evidence-only retry changes its signature declarations.",
    "guard_snippet": "return (v.hotfix,v.input_revisions,v.tests,v.extracted,v.declared,artifact_identity(v))",
    "potential_consequence": "Changed work passes as an unchanged submission with revised evidence.",
    "listed": "d47-analysis §3 row 13"
  },
  {
    "location": "v04/vibeloom-implementation.md:1104-1107",
    "trigger_condition": "A derivation returns every required child ID with structurally invalid revisions.",
    "guard_snippet": "return matches_derive and all(not guards(state(o)) for o in v.outputs)",
    "potential_consequence": "The derivation obligation closes without a usable replacement.",
    "listed": "d47-analysis §3 row 14"
  },
  {
    "location": "v04/vibeloom-implementation.md:1097-1101",
    "trigger_condition": "An accepted repair deletes the offending code path.",
    "guard_snippet": "changed_paths(v,accepted()) & (code_paths(accepted(),t.id) | code_paths(overlay(accepted(),v),t.id))",
    "potential_consequence": "The repair cannot match because the resulting snapshot no longer contains the path.",
    "listed": "d47-analysis §3 row 15"
  },
  {
    "location": "v04/vibeloom-implementation.md:574-580",
    "trigger_condition": "A product record cites system design or an architecture record cites only product items.",
    "guard_snippet": "require(record_prefix_matches_scope(p.id,p.about))",
    "potential_consequence": "Decision records enter the wrong authority category.",
    "listed": "d47-analysis §3 row 16"
  },
  {
    "location": "v04/vibeloom-implementation.md:184-192",
    "trigger_condition": "An unpromoted revision disappears from the store while remaining in history.",
    "guard_snippet": "require({ref(v.state) for v in store.revisions} == {ref(y) for y in history('items')})",
    "potential_consequence": "Verification succeeds despite a missing revision referenced by historical generations.",
    "listed": "d47-analysis §3 row 17"
  },
  {
    "location": "v04/vibeloom-implementation.md:952-957",
    "trigger_condition": "An upward generation supplies no downstream roots.",
    "guard_snippet": "if task == 'upward': require(roots)",
    "potential_consequence": "An upward proposal lacks the downstream behavior it claims to capture.",
    "listed": "d47-analysis §3 row 19"
  },
  {
    "location": "v04/vibeloom-implementation.md:1249-1253",
    "trigger_condition": "An unsubmitted path is restored to its accepted contents.",
    "guard_snippet": "if is_unsubmitted_report(q): return bool(reported_paths(q) & unsubmitted_paths())",
    "potential_consequence": "A resolved working-tree discrepancy remains in human attention.",
    "listed": "d47-analysis §3 row 20"
  },
  {
    "location": "v04/vibeloom-methodology.md:262",
    "trigger_condition": "A submitted plan cites valid requirements but embeds additional behavioral requirements in prose.",
    "guard_snippet": "allow_review_target(plan_revision) and evaluate_plan_criterion(plan_revision)",
    "potential_consequence": "The plan review criterion has no eligible review subject.",
    "listed": "d47-analysis §5 choice 6"
  },
  {
    "location": "v04/vibeloom-implementation.md:369-380",
    "trigger_condition": "A domain term used through common changes meaning outside the reviewed revision's basis.",
    "guard_snippet": "ids |= recorded_review_dependencies(x)",
    "potential_consequence": "A review remains current after terminology central to its judgment changes.",
    "listed": "d47-analysis §5 choice 7"
  },
  {
    "location": "v04/vibeloom-implementation.md:1174-1176",
    "trigger_condition": "The commit claims upstream acceptance requires the trigger to remain a parent.",
    "guard_snippet": "cascade explicitly accepts i.removed even when u.roots[0].id is absent from i.derives_from.",
    "potential_consequence": "A reader can incorrectly assume parentless removals always require direct acceptance.",
    "kind": "claim",
    "confidence": "high",
    "listed": "d48-report §4 choice 3"
  },
  {
    "location": "v04/vibeloom-implementation.md:1421-1434",
    "trigger_condition": "An earlier import tier resolves after an unrelated later candidate received a held accept.",
    "guard_snippet": "pool.extend(pending_imports_whose_tier_gate_changed(c))",
    "potential_consequence": "The later candidate becomes eligible without being reconsidered in the releasing pass.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:303-309",
    "trigger_condition": "A confirming editorial review becomes stale before direct promotion.",
    "guard_snippet": "confirmed = review_current_at_promotion(r,x) and r.agrees and r.same_meaning",
    "potential_consequence": "A stale judgment preserves downstream evidence and suppresses required re-derivation.",
    "listed": "new"
  }
]

Total findings: 58  
Marked `new`: 34

---

## Lens: Verification gap

[
  {
    "location": "v04/vibeloom-implementation.md:367",
    "trigger_condition": "Two outputs introduce different external parents in one derivation.",
    "guard_snippet": "Derive two scenarios from INT-001, adding INT-002@2 to the first and INT-004@1 to the second. Assert both states' sources equal the exact three-ref generation snapshot. Change INT-004 and assert neither state cascades.",
    "potential_consequence": "Recording only the first output's relations loses the second output's provenance and leaves both approvals current after its additional parent changes.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:971, v04/vibeloom-implementation.md:1180",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:518-529 exercises two outputs whose only additional relation is internal. Restricting generation_basis to written[:1] passed all 28 cases. Recording revision 1 for every additional parent also passed.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:364",
    "trigger_condition": "A generated trust boundary relates to a container exclusively through separates.",
    "guard_snippet": "Derive a trust boundary from a new non-functional requirement with separates=['SYS-001']. Assert SYS-001@1 is in sources, cascade initially succeeds and changing SYS-001 ends it.",
    "potential_consequence": "Omitting separates from related silently preserves inherited approval after the separated container changes.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:367, v04/vibeloom-implementation.md:1182",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:397-427 exercises parents and dependencies. Removing separates from related passed all 28 cases.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:367",
    "trigger_condition": "A pack-only relative has system-design descendants outside its basis.",
    "guard_snippet": "Extend case_related_item_basis_change_ends_inherited_approval. Assert SYS-002 and SYS-003 are absent from u.inputs.items. Change SYS-002 and assert cascade remains true before changing UX-001.",
    "potential_consequence": "Applying design closure to additional relatives would make unrelated component edits invalidate a derivation and require unnecessary direct decisions.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:1180",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:418-427 checks inclusion of a dependency's basis. Expanding design over governing and related IDs together passed all 28 cases.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:367",
    "trigger_condition": "An accepted decision record changes exclusively on a pack-only relative.",
    "guard_snippet": "Supply record_ids from an in-memory list. Derive with INT-002 as an additional parent. Assert its PDR is recorded, an unrelated PDR preserves cascade and a new PDR about INT-002 ends cascade.",
    "potential_consequence": "Generation snapshots could retain the correct item revisions while discarding the decisions governing those revisions. Inherited approval would survive a relevant decision change.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:317, v04/vibeloom-implementation.md:1182",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:264-265 always returns empty record lists. Replacing the expanded snapshot's records with the original slice's records passed all 28 cases.",
    "listed": "d48-report §4 row 1"
  },
  {
    "location": "v04/vibeloom-implementation.md:367",
    "trigger_condition": "Accepted code owned exclusively by a pack-only dependency changes at the same path.",
    "guard_snippet": "Give SYS-004 an artifact src/b/lib.rs. Make fingerprints include its revision hash. Derive SYS-005 as in the dependency case, assert the hash is recorded, change only the hash and assert cascade becomes false.",
    "potential_consequence": "A derivation could inherit approval against obsolete dependency code even though every recorded item revision remains current.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:357, v04/vibeloom-implementation.md:1182",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:234-237,267 reduces fingerprints to paths. The dependency case at lines 418-427 changes an item. Discarding additional relatives' code fingerprints passed all 28 cases.",
    "listed": "d48-report §4 row 1"
  },
  {
    "location": "v04/vibeloom-implementation.md:415",
    "trigger_condition": "A handoff governs a container whose components expose interfaces.",
    "guard_snippet": "Capture append_work into a list. Generate a handoff rooted at SYS-001. Assert h.pack.roots == h.governing == [SYS-001@1], targets contain SYS-001 through SYS-004, the slice includes those targets, write_scope contains src/a and src/b, and changing SYS-003 invalidates slice_current.",
    "potential_consequence": "A handoff could confuse governing roots with expanded targets, omit deeper descendants or deliver a slice that fails to protect the delegated work.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:965, v04/vibeloom-implementation.md:654",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:275 discards the handoff. Lines 373-387 inspect the draft pack for a component with one direct interface. Limiting design to one hop, omitting design from slice, and substituting expanded handoff roots each passed all 28 cases.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:429",
    "trigger_condition": "The engine sorts the caller's roots in place before constructing the pack.",
    "guard_snippet": "Derive with [INT-002@2, INT-001@1] carrying distinct approval IDs. Compare p.roots against an independently constructed expected sequence and assert the pending revision inherits INT-002's approval.",
    "potential_consequence": "Sorting changes the trigger and potentially the approving decision. The existing assertion compares against the same mutable list supplied to generate.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:219, v04/vibeloom-implementation.md:978",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:621-625 uses an agent task, no outputs and the original roots object as its oracle. In-place sorting passed all 28 cases. Selecting the last root's approval also passed.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:409",
    "trigger_condition": "A pending governing revision has a live base with the same ID.",
    "guard_snippet": "Create current INT-004@1, generate pending @2, then revise @2. Assert p.roots == p.targets == [@2], p.bases == [@1], @1 remains in common, and u.inputs contains @2 exclusively for that ID.",
    "potential_consequence": "The pack or recomputed generation snapshot could substitute the live base for the pending revision the agent actually revised, corrupting provenance.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:940, v04/vibeloom-implementation.md:971, v04/vibeloom-implementation.md:1153",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:567-576 uses a newly created pending root without a live base. Replacing either root overlay with setdefault passed all 28 cases.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:428",
    "trigger_condition": "Several reviews exist for the round's subject and other subjects.",
    "guard_snippet": "Record an earlier dissent, a newer applicable dissent at reviews/1 and a subsequent unrelated review. Assert p.review equals the newer applicable dissent's exact change ID and index.",
    "potential_consequence": "A round could answer obsolete or unrelated feedback, while still carrying a syntactically valid review key.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:219",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:628-636 supplies exactly one review at index zero. Selecting either the first or last review globally passed all 28 cases.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:428",
    "trigger_condition": "A round starts after its subject's previous review has become stale.",
    "guard_snippet": "Record a valid dissent on a derived scenario, change its parent, confirm latest_review returns None, then assert round generation cannot succeed or create a revision.",
    "potential_consequence": "Reproduced an ok round with review=None and a new pending revision. The pack cannot supply the review, note and gap required by M2 Targets and I4.",
    "gap_shape": "other",
    "consumer": "v04/vibeloom-implementation.md:959, v04/vibeloom-implementation.md:970",
    "evidence": "v04/vibeloom-methodology.md:133 and v04/vibeloom-implementation.md:135,219 require the answered review. The fixture at v04/archive/2026-12-17-d48-fixtures.py:628-636 exercises only a current review.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:428",
    "trigger_condition": "A reviewed-alternative request targets the second root of a multi-root round.",
    "guard_snippet": "Create independent dissents for A and B. Request a reviewed alternative for A, generate a round with roots [B,A] and an output revising A. Assert the request remains unanswered whenever the pack cites B's review.",
    "potential_consequence": "Reproduced a round citing CHG-002/reviews/1 for B while fulfilling the request generated from CHG-002/reviews/0 for A. matches accepts any governing root as the request subject, while pack_for selects the first root's review.",
    "gap_shape": "other",
    "consumer": "v04/vibeloom-implementation.md:1102-1111, v04/vibeloom-implementation.md:1130",
    "evidence": "Exercised settle, matches and match_answers with two current capabilities and a valid alternative. v04/archive/2026-12-17-d48-fixtures.py:157,325-328,628-636 bypasses reconciliation and supplies neither multiple roots nor request IDs.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:971",
    "trigger_condition": "A rejected batch contains an otherwise valid output relating to a live pack-only parent.",
    "guard_snippet": "Derive two scenarios from INT-001. Give the first parents INT-001 and INT-002, and the second only INT-002. Assert the logged generation is failed, inputs.items == [INT-001@1], outputs == [], and neither ID has a pending state.",
    "potential_consequence": "A rejected draft could expand its recorded inputs, leave partial revisions or disappear from the trace despite returning a failed generation.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:962, v04/vibeloom-implementation.md:981",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:559-564 uses an absent parent that cannot expand the slice and checks only the returned generation. Recomputing failed derivations' inputs from their drafts or omitting failed generations from history passed all 28 cases.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:993",
    "trigger_condition": "A revision simultaneously uses a near-only parent and a slice-only parent.",
    "guard_snippet": "Add flow USM-003 under USM-001. Revise USM-002 as an agent task with parents USM-003 and PRD-001. Assert the flow is exclusively near, the requirement exclusively in the initial slice, generation succeeds and both refs are recorded.",
    "potential_consequence": "Dropping either input source from the admission union would reject legitimate drafts.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:1000",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:508-515 uses a trigger also present in targets. Lines 532-540 use an existing derivation child also present in targets. Removing p.near or u.inputs.items separately passed all 28 cases.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:1000",
    "trigger_condition": "A draft names an additional live parent outside both its pack and initial slice.",
    "guard_snippet": "Run derive and import with root INT-001 and a functional requirement derived from INT-001 plus INT-002. Supply valid import evidence. Assert INT-002 is outside both read sources and both attempts fail with zero outputs.",
    "potential_consequence": "Replacing parent readability with mere existence would admit drafts relying on unseen live parents.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:970",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:487-495 checks an unread dependency. Lines 559-564 use a nonexistent parent and also omit the trigger. Allowing every existing parent passed all 28 cases.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:1000",
    "trigger_condition": "A repair, round or upward proposal introduces an unread departure.",
    "guard_snippet": "Parameterize a valid requirement revision across repair, round and upward tasks, supplying a current dissent for round. Add departs_from=['INT-099'] as the sole invalid relation. Assert failed outcome and zero outputs for each task.",
    "potential_consequence": "A task-specific bypass or omission of departs_from would reintroduce inconsistent relation admission.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:970-975",
    "evidence": "Despite its name, case_every_task_relates_within_its_read_set at v04/archive/2026-12-17-d48-fixtures.py:439-450 exercises agent alone and only depends_on. Exempting repair, round and upward, or dropping departures from related, passed all 28 cases.",
    "listed": "d47-analysis §2 facet 3"
  },
  {
    "location": "v04/vibeloom-implementation.md:996",
    "trigger_condition": "An import reuses a common item's ID while every proposed relation is readable.",
    "guard_snippet": "Use PRD-002 as the import root and parent of candidate term DOM-001. Assert DOM-001 is common and outside the initial slice, then assert rejection. Repeat with fresh DOM-002 and assert success.",
    "potential_consequence": "The read-set collision check can disappear without detection. The current case independently fails because its proposed parent USM-002 is unread.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:975",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:593-598 supplies empty roots. Its observed read set contains only DOM-001 and INT-003. Removing drafted & read passed all 28 cases.",
    "listed": "d48-report §4 row 4"
  },
  {
    "location": "v04/vibeloom-implementation.md:994",
    "trigger_condition": "An output depends on a later, newly written sibling through a non-parent relation.",
    "guard_snippet": "Under PRD-001, draft SYS-005 as a component of SYS-001 depending on new external system SYS-006. Order the component first. Assert import succeeds with valid evidence and the equivalent derivation fails.",
    "potential_consequence": "Requiring all import relations to point backward would reject permitted dependencies. Extending the import exception to ordinary derivations would admit unread siblings.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:1000",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:472-495 checks parent ordering and an external unread dependency. Lines 518-529 use a sibling that already exists. Substituting earlier for drafted, or populating drafted for every task, passed all 28 cases.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:1000",
    "trigger_condition": "An import candidate has both a live pack-only parent and an earlier candidate parent.",
    "guard_snippet": "Import container SYS-005 derived from DOM-001, then component SYS-006 derived from both. Assert success, DOM-001@1 in u.inputs, and the component's sources equal sorted(u.inputs.items + [u.outputs[0]]). Assert readiness changes from false to true when the container is promoted.",
    "potential_consequence": "A mistaken either-or parent check would reject valid imports. Dropping the earlier parent's exact revision from sources would also leave the trace incomplete.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:984-986, v04/vibeloom-implementation.md:1153",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:457-479 tests the parent sources separately. Its lineage assertion uses the same inputs_for calculation as creation. Rejecting mixed parent sets or omitting internal parents from inputs_for passed all 28 cases.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:1003",
    "trigger_condition": "An otherwise admissible multi-candidate import supplies evidence for only the first candidate.",
    "guard_snippet": "Use the valid container and component import with scan(e,2), supplying evidence only for the container. Assert u.outcome == 'failed', u.outputs == [] and neither candidate exists as pending.",
    "potential_consequence": "Checking only that the evidence map is nonempty would admit candidates lacking their own evidence and attribution.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:975",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:472-494 supplies complete evidence maps in every multi-candidate import. Replacing the per-ID lookup with a nonempty-map check passed all 28 cases.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:971",
    "trigger_condition": "An imported candidate's recorded transitive ancestor changes while its actual parent remains unchanged.",
    "guard_snippet": "Import a container derived from DOM-001. Assert USM-002 appears in sources. Change USM-002 and assert import_ready remains true. Then change DOM-001 and assert it becomes false.",
    "potential_consequence": "Treating every newly recorded source as an import promotion prerequisite would demand fresh candidates for changes beyond M8's parent rule.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:1163-1166",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:579-590 changes only the direct parent. Checking every source for currency passed all 28 cases. v04/vibeloom-methodology.md:415 specifies exact parent revisions.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:1010",
    "trigger_condition": "A multi-root derivation retains a secondary root while omitting the trigger.",
    "guard_snippet": "Use roots [INT-002@1, INT-001@1]. Assert a new scenario naming only INT-001 fails. Create an existing scenario under INT-002 and assert its rewrite naming only INT-001 succeeds but cannot cascade.",
    "potential_consequence": "Testing membership of any governing root would admit a new child unrelated to the trigger or transfer inherited approval to a reparented revision.",
    "gap_shape": "regression-gap",
    "consumer": "v04/vibeloom-implementation.md:1175, v04/vibeloom-implementation.md:1214",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:430-436,498-505 uses one root throughout. Replacing the first-root check with an any-root check independently in admissible and cascade passed all 28 cases.",
    "listed": "new"
  },
  {
    "location": "v04/vibeloom-implementation.md:1175",
    "trigger_condition": "A drafted removal's trigger changes meaning before promotion.",
    "guard_snippet": "Extend case_drafted_removal_inherits. After confirming initial cascade, change INT-001's meaning and assert not cascade(x).",
    "potential_consequence": "An early successful return for removals would bypass slice currency and permit deletion under an obsolete upstream accept.",
    "gap_shape": "broken-verification-gap",
    "consumer": "v04/vibeloom-implementation.md:1214",
    "evidence": "v04/archive/2026-12-17-d48-fixtures.py:550-556 checks only the initial approval. Returning true immediately for a removal after lineage checks passed all 28 cases.",
    "listed": "d48-report §4 row 3"
  }
]

**Total findings: 22 · New: 17**

---

## Lens: Structure

The canon helps agents produce admissible work and implementers reproduce the rules governing verification and promotion. **Structure model — Reference/Database**, calibrated for agent consumption.

Line references at `f5e9664` use [M for methodology](v04/vibeloom-methodology.md), [I for implementation](v04/vibeloom-implementation.md) and [F for fixtures](v04/archive/2026-12-17-d48-fixtures.py).

| Pass | Original Text | Revised Text | Changes | listed |
|---|---|---|---|---|
| structure | M2:112–115, I1:11, I8:953–960, 993–1000 — Pack and slice | **QUESTION** — Separate what the agent reads from which references the engine admits. Identify where the agent obtains slice-only references. | A story revision naming `PRD-001` was admitted although its pack contained no revision of that requirement. `draft` receives the pack without the slice. The distinction belongs in the task contract. **+10 words** | new |
| structure | M2:113, M3:216–218, I8:942–946 — Generation binders | **MERGE** the generation-specific input rules into the Slice definition, distinguishing applicable bindings from the broader inputs retained for generation. | An application-layer draft lost inherited approval after an unrelated presentation-layer constraint changed. M2 describes inputs as items that bind the output. The engine records a broader set. **+10 words** | new |
| structure | M2:85, 134, I6:369–380, 424–425 — Review inputs | **MOVE** the complete definition of review inputs to M2 Review. Reference it from Near items. | Reviewing `SYS-001` brings in `UX-001` through a child component. The revision's own basis excludes it. The missing distinction is between the target's basis and the combined basis of the target, its children and separating boundaries. **+10 words** | new |
| structure | M2:113–115, I6:363–367, I8:970–986, I9:1179–1182 — Generation slice | **MERGE** the membership rules into a table distinguishing the slice before drafting, after admission and after failure. State that admitted outputs share the expanded slice. | The current definition buries when membership changes and whose relations count. A second parent of one generated scenario becomes a recorded input of every scenario in that generation. Preserve the co-written-revision exception. **+10 words** | d48-report §4 rows 1–2 |
| structure | M2:88, 133, I5:289, I6:428–435, I8:1112–1137, I9:1390–1394 — Gap responses | **QUESTION** — Distinguish the model round from the `round` generation task. Identify where a derivation answering a gap receives the keyed review and redirect. | Gap responses count as rounds, yet their generation task is `derive`. Only `round` populates `pack.review`. The request carries information whose route to the drafting agent remains unspecified. **+10 words** | new |
| structure | I3:111, 126–127, I5:287, I8:935, 975, 988–1012 — `draft_result` | **MERGE** the dispersed result requirements into a task-by-field table covering shared fields, derivation, other item drafts, import and handoff. Include import ordering, candidate count and ID eligibility. | The agent must reconstruct its payload from prose and engine predicates. `evidence` is mandatory in the shape and accessed for every item draft, while its content is described only for imports. The fixtures supply `{}` elsewhere. **+10 words** | d47-analysis §4 Formats, d48-report §4 row 4 |
| structure | I3:122, M6:370–376, I9:1287–1293 — Decision redirects | **MERGE** redirect requirements into the decision table by subject. Distinguish revision rejection from report closure. | D48's “A reject always redirects” conflicts with the report branch, which accepts rejection with empty redirects. A single row covering every decision obscures the exception. **−10 words** | new |
| structure | I3:109, 139–146, I8:929, 1031, 1051 — Subject conversion | **CONDENSE** to columns for source, `type`, `ref`, `revision` and distinguishing detail. Show multipart `ref` construction within the relevant cells. | The universal `#` joining rule leaves readers to infer whether revision and evaluating CHG ID participate in the composite key. The constructors assign them separate fields. **−25 words** | new |
| structure | I3:69, 125, 131–137, I4:219, F:621–625 — Pack field mapping and rendering | **MERGE** the I3 mapping and I4 rendering paragraph into one table ordered by Markdown section, with source fields, rendering and ordering columns. Retain the I3 constructor. | “Refs in ID order” conflicts with trigger-first roots unless the reader finds the exception. The fixture deliberately reverses ID order. One table can expose that distinction and eliminate repeated mapping prose. **−90 words** | new |
| structure | I3:106, 121, 135, I4:219, I6:428–435 — Round header | **QUESTION** — Specify the rendering contract for `[missing current review]` and `[absent note or gap]` alongside the `# Task` fields. | A `round` generation without an existing review returned `ok` and `review=None` in the harness. I4 describes the review key and both paragraphs unconditionally. The exact format lacks those variants. **+10 words** | new |
| structure | M6:345–356, I3:127, I9:1169–1182 — Upstream acceptance | **MERGE** the upstream-accept sentence into its applicable approval-path row. Identify the first governing item as the source whose parent relationship matters. Retain the removal exception. | The paragraph follows every origin, although it qualifies one approval route. Co-locating the conditions distinguishes admission of a rewritten child from eligibility for inherited approval. **−20 words** | d48-report §4 row 3 |
| structure | M4:248–254, 267, M5:305–311, I6:497–503 — Status precedence | **MOVE** status consequences into the M5 status table, ordered by precedence. Keep Completeness focused on identifying gaps. | D48 assigns `unverified` to a gap and `drift` to dissent in separate passages. A review containing both produces `drift`. The status table should settle that overlap. **−10 words** | new |
| structure | I4:197, I8:948–982, I9:1216–1225 — Decision-record authorship | **MOVE** record creation rules from the file-format paragraph to the operation that creates each record. Clarify `[agent-authored record route]`. | I4 attributes agent appends to `generate`. Its declared result has no decision-record payload. The explicit ADR append occurs during promotion. File syntax currently carries an unresolved operation contract. **0 words** | new |
| structure | M2:52, 133, I3:87, I6:433–434 — Base | **CONDENSE** to “The revision current when this revision was created, if any.” | The M2 definition covers pending revisions alone. A review of a current revision can include its now-superseded base. The creation-time definition covers both uses. **0 words** | new |
| structure | F:593–598 — Import candidate ID case | **QUESTION** — Isolate ID reuse with paired candidates sharing an eligible parent. Make `USM-002` a root and vary only the candidate ID. | The existing case also violates parent eligibility. Substituting a fresh ID still fails. With the parent visible, `DOM-001` fails and `DOM-002` succeeds. The revised case would isolate the stated rule. **+10 fixture words** | new |
| structure | I6:333–367, 406–415, I8:938–946 — `design`, `related`, `slice` | **PRESERVE** the shared descendant traversal and explicit relation aggregation. Keep membership computation in pseudo-code. | These helpers reduce independent definitions of graph traversal and make the distinction between descendants and output relations inspectable. Inlining them would undermine D37. **0 words** | d48-report §7 I6 |

**Estimated reduction** — 85 canon words, approximately 0.5% of the measured 16,765 words, plus 10 fixture words. The recommendations advance D30 but leave the canon approximately 652 words above `16a2562`. No numerical length target was supplied. The principal trade-off is denser reference tables in exchange for fewer cross-section lookups.

**Total findings: 16 · New: 12**

