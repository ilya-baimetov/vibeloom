# VibeLoom implementation (v04)

> Tags `(Dn)`, `[PROPOSED Pn]` and `[OPEN On]` resolve in [decision-register.md](decision-register.md). Section I4 is retired (merged into I3).

## I1. Engine boundary

The core holds the contract stack and the checks. It does not depend on the host, and it meets the host at two ports. v04 ships one thin adapter, for BMad or the host agent [PROPOSED P6, P26] (D15; release pinning [OPEN O7]). P26's two ports replace P6's five. M10 owns the responsibility split and the D14 principle.

| Port | Direction | Carries |
|---|---|---|
| `in` | host → VibeLoom | Submissions with provenance and declaration evidence (I3)<br>Test runs and CI evidence (I5, I6)<br>Artifact changes, including code hot-fixes<br>Problem reports [PROPOSED P7]<br>Host-native IDs |
| `out` | VibeLoom → host | Handoffs: the contract slice, with EARS IDs as completion criteria (I3)<br>Repair requests and evidence requests (I8)<br>Findings (I7) and submission verdicts (I3)<br>IDs minted where the host has none (I2) |

- **Adapter duty** [PROPOSED P6]. The adapter maps host artifacts onto I2 items and I3 submissions. It does no orchestration and no scheduling. If the host can't supply some evidence, the adapter reports it as missing. The check then returns `incomplete` (I7), never a violation [OPEN O10].
- **Human decisions** do not cross a port. They enter through `reconcile` (I9) as I8 `decision` records.
- **Model attribution.** The I10 header lists every model and family. Each `reconcile` record lists its participants (I8).

## I2. Items, IDs, links

**Identity** (`traced`, M3; D25) [PROPOSED P28]. IDs are validated against the grammars below and the I13 registry; host-native ID adoption and cross-host allocation remain [OPEN O8].

```text
item    ^(INT|PRD|USM|DOM|SYS|L4|TST)-[A-Z][A-Z0-9]{1,3}-[0-9]{3,}$
record  ^(CHG|RCN|DEC|QUE|FND)-[0-9]{3,}$
```

[PROPOSED P28] Tier codes are closed. I13 defines the registered kind codes and their `tier` values.

**Item** [PROPOSED P26].

```text
{id, tier, kind, text, derives_from[], links[]{rel,target}, route?, route_reason?, revision, status, approval?{decision, via?}}
```

[PROPOSED P15, P26] A revision identifies one version of an item's content, routing and outgoing links; the engine assigns a fresh revision on every change (I13), so a superseded revision never becomes current again. Evidence names the revisions examined. Status changes preserve revisions. Only contract items carry `approval`, reconstructed from I8 records.

| Relation [PROPOSED P15] | Source → target |
|---|---|
| `derives_from[]` | Contract or design item → parent |
| `links[].rel = verifies` | Test → EARS item |
| `links[].rel = realizes` | C4-L4 signature → domain item |

[PROPOSED P15] Index IDs and reverse links in memory. Intent items are roots. Validate other parents against M3 [OPEN O4]. Traverse dependencies and dependants, including both neighbourhoods of an edited link.

**Status** (D20, D29). Evaluate in table order.

| Status | Current evidence |
|---|---|
| `drift` | A disagreement or confirmed violation remains current, including an unresolved veto. |
| `check` | Evidence is insufficient or invalidated (new vs stale is read from history, M11). |
| `ok` | Current evidence confirms all applicable obligations. |

[PROPOSED P25, P26] Invalidate affected evidence, including tests whose governing revision changed. Outstanding required tests leave status `check` unless a disagreement remains current, even after D28 approval. Review and decidable checks alone can establish `ok` only where no test obligation applies.

## I3. Delegated work and evidence

[PROPOSED P6, P7, P17] Send the governing I2 revisions, relevant design and signatures, goal, reasons and completion criteria through `out`. Receive submissions through `in`. A returned plan supplies ordered entries, contract citations and any accompanying prose.

**Submission** [PROPOSED P26].

```text
{work_id, input_revisions[], artifacts[]{ref,rev,model,family},
 declaration?{revision, signatures[]{id,path,sig,realizes[]},
             declared_at, validated_at?, validation_ok?, fill_started_at?},
 extracted[]{path,sig}, runs[], ci_evidence}
```

[PROPOSED P17] `work_id` is the host's opaque correlation key, outside I2's ID grammar. `input_revisions[]` contains `{id,revision}` pairs. Resolve each `{ref,rev}` to the submitted artifact and its items. Compare each test producer's family with every code producer whose work it tests. I5–I6 supply execution evidence. I10 specifies January provenance.

**Declaration and extraction** (D5, D14) [PROPOSED P16, P26, P29, P31].

1. Capture the declaration revision and `declared_at`. Validate each signature against current domain items through `realizes[]`. Record `validated_at` and `validation_ok` against that declaration.
2. Record `fill_started_at` and the resulting code revision. Extract signatures from that revision. A final snapshot alone cannot establish order.
3. Match normalized signatures by owner path and name to declared IDs. Preserve visibility, ordered parameter types, return type and generic constraints. Ignore formatting. Report missing, extra and changed signatures separately.

[PROPOSED P29, P31] JAN3 uses one restricted `syn` extractor for Rust `pub` signatures and I10's code count. Unsupported syntax, unavailable extraction or ambiguous mapping leaves comparison `incomplete`. An unavailable count is unknown.

**Submission verdict** (D14) [PROPOSED P25]. Any I7 `block` means `reject`, even alongside `incomplete`. Otherwise, `incomplete` withholds the verdict and requests evidence through `out`. Otherwise `accept`.

[PROPOSED P17] Return affected IDs, revisions, findings and evidence. Recheck repaired work against current inputs.

## I5. EARS→test evidence

Per-tier test kinds ([PROPOSED P5]) and the non-mechanical limits of test generation live in M8; delegation and after-the-fact enforcement live in M10; EARS forms live in I13. VibeLoom parses host-supplied test tags and reads execution evidence from `submission` records received through `in` (I1, I3) to feed I7 (`test-trace`, `coverage`, `run`, `untraced`).

**Test tags** (`traced` M3, `covered` M8; D10, D14) [PROPOSED P22, P26, P28]:
- Every test carries at least one machine-parseable `ears:<ID>` tag (for example `ears:PRD-REQ-012`) naming a live I2 EARS item ID (host-native mapping stays [OPEN O8]).
- A negative test for an `If … then` item (including a compound statement containing an `If … then` clause, I13) also carries `negative:<ID>` matching one of its `ears:<ID>` tags (for example `ears:PRD-REQ-012 negative:PRD-REQ-012`). `negative:<ID>` is the only negative-test tag.
- Tags sit in a host-idiomatic structured slot (attribute, runner tag, or comment immediately preceding the test definition) so a thin parser extracts `(test_id, item_id, is_negative)` without a custom runner.
- Each `(test_id, item_id)` registers a `verifies` link in I2 [PROPOSED P15]. I7 `test-trace` validates both tags.

**Routing and coverage** (`covered` M8; D10) [PROPOSED P22]:
- Routing lives on each EARS `item` (I2): `route` (`property` | `example` | `untestable`) and `route_reason` (required when `untestable`).
- Tags establish structural coverage only; coverage predicates and dispositions are defined once, in I7 `coverage`.

**Execution evidence** (`runs-green` M8, `covered` M8; D13, D21) [PROPOSED P22, P25, P26]:
- `submission.runs[]` binds `work_id`, governing `input_revisions[]`, and submitted `{ref, rev}` pairs for tests and code (I3) to:
  1. **Run outcomes** (`{test_id, outcome: pass | fail | skipped | unrun, item_ids[]}`) for `run` (I7).
  2. **Requirement-linked trace** (code units exercised only by tests with resolved `verifies` links, excluding untagged or unresolved tests) for `untraced` (I7; D13; granularity [OPEN O9]; LATER in I14).
- `submission.ci_evidence` carries contract-activation evidence (I6) for `run`.
- Missing or stale execution evidence (revisions not matching current inputs or submitted `{ref, rev}`) is handled by I7 (never a pass).

## I6. Language bindings

M9 owns binding scope, the ladder and future work. This section covers only the Rust reference binding [PROPOSED P10].

**Rust reference binding (`contracts` 0.6.11)** (D21):
- v04 targets the stable `contracts` crate v0.6.11 (2026-10-05): `#[requires]`, `#[ensures]` (`old(...)` supported only in `ensures`), `#[invariant]`, `debug_*`/`test_*` variants, and a trailing message string carrying the readable EARS ID (for example `"DOM-INV-004"`, I2 [PROPOSED P28]; [OPEN O8]).
- `core::contracts` is not used: it is nightly-only experimental (`rust-lang/rust#128044`), supports `requires`/`ensures` only, and lacks invariants (D21).

**EARS → Rust `contracts` 0.6.11 mapping** [PROPOSED P8, P28] (D21):

| EARS form / category (I13) | Rust `contracts` 0.6.11 construct | Binding notes |
|---|---|---|
| Ubiquitous on aggregate | `#[invariant(<pred>, "DOM-INV-004")]` | On the aggregate `impl` block; promote to `compiler-type` (valid-state newtypes/enums) where statically expressible (D22). |
| Event-driven (`When <X>`) | `#[ensures(<post>, "PRD-REQ-012")]` | On the method handling `X`, bound via declared C4-L4 signatures (M6, I3); `old(...)` is valid only inside `#[ensures]`. |
| State-driven (`While <Z>`) | Implication (`!Z \|\| Y`) in `#[ensures(..., "<ID>")]` or `#[invariant(..., "<ID>")]` | Use `#[ensures]` (with `old(...)` for pre-state guards) for transitions and `#[invariant]` for persistent state. |
| Unwanted (`If <X>, then <Y>`) | Postcondition on the `Err` path in `#[ensures(..., "<ID>")]` | Assert that `X` (via `old(...)` for pre-state) yields `Err` satisfying `Y`. **Never** `#[requires]`: an `If`-item obliges the system to handle `X`, not the caller to avoid it (D21). Its test obligations (a `negative:<ID>` test where applicable) are set by I7 `coverage`. |
| Optional (`Where <F>`) | `#[cfg(feature = "<F>")]` | Gates the contract attribute carrying `"<ID>"`. |
| Timing, sequence, cross-component, UX, NFR | None (no contract) | Map to tests (I5) or runtime monitors (M9, D21). |

`#[requires]` remains available for genuine caller preconditions outside `If … then` items [PROPOSED P8].

**CI contract evidence** (`runs-green` M8, `run` I7; D21) [PROPOSED P8, P25, P31]:
Contracts are never switched off in CI. `submission.ci_evidence` (received through `in`, I1, I3) must establish both:
1. **Build and manifest check**: no flags, features, or profiles strip contracts (`debug_*` accepted only with debug assertions enabled in CI; `test_*` only when CI runs the test harness).
2. **Activation probe**: a deliberately violated contract fires under the CI profile (I14).

Disabled contracts and missing `ci_evidence` are evaluated by I7 `run`.

**Verification rungs** [PROPOSED P9, P13, P26] (M9, I10; D21, D22):
Each governed item logs its highest-precedence active, uncontradicted `rung` in `items[].rung` (I10), independent of `findings[].check_class`:

| Precedence | `rung` | Active evidence required |
|---|---|---|
| 1 | `compiler-type` | Statically enforced by the type system or static proof via linked C4-L4 / static obligations (Kani and Verus: M9) |
| 2 | `contract` | Active `contracts` attribute carrying `"<ID>"` under passing CI contract evidence (`run`) |
| 3 | `test` | Passing EARS-tagged tests (`test-trace`, `run`; I5) |
| 4 | `monitor` | Registered active runtime monitor linked to `<ID>` with no active violation |
| 5 | `none` | Failing, incomplete, stale, or absent verification evidence (including `untestable` without a monitor) |

## I7. Check catalogue

[PROPOSED P13, P25, P26, P33] Evaluate each predicate separately. I10 records its family, predicate, affected IDs, class, disposition and evidence. D means `decidable` over structured inputs, M means `mechanical` tool observation and H means `heuristic` semantic judgment.

[PROPOSED P25] Only D and M may `block`. Heuristic violations `flag`. Missing or stale evidence gives `incomplete` and never passes [OPEN O10]. Distinguish unavailable evidence from an established omission or violation. A reviewer-confirmed violation enters I8 and prevents `ok` until reconciled (D2). A `flag` alone does not block delivery. Permitted exceptions can close without repair. Deferral preserves disposition and status. Whether any heuristic predicate should block remains [OPEN O14].

| Check | M rule | Predicates and dispositions [PROPOSED P25, P26] | Evidence |
|---|---|---|---|
| `graph` | `traced` | Missing, malformed, duplicate, reassigned or reused ID, invalid or missing parent, dangling link or derivation cycle → D `block`. | I2, I13 |
| `authority` | `approved-contract`, `tier-contract` | Current contract revision without valid approval, invalid D28 lineage or review, indirect upward acceptance or deferral referencing no finding → D `block`. Permitted same-family fallback → D `flag`. | I8 |
| `ears-form` | `ears-in-tier` | Invalid requirement or invariant syntax → M `block`. | I13 |
| `test-trace` | `traced` | Missing, malformed or unresolved EARS tag, or a `negative:<ID>` without a matching resolved `ears:<ID>` → D `block`. | I5 |
| `coverage` | `covered` | Missing route → D `incomplete`. Empty `untestable` reason → D `block`. Reasoned exemption → D `flag`. Require a linked test per testable item and a linked `negative:<ID>` test for each testable If-item, including compounds. A gap → D `incomplete` during its open test handoff, otherwise D `block`. Behavioural gap → H `flag`. | I5 |
| `run` | `runs-green` | Failed, skipped or demonstrably unrun required test, or disabled CI contracts → M `block`. | I5, I6 |
| `independence` | `independent` | Test and tested code share a producer family → D `block`. | I3 |
| `signatures` | `declare-extract` | Proven order violation, fill without successful validation, missing or invalid domain links, or unequal normalized signatures → D `block`. Missing timestamps or unavailable comparison → D `incomplete`. Domain incompatibility → H `flag`. | I3 |
| `status-log` | `item-status` | Omitted affected item, unsupported status, missing change line or required field, agreement at zero rounds, or status `check` or `drift` without an open request, queue target or active deferral → D `block`. | I2, I8, I10 |
| `reconciliation` | `reconciled` | Resolution contradicts current executable evidence or favours the spec without a review reference → D `block`. Inadequate review → H `flag`. Exhausting rounds yields `escalated` in I8. | I8 |
| `plan` | `traced` | Missing or unresolved contract citation → D `block`. Restated requirement → H `flag`. | I2, I3 |
| `tier-scope` | `ears-in-tier` | Out-of-tier subject → D `flag`, classified as a subject leak only for a lower-tier entity. Restatement or semantic leak → H `flag`. | M5, I13 |
| `design` | `design-checked`, `independent` | Missing cross-model review or architecture justification → D `block`. Misalignment or disputed triviality → H `flag`. Non-trivial changes escalate through I8. | I8 |
| `untraced` | `covered` | Code exercised by no requirement-linked test → M `flag`. Missing trace evidence → M `incomplete`. | I5 |

[PROPOSED P26] **Authority.** Resolve `approval.decision` to a human `decide`/`accept` targeting this revision directly or an ancestor revision on its derivation chain. For indirect acceptance, match the exact digest target `{id,revision}`, its `approval_root` and its `refs[]` to the downward reconcile named by `via`. That reconcile must cover the item and cite affirmative, revision-bound agreement from a different model and no current failing linked evidence at acceptance (D28). Require another family wherever configured. Missing review holds a proposal. Making it current without agreement blocks. Upward changes require direct acceptance.

[PROPOSED P26] **Signatures.** Require `declared_at < validated_at < fill_started_at` and `validation_ok = true`. Resolve every declared `L4-SIG` to current DOM items.

[PROPOSED P21] Unit-test coverage of all eleven named rules and the permitted predicate classes and dispositions.

## I8. Reconcile loop

M11 owns the meaning of `item-status` and `reconciled`; I7 owns the predicates of `authority` and `reconciliation`. This section runs them. Everything here is [PROPOSED P26] unless tagged otherwise.

**Pass.** One pass per change, in order, with no parallel dispatch.

1. **Scope.** Walk `derives_from` and `links[]` both ways from the changed items (I2). Each affected item, new ones included, takes status `check`, unless a disagreement is still current, in which case it stays `drift` (D29). No item newly becomes `drift` here.
2. **Execute first.** Through `out`, request evidence from the linked tests and contracts that are current against the item's revision. A current failure makes the item `drift`, and nothing overrides it (D18). A pass settles only what it covers. Stale tests are not evidence; regenerated tests are requested through `out` (D13).
3. **Check and review.** Run the applicable I7 checks. What they leave unsettled, and every executable failure, goes to a reviewer model. Spec against code: the code is presumed wrong, and a spec-favouring resolution must cite this review (D16). Child against parent: no presumption. Review picks the side to repair and never clears an executable failure (D18). A **confirmed violation** (a heuristic flag the reviewer confirms, or a decidable or mechanical flag that is not a permitted exception) makes the item `drift` without blocking delivery [PROPOSED P25]. **Permitted exceptions** are a reasoned `untestable` route and a same-family reviewer when no other family is configured.
4. **Rounds.** If the side is still unclear, the D17 participants (author, counterpart and inconsistency finder, or two cross-reviewers) run rounds, up to a configurable limit that defaults to 3 (D17's "about 3"). Agreement settles only what cannot be executed (D18) and returns to step 5; no agreement gives a `rounds` entry.
5. **Outcome.** Each affected item takes one row of the table below; items with different outcomes get separate `reconcile` records, so each record has one outcome.
6. **Close.** Write the records and new queue entries to the change line (I10).
   - An item is `ok` when, on its current revision, no disagreement, confirmed violation, `block` or `incomplete` finding is current and current passing tests meet every test obligation (D10, D29). Permitted exceptions do not prevent `ok`; families outside the active cut (I14) are not applicable [PROPOSED P31]. Otherwise the item is `drift` if a disagreement or confirmed violation is current, else status `check`.
   - A reconcile is `settled` only when all its items are `ok`; `settled_by` is `test` (executable evidence decided), `review` (step-3 checks or review decided) or `models` (rounds decided).
   - Every item left at status `check` or `drift` has an open request, an open queue target or a `defer`.

| Case | Action | Outcome |
|---|---|---|
| No disagreement after steps 2–3 (including an unchanged dependant) | None; step 6 sets the status. | `settled`, or `waiting` on a test or evidence request |
| Contract item re-derived downward; `authority`'s D28 predicates hold | Becomes current with `approval{decision: <root decide>, via: <the reconcile that re-derived it>}` and is a target of the pass's `digest` (one per `approval_root`). One root `decide` covers the cascade PRD → USM → DOM (D28). | `settled`; `waiting` while tests are outstanding |
| Same, reviewer evidence missing | Proposal held; a review request opens. | `waiting` |
| Same, reviewer disagrees or current evidence contradicts it (D28 b, c) | Proposal held; item `drift`; steps 3–4; on agreement, apply this table again. | `waiting` on repair, or `escalated` at the shared round limit; repeated agreement never overrides unchanged failing evidence |
| Upward change to an approved contract item | Proposal with `base` plus an `approval` entry; the item is `drift` because spec and code disagree, until `decide`/`accept` (D28; [OPEN O2]). | `waiting` |
| Direct contract edit, including a directly authored new item (no `base`) | Proposal plus an `approval` entry; the current revision, if any, keeps its evidence-derived status, and a new item has status `check`. | `waiting` |
| Design item change | Justification and cross-model review (I7 `design`). Confirmed trivial: applied and rechecked. Otherwise, or if the classification is missing or disputed: `architecture` entry [OPEN O5]. | `settled`, `waiting` while tests or evidence are outstanding, or `escalated` |
| Repair to code, tests or the plan | Repair request through `out`; the result returns as a submission (I3). | `waiting` |
| No agreement within the limit | `rounds` entry (D17) | `escalated` |
| Problem report through `in` | Store a `problem` entry with any affected targets [PROPOSED P7]. | Queue only; a later repair or disagreement enters reconciliation separately |

**Decisions** (through `reconcile`, I9).
- **Refused:** a decision naming a superseded target or a rejected proposal; an accept naming two competing proposals for one item, or with an empty `targets[]` on an entry that has competing proposals.
- **Accept** on a live proposal makes it current and starts a new pass from it. Accept on a `rounds`, `problem` or due `deferral` target without a proposal keeps the current revision and rechecks it; a persisting disagreement opens a repair request for the counterpart or a renewed escalation, and acceptance never clears a current executable failure (D18). Only a contract revision records `approval.decision` (I2).
- **Reject** retires each rejected proposal and keeps the current revision; `redirect` lists where the next pass starts (repair the counterpart, or re-derive). A **veto** is a reject naming a subset of a `digest`'s current targets: only those close, each becomes `drift`, and the redirected pass starts from them (D28).
- **`defer`** appends a decision referencing the original findings, a `deferral` entry for the affected targets and, per direction, a new `deferred` reconcile whose direction comes from the `RCN-` named in each finding's `evidence` (none if no reconcile raised the finding); status and disposition stay, and the entry shows once `revisit_on` passes, or at once if omitted (D2). A verdict never sets a correctness label (I10).

**Records.** Append-only, keyed by stable IDs (I2).

| Record | Fields |
|---|---|
| `reconcile` (`RCN-`) | `{id, item_ids[], direction, participants[]{role,model,family}, rounds, model_agreed, outcome, settled_by?, repair_ref?, queue_ref?, evidence_refs[], tokens, wall_time}`. `direction` is `up` or `down` (opposite directions get separate records); `rounds` counts distinct round numbers; `model_agreed` needs `rounds > 0` and survives a later escalation. |
| `decision` (`DEC-`) | `{id, change_id, kind, verdict?, targets[]{id,revision,base?}, redirect[]{id}?, refs[], reason, decided_by, revisit_on?}`. `redirect` is required on every reject; `decide` references a queue entry; `defer` references at least one finding and any queue entry it defers; an empty `targets[]` covers every open target except in the refused case. |
| `queue_entry` (`QUE-`) | `{id, kind, targets[]{id,revision,base?}, refs[], reason, approval_root?, evidence_refs[]}`, stored and logged in the change line's `queue[]`. A `digest` has `approval_root`, and its `refs[]` names every reconcile that auto-accepted one of its targets. An auto-accepted item's `approval` is rebuilt from the digest target matching its `{id, revision}`: `decision` = `approval_root`, `via` = the reconcile in `refs[]` whose `item_ids[]` contains the item. |

**Queue.** The only place waiting on a human is recorded; item status never shows it. A target stays open until a decision on the entry covers it or it is superseded: a current target when a newer revision of the item becomes current; a proposed target when its `base` is no longer current or a newer proposal for the item exists. An entry is open while any target is open; a targetless `problem` stays open until a `decide` references it. A `digest` needs no acknowledgement; an optional `decide`/`accept` closes the selected targets without changing their approval lineage or starting a pass.

## I9. Engine interface

[PROPOSED P19, P23, P26] The CLI and library expose the same JSON operations without a server.

| Operation | Input | Result |
|---|---|---|
| `generate` | Target tier, source IDs and revisions | Derived contract or design items, or a delegated handoff |
| `check` | Item IDs or submission | I7 findings, statuses and the I3 verdict when available |
| `reconcile` | Changed IDs and entry tier, or an I8 human decision | Reconciliations, decisions, findings and affected queue entries |
| `query attention` | Project | Open queue targets, including digests, standalone problem reports and due deferrals, with revisions, reasons and evidence |
| `query graph-cut` | IDs, direction and depth | Selected items and traversed I2 links, revisions and statuses |

[PROPOSED P19] Return `operation`, `data`, the applicable `change_id` and I10's `items[]` and `findings[]`. Follow I3 verdict precedence.

[PROPOSED P26] `reconcile` accepts `decide` with `accept` or `reject`, or `defer` referencing a finding. Require a non-empty `redirect[]{id}` on rejection. Validate references and apply I8's target, supersession and competing-proposal rules before changing state. Derive attention per target from stored entries, decisions and revision history.

[PROPOSED P11] The minimum workbench query set remains [OPEN O13].

## I10. Change log

M13 says what is measured and why. This section gives the JSONL schema the engine writes after every change (D26). Lines are never rewritten. Everything here is [PROPOSED P26] unless tagged otherwise.

Four things moved downstream to `v04/experiments.md`: the Conduit replay script, small-model best-of-k, the rung-share formula and the metric denominators. The register's Removed / moved list records the move.

| Line type | Fields |
|---|---|
| `header` | `{engine_version, models[]{model,family}, binding, code_unit}`. One per run. |
| `change` | `{change_id, entry_tier?, items[]{id,revision,status,rung?}, findings[]{id,check,predicate,item_ids[],check_class,disposition,evidence,deferral_ref?}, reconciliations[], decisions[], queue[], contract_items, code_items, tokens, wall_time}` |
| `label` | `{change_id, reconcile_id, correct, labeller, evidence}` |

| Field | Values |
|---|---|
| `entry_tier` | An I13 tier name (`intent`, `prd`, `usm`, `domain`, `system`, or `code` for a hot-fix, D20); null for a standalone problem report or a decision-only line. |
| `items[].status` | `ok`, `check`, `drift` (D29) |
| `items[].rung` | `compiler-type`, `contract`, `test`, `monitor`, `none` (I6) |
| `findings[].check`, `.predicate` | The I7 check family and the predicate that fired; `evidence` names the originating `RCN-` when a reconcile raised the finding |
| `findings[].check_class` | `decidable`, `mechanical`, `heuristic`. This field records what D26 calls the "rung that caught each issue" [PROPOSED P13]. |
| `findings[].disposition` | `block`, `flag`, `incomplete`. For a same-change deferral, `deferral_ref` names the decision; later deferrals resolve through `decisions[].refs[]`, and no prior line is rewritten. |
| `reconciliations[]`, `decisions[]`, `queue[]` | The I8 records this change created. Together with the queue kind, `direction`, `rounds`, `model_agreed` and `outcome` give D26's direction, rounds and escalations. The per-reconcile `tokens` and `wall_time` split effort by direction. |
| `tokens`, `wall_time` | Totals for the change. Effort that belongs to no reconcile counts as overhead. |

**Size counting** [PROPOSED P29].
- `contract_items` counts the current INT, PRD, USM and DOM items (D3).
- `code_items` counts extracted C4-L4 public signatures (`code_unit: "l4-pub-sig"`). It uses the same extractor as `signatures` (I3).
- `code_items` is 0 before code exists and `null` when extraction is unavailable; the ratio is `unknown` in either case.
- This unit may put Conduit well under 10x. The paper reports the ratio either way.

**Labels.**
- `agreed_but_wrong` is derived, not stored. It is `model_agreed ∧ ¬correct`, using the latest `label` for that reconcile.
  - Without model agreement it is `null`; with agreement but no label it is `unknown`.
- A human verdict never sets `correct`.
- In the Conduit run, labels come from the scripted expected outcomes. How labels are obtained anywhere else is [OPEN O12].

**January provenance** [PROPOSED P30].
- In the Conduit run, the harness acts as the adapter and calls the models directly, for example Opus for tests and Astra for code.
- For each `work_id`, it records in `submission` (I3):
  - each artifact's model and family;
  - the revision-bound events declared → validated → filled → extracted.
- Direct calls make this record possible, but they do not establish order or family on their own.
- Getting the same provenance from BMad is a v05 question.

## I11. v04 engine acceptance

[PROPOSED P21, P25, P26, P31] Start each revisioned fixture with a passing case. Mutate inputs independently and assert the predicate, class, disposition, affected IDs and applicable I3 verdict. Supply semantic judgments as fixture inputs. I14 assigns the delivery cut.

| Check fixture | Mutations and expected results |
|---|---|
| `graph` | Accept `TST-E2E-001` and a rename preserving its ID. Reuse an ID, remove a parent or introduce a cycle → `block`. |
| `authority` | Invalid ancestor, same reviewer model, unused available family, unauthorized upward acceptance or unreferenced deferral → `block`. Permitted same-family fallback → `flag` without a repair requirement. Missing review → `waiting` with a request. Disagreement → rounds. Current contradictory evidence prevents auto-acceptance and triggers repair. |
| `ears-form` | Parse all five forms; accept `Theme` and `IfConfig` as entity names and reject a doubled terminal period. Parse `When a user submits, if the title is empty, then the system shall reject the request.` uniquely as a compound containing `If`. Remove a required comma or `then`, or supply a blank subject (`The shall respond.`) or response → `block`. |
| `test-trace` | Resolve `ears:PRD-REQ-012`. Remove or corrupt a tag, reference a retired item, or use an unmatched `negative:<ID>` → `block`. |
| `coverage` | Remove the sole test or relevant `negative:<ID>` → `incomplete` during an open handoff, otherwise `block`. Missing route → `incomplete`. Reasoned `untestable` If-item → `flag` and exemption without repair, empty reason → `block`. Unrelated tagged test → behavioural `flag`. |
| `run` | Fail, skip or demonstrably omit a required run, or disable CI contracts → `block`. Stale evidence → `incomplete`. |
| `independence` | Same producer family → `block` and `reject`, even with passing tests and missing declaration timestamps. Missing attribution alone → `incomplete` with no verdict. |
| `signatures` | Formatting-only change passes. Reverse events, fill after failed validation, break a domain link, add or remove a signature, or change only a return type → `block`. Snapshot alone or unavailable extraction → `incomplete` with no verdict. Semantic mismatch → `flag`. |
| `status-log` | Invalidation → status `check` unless current `drift` persists. Rechecked unchanged dependant → `ok`. Omit an affected item, log line or required follow-up, claim unsupported `ok`, or record agreement at zero rounds → `block`. |
| `reconciliation` | Override a failing test or favour the spec without review evidence → `block`. Poor review → `flag`. Exhaust rounds → `escalated`. Refuse acceptance of incompatible alternatives. Defer earlier findings from both directions in one decision (one `deferred` reconcile per direction); after restart, recover the deferred outcome and due queue entry with unchanged status, disposition and original log line. |
| `plan` | Dangling citation → `block`. Confirmed restatement → `flag`. |
| `tier-scope` | Out-of-tier subject, restatement or misplaced detail → `flag`. A higher-tier subject alone produces no lower-tier leak finding. |
| `design` | Missing justification or cross-model review → `block`. Misalignment → `flag`. Confirmed trivial change proceeds. Non-trivial or disputed change escalates. Acceptance applies the design without contract `approval`. |
| `untraced` | Exercise a unit only through an untagged test → `flag` that unit. Remove trace evidence → `incomplete`. |

| End-to-end fixture | Acceptance evidence |
|---|---|
| Downward cascade | Approve a PRD edit. Auto-accept reviewed USM and DOM revisions under one root decision. Recover both approvals from one digest after restart and an unrelated edit. Veto one current target with a redirect. Only that target closes. Its `drift` survives pending test regeneration. Refuse a superseded veto, including after A→B→A content edits. Digest acknowledgement preserves approval lineage. |
| Upward hot-fix | Propose PRD r4 against current r3. Agreement leaves r3 current. Restart, then `decide`/`accept` applies r4's stored text and rechecks dependants. Separately refuse r4 after r5 is proposed or r3 changes. Reject r4 with a redirect, retain r3, restart and refuse acceptance of rejected r4. |
| Ambiguous specification | A current failure establishes `drift`. Two participants over three unresolved rounds yield `rounds = 3`, `model_agreed = false` and `escalated`. In a separate run, agreement prompts re-evaluation without clearing the failure. After escalation, or after a deferral of it expires, `decide`/`accept` without a proposal leaves `drift` with an open repair request. |
| Stale tests | Auto-accept a revised testable item with an obsolete passing test. Require status `check` until regenerated tests pass. Apply the same rule to a new testable invariant. An approved epic without test obligations can close on review and decidable checks. |
| Conduit mini-replay | Replay both directions and a targetless problem report: null entry tier, a `problem` entry and no reconcile; after restart it stays open until decided. A targeted problem report also creates only a queue entry. Verify I10 fields, persisted queue targets, attribution, effort and separate check classes and rungs. Agreement survives a later escalation. A negative independent label exposes agreed-but-wrong. A verdict alone never labels correctness. Without agreement, an unlabelled reconcile yields `null`. |

## I13. On-disk format and EARS grammar

Everything in this section is [PROPOSED P27] unless tagged otherwise (D8, D25, D26; EARS source M16).

**Governed project layout.** Contract and system-design artifacts live in hand-editable Markdown under `spec/`. Engine state and append-only logs live under `.vibeloom/`. Host-owned artifacts (plan, code, tests) stay in host paths and enter through `in` (I1, I3). Deployment is deferred ([OPEN O3], [PROPOSED P31]).

```text
spec/
  intent.md           # INT: traits and scenarios (exemplars in frontmatter as provenance, D4)
  prd.md              # PRD: functional requirements, NFRs, constraints
  usm.md              # USM: epics and stories
  domain.md           # DOM: aggregates, entities, EARS invariants
  system.md           # SYS: single C2/C3 containers & components artifact (C1 view LATER, [PROPOSED P31])
.vibeloom/
  id-registry.yaml    # Open kind-code registry (18 starter prefixes below + project additions)
  items.json          # Item state (revision sequences, statuses, approvals, indexed L4/TST) plus persisted pending proposals
  change-log.jsonl    # Append-only D26 change log: header, change, label lines; the single store for reconcile and decision records (I10)
  queue.jsonl         # Append-only queue_entry records (I8, I9; also logged in each change line's `queue[]`, I10)
  submissions.jsonl   # Append-only submission records (I3)
```

One file per tier is the default; a tier directory (`spec/<tier>/*.md`) is also valid when a spec grows. `.vibeloom/*.jsonl` files are UTF-8 JSONL (one JSON object per line, never rewritten). `spec/` always holds current revisions; pending proposed revisions wait in `.vibeloom/items.json` keyed by `{id, revision}` (with `base` when revising a current item) until accepted, rejected or superseded (I8).

**Tiers and ID registry (`id-registry.yaml`)** [PROPOSED P28]. Tier names (used in `item.tier`; `spec/` frontmatter uses the first five, I10 `entry_tier` the first six) map to ID tier codes: `intent`=INT, `prd`=PRD, `usm`=USM, `domain`=DOM, `system`=SYS, `code`=L4, `test`=TST. The registry lists each permitted `<TIER>-<KIND>` prefix and whether its items must parse as EARS (`ears`). The 18 starter prefixes:

| Tier | Prefixes (`ears: true` in bold) |
|---|---|
| intent | `INT-TRT`, `INT-SCN` |
| prd | **`PRD-REQ`**, **`PRD-NFR`**, **`PRD-CON`** |
| usm | `USM-EPC`, `USM-STR` |
| domain | `DOM-AGG`, `DOM-ENT`, **`DOM-INV`** |
| system | `SYS-CNT`, `SYS-CMP`, **`SYS-REQ`** |
| code | `L4-SIG` |
| test | `TST-E2E`, `TST-PRP`, `TST-INT`, `TST-EXM` |

**Artifact file format (Markdown + YAML).** Each file opens with YAML frontmatter naming `tier` (and optional `exemplars` provenance in `intent.md`, D4). Each item starts with a level-2 heading `## <ID>` (an optional display title after ` — ` is non-key, D25), followed by an optional fenced `yaml` metadata block (`derives_from`, `links`, `route`, `route_reason`) and the item's `text` paragraph. `tier` and `kind` are derived from `<ID>` and checked against the file frontmatter and `id-registry.yaml`. The engine assigns a fresh per-item revision whenever `{id, text, derives_from, links, route, route_reason}` changes and persists the revision sequence in `items.json`; status updates and title renames never change `revision`.

````markdown
---
tier: prd
---

## PRD-REQ-012 — Auth token expiry
```yaml
derives_from: [INT-TRT-002]
route: example
```
If the bearer token is expired, then the system shall reject the request with HTTP 401.
````

**EARS forms and grammar** (D8, M5, M16). `ears-form` (I7) parses every item whose kind has `ears: true` in `id-registry.yaml` against this single-sentence grammar. Keywords (`Where`, `While`, `When`, `If`, `then`, `the`, `shall`) match case-insensitively at word boundaries; `SP` is one or more ASCII spaces; lexical fields are trimmed before the non-empty test.

```ebnf
statement     = [ where_clause "," SP ] [ while_clause "," SP ] [ when_clause "," SP ]
                ( unwanted_tail | normal_tail ) "." ;

where_clause  = "Where" SP phrase ;
while_clause  = "While" SP phrase ;
when_clause   = "When"  SP phrase ;
unwanted_tail = "If"    SP phrase "," SP "then" SP core ;
normal_tail   = core ;

core          = subject SP "shall" SP response ;
subject       = [ "the" SP ] entity ;   (* "the" is consumed when present; entity must be non-empty after it *)

(* Lexical constraints — make the grammar deterministic and unambiguous:
   phrase   : non-empty text with no ",", no "." at the end or followed by SP, and no standalone word "shall"
   entity   : non-empty text with no ",", ".", ";", no standalone word "shall",
              not starting with the standalone word where, while, when, if, then or the
   response : non-empty text with no standalone word "shall" and no "." at the end or followed by SP *)
```

| Form | Clauses present | `has_if` |
|---|---|---|
| Ubiquitous | `normal_tail` only | false |
| Event-driven | `when_clause` + `normal_tail` | false |
| State-driven | `while_clause` + `normal_tail` | false |
| Unwanted behaviour | `unwanted_tail` only | true |
| Optional feature | `where_clause` + `normal_tail` | false |
| Compound | two or more of {`where_clause`, `while_clause`, `when_clause`, `unwanted_tail`}, in canonical order | true if `unwanted_tail` is present |

Test obligations that follow from `has_if` (for example a `negative:<ID>` test) and their dispositions are defined once, in I7 `coverage`.

The parser extracts three outputs directly: the EARS form, a boolean `has_if` (whether `unwanted_tail` matched, feeding `coverage` in I5/I7), and `entity` (feeding `tier-scope` in I7; M5 [PROPOSED P2]). Optional `"the"` in `subject` admits both product-tier subjects (`The system`, an actor) and direct IDs or aggregate names (`DOM-AGG-001`, `Article`, `SYS-CMP-003`).

## I14. v04.0 cut

[PROPOSED P31] JAN3 targets the Conduit replay and D26 logging by 3 January 2027 with one implementer working 21–27 December. LATER predicates are inapplicable to JAN3 and never reported as passing.

| Surface | JAN3 | LATER |
|---|---|---|
| I7 checks and matching I11 fixtures | `graph`, `authority`, `ears-form`, `test-trace`, `coverage`, `run`, `independence`, `signatures`, `status-log`, `reconciliation` | `plan`, `tier-scope`, `design`, `untraced` |
| Variants within JAN3 families | Structural coverage, I3 restricted extraction, declaration order, domain links, executable precedence, recorded review evidence and bounded rounds | Semantic coverage, semantic domain fit and automated review-quality assessment |
| I9 operations | `check`, `reconcile` including decisions, `generate` for re-derivation, `query attention` | General `generate`, `query graph-cut` |
| I11 end-to-end fixtures | Downward cascade, upward hot-fix, ambiguous specification, stale tests, Conduit mini-replay | None |
| Supporting work | I10 direct-call harness, Rust mapping, CI activation probe, JSONL log and stored queue | BMad integration, general Rust extraction, generated C1 view and deployment tier |

[PROPOSED P31] If the restricted extractor is unavailable on 27 December, retain I3's `incomplete` result and report the missing measurement.

## I12. Open questions

| ID | Question [OPEN] |
|---|---|
| O7 | Should v04 be pinned to the BMad release available on 21 Dec? |
| O8 | Readable prefixed IDs are [PROPOSED P28]. Still open: are host-native IDs adopted or aliased, and how are IDs allocated across hosts? |
| O9 | How fine-grained is "untraced code"? |
| O10 | What evidence establishes declaration order and producer family when host records are incomplete? |
| O12 | Outside the scripted Conduit run, how do reconciles get independent correctness labels? |
| O13 | Which queries are essential for dogfooding? |

D29 closes O11. The methodology questions, including the narrowed O14, are in M17.
