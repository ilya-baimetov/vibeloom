# D50 · Codex rewrite notes

[Candidate](2026-12-17-d50-codex-implementation.md) · [Runnable cases](2026-12-17-d50-codex-fixtures.py) · [Proposed cuts](2026-12-17-d50-codex-concept-cuts.md) · [Baseline](../vibeloom-implementation.md) · [Method](../vibeloom-methodology.md) · [D49 list](2026-12-17-d49-report.md#13-the-build-list-in-one-table)

[203 cases](2026-12-17-d50-codex-fixtures.py) behave as asserted, including two that reproduce open defects. Of the original [49 rows](2026-12-17-d49-report.md#13-the-build-list-in-one-table), I count 33 closed, 11 open, one moot and four questions answered. Rows 50–53 record issues introduced and addressed during the rewrite. Rows 54–56 are new open boundaries. Claude’s comparison and Ilya’s rulings remain independent.

## Structure

**Decision.** Compute membership, capture a value and compare that value at the point of use. A review sees the target’s code. A submission sees its governed surface. A derivation has both a shared snapshot and one per child. Those differences are arguments to the same capture operation. Authority remains a separate question.

```text
                       graph at a log prefix
                                │
             ┌──────────────────┴──────────────────┐
             │                                     │
      pack for one task                  seeds → basis → capture
   common, targets, near                  items, records, code
             │                                     │
             └──────────► draft ◄──────────────────┘
                            │
                       admission
                            │
              one revision per draft ID
                            │
              guards + decision + review
                            │
                promotion in Reconcile ───► affected inputs
                            │                      │
                 editorial check frozen      status, attention
                                             and requests
```

The draft can use the slice for admission under M2. The pack is the sole reading context. That distinction explains the unresolved conflict in row 22. For the merge I would keep the common capture operation, the promotion-time comparison and the validation of responses against the pre-response state.

| Mechanism | Present engine | Candidate | Items resolved in whole or part |
|---|---|---|---|
| Recorded inputs and inherited approval | Generation adds broad tier sets before drafting. Per-output sources subtract batch IDs. Separate snapshot builders. | Project exact roots once per view. Select binders against the output graph. Both snapshots pass through `capture` and directional `same`. Co-written relatives still have to be in force. | 23, 40, 42, 49 |
| Editorial equivalence | Search historical reviews up to the promotion line on every comparison. | Record one successful review evaluation at promotion. Follow base links only across those evaluations. | 39, 49 |
| Draft admission | Separate item and brief predicates. The draft primitive also claims semantic validation. | Decode the envelope once. One predicate covers attribution, result type, visibility, IDs, batch order and trigger. Allocate versions only on success. | 2 in part, 19, 28, 44 |
| Packs and reading | Near, dependency surface and review context each traverse the graph. | Direct inputs plus child, sibling and dependency interfaces give near. Context uses the same closure with a single code focus. Delegation descends through intervening tiers. | 4, 29, 30, 45 |
| Import order | Parent order on admission, rank and source checks on promotion. Fixed promotion pool. | Earlier candidates join the readable set incrementally. Rank and exact parents govern approval. A changed peer brings the import back into the pool. | 23, 27, 38 |
| Structural checks | Parent validity delegated to prose. Record prefixes checked in isolation. | Parent groups are M3 data. Counts, missing edges, departure records and record scope are executable. Load compares the store and trace in both directions. | 11, 16, 17, 46–48 |
| Submission checks | Separate change tests for surfaces, scope, runner selection and repair. | Overlay once for evaluation. Compare complete artifacts and declarations at both ends. Check touched requirements and plan citations. | 8, 9, 12, 13, 15, 35–37 |
| Executable evidence | Valid passing tests use submission snapshots. Only failing tests cause persistent drift. | Revisit every test consumer of affected evidence. Replay test and runner failures against accepted code at each horizon. | 1, 3, 10 in part |
| Requests and answers | Separate relevance and response dispatch. Locate incoming review before staging. | `matches` evaluates the subject with or without a proposed result. Resolve claims before staging and locate the response afterwards. Reissue unfulfilled derivations on fresh inputs. | 7, 14, 29, 32, 33 |
| Disputes, rounds and rulings | Dissent on a review and replacement of a revision checked separately by callers. | The dispute predicate itself respects replacement. Gap and dissent rulings retain distinct keys and a shared budget. | 32, 43 |
| Approval and promotion | Decide once, settle the original pool, promote in order. | Expand exact targets inside validation. Rebuild eligibility after each winner, retaining the original priority. Retire competitors and freeze justification with the promotion. | 11, 38, 39, 49 |
| Propagation and attention | Reverse closure over graph inputs with one hop up. Revisit entries by targets and refs. | Compare relation sets, walk entry and current projections, add recorded consumers, intersect open entries with redirects too. File differences supply the cause of automatic reports. | 1, 5, 20, 34, 42 |
| Continuations | Prose union of originating lines. | `continued` takes the first rows for targets and entries plus answered requests, returned handoffs and independent inputs. | 11 |

## Build list

Case names are exact identifiers in the [fixture copy](2026-12-17-d50-codex-fixtures.py). An open row can include a tested improvement. A question records the interpretation implemented for this iteration.

| # | Disposition | Evidence or remaining boundary |
|---|---|---|
| 1 | closed | `case_cross_submission` changes B and checks A’s new status and request on the pass line. |
| 2 | open | `case_unseen_identity` blocks unseen live rewrites and reserved import IDs. A visible ID can still be adopted (`case_derivation_adopts_an_existing_item`). No new-ID allocator for draft labels. |
| 3 | closed | `case_runner_drift` configures a future component ID before the first item. I5 makes that prospective interpretation explicit. A typo can still leave a runner dormant. |
| 4 | closed | `case_deep_handoff` checks both root kinds, target, owned prefix and currency. Ordinary generation retains the narrower rule pinned by `case_generation_slice_adds_what_binds`. |
| 5 | closed | `case_relation_ends` checks both dependency endpoints on the line. `affected` compares each of the four explicit relation lists. |
| 6 | open | An invalid historical record still emits a repair request. A submission cannot correct it. Supersession alone leaves the bad historical row. |
| 7 | closed | `case_derive_refresh` sees the old request lapse and a new one issued for the same tier. |
| 8 | closed | `case_external_signature` changes code for an existing in-scope declaration and checks the external target in the evidence basis. See 50. |
| 9 | closed | `case_plan_scope` requires the refresh finding for an out-of-scope citation. |
| 10 | open | `case_runner_drift` establishes drift on an unchanged governed build. A workspace rerun with empty item basis still has no revision to charge. See 51. |
| 11 | moot | The six policy-bearing primitive definitions disappear. I9 computes continuation, file differences and target expansion. I7 computes overlay and parent validity. I6 selects paths. I5 keeps local schema and M3 table access. |
| 12 | closed | `case_negative_condition` requires a tag violation on an ordinary EARS statement. |
| 13 | closed | `case_retry_surface` holds extraction constant and changes the declaration. See 52. |
| 14 | closed | `case_response_validation` leaves a derivation open when its output fails EARS form. |
| 15 | closed | `case_repaired_by_deletion` removes the offending assertion file and checks the answer ID. |
| 16 | closed | `case_record_tiers` checks both directions. Mixed records fail and empty scope takes PDR. |
| 17 | closed | `case_inventory` exercises I5 load with a missing pending revision. I4’s verifier stays byte-identical. |
| 18 | open | Imports retain the cross-tier common set. `case_import_boundary_separates_only_what_it_read` and `case_unread_parent_is_refused` require some design and intent items to stay invisible. |
| 19 | closed | `case_upward_source` checks atomic refusal before drafting. |
| 20 | closed | `case_restoration` drops a report as soon as the difference disappears. |
| 21 | open | `known_system_siblings_end_each_other`. M6 and D49 still compare the entire generation slice. A new system requirement changes membership. |
| 22 | open | `known_slice_only_parent_is_admitted`. M2 Generation and D47 permit the union. Restricting this needs a ruling. |
| 23 | closed | `case_import_bindings` checks a layer match, another layer and a system-wide requirement. |
| 24 | open | M6 guards still project one candidate. A mutually dependent group of new components needs atomic approval or a different graph. |
| 25 | open | M2 requires earlier parents only. M8 tier order applies at promotion. `case_story_map_candidate_waits_for_a_product_one` admits either draft order. |
| 26 | open | I8 states how the paths-only operation maps to Generate. I1 still exposes two ways to start a scan with different possible inputs. |
| 27 | closed | `case_import_bindings` checks requested paths on the empty scan’s evaluation. The files actually inspected remain in the scan. |
| 28 | closed | `case_import_evidence_only` supplies spurious evidence on a derivation. |
| 29 | closed | `case_response_validation` observes the matching request and required tier at draft time. |
| 30 | closed | `case_second_justification_counts` retains the second ADR. `case_review_skips_the_justification_of_its_own_revision` covers the first. |
| 31 | open | I3 draft results have no decision record payload. Automatic promotion ADRs are the only agent-authored path here. |
| 32 | closed | `case_alternative_expires` observes the request before and after agreement. |
| 33 | closed | `case_staged_review` verifies both the request ID and the staged review locator. |
| 34 | closed | `case_redirect_resurfaces` changes the redirect alone and checks that the deferred target is outside the pass population. |
| 35 | closed | `case_author_is_impact` changes only attribution. |
| 36 | closed | `case_runner_drift` changes only a realization and requires the component runner. |
| 37 | closed | `case_build_manifest` retains Rust code and changes only Cargo.toml. The I7 trigger set is explicit. |
| 38 | closed | `case_import_reconsidered` rejects an unrelated earlier candidate and promotes the waiting one on the same line. |
| 39 | closed | `case_stale_confirmation` interposes a record before promotion. |
| 40 | closed | `case_unscoped_constraint_binds_nothing` covers opening scope. `case_import_bindings` checks actual outputs. |
| 41 | open | `case_review_context` requires children, separating boundaries and their bases. M2 Review includes existing realizations. The breadth of their transitive inputs remains a choice. |
| 42 | closed | `case_slice_consumer` checks membership and attention after a record about a design descendant outside the child’s sources. |
| 43 | closed | `case_replacement_ends_rounds` rejects a new round after a dispute rejection. |
| 44 | answer | I5 Task decodes field types. I8 `admissible` checks meaning, shape of the task result, relation scope and brief completeness. |
| 45 | answer | I6 `capture` selects a tagged test file. Only an exercise intersecting selected code expands to other exercised paths. I8 `code_paths` separately follows a tagged test to the code it tests for M5 repair. |
| 46 | answer | I7 `structural` reports the missing edge, checks surviving kinds and maxima, and checks minima when the set is complete. |
| 47 | closed | `case_departure_reason` requires an accepted record about the item. M4 Dependencies still assigns the explanation’s adequacy to review. |
| 48 | answer | Yes within the ID tier, as M5 classifies a kind change as meaning. I7 checks the projected kind and every affected relation. |
| 49 | closed | `case_editorial_design_preserves_approval` checks equivalence, actual ADR append and continued inheritance. |
| 50 | closed | An external signature target could change while a handoff stayed current. `case_external_signature` checks that a changed target now forces refresh on return. |
| 51 | closed | A non-test failure attached to the whole basis. `case_runner_drift` now checks that component failure spares the product requirement. Workspace failure still covers the matching basis. |
| 52 | closed | Freezing artifact rows prevented supplying missing attribution. `case_missing_attribution` fills a missing name while preserving the known family. |
| 53 | closed | A possible binder could admit a parent missing from the final slice. `case_admission_uses_recorded_scope` now requires that the parent belong to the actual pack or slice. |
| 54 | open | Historical promotions lack the new editorial evaluation. The conservative fallback ends inherited approval on those versions. A migration would need to replay their promotion prefixes. |
| 55 | open | The build-evidence trigger recognizes filenames. A configuration file sharing a basename with a Rust build input can cause an unnecessary wait. |
| 56 | open | I3 leaves evaluation scope untyped. A reader that assumes the old graph check tuple may misread the new import and editorial projections. A shared schema for these two scopes needs a decision. |

## Intended differences

The comparison starts from the [present text](../vibeloom-implementation.md). “Now” refers to the [candidate](2026-12-17-d50-codex-implementation.md). An item number points to the build table above. Diagnostics and trace data are included because a change can be visible there even if the verdict stays the same.

| Input or observation | Present → now | Basis |
|---|---|---|
| Store inventory on load | Stored versions checked individually → duplicate stored refs and missing logged refs also abort. `verify_store` itself is unchanged. | 17, M8 Traces |
| Component named before it exists | Scope left implicit → prospective ID with exact matching when work appears. No reservation, no runner settings change. | 3, M2 Runner |
| Governing capability, story or other ancestor of design through non-system tiers | System-only descent → handoff targets, slice, signatures, criteria, owned prefixes and freshness include system descendants reached through intervening tiers. Intermediates appear only when otherwise required. | 4, M2 Slice, M7 |
| Generation before output is known, including failure | Broad tier seeds with design descent from every binder → governing descent plus basis of potential binders. Unscoped product constraints are excluded as binders. Failures retain this opening scope. | 23, 40, M2 Slice and Generation |
| Successful item draft, including import or zero outputs | Fixed opening slice → recapture against bindings of actual outputs. Admission uses that same actual slice and the pack. A component can inherit the layer of a drafted container. Empty output adds no binders. Existing root membership and relations can still pull in a constraint. | 23, 40, 53 |
| Relation versus identity | Any ID at the tier → a live rewrite requires visibility. Import candidates must be new across all known IDs, including retired and removed items. A visible existing child can still be adopted. | 2, M2 ID and Removal |
| Rootless upward task | Draft attempted → abort before drafting. | 19, M2 Upward proposal |
| Review of a revision with several justifications | All skipped → skip the first in file order only. Its supersession does not exempt its successor. | 30, M2 evidence inputs |
| Editorial decision | Last review on or before promotion line regardless of currency → latest applicable confirmation at promotion with equal structural fields. Successful comparison appends a review evaluation with exact revision and review locator in scope. Pending versions have no frozen result. | 39, M5 change classes |
| Existing logs without those evaluations | A historical review scan could grant equivalence → an unmarked promotion is conservatively treated as meaning. Using this candidate with preexisting logs would need replay at each promotion prefix to retain those classifications. | 39, M5 unsettled class |
| Editorial design promotion | New automatic ADR invalidated inherited approval → inheritance alone tolerates additions justifying intervening editorial promotions with a decision ID and a record on the promotion line. Other records, handoffs, reviews and runs keep their own currency rules. | 49, M6 upstream accept |
| Shapes and records | Parent counts unspecified for broken references → surviving kinds and maxima still checked. Scope mismatch, empty ADR, mixed scope and missing accepted departure record now produce blocks. Kind changes within tier stay legal. | 16, 46–48, M3, M8 |
| Import attempt | Summary alone → additional evaluation scoped by import and requested paths with recorded input refs, including failures and empty scans. Scanned files remain unchanged. | 27, M8 Import |
| Spurious import data on other tasks | Attached to the output state → ignored. | 28, I3 attribution |
| Request-bound generation | Draft sees ordinary task inputs → it also receives live named requests as requested outcomes. The I4 pack format stays fixed. | 29, M2 Request |
| Derive response | Presence of all children sufficed → every output must also pass guards. An admitted but blocked batch can leave the request open. | 14 |
| Old derivation obligation | Context change could silently end it → renew for the exact revision and tier if still due and children remain. A tier with no children drops out. Derive requests are now issued during current-item attention, so REQ order may change. | 7, M5 meaning |
| Review answering a request | Locator lookup before append could fail → validate claims, append once, then obtain locator. A bad claim stages neither answer nor review. | 33 |
| Alternative after agreement or ruling | Request could outlive dispute → only live dissent qualifies. Reject through a dispute bars further rounds even after another dissent on that revision. Replacement keeps drift. | 32, 43, M6 |
| Deferral with redirect | Revisit by entry targets and refs → also use deferred redirects. Pending deferral refs carry redirects. History can conservatively resurface an entry on an earlier deferral’s redirect. | 34 |
| Unsubmitted paths | Path list treated like a permanent report → automatic reasons contain a leading `unsubmitted` and sorted paths. The exact difference must persist. A manual report has one reason and stays human-controlled. | 20, M2 loss of cause |
| Accepted code repair | Surviving code alone could answer → a change to former or resulting non-test paths counts, including deletion and code exercised by the item’s tagged tests. A co-exercised file alone needs its own qualifying link or ownership. | 15, 45, M5 uphold upstream |
| Artifact with changed attribution | Path, role and hash comparison → full row equality for change, scope, plan edits, replacement surfaces, repair and runner selection. Missing attribution can still be completed on a retry. | 35, 52, M2 Evidence |
| Evidence retry | Declarations and reported authors could change → freeze declarations and supplied nonblank author fields, preserve path, role, hash and order. | 13, M7 Submissions |
| Delegated plan | Citations could escape scope → every resulting citation must fall within the handoff slice. Include their basis in impact checks and required tests. Hot-fix planning retains derived scope. | 9, M4 graph |
| Existing touched declaration realizes an item outside the handoff | Automatic refresh → allow the visible target still in force and its basis. Check actual coverage and capture the expanded evidence basis. Changing target meaning forces refresh. The slice itself remains unchanged. | 8, 50, M7 |
| Runner selection, result and persistence | File and test paths only → include declared artifacts. Valid non-test failure on matching accepted work produces drift and code requests keyed by change, runner marker and ID. Revisit submission inputs. Component failures attach to that component, workspace failures to the matching basis. Record-only changes preserve them. | 10, 36, 51, M4 run |
| Negative tags | Subset of EARS tags sufficed → the parsed statement must also have an unwanted clause. | 12, M3 verifies |
| Rust build | Only submitted live bound code triggered CI evidence → also check edits to Cargo.toml, Cargo.lock, config.toml or build.rs with accepted bound code. This conservative filename test includes matching basenames outside the actual build. | 37, M4 run |
| Pass population | Graph walk and a fixed initial pool → add changed relation endpoints on both sides, test targets of intersecting submission bases, pending consumers of generation inputs or sources, and peers of changed outputs. The expansion includes old submissions, so extra checks and requests can appear. | 1, 5, 38, 42, M5 |
| Promotions, rounds and attention | Settle initial pool once → recompute eligibility and settle the expanded pool after each promotion. A proposal’s generation reason and guard details appear together when due. A winner can avoid a transient proposal entry. At exit an approved pending revision can await the next Reconcile in any pass. | 38, 42, M4 reconciled, M6 |
| Trace ancestry and record order | Prose continuation inferred from traversal inputs → earliest target and entry lines, answered requests, returned work and independent inputs explicitly determine sorted origins. Automatic ADR IDs enter the line at promotion. | 11, M2 Change, M8 Traces |

## Harness correspondence

[Source harness](2026-12-17-d48-fixtures.py) and [copy](2026-12-17-d50-codex-fixtures.py) retain the same helper bodies. The source docstring describes the baseline, including its old function count and the normal pass stub. In the added pass cases, `full_pass` executes the implementation in a fresh namespace on the same project and retains the three original finding collectors. It calls the real Reconcile entry point. The ordinary fixture helpers retain their stub.

| Category | Change |
|---|---|
| Translated calls | None. Existing cases still call their original internal entry points with the original parameters. |
| Disputed cases | None. Both surviving `known_` cases run. |
| Fields left unused | None newly unused. In particular the output-specific sources, generation inputs, review basis, imported evidence, rounds, review citations and promotion records still have separate consumers. |
| Known → ordinary | `known_second_justification_is_skipped` → `case_second_justification_counts` (30). `known_unscoped_constraint_joins_a_design_slice` → `case_unscoped_constraint_binds_nothing` (40). |
| Known → ordinary | `known_round_after_a_reject_through_the_dispute` → `case_replacement_ends_rounds` (43). `known_reworded_design_item_ends_inherited_approval` → `case_editorial_design_preserves_approval` (49). |
| Added | 30 cases including `case_justification_is_local`, which distinguishes inheritance from handoff currency. `lawful` and the manual-write check remain active. |
| Mutation scope | `binders` replaces `binds`, `inputs` replaces `basis_inputs`, `near` absorbs `surface`, `admissible` absorbs `briefed`. Added `promote` for the frozen classification and `replacing` for round admission. Remaining swept names retained. |

| I5 boundary | Change in Engine.primitives or relocation |
|---|---|
| Staging | `open_change` also captures entry state values. `changed_states` compares against them. `projections` supplies both horizons and each one-pending variant. `commit` freezes touched states with zero simulated cost. In-memory lines are staged on open. |
| Working paths | `unsubmitted` reads scripted differences, empty by default. The cases do not compute filesystem hashes. |
| Human edits | `sections` supplies the scripted file overrides. `fields` can include text, title and aliases. I9 now compares displayed, current and incoming values and creates removals. |
| Target expansion | Removed `resolve`. I9 `valid` expands exact refs, bare human edits and attention targets against the same prefix. |
| Parsing | One `ears` result replaces `parsed`, `unwanted` and `system_subject` using the same grammar. |
| Schema | `valid_shape` applies the existing shape checker with no parent graph. `parts` supplies the parent groups and the M3 realization alternatives. I7 evaluates counts and edges. The closing fixture check still uses its own full shape validation. |
| Code selection | Removed `paths_for`. I6 `capture` selects evidence paths. I8 `code_paths` selects repair paths. |
| Code fold | `read_code` returns the original submission graph and assertion links from scripted bytes. `accepted` invokes executable I7 `overlay` for each accept. `overlay` and `live_artifact` moved out of the primitive set. |
| Draft | One extra argument carries matching requests. The script exposes those received as `goals`. Scripted results are unchanged. |
| Origins | I9 `continued` computes the ancestry union. The original harness provided no implementation of this primitive. |

## Size

Measured from the first byte of the I5 heading through EOF, UTF-8, final newline included. Functions count all Python function definitions in pseudo blocks, including nested ones. The top-level column excludes nested definitions. Primitives count distinct callable names defined in the I5 tables. I1–I4 match byte for byte.

| Text | Bytes | Lines | Functions | Top-level | I5 primitives |
|---|---:|---:|---:|---:|---:|
| [Present](../vibeloom-implementation.md#i5-primitives) | 57,951 | 1,245 | 101 | 99 | 72 |
| [Candidate](2026-12-17-d50-codex-implementation.md#i5-primitives) | 57,513 | 1,238 | 94 | 92 | 66 |

The size gain is small. The larger change is that six policies previously specified in prose can now be run as written. I would decide on those mechanisms separately from the proposed changes to approval scope.

## Mutation results

Run from the project root on the final [fixture copy](2026-12-17-d50-codex-fixtures.py) and [implementation](2026-12-17-d50-codex-implementation.md).

```sh
python3 v04/archive/2026-12-17-d50-codex-fixtures.py v04/archive/2026-12-17-d50-codex-implementation.md
python3 v04/archive/2026-12-17-d50-codex-fixtures.py v04/archive/2026-12-17-d50-codex-implementation.md --mutate
```

The ordinary run exits successfully. Mutation mode exits 1. Unmatched text replacements count against that exit status. A stale replacement never executed. The original named edits, harness edits and all three exception lists are unchanged. The node sweep distinguishes a failed assertion from an exception in the first failing case.

```text
203 of 203 cases behave as stated
34 of 161 named edits fail a case
token sweep: 430 of 444 distinct edits fail a case, 2 are excused, 1 listed as unpinned, 11 survive
node sweep: 475 edits, 383 fail a case's assertion, 43 raise an error in their first failing case, 2 are excused, 47 survive
97 of 116 edits to the harness fail a case
```

| Text replacement table | Failed a case | Stale | Survived after running |
|---|---:|---:|---:|
| NAMED | 34 | 127 | 0 |
| HARNESS | 97 | 19 | 0 |

### Token sweep

Every printed survivor follows verbatim. The last three lines give the surviving edits counted separately by the unchanged lists, replayed against this same text.

```text
SURVIVED same line 362: if k.id == a.id and a.revision < k.revision <= b.revision}  =>  if k.id == a.id or a.revision < k.revision <= b.revision}
SURVIVED same line 362: if k.id == a.id and a.revision < k.revision <= b.revision}  =>  if k.id == a.id and a.revision < k.revision >= b.revision}
SURVIVED same line 362: if k.id == a.id and a.revision < k.revision <= b.revision}  =>  if k.id == a.id and a.revision <= k.revision <= b.revision}
SURVIVED same line 363: appended = {p.id for p in records() if p.justifies in joins and p.decision_id  =>  appended = {p.id for p in records() if p.justifies in joins or p.decision_id
SURVIVED same line 364: and any(p.id in c.records and p.justifies in c.promoted for c in lines())}  =>  or any(p.id in c.records and p.justifies in c.promoted for c in lines())}
SURVIVED same line 364: and any(p.id in c.records and p.justifies in c.promoted for c in lines())}  =>  and any(p.id in c.records or p.justifies in c.promoted for c in lines())}
SURVIVED pack_for line 430: record_ids(common | targets | around),  =>  record_ids(common & targets | around),
SURVIVED pack_for line 433: key(latest_review(state(roots[0]))) if task == "round" else None)  =>  key(latest_review(state(roots[-1]))) if task == "round" else None)
SURVIVED generate line 910: if z.ok and task != "handoff":  =>  if z.ok or task != "handoff":
SURVIVED generate line 910: if z.ok and task != "handoff":  =>  if True:
SURVIVED generate line 932: u.inputs = b  =>  pass
EXCUSED generate line 902: require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))  =>  require(len(roots) == 1 and unresolved(latest_review(state(roots[-1])),"dispute"))
UNPINNED generate line 920: match_answers(c,answer_ids,h)  =>  pass
EXCUSED generate line 935: reconcile_pass(c,ids_of(u.outputs),False)  =>  pass
```

### Node sweep

Every printed survivor follows verbatim. The final two lines identify the surviving edits counted separately by EXCUSED_NODES.

```text
SURVIVED binders line 284: without `not i or p.id not in i.departs_from`
SURVIVED binders line 289: without `ears(p)`
SURVIVED design line 301: `set(ids) & g.keys()` without its right side
SURVIVED design line 303: without the filter `tier(k) == 'system'`
SURVIVED design line 303: only the rest of `reached`
SURVIVED capture line 308: only the first of `g[k].owns`
SURVIVED capture line 313: only the first of `records()`
SURVIVED capture line 317: only the first of `tests`
SURVIVED generation_basis line 335: only the first of `writes`
SURVIVED generation_basis line 334: `g | {i.id: i for i in writes}` without its right side
SURVIVED generation_basis line 336: `binders(tier(i.id), projected, i) & g.keys()` without its right side
SURVIVED generation_basis line 334: only the first of `writes`
SURVIVED generation_basis line 334: only the rest of `writes`
SURVIVED editorial line 344: without `e.checks == ['review']`
SURVIVED equivalent line 347: without `b.id == a.id`
SURVIVED same line 361: only the rest of `pairs`
SURVIVED same line 361: without the filter `k.id == a.id and a.revision < k.revision <= b.revision`
SURVIVED same line 361: only the rest of `history('promoted')`
SURVIVED same line 363: only the first of `records()`
SURVIVED same line 362: without `k.id == a.id`
SURVIVED same line 362: without `a.revision < k.revision <= b.revision`
SURVIVED same line 363: without `p.justifies in joins`
SURVIVED same line 363: without `p.decision_id`
SURVIVED same line 363: without `any((p.id in c.records and p.justifies in c.promoted for c in lines()))`
SURVIVED same line 364: without `p.id in c.records`
SURVIVED same line 364: without `p.justifies in c.promoted`
SURVIVED same line 364: only the rest of `lines()`
SURVIVED near line 402: `ps.intersection(i.depends_on) & g.keys()` without its right side
SURVIVED pack_for line 424: `targets | around` without its left side
SURVIVED pack_for line 410: only the rest of `g.values()`
SURVIVED pack_for line 430: `common | targets | around` without its left side
SURVIVED pack_for line 430: `common | targets` without its right side
SURVIVED pack_for line 430: `common | targets` without its left side
SURVIVED generate line 906: always `[q for q in outstanding() if q.id in answer_ids]`
SURVIVED generate line 910: without `z.ok`
SURVIVED generate line 910: without `task != 'handoff'`
SURVIVED generate line 906: without the filter `q.id in answer_ids`
SURVIVED generate line 906: only the first of `outstanding()`
SURVIVED generate line 910: another string for `handoff`
SURVIVED import_ready line 1082: without `set(parents) <= intended.keys()`
SURVIVED promote line 1138: only the first of `pending(x.id)`
SURVIVED promote line 1135: another string for `superseded`
SURVIVED promote line 1141: always `generation_of(x).reason`
SURVIVED promote line 1141: another string for `downward`
SURVIVED replacing line 1156: without `ref(x) in d.targets`
SURVIVED replacing line 1157: only the first of `rulings('dispute')`
SURVIVED unresolved line 1161: without `k == 'dispute'`
EXCUSED_NODES generate line 892: another string for `import`
EXCUSED_NODES lineage line 1071: without `u.outcome == 'ok'`
```
