# VibeLoom implementation (v04)

> How the v04 engine and tooling realize the methodology. The only open question is O3 (deployment, LATER; I12). Logic is written once, in `pseudo` blocks (Python-like); field and enum names follow the record schemas, and helper names such as `disagreements(item)` stand for engine queries. Placeholders are `{snake_case}`, and braces mean nothing else; record shapes are written `name(field, …)`; entities are cited by ID in backticks (`PRD-REQ-012`), and fields by dotted path (`item.status`). Section I4 is retired (merged into I3).

## I1. Engine boundary

The core holds the contract stack and the checks. It does not depend on any host: it meets a host at two ports, through one thin adapter per host (for example BMad or OpenSpec). M10 owns the responsibility split and after-the-fact enforcement.

| Port | Direction | Carries |
|---|---|---|
| `in` | host → VibeLoom | Submissions with provenance and declaration evidence (I3)<br>Test runs and CI evidence (I5, I6)<br>Artifact changes, including code hot-fixes<br>Problem reports<br>Host-native IDs |
| `out` | VibeLoom → host | Handoffs: the contract slice, with EARS IDs as completion criteria (I3)<br>Repair requests and evidence requests (I8)<br>Findings (I7) and submission verdicts (I3)<br>IDs minted where the host has none (I2) |

**Adapter contract.** Every adapter satisfies this checklist. One doc per host, `adapter-{host}.md`, fills it in; those docs are canon but not core.

```pseudo
def adapter_conforms(adapter):
    return all([
        adapter.entity_map,       # (a) host objects -> item prefixes (I13); what the host has no equivalent for is named
        adapter.id_aliasing,      # (b) host IDs -> item.aliases[]; VibeLoom mints IDs where the host has none (I2)
        adapter.event_map,        # (c) host lifecycle events -> `in` records: artifact changes incl. code hot-fixes,
                                  #     submissions (I3), test runs and CI evidence (I5, I6), problem reports
        adapter.evidence_map,     # (d) declaration timestamps, producer model and family, test runs, CI contract
                                  #     activation; missing evidence is reported, so the check returns "incomplete" (I7)
        adapter.handoff_map,      # (e) `out` handoffs (contract slice, completion criteria, repair and evidence
                                  #     requests) -> host tasks or prompts
        adapter.token_map,        # (f) host substitution tokens ($ARGUMENTS, ${CLAUDE_*}, {{args}}, $()) -> {snake_case}
                                  #     names, reusing host names such as {project-root}; host tokens never enter the canon
        not adapter.orchestrates, # (g) no orchestration and no scheduling
    ])
```

- **Human decisions** do not cross a port. They enter through `reconcile` (I9) as I8 `decision` records.
- **Model attribution.** The I10 header lists every model and family. Each `reconcile` record lists its participants (I8).

## I2. Items, IDs, links

**Identity** (`traced`, M3). An item ID has the form `{prefix}-{nnn}`. IDs are validated against the grammars below and the closed I13 prefix list. Host-native IDs are aliases, stored in `item.aliases[]`; VibeLoom IDs are the keys.

```text
item    ^(INT-TRT|PRD-REQ|USM-STR|DOM-ENT|DOM-INV|UX-SCR|UX-REQ|SYS-CMP|SYS-REQ|L4-SIG|TST-CAS)-[0-9]{3,}$
record  ^(CHG|RCN|DEC|QUE|FND)-[0-9]{3,}$
```

The eleven prefixes are a closed list for v04 (I13); adding one is a canon change.

**Item**.

```text
item(id, tier, kind?, aliases[], text, derives_from[], links[]: link(rel, target), route?, route_reason?, revision,
     status, approval?: approval(decision, via?))
```

A revision identifies one version of an item's content, routing and outgoing links; the engine assigns a fresh revision on every change (I13), so a superseded revision never becomes current again. Evidence names the revisions examined. Status changes preserve revisions. Only contract items carry `approval`, reconstructed from I8 records. `kind` is an optional, non-key label (for example `scenario`, `epic`, `aggregate`, `container`, `nfr`, `e2e`) that no check reads.

| Relation | Source → target |
|---|---|
| `derives_from[]` | Contract or design item → parent |
| `links[].rel = verifies` | Test → EARS item |
| `links[].rel = realizes` | C4-L4 signature → domain item or `UX-SCR` screen |

Index IDs and reverse links in memory. Intent items are roots. Validate other parents against M3: a domain or UX item may derive from USM and PRD items. Traverse dependencies and dependants, including both neighbourhoods of an edited link.

**Status.** A change invalidates affected evidence, including tests whose governing revision changed. Status is then evaluated on the item's current revision:

```pseudo
def status(item):
    if disagreements(item) or confirmed_violations(item):    # includes an unresolved veto
        return "drift"
    if any(f.disposition in ("block", "incomplete") for f in current_findings(item)):
        return "unverified"                                  # only families in the active scope (I14)
    if not all(passing_current_tests(item, ob) for ob in test_obligations(item)):
        return "unverified"                                  # even after auto-acceptance
    return "ok"            # no test obligation: checks and review alone suffice; permitted exceptions never block ok
```

Whether an `unverified` item is new or stale is read from its history (M11).

## I3. Delegated work and evidence

Send the governing I2 revisions, relevant design and signatures, goal, reasons and completion criteria through `out`. Receive submissions through `in`. A returned plan supplies ordered entries, contract citations and any accompanying prose.

**Submission**.

```text
submission(work_id, input_revisions[]: item_rev(id, revision),
           artifacts[]: artifact(ref, rev, model, family),
           declaration?: declaration(revision, signatures[]: signature(id, path, sig, realizes[]),
                                     declared_at, validated_at?, validation_ok?, fill_started_at?),
           extracted[]: extracted_sig(path, sig), runs[], ci_evidence)
```

`work_id` is the host's opaque correlation key, outside I2's ID grammar. `input_revisions[]` holds `item_rev(id, revision)` pairs. Resolve each `artifact(ref, rev, …)` to the submitted artifact and its items. Compare each test producer's family with every code producer whose work it tests. I5–I6 supply execution evidence.

**Declaration and extraction**.

1. Capture the declaration revision and `declared_at`. Validate each signature against the current domain items or `UX-SCR` screens it names through `realizes[]`. Record `validated_at` and `validation_ok` against that declaration.
2. Record `fill_started_at` and the resulting code revision. Extract signatures from that revision. A final snapshot alone cannot establish order.
3. Match normalized signatures by owner path and name to declared IDs. Preserve visibility, ordered parameter types, return type and generic constraints. Ignore formatting. Report missing, extra and changed signatures separately.

v04.0 uses one restricted `syn` extractor for Rust `pub` signatures and I10's code count. Unsupported syntax, unavailable extraction or ambiguous mapping leaves comparison `incomplete`. An unavailable count is unknown.

**Submission verdict.** One verdict per submission, from its I7 findings:

```pseudo
def verdict(findings):
    if any(f.disposition == "block" for f in findings):
        return "reject"                     # even alongside "incomplete"
    if any(f.disposition == "incomplete" for f in findings):
        return None                         # withheld; request the evidence through `out`
    return "accept"
```

Return affected IDs, revisions, findings and evidence. Recheck repaired work against current inputs.

## I5. EARS→test evidence

Per-tier test kinds and the non-mechanical limits of test generation live in M8; delegation and after-the-fact enforcement live in M10; EARS forms live in I13. VibeLoom parses host-supplied test tags and reads execution evidence from `submission` records received through `in` (I1, I3) to feed I7 (`test-trace`, `coverage`, `run`, `untraced`).

**Test tags** (`traced` M3, `covered` M8):
- Every test carries at least one machine-parseable `ears:{id}` tag (for example `ears:PRD-REQ-012`) naming a live I2 EARS item ID; a host test ID maps through `item.aliases[]`.
- A negative test for an `If … then` item (including a compound statement containing an `If … then` clause, I13) also carries `negative:{id}` matching one of its `ears:{id}` tags (for example `ears:PRD-REQ-012 negative:PRD-REQ-012`). `negative:{id}` is the only negative-test tag.
- Tags sit in a host-idiomatic structured slot (attribute, runner tag, or comment immediately preceding the test definition) so a thin parser extracts `(test_id, item_id, is_negative)` without a custom runner.
- Each `(test_id, item_id)` registers a `verifies` link in I2. I7 `test-trace` validates both tags.

**Routing and coverage** (`covered` M8):
- Routing lives on each EARS `item` (I2): `route` (`property` | `example` | `untestable`) and `route_reason` (required when `untestable`).
- Tags establish structural coverage only; coverage predicates and dispositions are defined once, in I7 `coverage`.

**Execution evidence** (`runs-green` M8, `covered` M8):
- `submission.runs[]` binds `work_id`, governing `input_revisions[]`, and the submitted test and code artifacts (I3) to:
  1. **Run outcomes** (`run_outcome(test_id, outcome, item_ids[])`, where `outcome` is `pass`, `fail`, `skipped` or `unrun`) for `run` (I7).
  2. **Requirement-linked trace** (code units exercised only by tests with resolved `verifies` links, excluding untagged or unresolved tests) for `untraced` (I7; counted per public C4-L4 signature; LATER in I14).
- `submission.ci_evidence` carries contract-activation evidence (I6) for `run`.
- Missing or stale execution evidence (revisions not matching current inputs or submitted artifacts) is handled by I7 (never a pass).

## I6. Language bindings

M9 owns the ladder and binding scope. This section covers only the Rust reference binding.

**Rust reference binding (`contracts` 0.6.11)**:
- v04 targets the stable `contracts` crate v0.6.11 (2026-10-05): `#[requires]`, `#[ensures]` (`old(...)` supported only in `ensures`), `#[invariant]`, `debug_*`/`test_*` variants, and a trailing message string carrying the readable EARS ID (for example `"DOM-INV-004"`, I2).
- `core::contracts` is not used: it is nightly-only experimental, supports `requires`/`ensures` only, and lacks invariants.

**EARS → Rust `contracts` 0.6.11 mapping**:

| EARS form / category (I13) | Rust `contracts` 0.6.11 construct | Binding notes |
|---|---|---|
| Ubiquitous on aggregate | `#[invariant({pred}, "DOM-INV-004")]` | On the aggregate `impl` block; promote to `compiler-type` (valid-state newtypes/enums) where statically expressible. |
| Event-driven (`When {x}`) | `#[ensures({post}, "PRD-REQ-012")]` | On the method handling `{x}`, bound via declared C4-L4 signatures (M6, I3); `old(...)` is valid only inside `#[ensures]`. |
| State-driven (`While {z}`) | Implication (`!{z} \|\| {y}`) in `#[ensures(..., "{id}")]` or `#[invariant(..., "{id}")]` | Use `#[ensures]` (with `old(...)` for pre-state guards) for transitions and `#[invariant]` for persistent state. |
| Unwanted (`If {x}, then {y}`) | Postcondition on the `Err` path in `#[ensures(..., "{id}")]` | Assert that `{x}` (via `old(...)` for pre-state) yields `Err` satisfying `{y}`. **Never** `#[requires]`: an `If`-item obliges the system to handle `{x}`, not the caller to avoid it. Its test obligations (a `negative:{id}` test where applicable) are set by I7 `coverage`. |
| Optional (`Where {f}`) | `#[cfg(feature = "{f}")]` | Gates the contract attribute carrying `"{id}"`. |
| Timing, sequence, cross-component, UX interaction, NFR | None (no contract) | Map to tests (I5) or runtime monitors (M9). |

`#[requires]` remains available for genuine caller preconditions outside `If … then` items.

**CI contract evidence** (`runs-green` M8, `run` I7):
Contracts are never switched off in CI. `submission.ci_evidence` (received through `in`, I1, I3) must establish both:
1. **Build and manifest check**: no flags, features, or profiles strip contracts (`debug_*` accepted only with debug assertions enabled in CI; `test_*` only when CI runs the test harness).
2. **Activation probe**: a deliberately violated contract fires under the CI profile (I14).

Disabled contracts and missing `ci_evidence` are evaluated by I7 `run`.

**Verification rungs** (M9, I10):
Each governed item logs its highest-precedence active, uncontradicted `rung` in `items[].rung` (I10), independent of `findings[].check_class`:

| Precedence | `rung` | Active evidence required (code outside a built binding reaches at most `test`) |
|---|---|---|
| 1 | `compiler-type` | Statically enforced by the type system or static proof via linked C4-L4 / static obligations (Kani and Verus: M9) |
| 2 | `contract` | Active `contracts` attribute carrying `"{id}"` under passing CI contract evidence (`run`) |
| 3 | `test` | Passing EARS-tagged tests (`test-trace`, `run`; I5) |
| 4 | `monitor` | Registered active runtime monitor linked to `{id}` with no active violation |
| 5 | `none` | Failing, incomplete, stale, or absent verification evidence (including `untestable` without a monitor) |

## I7. Check catalogue

Evaluate each predicate separately. I10 records its family, predicate, affected IDs, class, disposition and evidence. D means `decidable` over structured inputs, M means `mechanical` tool observation and H means `heuristic` semantic judgment.

Each predicate yields at most one finding:

```pseudo
def disposition(check_class, evidence, violated, table_value):
    if evidence is None or stale(evidence):
        return "incomplete"                 # never a pass; unavailable is not an established violation
    if not violated:
        return None                         # no finding
    if check_class == "heuristic":
        return "flag"                       # no heuristic predicate blocks
    return table_value                      # "block" or "flag" per the table below
```

A `flag` alone does not block delivery; a reviewer-confirmed violation enters I8 and makes the item `drift` (I2). Permitted exceptions close without repair. Deferral preserves disposition and status.

| Check | M rule | Predicates and dispositions | Evidence |
|---|---|---|---|
| `graph` | `traced` | Missing, malformed, duplicate, reassigned or reused ID, invalid or missing parent, dangling link or derivation cycle → D `block`. | I2, I13 |
| `authority` | `approved-contract`, `tier-contract` | Current contract revision without valid approval, invalid auto-accept lineage or review, indirect upward acceptance or deferral referencing no finding → D `block`. Permitted same-family fallback → D `flag`. | I8 |
| `ears-form` | `ears-in-tier` | Invalid requirement or invariant syntax → M `block`. | I13 |
| `test-trace` | `traced` | Missing, malformed or unresolved EARS tag, or a `negative:{id}` without a matching resolved `ears:{id}` → D `block`. | I5 |
| `coverage` | `covered` | D: `coverage(item)` below. Behavioural gap → H `flag`. | I5 |
| `run` | `runs-green` | Failed, skipped or demonstrably unrun required test, or disabled CI contracts → M `block`. | I5, I6 |
| `independence` | `independent` | Test and tested code share a producer family → D `block`. | I3 |
| `signatures` | `declare-extract` | D: `signatures(submission)` below. Domain or screen incompatibility → H `flag`. | I3 |
| `reconciliation` | `reconciled` | Resolution contradicts current executable evidence or favours the spec without a review reference → D `block`. Inadequate review → H `flag`. Exhausting rounds yields `escalated` in I8. | I8 |
| `plan` | `traced` | Missing or unresolved contract citation → D `block`. Restated requirement → H `flag`. | I2, I3 |
| `tier-scope` | `ears-in-tier` | Out-of-tier subject → D `flag`, classified as a subject leak only for a lower-tier entity. Restatement or semantic leak → H `flag`. | M5, I13 |
| `design` | `design-checked`, `independent` | Missing cross-model review or architecture justification → D `block`. Not `trivial` (M6) → no finding; it raises an `architecture` queue entry (I8). Misalignment → H `flag`. | I8 |
| `untraced` | `covered` | A public C4-L4 signature that no requirement-linked test executes → M `flag`. Missing trace evidence → M `incomplete`. | I5 |

**Authority.** Resolve `approval.decision` to a human `decide`/`accept` targeting this revision directly or an ancestor revision on its derivation chain. For indirect acceptance, match the exact digest target `target(id, revision)`, its `approval_root` and its `refs[]` to the downward reconcile named by `via`. That reconcile must cover the item and satisfy `auto_accept(rev)` (M3) at acceptance: `upstream_change_human_approved(rev)`, `independent_reviewer_agrees(rev)` (affirmative, revision-bound agreement from a different model) and not `current_executable_evidence_contradicts(rev)`. Require another family wherever configured. Missing review holds a proposal. Making it current without agreement blocks. Upward changes require direct acceptance.

**Coverage** (EARS items; `has_if` from I13, `negative:{id}` tags from I5):

```pseudo
def coverage(item):
    if item.route is None:
        return "incomplete"
    if item.route == "untestable":
        return "flag" if item.route_reason else "block"
    tests = verifying_tests(item)                           # links[].rel == "verifies"
    gap = not tests or (has_if(item) and not any(negative_for(t, item.id) for t in tests))   # negative:{id} names this item
    if gap:
        return "incomplete" if open_test_handoff(item) else "block"
    return None
```

**Signatures** (I3 submission):

```pseudo
def signatures(submission):
    if not in_built_binding(submission):
        return None                                          # code outside a built binding: tests only, rung `test`
    d = submission.declaration
    if d is None or None in (d.declared_at, d.validated_at, d.fill_started_at) or extraction_unavailable(submission):
        return "incomplete"
    if not (d.declared_at < d.validated_at < d.fill_started_at) or not d.validation_ok:
        return "block"
    if any(not current_realizable_items(s.realizes) for s in d.signatures):   # DOM or UX-SCR
        return "block"
    if normalize(d.signatures) != normalize(submission.extracted):
        return "block"
    return None
```

**Engine invariants.** These are unit-tested engine guarantees, not project checks; a violation is an engine bug. Every affected item gets a status and a change line with its required fields; the only statuses are `ok`, `unverified` and `drift`; agreement needs `rounds > 0`; and every `unverified` or `drift` item has an open request, an open queue target or an active deferral. Unit tests also cover invalidation to `unverified`, a rechecked unchanged dependant reaching `ok`, and catalogue validation: all ten named rules and the permitted predicate classes and dispositions.

## I8. Reconcile loop

M11 owns the meaning of item status and of `reconciled`; I7 owns the predicates of `authority` and `reconciliation`. This section runs them.

**Pass.** One pass per change, in order, with no parallel dispatch. The participants are an author, a counterpart and an inconsistency finder, or two cross-reviewers (M11). **Permitted exceptions** are a reasoned `untestable` route and a same-family reviewer when no other family is configured.

```pseudo
max_rounds = 3                                         # configurable

def reconcile_pass(change):
    affected = walk_both_ways(change.items)            # derives_from and links[] (I2); new items included
    for item in affected:                              # phase 1, mark: nothing newly becomes drift here
        item.status = "drift" if disagreements(item) else "unverified"
    for item in affected:                              # phase 2, execute first, through `out`
        request_current_evidence(item)                 # stale tests are not evidence; regenerated tests are requested
        if current_failure(item):
            add_disagreement(item)                     # nothing overrides a current failure
    for issue in unsettled_by_checks(affected) + executable_failures(affected):   # phase 3, review and rounds
        side = review(issue)                           # spec vs code: code presumed wrong, and a spec-favouring
                                                       # resolution cites this review; child vs parent: no presumption
        if confirmed_violation(issue) and not permitted_exception(issue):
            add_disagreement(issue.item)               # drift, without blocking delivery
        rounds = 0
        while side is None and rounds < max_rounds:
            rounds += 1
            side = participants_round(issue)           # agreement settles only what cannot be executed
        if side is None:
            raise_entry("rounds", issue)               # outcome "escalated"
        # a review or agreement never clears an executable failure
    for item in affected:                              # phase 4, outcome
        apply_outcome_row(item)                        # table below; one outcome and one direction per reconcile record
    for item in affected:                              # phase 5, status
        item.status = status(item)                     # I2
    for r in reconciles(change):
        if all(item_by_id(i).status == "ok" for i in r.item_ids):
            r.outcome = "settled"                      # r.settled_by: "test", "review" or "models", whichever decided
    write_change_line(change)                          # records and new queue entries (I10)
```

| Case | Action | Outcome |
|---|---|---|
| No disagreement after phases 2–3 (including an unchanged dependant) | None; phase 5 sets the status. | `settled`, or `waiting` on a test or evidence request |
| Contract item re-derived downward; `auto_accept(rev)` holds (M3, `authority`) | Becomes current with `approval.decision` = the root `decide` and `approval.via` = the reconcile that re-derived it, and is a target of the pass's `digest` (one per `approval_root`). One root `decide` covers the cascade PRD → USM → DOM and UX. | `settled`; `waiting` while tests are outstanding |
| Same, reviewer evidence missing | Proposal held; a review request opens. | `waiting` |
| Same, but not `independent_reviewer_agrees(rev)`, or `current_executable_evidence_contradicts(rev)` | Proposal held; item `drift`; phase 3 runs; on agreement, apply this table again. | `waiting` on repair, or `escalated` at the shared round limit; repeated agreement never overrides unchanged failing evidence |
| Upward change to an approved contract item | Proposal with `base` plus an `approval` entry; the item is `drift` because spec and code disagree, until a human `decide`/`accept`; model agreement only proposes. | `waiting` |
| Direct contract edit, including a directly authored new item (no `base`) | Proposal plus an `approval` entry; the current revision, if any, keeps its evidence-derived status, and a new item is `unverified`. | `waiting` |
| Design item change | Justification and cross-model review (I7 `design`). `trivial` (M6): applied and rechecked. Otherwise: `architecture` entry. | `settled`, `waiting` while tests or evidence are outstanding, or `escalated` |
| Repair to code, tests or the plan | Repair request through `out`; the result returns as a submission (I3). | `waiting` |
| No agreement within the limit | `rounds` entry | `escalated` |
| Problem report through `in` | Store a `problem` entry with any affected targets. | Queue only; a later repair or disagreement enters reconciliation separately |

**Decisions** (through `reconcile`, I9).
- **Refused:** a decision naming a superseded target or a rejected proposal; an accept naming two competing proposals for one item, or with an empty `targets[]` on an entry that has competing proposals.
- **Accept** on a live proposal makes it current and starts a new pass from it. Accept on a `rounds`, `problem` or due `deferral` target without a proposal keeps the current revision and rechecks it; a persisting disagreement opens a repair request for the counterpart or a renewed escalation, and acceptance never clears a current executable failure. Only a contract revision records `approval.decision` (I2).
- **Reject** retires each rejected proposal and keeps the current revision; `redirect` lists where the next pass starts (repair the counterpart, or re-derive). A **veto** is a reject naming a subset of a `digest`'s current targets: only those close, each becomes `drift`, and the redirected pass starts from them.
- **`defer`** appends a decision referencing the original findings, a `deferral` entry for the affected targets and, per direction, a new `deferred` reconcile whose direction comes from the `RCN-` named in each finding's `evidence` (none if no reconcile raised the finding); status and disposition stay, and the entry shows once `revisit_on` passes, or at once if omitted. A verdict never sets a correctness label (I10).

**Records.** Append-only, keyed by stable IDs (I2).

| Record | Fields |
|---|---|
| `reconcile` (`RCN-`) | `reconcile(id, item_ids[], direction, participants[]: participant(role, model, family), rounds, model_agreed, outcome, settled_by?, repair_ref?, queue_ref?, evidence_refs[], tokens, wall_time)`. `direction` is `up` or `down` (opposite directions get separate records); `rounds` counts distinct round numbers; `model_agreed` needs `rounds > 0` and survives a later escalation. |
| `decision` (`DEC-`) | `decision(id, change_id, kind, verdict?, targets[]: target(id, revision, base?), redirect[]?, refs[], reason, decided_by, revisit_on?)`. `redirect[]` lists item IDs and is required on every reject; `decide` references a queue entry; `defer` references at least one finding and any queue entry it defers; an empty `targets[]` covers every open target except in the refused case. |
| `queue_entry` (`QUE-`) | `queue_entry(id, kind, targets[]: target(id, revision, base?), refs[], reason, approval_root?, evidence_refs[])`. It is persisted only in the change line's `queue[]` (I10). A `digest` has `approval_root`, and its `refs[]` names every reconcile that auto-accepted one of its targets. An auto-accepted item's `approval` is rebuilt from the digest target matching its `target(id, revision)`: `decision` = `approval_root`, `via` = the reconcile in `refs[]` whose `item_ids[]` contains the item. |

**Queue.** The only place waiting on a human is recorded; item status never shows it. A target stays open until a decision on the entry covers it or it is superseded: a current target when a newer revision of the item becomes current; a proposed target when its `base` is no longer current or a newer proposal for the item exists. An entry is open while any target is open; a targetless `problem` stays open until a `decide` references it. A `digest` needs no acknowledgement; an optional `decide`/`accept` closes the selected targets without changing their approval lineage or starting a pass.

## I9. Engine interface

The CLI and library expose the same JSON operations without a server.

| Operation | Input | Result |
|---|---|---|
| `generate` | Target tier, source IDs and revisions | Derived contract or design items, or a delegated handoff |
| `check` | Item IDs or submission | I7 findings, statuses and the I3 verdict when available |
| `reconcile` | Changed IDs and entry tier, or an I8 human decision | Reconciliations, decisions, findings and affected queue entries |
| `query attention` | Project | Open queue targets, including digests, standalone problem reports and due deferrals, with revisions, reasons and evidence |
| `query graph-cut` | IDs, direction and depth | Selected items and traversed I2 links, revisions and statuses |

Return `operation`, `data`, the applicable `change_id` and I10's `items[]` and `findings[]`. Follow I3 verdict precedence.

`reconcile` accepts `decide` with `accept` or `reject`, or `defer` referencing a finding. Require a non-empty `redirect[]` on rejection. Validate references and apply I8's target, supersession and competing-proposal rules before changing state. Derive the open queue, per target, from the change log's queue entries, decisions and revision history; any cache in `items.json` must be rebuildable from the log.

v04.0 needs one query, `query attention`; `query graph-cut` is LATER (I14).

## I10. Change log

This section gives the JSONL schema the engine writes after every change. Lines are never rewritten.

| Line type | Fields |
|---|---|
| `header` | `header(engine_version, models[]: model_ref(model, family), binding, code_unit)`. One per run. |
| `change` | `change(change_id, entry_tier?, items[]: item_state(id, revision, status, rung?), findings[]: finding(id, check, predicate, item_ids[], check_class, disposition, evidence, deferral_ref?), reconciliations[], decisions[], queue[], contract_items, code_items, tokens, wall_time)` |
| `label` | `label(change_id, reconcile_id, correct, labeller, evidence)` |

| Field | Values |
|---|---|
| `entry_tier` | An I13 tier name (`intent`, `prd`, `usm`, `domain`, `ux`, `system`, or `code` for a hot-fix); null for a standalone problem report or a decision-only line. |
| `items[].status` | `ok`, `unverified`, `drift` |
| `items[].rung` | `compiler-type`, `contract`, `test`, `monitor`, `none` (I6) |
| `findings[].check`, `.predicate` | The I7 check family and the predicate that fired; `evidence` names the originating `RCN-` when a reconcile raised the finding |
| `findings[].check_class` | `decidable`, `mechanical`, `heuristic` |
| `findings[].disposition` | `block`, `flag`, `incomplete`. For a same-change deferral, `deferral_ref` names the decision; later deferrals resolve through `decisions[].refs[]`, and no prior line is rewritten. |
| `reconciliations[]`, `decisions[]`, `queue[]` | The I8 records this change created. Together with the queue kind, `direction`, `rounds`, `model_agreed` and `outcome` give direction, rounds and escalations. The per-reconcile `tokens` and `wall_time` split effort by direction. |
| `tokens`, `wall_time` | Totals for the change. Effort that belongs to no reconcile counts as overhead. |

**Size counting**.
- `contract_items` counts the current INT, PRD, USM, DOM and UX items.
- `code_items` counts extracted C4-L4 public signatures (`code_unit: "l4-pub-sig"`). It uses the same extractor as `signatures` (I3).
- `code_items` is 0 before code exists and `null` when extraction is unavailable; the ratio is `unknown` in either case.

**Labels.**
- `agreed_but_wrong` is derived, not stored. It is `model_agreed ∧ ¬correct`, using the latest `label` for that reconcile.
  - Without model agreement it is `null`; with agreement but no label it is `unknown`.
- A human verdict never sets `correct`.
- A later human correction (a veto, or an upward fix touching the same item) labels an auto-resolution `correct = false`; without one, it stays unlabelled.

## I11. v04 engine acceptance

Start each revisioned fixture with a passing case. Mutate inputs independently and assert the predicate, class, disposition, affected IDs and applicable I3 verdict. Supply semantic judgments as fixture inputs. I14 assigns the delivery cut.

| Check fixture | Mutations and expected results |
|---|---|
| `graph` | Accept `TST-CAS-001` and a rename preserving its ID. Reuse an ID, remove a parent or introduce a cycle → `block`. |
| `authority` | Invalid ancestor, same reviewer model, unused available family, unauthorized upward acceptance or unreferenced deferral → `block`. Permitted same-family fallback → `flag` without a repair requirement. Missing review → `waiting` with a request. Disagreement → rounds. Current contradictory evidence prevents auto-acceptance and triggers repair. |
| `ears-form` | Parse all five forms; accept `Theme` and `IfConfig` as entity names and reject a doubled terminal period. Parse `When a user submits, if the title is empty, then the system shall reject the request.` uniquely as a compound containing `If`. Remove a required comma or `then`, or supply a blank subject (`The shall respond.`) or response → `block`. |
| `test-trace` | Resolve `ears:PRD-REQ-012`. Remove or corrupt a tag, reference a retired item, or use an unmatched `negative:{id}` → `block`. |
| `coverage` | Remove the sole test or relevant `negative:{id}` → `incomplete` during an open handoff, otherwise `block`. Missing route → `incomplete`. Reasoned `untestable` If-item → `flag` and exemption without repair, empty reason → `block`. Unrelated tagged test → behavioural `flag`. |
| `run` | Fail, skip or demonstrably omit a required run, or disable CI contracts → `block`. Stale evidence → `incomplete`. |
| `independence` | Same producer family → `block` and `reject`, even with passing tests and missing declaration timestamps. Missing attribution alone → `incomplete` with no verdict. |
| `signatures` | Formatting-only change passes. Reverse events, fill after failed validation, break a domain link, add or remove a signature, or change only a return type → `block`. Snapshot alone or unavailable extraction → `incomplete` with no verdict. Semantic mismatch → `flag`. |
| `reconciliation` | Override a failing test or favour the spec without review evidence → `block`. Poor review → `flag`. Exhaust rounds → `escalated`. Refuse acceptance of incompatible alternatives. Defer earlier findings from both directions in one decision (one `deferred` reconcile per direction); after restart, recover the deferred outcome and due queue entry with unchanged status, disposition and original log line. |
| `plan` | Dangling citation → `block`. Confirmed restatement → `flag`. |
| `tier-scope` | Out-of-tier subject, restatement or misplaced detail → `flag`. A higher-tier subject alone produces no lower-tier leak finding. |
| `design` | Missing justification or cross-model review → `block`. Misalignment → `flag`. A `trivial` change proceeds; adding a `SYS-REQ` escalates. Acceptance applies the design without contract `approval`. |
| `untraced` | Exercise a public signature only through an untagged test → `flag` that signature. Remove trace evidence → `incomplete`. |

| End-to-end fixture | Acceptance evidence |
|---|---|
| Downward cascade | Approve a PRD edit. Auto-accept reviewed USM and DOM revisions under one root decision. Recover both approvals from one digest after restart and an unrelated edit. Digest acknowledgement preserves approval lineage. (Veto cases are LATER, I14.) |
| Upward hot-fix | Propose PRD r4 against current r3. Agreement leaves r3 current. Restart, then `decide`/`accept` applies r4's stored text and rechecks dependants. Separately refuse r4 after r5 is proposed or r3 changes. Reject r4 with a redirect, retain r3, restart and refuse acceptance of rejected r4. |
| Ambiguous specification | A current failure establishes `drift`. Two participants over three unresolved rounds yield `rounds = 3`, `model_agreed = false` and `escalated`. In a separate run, agreement prompts re-evaluation without clearing the failure. After escalation, or after a deferral of it expires, `decide`/`accept` without a proposal leaves `drift` with an open repair request. |
| Stale tests | Auto-accept a revised testable item with an obsolete passing test. Require `unverified` until regenerated tests pass. Apply the same rule to a new testable invariant. An approved epic without test obligations can close on review and decidable checks. |
| Change-stream replay | Replay both directions and a targetless problem report: null entry tier, a `problem` entry and no reconcile; after restart it stays open until decided. A targeted problem report also creates only a queue entry. Verify I10 fields, persisted queue targets, attribution, effort and separate check classes and rungs. Agreement survives a later escalation. A negative independent label exposes agreed-but-wrong. A verdict alone never labels correctness. Without agreement, an unlabelled reconcile yields `null`. |

## I13. On-disk format and EARS grammar

**Governed project layout.** Contract and system-design artifacts live in hand-editable Markdown under `spec/`. Engine state and append-only logs live under `.vibeloom/`. Host-owned artifacts (plan, code, tests) stay in host paths and enter through `in` (I1, I3). Deployment is deferred ([OPEN O3]).

```text
spec/
  intent.md           # INT: traits and scenarios (exemplars in frontmatter as provenance)
  prd.md              # PRD: functional requirements, NFRs, constraints
  usm.md              # USM: epics and stories
  domain.md           # DOM: aggregates, entities, EARS invariants
  ux.md               # UX: screens and EARS interaction rules (mockups attached as provenance)
  system.md           # SYS: single C2/C3 containers & components artifact (C1 view LATER)
.vibeloom/
  items.json          # Item state (revision sequences, statuses, approvals, indexed L4/TST), persisted pending proposals, and an open-queue cache rebuildable from the change log
  change-log.jsonl    # Append-only change log: header, change, label lines; the single store for reconcile, decision and queue records (I10)
  submissions.jsonl   # Append-only submission records (I3)
```

One file per tier is the default; a tier directory (`spec/{tier}/*.md`) is also valid when a spec grows. `.vibeloom/*.jsonl` files are UTF-8 JSONL (one JSON object per line, never rewritten). `spec/` always holds current revisions; pending proposed revisions wait in `.vibeloom/items.json` keyed by `item_rev(id, revision)` (with `base` when revising a current item) until accepted, rejected or superseded (I8).

**Tiers and prefixes**. The prefix list is closed for v04: one prefix per tier, plus a second in domain, UX and system, where EARS and structural items coexist. A distinction gets a prefix only where a check uses it. Tier names are used in `item.tier`; `spec/` frontmatter uses `intent` to `system`, and I10 `entry_tier` uses `intent` to `code`.

| Tier name | Prefix | EARS (`ears-form`) |
|---|---|---|
| `intent` | `INT-TRT` (traits and scenarios) | no |
| `prd` | `PRD-REQ` (functional requirements, NFRs, constraints) | yes |
| `usm` | `USM-STR` (epics and stories) | no |
| `domain` | `DOM-ENT` (entities and aggregates) | no |
| `domain` | `DOM-INV` (invariants) | yes |
| `ux` | `UX-SCR` (screens and views; mockups attach here as unchecked provenance) | no |
| `ux` | `UX-REQ` (interaction rules) | yes |
| `system` | `SYS-CMP` (containers and components) | no |
| `system` | `SYS-REQ` (system requirements) | yes |
| `code` | `L4-SIG` (C4-L4 signatures) | no |
| `test` | `TST-CAS` (test cases of any kind) | no |

Finer distinctions (trait or scenario, epic or story, aggregate or entity, container or component, NFR or constraint, test kind) go into the optional `kind` field (I2). A test's kind needs no prefix: routing lives on the EARS item it verifies (I5).

**Artifact file format (Markdown + YAML).** Each file opens with YAML frontmatter naming `tier` (and optional `exemplars` provenance in `intent.md`). Each item starts with a level-2 heading `## {id}` (an optional display title after ` — ` is non-key), followed by an optional fenced `yaml` metadata block (`kind`, `derives_from`, `links`, `route`, `route_reason`) and the item's `text` paragraph. `tier` is derived from the prefix of `{id}` and checked against the file frontmatter. The engine assigns a fresh per-item revision whenever any of `id`, `text`, `derives_from`, `links`, `route` or `route_reason` changes and persists the revision sequence in `items.json`; status updates and title renames never change `revision`.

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

**EARS forms and grammar** (M5). `ears-form` (I7) parses every item whose prefix is marked EARS in the table above against this single-sentence grammar. Keywords (`Where`, `While`, `When`, `If`, `then`, `the`, `shall`) match case-insensitively at word boundaries; `SP` is one or more ASCII spaces; lexical fields are trimmed before the non-empty test.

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
| Compound | two or more of `where_clause`, `while_clause`, `when_clause` and `unwanted_tail`, in canonical order | true if `unwanted_tail` is present |

Test obligations that follow from `has_if` (for example a `negative:{id}` test) and their dispositions are defined once, in I7 `coverage`.

The parser extracts three outputs directly: the EARS form, a boolean `has_if` (whether `unwanted_tail` matched, feeding `coverage` in I5/I7), and `entity` (feeding `tier-scope` in I7; M5). Optional `"the"` in `subject` admits both product-tier subjects (`The system`, an actor) and direct IDs or aggregate names (`DOM-ENT-001`, `Article`, `SYS-CMP-003`).

## I14. v04.0 cut

v04.0 is the first delivery scope. LATER predicates are inapplicable to v04.0 and never reported as passing.

| Surface | v04.0 | LATER |
|---|---|---|
| I7 checks and matching I11 fixtures | `graph`, `authority`, `ears-form`, `test-trace`, `coverage`, `run`, `independence`, `signatures`, `reconciliation` | `plan`, `tier-scope`, `design`, `untraced` |
| Variants within v04.0 families | Structural coverage, I3 restricted extraction, declaration order, domain links, executable precedence, recorded review evidence, bounded rounds, downward auto-accept and digest logging | Semantic coverage, semantic domain fit, automated review-quality assessment, digest veto, redirect on veto and superseded-veto refusal |
| I9 operations | `check`, `reconcile` including decisions, `generate` for re-derivation, `query attention` | General `generate`, `query graph-cut` |
| I11 end-to-end fixtures | Downward cascade, upward hot-fix, ambiguous specification, stale tests, change-stream replay | None |
| Supporting work | Rust mapping, CI activation probe, JSONL log, engine-invariant unit tests | Host adapters (`adapter-{host}.md`), general Rust extraction, generated C1 view and deployment tier |

If the restricted extractor is unavailable, retain I3's `incomplete` result and report the missing measurement.

## I12. Open questions

Only [OPEN O3] remains, parked for LATER: where the deployment tier sits and who approves it. All other questions are decided.
