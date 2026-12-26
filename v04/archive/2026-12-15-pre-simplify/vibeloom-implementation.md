# VibeLoom implementation (v04)

> Tags `(Dn)`, `[PROPOSED Pn]` and `[OPEN On]` resolve in [decision-register.md](decision-register.md).

## I1. Engine boundary

The core holds the contract stack and the checks and does not depend on the host. It meets the host at five ports. v04 ships one thin adapter, for BMad or the host agent [PROPOSED P6] (D15). M10 owns the responsibility split, the excluded machinery and `reject-after-fact`; I3 owns the rejection mechanics. This section lists only what crosses each port.

| Port | Host → VibeLoom | VibeLoom → host | Rules fed |
|---|---|---|---|
| plan | Plan items and the IDs they cite | USM slice | `plan-cites-only` |
| build | Submission record with per-artifact provenance (I3); C4-L4 declaration receipt (I4) | Contract and system-design slice, with EARS IDs as completion criteria (I3); downward repairs to code (I8) | `declare-first`, `extract-matches`, `family-split`, `reject-after-fact` |
| test | Tagged tests, routing records and execution evidence (I5); contract-activation evidence (I6) | EARS items to cover, declared signatures, requests for execution evidence, and requests to regenerate stale tests (I8) | `test-per-item`, `negative-for-if`, `test-tagged`, `route-or-flag`, `tests-pass`, `untraced-code`, `contracts-on-in-ci` |
| events | Artifact changes, including code hot-fixes; report-problem calls [PROPOSED P7] | Findings, rejections, attention-queue entries (I8, I9) | `drift-status`, `bounded-loop` |
| IDs | Host-native IDs | IDs minted by VibeLoom where the host has none (I2) | `stable-id` |

- **Adapter duty** [PROPOSED P6]. The adapter maps host artifacts onto these records and does nothing else: no orchestration and no scheduling. If the host cannot supply evidence such as declaration order or producer family, the adapter reports it as missing. The check then returns `Incomplete` (I7), not a violation ([OPEN O10]).
- **Human decisions** do not cross a host port. Approvals, deferrals, architecture approvals and escalation resolutions enter through the engine interface (I9) as I8 `decision` records.
- **Model attribution** [PROPOSED P18, P24]. The I10 run header lists every model and family the engine uses. Each reconcile round records its model and family (I8).
- Whether to pin v04 to the BMad release available on 21 Dec is [OPEN O7].

## I2. Items, IDs, links

**ID grammar** [PROPOSED P12] (D25, M3 `stable-id`).

```ebnf
id        = local_id | host_id ;
local_id  = "vl:" kind ":" uuid ;
host_id   = "host:" namespace ":" encoded_native_id ;
kind      = lower { lower | digit | "-" } ;
namespace = lower { lower | digit | "-" } ;
```

`lower` and `digit` denote ASCII lowercase letters and decimal digits. `uuid` is a UUID in hyphenated hexadecimal form. `encoded_native_id` reversibly encodes the host's stable key. A rename leaves the ID unchanged. Exact grammar, namespace allocation and readable alternatives to UUIDs remain [OPEN O8].

**Item record** [PROPOSED P15] (D5, D10, D20, D25).

```text
id, kind, derives_from[], links[]{rel, target}, revision, status
```

`revision` identifies the version of the item's content and outgoing links. Check evidence identifies the revisions it examined. A status update alone leaves the revision unchanged.

| Relation | Source → target | Storage |
|---|---|---|
| `derives_from` | Contract or system-design item → parent item | `derives_from[]` |
| `verifies` | Test → EARS item | `links[]` |
| `realizes` | C4-L4 element → domain element | `links[]` |

Intent roots have an empty `derives_from[]`. Validate parent kinds against M3, leaving supplementary domain-to-PRD links [OPEN O4]. Build an ID index and a reverse index in memory. Traverse outgoing links for dependencies and incoming links for dependants. On a link change, inspect both the old and new neighbourhoods. No graph database is needed.

**Status vocabulary** [PROPOSED P15] (M11 `drift-status`, [OPEN O11]).

| Status | Evidence |
|---|---|
| `unknown` | Insufficient check evidence so far |
| `stale` | Previously checked inputs have changed |
| `drift` | A check established disagreement on current revisions |
| `consistent` | All applicable consistency checks passed on current revisions |

A changed dependency invalidates the affected evidence. Previously checked items become `stale` until rechecked. This includes tests whose governing EARS item changed, even if their implementation is unchanged.

Only current evidence can establish `drift` or `consistent`. A passing execution establishes only the obligations it covers. Outstanding semantic disagreements go through I8. Escalation and deferral are separate records. Neither erases a disagreement.

## I3. Delegated work and evidence

**Handoff** [PROPOSED P6] (D12–D15). Start with the requested item IDs. Follow I2 links to collect their governing contract items, applicable design elements and existing signatures. Include the revisions and relevant checks. Supply the goal, reasons and completion criteria [PROPOSED P7] (D19).

For a returned plan, resolve each citation against the supplied contract revisions. Check the ordered entries for missing references and review any prose for restated requirements (D6, M3 `plan-cites-only`).

**Submission record** [PROPOSED P17] (D13, D14).

```text
work_id,
input_revisions[]: {id, revision},
artifacts[]: {artifact_ref, revision, producer_model, producer_family},
execution_evidence[]
```

Each artifact reference resolves to the submitted version and its addressable items. The `{artifact_ref, revision}` pairs in I5 execution evidence identify the corresponding test and implementation entries in `artifacts[]`. `input_revisions[]` identifies the governing EARS revisions. Declaration evidence is described in I4.

| Check | Evidence used |
|---|---|
| M10 `family-split` | Compare each test producer's family with the families of the code it tests. Use artifact-level attribution even within one submission. |
| M6 `design-cross-model-review` | Compare the design author's model with the reviewer's model. |
| Reviewer-family independence [PROPOSED P1] (D7) | Compare reviewer and author families separately from the two checks above. |

**Rejection** (M10 `reject-after-fact`, D14). Run I7 against the returned artifacts. A blocking violation rejects the affected output. A passing test run cannot override a failed provenance or declaration check.

[PROPOSED P17] Return the failed checks, affected IDs, revisions and evidence to the host. Recheck a corrected submission against current inputs. Distinguish absent producer evidence from a demonstrated family match [OPEN O10]. I7 gives the proposed treatment of incomplete evidence.

## I4. C4-L4 declare/extract protocol

[PROPOSED P16] (D5, D14, D25). Associate the following evidence with one `work_id` and the relevant artifact revisions.

| Order | Event | Evidence |
|---|---|---|
| 1 | Capture declaration | Receipt identifying the declared C4-L4 IDs, signatures and input revisions |
| 2 | Validate declaration | Domain-item references, validation results and declaration revision |
| 3 | Fill and submit implementation | Host evidence of implementation start after validation, plus submitted code revision |
| 4 | Extract signatures | Binding-specific extraction from that code revision |
| 5 | Compare | Missing, extra and changed C4-L4 elements |

For `declare-first` (M7), use ordered host events or capture the declaration and successful validation before handing implementation work to the host. A final snapshot alone cannot establish order. Record missing evidence separately from evidence of reversed order [OPEN O10].

For `extract-matches` (M7), normalize both views with the same binding-specific rules. Preserve signature semantics, including owning element, name, visibility, parameter order and types, return type and applicable generic constraints. Ignore formatting. Match elements by stable ID using the binding's source-to-ID mapping.

| Difference | Comparison |
|---|---|
| Missing | Declared ID absent from extraction |
| Extra | Extracted element absent from declaration |
| Changed | Same ID, unequal normalized signatures |

An unmappable element or failed extraction leaves the comparison incomplete. A completed comparison passes only when all three difference sets are empty.

## I5. EARS→test evidence

Per-tier test kinds ([PROPOSED P5]) and the non-mechanical limits of EARS→test generation are defined in M8; the host responsibility split and excluded machinery are defined in M10. VibeLoom parses host-supplied test tags, routing records, and execution evidence across the test port in the submission record (I1, I3 [PROPOSED P17]) to feed I7.

**Evidence pipeline [PROPOSED P22]** (D8, D10, D13, D14):

| Input | Evidence produced | Consumed by |
|---|---|---|
| EARS form (M5) | Behavioural obligation and whether `negative-for-if` applies | I7 (`test-per-item`, `negative-for-if`) |
| Requirement semantics | Routing record (`property`, `example`, or `untestable` finding) | I7 (`route-or-flag`) |
| EARS ID and test ID | `verifies` link (`test -> EARS item`, I2 [PROPOSED P15]) | I7 (`test-tagged`, `test-per-item`) |
| Execution evidence | Revision-bound run outcomes, requirement-linked exercised code, and contract-activation evidence (I6) | I7 (`tests-pass`, `untraced-code`, `contracts-on-in-ci`) |

**Test-tag syntax [PROPOSED P22]** (`test-tagged`, M8; D10, D14):

- Every test carries at least one machine-parseable token `ears:<item_id>` naming an EARS item ID (grammar in I2 [PROPOSED P12]; readable-vs-UUID form [OPEN O8]).
- A candidate negative test for `negative-for-if` adds `case:negative` (or `negative:<item_id>` when a single test links multiple EARS items).
- Tags sit in a host-idiomatic structured location (test attribute, runner tag, or structured comment immediately preceding the test definition) so a thin parser extracts `(test_id, item_id, case)` without a custom runner.
- Each extracted `(test_id, item_id)` pair registers a `verifies` link in I2 ([PROPOSED P15]); `case:negative` flags candidate negative tests for I7's `Negative case` check. Any test with a missing, malformed, or unresolved EARS ID fails `test-tagged` (`Test trace` in I7) and triggers `reject-after-fact` (M10, I3, I7; D14).

**Routing record [PROPOSED P22]** (`route-or-flag`, M8; D10):

- Each EARS item has one routing entry: `{ item_id, ears_form, route: "property" | "example" | "untestable", reason? }`.
- `property` routes to property-based testing (M9, I6); `example` routes to example-based testing; `untestable` requires a non-empty `reason` and emits a `route-or-flag` finding (D10; whether the flag also blocks is [OPEN O14]). Missing routing entries yield `Incomplete` (I7 [PROPOSED P20]); an `untestable` entry without a non-empty `reason` is invalid.
- Routing and coverage are evaluated independently (I7 [PROPOSED P20]): an `untestable` entry supplies routing evidence only and never satisfies `test-per-item` or `negative-for-if`. Missing tests and missing negative cases are reported independently, with their blocking policy for valid `untestable` items left [OPEN O14].

**Per-EARS-form evidence [PROPOSED P22]** (D8, D10, D13):

Every testable EARS item requires `>= 1` EARS-tagged test matching its `route` (`property` or `example`).

| EARS form (M5, M16) | Behavioural evidence (`test-per-item`, `test-tagged`) | `negative-for-if` evidence |
|---|---|---|
| Ubiquitous (`The <system> shall ...`) | Asserts invariant / universal `<response>` | None |
| Event-driven (`When <trigger>, ...`) | Exercises `<trigger>` and asserts `<response>` | None |
| State-driven (`While <state>, ...`) | Enters `<state>` and asserts `<response>` | None |
| Unwanted behaviour (`If <condition>, then ...`) | Covered by the negative test (or additional tagged tests) | Required (D10): `>= 1` tagged negative test (`case:negative` or `negative:<item_id>`) inducing `<condition>` and asserting `<response>` |
| Optional feature (`Where <feature>, ...`) | Exercises `<response>` with `<feature>` active | None unless combined with `If … then` |

- Compound EARS statements combine the evidence obligations of their constituent clauses; any containing an `If … then` clause carries `negative-for-if` (D10). `case:negative` or `negative:<item_id>` identifies candidate tests structurally; I7's `Negative case` check verifies heuristically that the test induces `<condition>` and asserts `<response>`.

**Execution evidence [PROPOSED P22]** (I1, I3; D13, D21):

- Binds `work_id`, governing EARS revisions from `input_revisions[]` and submitted `{artifact_ref, revision}` pairs for tests and implementation (I3) to:
  1. **Run outcomes** (`test_id`, `outcome: pass | fail | skipped | unrun`, linked `item_ids[]`) for `tests-pass` (M10, I7; D13); `fail`, `skipped`, or `unrun` on any required test fails `tests-pass`.
  2. **Requirement-linked exercised code** (code units exercised by tests with valid, resolved `verifies` links only, excluding untagged or unresolved tests) for `untraced-code` (M10, I7; granularity [OPEN O9]; whether the flag also blocks is [OPEN O14]).
  3. **Contract-activation evidence** (binding-specific CI details in I6) for `contracts-on-in-ci` (M9, I7; D21).
- Missing or stale execution evidence (revisions not matching the submitted artifacts) yields `Incomplete` in I7 ([PROPOSED P20]), never a passing verdict or an `untraced-code` claim.

## I6. Language bindings

Binding policy, the verification ladder ([PROPOSED P9]), binding status (reference, accepted, tests-only, rejected), optional stronger rungs, and future work are defined in M9. Per M9 ([PROPOSED P10]), this section specifies the Rust reference binding built in v04, CI evidence for `contracts-on-in-ci`, the five accepted non-Rust mapping tables, and per-binding rung-share computation.

**Rust reference binding (`contracts` 0.6.11)** (D21):

- **Crate choice.** v04 targets the stable `contracts` crate v0.6.11 (latest stable, 2026-10-05), which provides `#[requires]`, `#[ensures]` (`old(...)` supported only inside `ensures`), `#[invariant]`, `debug_*`/`test_*` variants, and a trailing message string literal carrying the EARS item ID (I2 [PROPOSED P12]; readable-vs-UUID form [OPEN O8]) (D21).
- **Why `core::contracts` is not used.** Rust's `core::contracts` is nightly-only experimental (tracking issue `rust-lang/rust#128044`), supports `requires`/`ensures` only, and has no `invariant` support (D21).

**EARS → Rust `contracts` 0.6.11 mapping [PROPOSED P8]** (D21):

| EARS form / category | Rust `contracts` 0.6.11 construct | Binding notes |
|---|---|---|
| Ubiquitous on aggregate (`The <agg> shall ...`) | `#[invariant(<pred>, "<ears_id>")]` | On the aggregate `impl` block; promote to `compiler-type` (e.g., valid-state newtypes/enums) where statically expressible (M9, D22). |
| Event-driven (`When <X>, ...`) | `#[ensures(<post>, "<ears_id>")]` | On the method handling `X`, bound via declared C4-L4 signatures (M7, I4); `old(...)` is valid only inside `#[ensures]`. |
| State-driven (`While <Z>, ...`) | Implication (`!Z \|\| Y`) in `#[ensures(..., "<ears_id>")]` or `#[invariant(..., "<ears_id>")]` | Use `#[ensures]` (with `old(...)` for pre-state guards) for transitions and `#[invariant]` for persistent aggregate state. |
| Unwanted behaviour (`If <X>, then <Y>`) | Postcondition on the `Err` path in `#[ensures(..., "<ears_id>")]` | Assert that `X` yields the `Err` path satisfying `Y` (not merely checking `Y` when `Err` happens to be returned). **Never** `#[requires]`: an `If`-item obliges the system to handle `X`, not the caller to avoid it (D21). Also requires a negative test (`negative-for-if`, M8, I5). |
| Optional feature (`Where <F>, ...`) | `#[cfg(feature = "<F>")]` | Gates the contract attribute (and feature-scoped item) carrying `"<ears_id>"`. |
| Timing, sequence, cross-component, UX, NFR | None (no contract) | Map to tests (I5) or runtime monitors (M9; D21). |

Under [PROPOSED P8], `#[requires]` remains available for genuine caller preconditions outside `If … then` items.

**CI evidence for `contracts-on-in-ci` [PROPOSED P8]** (M9, I7; D21):

1. **Build and manifest inspection** confirming no build flags, features, or profiles disable or compile out contract assertions in CI (`debug_*` variants are accepted only when CI runs with debug assertions enabled; `test_*` variants only when CI executes the test harness).
2. **CI execution evidence** (carried as contract-activation evidence on the test port, I1, I5) confirming contract assertions ran active in CI (e.g., recorded profile flags or a negative contract-violation probe). Missing CI evidence yields `Incomplete` in I7 ([PROPOSED P20]).

**Accepted non-Rust bindings: reference mapping tables [PROPOSED P10]** (M9; D23):

Across all bindings, timing, sequence, cross-component, UX, and NFR items have no contract and map to tests or monitors [PROPOSED P8, P10]; optional-feature (`Where`) items use each language's feature or configuration guard.

| Binding | Compiler / type rung | Contract rung (Ubiquitous / When / While / `If`-error) | Test rung (oracle + generator) | Monitor rung |
|---|---|---|---|---|
| Python (pragmatic, D23) | Static type annotations (type checker) | `icontract`: `@invariant` / `@ensure` (`OLD`) / guarded implication / `@ensure` on error result (never `@require`); EARS ID in description | `Hypothesis` + `CrossHair` using `icontract` as oracle (M9, D23) | Runtime checks / telemetry |
| Eiffel (D23) | Static types, void safety, generic constraints | Native DbC: `invariant` / `ensure` (`old`) / `implies` / error-outcome `ensure` (never `require`); EARS ID in assertion tag | Contract-driven / property tests using native contracts as oracle (M9) | Runtime checks / telemetry |
| Haskell (D23) | ADTs, typeclasses, `LiquidHaskell` refinement types (statically proved; D23) | Runtime pre/post/invariant assertion wrappers where not statically proved; EARS ID in assertion message | `QuickCheck` property tests (D23) + example tests | Runtime checks / telemetry |
| Scala (D23) | Static types (sealed ADTs, opaque/refined types) | `ensuring` / assertion helpers + aggregate invariant checks (`If` on `Either`/`Try` error path, never `require`); EARS ID in assertion message | Property-based + example tests using contracts as oracle (M9) | Runtime checks / telemetry |
| Dafny (D23) | Static types + statically proved specifications (`ensures` with `old`, `Valid()`; `If` on error-return postcondition, never `requires`); EARS ID in attribute/comment | Unproved / runtime-checked postconditions and `Valid()` predicates where static proof is deferred; EARS ID in attribute/comment | Compiled-target tests for unproved or external-boundary obligations | Runtime checks / telemetry |

**Per-binding rung-share computation [PROPOSED P9]** (M9, M13, I10; D22):

Each in-scope EARS item `i` evaluated under binding `b` receives a single deterministic `rung` value in `items[].bindings[].rung` (I10 [PROPOSED P18]) equal to the **highest-precedence rung** with current (non-stale), passing/active verification evidence uncontradicted by any failing check for `(i, b)`:

| Precedence | `rung` value | Active evidence required |
|---|---|---|
| 0a (optional) | `verus` | Passing optional stronger Rust Verus verification harness linked to `<ears_id>` (D21, M9) |
| 0b (optional) | `kani` | Passing optional stronger Rust Kani model-check harness linked to `<ears_id>` (D21, M9) |
| 1 | `compiler-type` | Statically enforced by the binding's type system or static verifier via a linked C4-L4 signature or static obligation |
| 2 | `contract` | Active contract attribute carrying `<ears_id>` under `contracts-on-in-ci` with no failing contract check in the current run |
| 3 | `test` | Passing EARS-tagged tests (`test-tagged`, `tests-pass`; M8, I5) with no higher-rung enforcement |
| 4 | `monitor` | Registered active runtime monitor linked to `<ears_id>` with no active violation |
| 5 | `none` | Failing, incomplete, stale, or absent verification evidence (including `untestable` without a monitor); retained in `E_b` so gaps are never hidden |

For binding `b` with in-scope EARS item set `E_b` (all EARS items governed under binding `b`, verified or not):
- When `|E_b| > 0`, `share(b, r) = |{ i in E_b : rung(i, b) = r }| / |E_b|`, with `sum_r share(b, r) = 1`.
- When `|E_b| = 0`, shares are undefined (`unknown`).
- For tests-only bindings (M9; D23), the `contract` rung has share `0`.

I10 logs `items[].bindings[].rung` independently of `findings[].check_class` (M9, I7 [PROPOSED P13, P18]).

## I7. Check catalogue

Rule names refer to `vibeloom-methodology.md`. VibeLoom evaluates the results. The owner column identifies who supplies the evidence or resolves the finding, using the roles in M10 plus `Host`, `Host test author`, `VibeLoom`, `Human` and `Tier owner` where applicable.

**Check class** [PROPOSED P13] (D26; distinct from D22 ladder rungs). Use `decidable` for a predicate over complete structured inputs, `mechanical` for a tool observation such as a test run, and `heuristic` for semantic judgment. Record the class of the check that found the issue in `findings[].check_class`. Record the binding's verification rung separately in I10.

**Disposition.** `Block` follows D2/D14 for established obligation violations. `Flag` follows D9/D10/D13. Whether those flags also block remains [OPEN O14]. `Measure`, `Escalate` and `Incomplete` describe engine handling [PROPOSED P20]. Escalation triggers follow M6 and M11.

[PROPOSED P20] When required evidence is insufficient or stale, report `Incomplete` and withhold a passing verdict for that check. Preserve the distinction from a demonstrated violation [OPEN O10].

[PROPOSED P20] Evaluate routing, test presence, behavioural coverage and negative-case coverage independently. An `untestable` record supplies routing evidence only. Report every missing test and negative case. For gaps attributable to a valid `untestable` record, retain the flag and leave the blocking decision [OPEN O14]. Never count an absent test as coverage.

| Check | Input | M rule | Check class | Disposition | Owner | Evidence |
|---|---|---|---|---|---|---|
| Obligation coverage | Tier obligations and checks | `tier-contract` M4 | decidable | Block | Tier owner | Missing check or failed obligation, subject to [OPEN O14] |
| Intent approval | Traits, scenarios, approval | `traits-are-contract` M2 | decidable | Block | Business analyst + PM | Approved revision or missing approval |
| Identity | Item records, prior revisions | `stable-id` M3 | decidable | Block | Tier owner | Missing, duplicate or reassigned ID |
| Derivation integrity | I2 links and item kinds | `tier-contract` M4, `stable-id` M3 | decidable | Block | Tier owner | Missing parent, dangling target or derivation cycle |
| Contract size | I10 counts | `size-budget` M4 | decidable | Measure [PROPOSED P20] | PM | Ratio and counting basis [OPEN O6] |
| Plan references | Plan entries and contract IDs | `plan-cites-only` M3 | decidable | Block | PO | Missing or unresolved citation |
| Plan prose | Entry and cited requirement | `plan-cites-only` M3 | heuristic | Block | PO | Confirmed restatement |
| EARS form | Requirement or invariant | `ears-everywhere` M5 | mechanical | Block | Tier owner | Statement and parse result |
| Subject scope | Subject and tier entities | `tier-subject` M5 [PROPOSED P2] | decidable | Flag [PROPOSED P20] | Tier owner | Subject outside the tier's permitted set |
| Subject leak | Subject and entity tiers | `no-leak` M5 | decidable | Flag | Tier owner | Subject belongs to a lower tier under [PROPOSED P2] |
| Refinement | Child and parent text | `refine-not-restate` M5 [PROPOSED P3] | heuristic | Flag [PROPOSED P20] | Tier owner | Missing refinement |
| Semantic leak | Statement in tier context | `no-leak` M5 | heuristic | Flag | Tier owner | Misplaced detail and its proper tier |
| Design alignment | C1–C3, PRD, domain | `design-bidirectional` M6 | heuristic | Block | Architect | Unsupported design claim or unmet obligation |
| Design review | Author and review records | `design-cross-model-review` M6 | decidable | Block | Architect | Missing review or identical models |
| Architecture change | Design diff and justification | `design-stability-gate` M6 | heuristic | Block unjustified change, escalate unless trivial | Architect | Rationale and human decision where required [OPEN O5] |
| Declaration order | I4 events | `declare-first` M7 | decidable | Block | Developer | Event order and validation result |
| Domain alignment | Declaration and domain model | `declare-first` M7 | heuristic | Block | Developer | Incompatible signature and domain obligation |
| Signature equality | I4 normalized views | `extract-matches` M7 | decidable | Block | Developer | Three difference sets |
| Coverage | EARS and test IDs | `test-per-item` M8 | decidable | Block, subject to [OPEN O14] for untestable items | Host test author | Uncovered item IDs |
| Behavioural coverage [PROPOSED P20] | Current EARS item, linked tests and I5 evidence | `test-per-item` M8 | heuristic | Block confirmed absence of behavioural coverage, subject to [OPEN O14] | Reviewer | Obligation, exercised condition and response assertion |
| Negative case | If-item, test and oracle | `negative-for-if` M8 | heuristic | Block, subject to [OPEN O14] for untestable items | Host test author | Missing unwanted condition or response assertion |
| Test trace | Test tags and EARS IDs | `test-tagged` M8 | decidable | Block | Host test author | Missing or unresolved tag |
| Test routing | I5 routing record | `route-or-flag` M8 | heuristic | Flag valid untestable items; block an entry missing its reason [PROPOSED P20] | Host test author | Route, or non-empty reason testing is infeasible |
| CI contracts | I6 CI evidence | `contracts-on-in-ci` M9 | mechanical | Block | Developer | Disabled contracts |
| Execution | I5 run evidence | `tests-pass` M10 | mechanical | Block | Host | Failed or demonstrably unrun tests |
| Execution trace | Code inventory and requirement-linked coverage | `untraced-code` M10 | mechanical | Flag | Developer | Unexercised code [OPEN O9] |
| Producer independence | I3 artifact provenance | `family-split` M10 | decidable | Block | Host | Code/test pair and matching family |
| Submission verdict | Blocking findings and host result | `reject-after-fact` M10 | decidable | Block | VibeLoom | Rejected artifact revisions |
| Change impact | I2 revisions and check results | `drift-status` M11 | decidable | Block missing or unsupported status [PROPOSED P20] | VibeLoom | Affected IDs, statuses and supporting revisions |
| Disagreement review | Conflict and repair evidence | `no-silent-spec-win` M11 | heuristic | Block | Reviewer | Unsupported resolution |
| Evidence precedence | Test outcomes and proposed resolution | `executable-decides` M11 | decidable | Block | VibeLoom | Resolution contradicts executable evidence |
| Round limit | I8 rounds and agreement | `bounded-loop` M11 | decidable | Escalate | VibeLoom | Unresolved items and round count |
| Deferral | I8 decision record | `recorded-deferral` M4 | decidable | Block unauthorized deferral | Human | Absent human decision |
| Change logging | I10 change record and I8 closing states | `drift-status` M11, D26 | decidable | Flag incomplete record [PROPOSED P20] | VibeLoom | Missing fields, missing statuses, or an affected item left `unknown` or `stale` at close without the closing evidence I8 requires, or `model_agreed = true` with `rounds = 0` |

[PROPOSED P20] Route suspected semantic violations through I8 for confirmation before applying the listed disposition. Reuse its review for behavioural coverage. A valid tag establishes a link. The review establishes whether the linked tests collectively exercise the current obligation. Missing execution traces cannot establish that code went unexercised.

[PROPOSED P20] A recorded deferral preserves the original finding's disposition and item status. Link the finding to the I8 decision through `deferral_ref` in I10 [PROPOSED P18].

## I8. Reconcile loop

M11 owns the semantics of `drift-status`, `no-silent-spec-win`, `executable-decides` and `bounded-loop`. M12 owns where review happens. This section runs them. The following are [PROPOSED P24]: the loop records, the model assignment, the round limit, the review pairing, keeping a proposed repair separate from an accepted change, holding re-derived contract revisions until approval, approval verdicts and redirects, the single-valued `agreement_outcome`, the new pass after an accepted approval, and `model_agreed` as the only definition of model agreement. Decided parts carry their D tags.

**Loop.** Each change gets one pass, and changes are processed in sequence. There is no parallel dispatch.

1. **Scope.** Start from the changed item. Walk the I2 links (`derives_from`, `verifies`, `realizes`) in both directions to find the affected items. Affected items that have earlier check evidence become `stale` (I2). This includes tests whose `verifies` target changed. No item becomes `drift` at this step (D20). Newly added items, and affected items without earlier evidence, stay `unknown` and go through steps 2–3 like `stale` items.
2. **Execute first.** For each affected item, use only linked tests and contracts that are current, meaning they are not themselves `stale` against the item's current revision. Request execution evidence for them through the test port.
   - Current failing evidence makes the item `drift` (`executable-decides`, D18). Model agreement never overrides it.
   - Current passing evidence settles only the obligations those tests and contracts cover. It does not make the item `consistent` by itself.
   - Stale tests are not evidence. VibeLoom requests regenerated tests through an I3 handoff (D13). It does not write the tests itself.
3. **Check and review.** For every affected item that is `unknown`, `stale` or `drift` after step 2, run the applicable I7 checks, including the heuristic ones such as `design-bidirectional` and `refine-not-restate`. Anything those checks leave unsettled, and every current executable failure, goes to semantic review by a reviewer model [PROPOSED P24]. For an executable failure, the review only decides which side is wrong (D16). It cannot clear the failure. The item stays `drift` until a repair passes the current tests, or until an approved spec revision has regenerated tests that pass (`executable-decides`, D18):

   | Pair | Review | Presumption |
   |---|---|---|
   | Spec ↔ code | Code against spec | The code is wrong (D16). A resolution in the spec's favour must cite this review (`no-silent-spec-win`). |
   | Contract or design child ↔ parent | Child against parent | None [PROPOSED P24]. D16 covers spec–code disagreements only. |

   An item becomes `consistent` only when every applicable check passes on current revisions, executable ones included (I2). A confirmed disagreement makes it `drift`.
4. **Model rounds.** For each `drift` item where it is unclear which side should change, the assigned models follow the D17 pattern [PROPOSED P24]: an author, a counterpart and an inconsistency finder, or two models reviewing each other. Each participant writes one `rounds[]` entry per round, with that round's `n` and its role, model and family. One round is one value of `n`. The round limit is configurable and defaults to 3 [PROPOSED P24], matching D17's "about 3". Model agreement can settle only what cannot be executed (D18).
5. **Outcome.**
   - *Downward* (side settled in step 3 or agreed in step 4). Contract and design items are re-derived through `generate` (I9). A re-derived contract-tier item is a proposal. The engine records it as `repair_ref` and adds a pending-approval entry to the attention queue. The proposal becomes current, and can close `consistent`, only after an accepting `approval` through I9 (D5, M12). Until then the approved revision stays current and keeps its step-3 status. That status is `drift` where step 3 confirmed disagreement. It is `stale` where the revision's evidence was only invalidated, for example by a `generate` request with no disagreement verdict. The outcome is `awaiting_approval` [PROPOSED P24]. Re-derived design items follow `design-stability-gate` (M6). Repairs to code, tests or the plan go to the host as an I3 handoff and come back through I7 (D13).
   - *Agreed, upward.* If the upstream item is a contract item, the engine records the proposed change as `repair_ref` and adds a pending-approval entry to the attention queue. The outcome is `awaiting_approval`, and the item stays `drift`. An approved contract item changes only through an accepting `approval`. This holds until [OPEN O2] is settled [PROPOSED P24]. If the upstream item is a system-design item, the repair goes through `design-stability-gate` (Other triggers). A confirmed trivial change is applied and rechecked without approval. A non-trivial change escalates with trigger `architecture` (D5).
   - *Accepted.* An `approval` with `verdict = accept` that references the current `repair_ref` makes the proposed revision current and records the decision in `accepted_by`. It then starts a new pass (steps 1–6) from that revision, so every dependant it touches reaches a step-6 closing state. A decision for a superseded proposal is rejected (I9), and the approved revision does not change [PROPOSED P24].
   - *Rejected.* An `approval` with `verdict = reject` closes the `repair_ref` and its queue entry. The approved revision stays current and keeps its status (D16). The decision's `redirect` sets the next step. `revise_proposal` re-derives a new proposal for the same item. `repair_counterpart` repairs the other side: an I3 handoff for code, tests or plan, or a new proposal for a contract item. The engine appends an I10 correction that records the verdict in `accepted_by`. The rejection leaves `resolution_correct` unchanged. A human may reject a correct proposal for reasons such as priorities or wording, so a verdict is not a correctness label. How labels are obtained independently stays [OPEN O12]. If a `revise_proposal` proposal is later accepted, a new pass starts as under *Accepted* [PROPOSED P24].
   - *Not agreed within the limit.* The loop writes an escalation with trigger `rounds_exhausted` to the attention queue (D17). An `escalation_resolution` through I9 closes the escalation and carries a `redirect`: `repair_counterpart` (repair the side the human names in `targets[]`: an I3 handoff for code, tests or plan, or a proposal for a contract item) or `revise_proposal` (re-derive a new proposal). It then starts a new pass (steps 1–6) from the affected items, so each reaches a step-6 closing state [PROPOSED P24].
6. **Close.** The pass writes `reconciliations[]` into the I10 change record. Every affected item must end in one of these states [PROPOSED P24]:
   - `consistent`;
   - `drift`, with an open repair handoff, an escalation, a deferral, or a proposed contract revision (either direction) awaiting an `approval` decision;
   - `stale`, but only while it waits on a recorded I3 handoff for evidence or regenerated tests, or on an `approval` decision for a re-derived contract revision proposed without a disagreement verdict.

   No item closes `unknown`. An item that is still `unknown` or `stale` with none of these is reported as an incomplete pass (I7 "Change logging").

**Other triggers.**

| Trigger | Handling |
|---|---|
| Architecture change (`design-stability-gate`) | Needs a justification and a `design-cross-model-review` verdict (D5). The architect role records next to the justification whether the change is trivial, and the reviewer confirms that classification [PROPOSED P24]. A confirmed trivial change goes ahead without escalating. A non-trivial change escalates with trigger `architecture` (D5), and a human `architecture_approval` resolves it. Accept applies the change and starts a new pass (steps 1–6) from the changed design items. Reject keeps the current design revision; its `redirect` routes the remaining disagreement (`repair_counterpart` or `revise_proposal`), and a new pass (steps 1–6) follows, so the item reaches a step-6 closing state [PROPOSED P24]. Until [OPEN O5] is settled, a missing or disputed classification counts as non-trivial [PROPOSED P24]. |
| Approval gate or end of build | Invoke semantic review (step 3) at these checkpoints rather than on intermediate host tool calls [PROPOSED P7] (M12). |
| Report-problem call (events port) | Becomes an escalation with trigger `report_problem` [PROPOSED P7]. |
| Human deferral (`recorded-deferral`, D2) | Requires a `deferral` decision. The check stays on, the finding keeps its I7 disposition, and the item keeps its I2 status. The finding gets a `deferral_ref` (I10). |

**Records** [PROPOSED P24]. All records are append-only and keyed by stable IDs (I2).

| Record | Fields |
|---|---|
| reconcile | `reconcile_id`, `item_ids[]`, `pair` (spec-code / child-parent), `direction` (up/down), `rounds[]{n, role, model, family, position, evidence_refs[]}`, `round_limit`, `model_agreed` (true only when step 4 reached agreement), `agreement_outcome` (exactly one value: the first that applies in the order escalated / deferred / awaiting_approval / agreed / decided_by_review / decided_by_test / pending / unknown; `escalated` means an escalation still open and `deferred` an active deferral; when either closes, an I10 correction sets the next applicable value in this order), `repair_ref`, `handoff_ref`, `accepted_by` (`{decision_id, verdict}` of the approval decision, or null), `tokens`, `wall_time` |
| escalation | `escalation_id`, `item_ids[]`, `trigger` (rounds_exhausted / architecture / report_problem), `positions[]`, `evidence_refs[]`, `resolution` (decision ID or none) |
| decision | `decision_id`, `kind` (approval / deferral / architecture_approval / escalation_resolution), `verdict` (accept / reject; approval and architecture_approval only), `redirect` (revise_proposal / repair_counterpart; rejected approval, rejected architecture_approval and escalation_resolution; optional for a `report_problem` escalation that needs no repair), `change_id`, `targets[]{id, revision}`, `refs[]` (the `repair_ref` of a proposed revision, an escalation or a finding), `check` (deferral only), `reason`, `decided_by`, `revisit_on` (deferral only). Approvals cover contract tiers, trait lists, accepted upward repairs and re-derived contract revisions. |

The attention queue holds open escalations (`rounds_exhausted`, `architecture`, `report_problem`), pending approvals, and deferrals that are due for revisit. It is read through I9's `attention` query, and decisions are written back through I9.

## I9. Engine interface

[PROPOSED P23] (D27). Run the core as a library and CLI, with no server. Both expose the same operations and JSON results [PROPOSED P19] (D12–D15, D27).

| Operation | Input | Result |
|---|---|---|
| `generate` | Target tier, source IDs and revisions | Generated contract or design items, or a handoff through I1 for delegated work |
| `check` | Item IDs or I3 submission | I7 findings, item statuses and submission verdict |
| `reconcile` | Changed IDs and entry tier, or a human decision referencing an existing change | I8 resolutions, decision record IDs, outstanding findings and escalations |
| `query` | Query name and parameters | Matching records from the current project state |

**Human decisions** [PROPOSED P19, P24]. `reconcile` accepts all four I8 decision kinds (`approval`, `deferral`, `architecture_approval`, `escalation_resolution`). An `approval` or `architecture_approval` carries `verdict` (accept / reject). A rejected `approval`, a rejected `architecture_approval` and an `escalation_resolution` also carry `redirect` (I8); `targets[]` names the side to repair. Supply `change_id`, `targets[]{id, revision}` and `refs[]` identifying the applicable repair (`repair_ref`), escalation or finding. For a proposed repair, target the proposed revision and validate its governing revisions before applying either verdict. Record the human's identity, decision and reason. Return the decision record ID and updated queue state.

Reject a decision targeting a superseded revision or unrelated escalation. Apply an accepted decision only to its referenced items and queue entry. A deferral retains the original finding as specified in I7.

**Shared result** [PROPOSED P19]. Reuse I10's item and finding structures. Include `change_id` for operations associated with a change. `data` holds the operation-specific result.

```json
{
  "operation": "check",
  "change_id": "change-17",
  "items": [
    {
      "id": "host:demo:42",
      "revision": "r3",
      "status": "unknown",
      "bindings": []
    }
  ],
  "findings": [
    {
      "check": "Declaration order",
      "item_ids": ["host:demo:42"],
      "check_class": "decidable",
      "disposition": "Incomplete",
      "evidence": "Only the final implementation snapshot was supplied.",
      "deferral_ref": null
    }
  ],
  "data": {"verdict": "incomplete"}
}
```

**Workbench queries** [PROPOSED P11] (D27, M12). The minimum query set remains [OPEN O13].

| JSON request | `data` |
|---|---|
| `{"query":"attention"}` | Open escalations (`rounds_exhausted`, `architecture`, `report_problem`), pending approvals, and due deferrals with target IDs, revisions, reasons and supporting evidence |
| `{"query":"graph-cut","ids":["host:demo:42"],"direction":"both","depth":1}` | Selected items and traversed I2 links, including revisions and statuses |

[PROPOSED P11] Generated HTML views and VS Code or Orca shells consume this interface downstream.

## I10. Observability and experiments

M13 owns what is measured and why. This section gives the log format, the denominators and the experiment protocols. Everything here is [PROPOSED P18] unless tagged otherwise (D26).

**Change log.** The log is JSONL (D26). Each run starts with one header line listing the engine version, the models and families, the bindings in use, and the code counting unit ([OPEN O6]). After the header there is one line per change:

```text
change_id, entry_tier,
items[]: {id, revision, status, bindings[]: {binding, rung}},
findings[]: {check, item_ids[], check_class, disposition, evidence, deferral_ref},
reconciliations[]: {reconcile_id, item_ids[], pair, direction, rounds, model_agreed, escalation, agreement_outcome, accepted_by, resolution_correct, agreed_but_wrong, tokens, wall_time},
contract_items, code_items, tokens, wall_time
```

| Field | Values |
|---|---|
| `entry_tier` | intent, prd, usm, domain, system, deployment, code (D20; deployment per D9, [OPEN O3]) |
| `items[].status` | The I2 vocabulary ([OPEN O11]) |
| `items[].bindings[].rung` | The I6 enum (`compiler-type`, `contract`, `test`, `monitor`, `kani`, `verus`, `none`), as computed in I6 [PROPOSED P9] |
| `findings[].check` | An I7 check name |
| `findings[].check_class` | decidable, mechanical or heuristic [PROPOSED P13]. This field logs what D26 calls the "rung that caught each issue". |
| `findings[].deferral_ref` | The I8 deferral decision ID, or null. The disposition itself does not change. |
| `reconciliations[].agreement_outcome` | Exactly one I8 value, the first that applies in the I8 order. `decided_by_test`: current executable evidence settles the obligation with no step-3 side choice and no step-4 rounds. `decided_by_review`: step-3 review settles it without model rounds, including choosing which side of a failing test to repair. `agreed`: step-4 rounds agree within `round_limit`. `pending`: waiting on a host handoff, with nothing else decided. `awaiting_approval`: a proposed contract revision (upward repair or downward re-derivation, with or without model rounds) waits on a human `approval` (I8, I9). Other applicable checks and required approvals still govern item consistency [PROPOSED P24]. |
| `reconciliations[].rounds` | Number of distinct `rounds[].n` values in the I8 record, so several participants in one round count once (`0` if settled before step 4) |
| `reconciliations[].model_agreed` | The I8 flag. It is true only when step-4 rounds reached agreement, whatever the closing `agreement_outcome`: an agreed repair that then escalates with `architecture` stays true. A true value requires `rounds > 0`. This flag alone defines the model-agreement population. |
| `reconciliations[].escalation` | The I8 escalation ID and trigger, or null |
| `reconciliations[].accepted_by` | The I8 `approval` decision ID and its `verdict` for an `awaiting_approval` proposal, or null. It is set later by a correction. |
| `reconciliations[].tokens`, `.wall_time` | The effort for that reconciliation, so a change with both upward and downward repairs can be split by direction |
| `resolution_correct` | `true`, `false` or `unknown` for `decided_by_test`, `decided_by_review`, `agreed` and `awaiting_approval` outcomes, and for any reconciliation with `model_agreed = true`. It starts as `unknown`, and a missing label never counts as correct. A human verdict (`accepted_by`) never sets it ([OPEN O12]). |
| `agreed_but_wrong` | Defined only when `model_agreed = true`. Then it is `true` when `resolution_correct = false`, `false` when `resolution_correct = true`, and `unknown` when unlabelled. Outside it, the value is `null`. |
| `contract_items`, `code_items` | Counts after the change, for the size-budget ratio (D3) |
| `tokens`, `wall_time` (change level) | Totals for the change. Effort not attributed to any reconciliation is reported as overhead. |

**Corrections.** Lines are never rewritten. A later label or decision, such as an agreed-but-wrong case discovered afterwards or a human verdict on an `awaiting_approval` proposal (I8), is appended as `{type: "correction", change_id, path, value, labeller, evidence}`. Apply corrections in append order to the referenced reconciliation. A verdict updates only `accepted_by`. A correctness label updates `resolution_correct` and recomputes `agreed_but_wrong`. Independent labelling remains [OPEN O12].

**Denominators.**

| Metric (M13) | Numerator / denominator |
|---|---|
| Contract:code ratio | `contract_items` / `code_items`, under the unit named in the header (`unknown` when `code_items` is `0` or absent; [OPEN O6]) |
| Escalation rate | Reconciliations escalated with `rounds_exhausted` / reconciliations that reached model rounds. Architecture escalations and problem reports are counted separately, each against its own population. |
| Rounds to agreement | Mean `rounds` over reconciliations with `model_agreed = true` |
| Auto-resolution quality | Labelled correct / labelled, reported separately for `decided_by_test`, `decided_by_review` and `agreed`. `awaiting_approval` cases form their own group. Unlabelled and `pending` cases are reported separately. Human accept and reject verdicts (`accepted_by`) are counted separately and are never labels. |
| Agreed-but-wrong rate | `agreed_but_wrong = true` / reconciliations with `model_agreed = true` whose `agreed_but_wrong` is `true` or `false` |
| Check-class share | Findings per `check_class` / all findings |
| Rung share | Per binding, computed in I6 from `items[].bindings[].rung` |
| Direction effort | Reconciliation `tokens` and `wall_time` summed by `direction`; overhead reported separately |

**Conduit replay** (D26). The script is an ordered list of 15–20 changes on the RealWorld/Conduit spec. It covers every entry tier, including code hot-fixes. Each change carries `{seq, entry_tier, edit, expected: {affected_ids[], direction, resolution}}`. Expected outcomes are written before the run and supply the `resolution_correct` (and hence `agreed_but_wrong`) labels wherever they apply. The harness calls `reconcile` (I9) once per change, in sequence, and supplies any scripted human decisions through I9. It then writes the change log and a metrics summary. The fixture is in I11.

**Small-model best-of-k** (D24; a research question, M13) [PROPOSED P18].

| Element | Setting |
|---|---|
| Models | Qwen3-Coder-30B-A3B (primary) and Devstral Small 2 24B, run locally on an M1 Max with 32 GB (D24) |
| Input | The same contract slice and declared C4-L4 signatures that any delegate receives (I3, I4) |
| Tests | EARS-derived tests from another model family (`family-split`), with contracts on (`contracts-on-in-ci`). Before candidate generation, partition the run's unique test IDs once into disjoint selection and held-out sets. Freeze and log the partition and test revisions for all candidates and the baseline. Derive each item's subsets by intersecting its linked IDs with each global set. Keep at least one selection test per covered item. Report every item lacking held-out evidence. Withhold held-out tests and outcomes from generation and selection. |
| Eligibility | A candidate is eligible if it passes every selection-set test and satisfies `extract-matches` |
| Selection | The lowest-index eligible candidate is selected. If none is eligible, the outcome is `none_passed` and nothing is selected. *k* is logged. |
| Acceptance | Selection only ranks candidates. The selected candidate is submitted as an ordinary I3 submission, and all I7 checks apply, including `tests-pass` on all linked tests. |
| Score | Passing unique held-out test IDs / all applicable unique held-out test IDs for the selected candidate. Report `unknown` for an empty denominator and `none_passed` separately. |
| Logged | Per candidate: selection outcomes by test ID, `extract-matches`, tokens and wall time. After selection, held-out outcomes for the selected candidate and the baseline, using I5 outcome values. |
| Baseline | The host's default coding model at *k* = 1, on the same work items and test sets |

The dogfooding logs belong to M14 and are not part of this schema.

## I11. v04 engine acceptance

[PROPOSED P21] Use small, revisioned fixtures with recorded host evidence. For each row, run the passing case, change only the indicated input and assert the I7 finding, affected IDs and disposition. Supply review judgments as fixture inputs for heuristic checks. These fixtures test engine handling of judgments. I10 measures resolution quality.

| Rule or check | Passing fixture | Mutation and expected result |
|---|---|---|
| `tier-contract` | Each obligation has a passing check and valid derivation | Remove a check, delete a parent or introduce a cycle → block |
| `traits-are-contract` | Trait and scenario revision approved through I9 | Supply only exemplar provenance → block |
| `stable-id` | Rename with unchanged ID | Reuse the ID for another item → block |
| `size-budget` | Known counts and counting basis | Exceed the M4 budget → report ratio and breach. Remove the denominator → report unknown [OPEN O6] |
| `plan-cites-only` | Ordered contract references | Insert a dangling reference or a confirmed requirement restatement → block |
| `ears-everywhere` | Parsed EARS requirement | Replace it with an unstructured requirement → block |
| `tier-subject` [PROPOSED P2] | Subject in the tier's allowed set | Substitute an out-of-tier subject → flag. A higher-tier subject alone produces no lower-tier leak finding |
| `refine-not-restate` [PROPOSED P3] | Child adds an owner and relevant detail | Confirm a verbatim restatement → flag |
| `no-leak` | Product requirement with appropriate detail | Insert a lower-tier subject, then separately insert implementation detail under a valid subject → flag through the respective checks |
| `design-bidirectional` | Supported design covering PRD and domain obligations | Remove coverage or add an unsupported behavioural claim → block |
| `design-cross-model-review` | Different author and reviewer models | Remove the review or reuse the author model → block |
| `design-stability-gate` | Justified non-trivial change with human approval through I9 | Remove justification → block. Remove the human decision → retain escalation |
| `design-stability-gate` | Architect and reviewer agree a justified change is trivial → no escalation | Remove or dispute the classification → escalate under I8 [PROPOSED P24] |
| `declare-first` | I4 ordered events and successful domain validation | Reverse validation and fill, or supply a domain-incompatible declaration → block. Supply only the final snapshot → incomplete |
| `extract-matches` | Equal normalized signatures despite formatting changes | Delete, add or change a signature → block with the corresponding difference |
| `test-per-item` | Every EARS ID has a linked test covering its obligation | Remove the only linked test for a testable item → block |
| `test-per-item` — Behavioural coverage | Tagged When-test exercises its trigger and asserts its response | Retain the correct tag on an unrelated passing test → ID check passes, confirmed behavioural gap blocks |
| `negative-for-if` | Test exercises the unwanted condition and checks the response | Retain only a normal-path test or remove the response assertion → block |
| `test-tagged` | Test tag resolves to an EARS item | Remove the tag or reference a nonexistent ID → block |
| `route-or-flag` | Property-based or example-based route | Supply an untestable If-item without tests → flag with reason and report both coverage gaps [OPEN O14]. Omit the reason → block |
| `contracts-on-in-ci` | I6 evidence confirms active assertions | Disable contracts in CI → block |
| `tests-pass` | Current run passes | Fail or skip a required test → block. Supply only stale run evidence → incomplete |
| `untraced-code` | Requirement-linked tests exercise the code inventory | Exercise one unit only through an untagged test → flag that unit. Remove coverage evidence → incomplete |
| `family-split` | One submission contains code and tests from different families | Change the test producer to another model in the code family → block. Remove attribution → incomplete |
| `reject-after-fact` | Clean submission accepted | Submit passing tests with a demonstrated family violation → reject |
| `drift-status` | Current evidence agrees | Edit an upstream item → stale. Recheck equivalent wording → consistent. Confirm disagreement → drift. Omit status or claim unsupported consistency → block |
| `no-silent-spec-win` | Disagreement reviewed against both artifacts | Record a confirmed silent overwrite in the spec's favour → block |
| `executable-decides` | Resolution agrees with executable evidence | Record model agreement against a failing applicable test → block |
| `bounded-loop` | Non-executable disagreement resolved within the round limit | Exhaust the configured rounds without agreement → escalate. Two participants over three rounds → `rounds = 3` |
| `recorded-deferral` | Human decision submitted through I9 and linked through `deferral_ref` | Remove the decision → block deferral. Preserve the original finding's disposition and drift status in both cases |
| Change logging | I10 record includes current statuses, findings and reconciliation evidence | Remove a required field → flag the incomplete record |

[PROPOSED P21] For the three [OPEN O14] cases, assert the flag independently of the unresolved blocking policy. An untestable record contributes zero tests to coverage.

| End-to-end fixture [PROPOSED P21] | Acceptance evidence |
|---|---|
| Stale tests | Tighten a PRD limit from 5 seconds to 2 seconds. Existing tests still assert 5 seconds and pass. Withhold `consistent` and `decided_by_test` until current evidence covers the revised obligation. |
| Contract-only change | Edit a PRD item with USM and domain dependants before code exists. Review affected parent–child pairs. Record agreement, confirmed drift or escalation for each unresolved pair. None remains stale solely because executable evidence is unavailable. |
| Partial executable evidence | Supply current passing tests alongside a confirmed PRD–design disagreement. Preserve the disagreement and route it through I8. |
| Human decisions | Resolve an architecture escalation with `architecture_approval` and a `rounds_exhausted` escalation with `escalation_resolution`, both through `reconcile`, while a third escalation remains open. Confirm only the targeted entries close and the original finding remains available. After each resolution, the touched items reach a step-6 closing state through the routed repair or proposal. Reject an `architecture_approval` for an item in confirmed drift → the redirect opens a repair or proposal and the item closes in a permitted step-6 state. Submit a decision for a superseded revision → reject without changing either item's current state. |
| Bidirectional change | A PRD edit reaches dependent items. A code hot-fix reaches upstream review. A mixed-direction change preserves both directions without double-counting effort. |
| Upward design repair | A code change exposes a C3 error. A justified, reviewed trivial repair proceeds without contract approval. A non-trivial repair raises an `architecture` escalation requiring `architecture_approval`. |
| Agreement accounting | Two participants record positions in each of three rounds and reach agreement on a contract proposal. Assert `rounds = 3`, `model_agreed = true` and `awaiting_approval`. Case 2: models agree after three rounds on a non-trivial C3 repair, which then escalates with `architecture`. Assert `agreement_outcome = escalated` and `model_agreed = true`. Unlabelled, the case enters rounds-to-agreement but not the agreed-but-wrong denominator. After a correction sets `resolution_correct`, it enters both. Case 3: rounds end without agreement, then an `escalation_resolution` leads to a re-derived proposal. Assert `awaiting_approval`, `rounds > 0` and `model_agreed = false`, and exclude the case from both denominators. A zero-round derivation awaiting approval is also excluded from both. Logging `model_agreed = true` with `rounds = 0` → a Change logging flag. |
| Failing test, ambiguous spec | A current test fails against an ambiguous EARS item. The item becomes `drift` and still goes through step 3 review and step 4 rounds. If the models agree the spec is wrong, an upward proposal results. The item stays `drift` until an approved revision has regenerated tests that pass. It never closes `consistent` on agreement alone, and it is logged with exactly one `agreement_outcome` (`awaiting_approval`). |
| New item | Add a domain invariant with no prior evidence. It starts `unknown` and is checked and reviewed in step 3. It closes `consistent`, or `drift` with a handoff, escalation or deferral. It never closes `unknown`. |
| Pending upward approval | A code hot-fix leads the models to agree that a PRD item is wrong. The pass closes with the PRD item `drift`, outcome `awaiting_approval`, a `repair_ref`, a queue entry, and the approved revision unchanged. Accept through I9 → the proposed revision becomes current, `accepted_by` is set and a new pass (steps 1–6) runs. A domain invariant that contradicts the new PRD revision closes `drift` with a proposal, handoff or escalation. No touched item lacks a step-6 closing state. Reject with `redirect = repair_counterpart` → the PRD revision is unchanged, the queue entry closes, a code repair handoff opens and the item closes `drift` with that handoff. `accepted_by` records the rejection, and `resolution_correct` keeps its prior value (`unknown` or a scripted label). Decide on a superseded proposal → the decision is rejected, with no state change. Repeat with a trivial C3 design error in place of the PRD item → the repair is applied without approval. Repeat with a non-trivial one → `architecture` escalation, and no `awaiting_approval`. |
| Downward re-derivation | Edit a PRD item. Step 3 confirms that the dependent domain invariant contradicts the revised requirement. The dependent USM story is regenerated through `generate` with no disagreement verdict. Without approval: each proposal has a `repair_ref` and a queue entry, the outcome is `awaiting_approval` with `rounds = 0`, the current invariant stays `drift`, the current story stays `stale`, and nothing is `consistent`. Neither enters the I10 model-agreement population. Accept through I9 → the new revisions become current and can close `consistent`. Reject the story with `redirect = revise_proposal` → the approved story stays current and a new proposal opens. Deciding test: no I8 path changes a contract item's current revision without an accepting `approval` decision record. |
| Conduit replay | Replay the I10 script against recorded inputs. Account for every change, including escalations, unresolved outcomes, tokens and wall time. Inspect `findings[].check_class` and `items[].bindings[].rung` independently. |
| Candidate selection | Supply passing and failing candidates, an all-failing set and a set with no matching signatures. Select only eligible candidates. Record when none qualifies. Changing held-out outcomes alone must leave selection unchanged. |
| Shared test IDs | Link test T to A and B, test U to A only, and test V to C only. Use selection IDs {T, V} and held-out IDs {U}. Assert an empty global intersection, T in both A's and B's selection subsets, no held-out evidence for B or C, and each unique test counted once. Reject a partition assigning T to both sets. |
| Standalone operation | Run I9 against a fixture adapter. Inspect the call trace and dependencies against M10. Verify that the engine needs no planner, dispatcher, test writer, scheduler or wave machinery. |

## I12. Open questions

| ID | Question [OPEN] | Affects | Ledger |
|---|---|---|---|
| O7 | Should v04 be pinned to the BMad release available on 21 Dec? | I1 | D15 |
| O8 | What are the exact ID grammar, namespaces and allocation rules? Should local IDs be UUIDs or readable, given that EARS IDs appear in contract messages and test tags that people read? | I2, I5, I6 | D21, D25 |
| O9 | How fine-grained is "untraced code"? | I5, I7 | D13 |
| O10 | What evidence establishes declaration order and producer family when host records are incomplete? | I1, I3, I4, I7 | D5, D14 |
| O11 | Which status vocabulary separates stale evidence from confirmed drift? | I2, I8, I10 | D20 |
| O12 | How do agreed-but-wrong cases get independent labels? | I10 | D26 |
| O13 | Which queries are essential for dogfooding? | I9 | D27 |
