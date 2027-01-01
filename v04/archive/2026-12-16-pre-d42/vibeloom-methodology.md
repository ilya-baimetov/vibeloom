# VibeLoom methodology (v04)

## M1. Scope and canon

- This file states what VibeLoom requires of any host and engine. Its four named rules are `approved`, `traced`, `verified` and `reconciled`. The I5 checks evaluate `traced` and `verified`. `approved()` (I6) evaluates `approved`, and `reconcile_pass` (I6) evaluates `reconciled`. `review` (M5) judges every other statement here.
- `vibeloom-implementation.md` states how the v04 engine realizes these rules, up to the `in` and `out` ports and the adapter contract (I1).
- These files are the complete canon for agents. `decision-register.md` is the human-only companion. Earlier section numbers (M0–M17, I1–I14) are retired.

## M2. Layers and authority

VibeLoom keeps three layers consistent in both directions over a product's whole life. Derivation carries changes downward, and reconciliation (M5) carries them upward. Every governed item belongs to one tier. The contract is the source of truth.

| Layer | Tiers and items |
|---|---|
| Contract | Intent (`INT-TRT`) → PRD (`PRD-REQ`: functional requirements, NFRs, constraints) → USM (`USM-STR`: epics and stories) → domain (`DOM-ENT`, `DOM-INV`) beside UX (`UX-SCR`, `UX-REQ`) |
| System design | C4 levels C1–C3. C1 (context) is a view of the PRD. `SYS-CMP` items are C2–C3 containers and components, and `SYS-REQ` items are their requirements |
| Code | C4-L4 public signatures, implementation and tests, owned by the host. Governance ends at C4-L4 |

**Intent by patterns.** A human states intent as exemplars with contrasts, deltas and mockups. The agent distils them into differentiating traits and scenarios (`INT-TRT`), which become the contract once approved. Exemplars and mockups are provenance; mockups attach to `UX-SCR` screens.

**Decision records.** `spec/decisions.md` keeps rationale as provenance: `PDR` records for contract tiers and `ADR` records for system design, in the format of implementation I8. Every `generate` call and every handoff includes the `accepted` records whose `about` names an item in its scope.

**Plan.** The plan is an execution order over USM stories. Each entry cites live contract IDs. Requirements live in the contract.

**`approved`.** A contract or system-design revision becomes current through a human `accept`, in one of two ways.
- **Directly:** the accept names the revision. Every human edit enters this way. So does each contract tier's first generation, meaning the intent, PRD, USM, domain or UX revisions created before the tier's first item becomes current.
- **Under an upstream accept:** this path is open to later downward derivations in a contract tier and to every downward derivation in system design. All of these must hold:
  - the engine derived the revision downward from a revision that the accept made current;
  - that upstream revision is still current;
  - the revision is the only open proposal for its item;
  - the latest current independent review (M5) of this exact revision agrees with it;
  - current executable evidence is consistent with it.

Upward and agent-initiated changes are proposals, and a human decides each one. Model agreement proposes.

Promoting an agent-authored revision requires a known author model and family. An agent-authored system-design revision also needs, on either path, a current independent review and a justification:
- for a downward derivation, an agreeing review whose note is the justification;
- for an agent-initiated change, the proposal's reason.

Approval makes a revision current. Status `ok` also needs current verification (M4, M5).

## M3. Traceability and form

**`traced`.** Every contract and system-design item has an ID made of a closed prefix and a number. Each ID is permanent and used once.
- Every item carries a VibeLoom ID as its key. VibeLoom mints that ID when the item first enters and stores host-native IDs as aliases.
- Every item except an intent trait derives from parents of the kinds listed in implementation I2. Derivation is acyclic.
- Plan entries cite contract IDs.
- Tests carry `ears:{id}` tags naming the EARS items they verify. A test is identified by its host reference.
- Each public Rust signature lists, in `realizes[]`, the `DOM-ENT`, `DOM-INV` or `UX-SCR` items it realizes. A signature is identified by its code path.

Every `PRD-REQ`, `UX-REQ`, `DOM-INV` and `SYS-REQ` is a single EARS statement in the grammar of implementation I8. The subject names an entity of the item's own tier:
- PRD: "the system" or an actor;
- UX: a `UX-SCR` screen, or an actor acting on one;
- domain: an aggregate or entity;
- system: a `SYS-CMP` component.

Checks: `graph`, `ears-form`.

## M4. Verification and delegation

**`verified`.** Code agrees with the contract and design when all of these hold for the current revisions:
- **Coverage.** Each testable EARS item has at least one test tagged with its ID. An item with an `If` clause also has a negative test, which triggers the unwanted condition and checks the required response. An item exempt from testing carries an `untestable_reason`.
- **Runs.** Every tagged test runs and passes. Rust contract assertions stay active in the CI configuration that ran the tests.
- **Independence.** Tests come from a different model family than the code they test.
- **Signatures (Rust).** The declared public signatures equal the extracted ones across the whole governed surface, and each one realizes live domain or UX items. Rust is the one built binding in v04. Code in other languages is verified by its tagged tests.

Checks: `coverage`, `run`, `signatures`, and `review` (M5).

**Delegation.** VibeLoom generates the contract and the system design, and it owns the checks. The host generates code, tests and the plan from a handoff. The handoff carries the relevant contract slice, with EARS IDs as the completion criteria. VibeLoom checks every submission after the fact and rejects it on any blocking finding. Rules quoted in a delegate's prompt help; the checks enforce them.

## M5. Reconciliation and human control

A change can enter at any tier: intent, PRD, USM, domain, UX, system design, or a code hot-fix.
- A human may edit any item file under `spec/` directly. The edit becomes a pending revision:
  - an `accept`, in the same `reconcile` call or a later one, makes it current (`approved`);
  - a `reject` restores the current text.
- Deleting an item's section is an edit too: it becomes a pending removal. Once a removal is current, the item's ID stays reserved, and every item, test, signature or plan entry that still cites it fails its check until it is re-derived or removed.
- Agents change `spec/` through `generate`.
- An edit that an independent review finds meaning-preserving is editorial: the tests, runs and reviews below it stay current.
- The change propagates downward by derivation and upward by reconciliation. It continues until every affected item is `ok` or waiting on a human.

**Status.** Every item has exactly one status:
- `ok`: current evidence confirms that the item agrees with its upstream and downstream;
- `unverified`: current evidence is still missing, because the item is new or a dependency changed;
- `drift`: an upstream or downstream item disagrees with it.

Waiting on a human is recorded in the queue, separately from status.

**`reconciled`.** Every reconciliation meets these conditions:
1. Each item refines its parent at its own tier's level of detail. UX holds interaction rules. Domain rules live in `DOM-INV`, and system and API detail live in system design.
2. System design satisfies the PRD, domain and UX items it serves, and those items support its claims.
3. When spec and code disagree, the code is presumed wrong. A resolution that upholds the spec cites a current independent review, whether an agent or a human makes the resolution.
4. Executable evidence decides wherever it exists. A current failing test stays decisive until the code or the contract changes. Model agreement settles questions of judgment.
5. Models reconcile for at most `max_rounds` rounds (default 3). A dispute that is still open after that goes to the human.
6. A reviewer is independent of the author: a different model, and from a different family whenever another family is configured.

`review` is the one judgment check. An independent agent judges refinement, restatement and leaks between tiers, design alignment, plan restatement, test adequacy, signature fit and each `untestable_reason`. A disagreeing review sets the item to `drift`. Submission verdicts come from the mechanical checks.

**Human decisions.** A human makes every decision. Each decision has one `action`.
- **`accept`** on a pending revision makes it current through `approved`. On a dispute's queue entry, it upholds the current revision and cites a current independent review.
- **`reject`** on a pending proposal retires it. On a dispute's queue entry, it closes the entry and VibeLoom requests a replacement through `generate`. The item stays `drift` until a newer revision is current. Every `reject` carries `redirect[]`. On item targets, `redirect[]` names where the next pass starts.
- **`defer`** postpones. The entry stays visible and returns whenever a pass touches its targets. A deferred revision waits for the human's next decision.
- On a problem report's entry, an `accept` or `reject` only closes the entry.

To overrule a revision that became current under an upstream accept, the human edits it and accepts the edit, or accepts a replacement proposal from `generate`.

**Attention.** `query attention` (I7) shows everything waiting on a human: open queue entries, pending revisions and held revisions. It also shows a read-only digest of the revisions made current under an upstream accept since a given change. Agents working on their own report problems through `in`, and each report becomes a queue entry.

**Review walk.** An agent brings what is waiting to the human one entry at a time, highest impact first. Each entry comes with its reason, evidence, downstream impact and a recommended resolution. Where the choice is genuinely ambiguous, the agent also offers up to two alternatives as further pending revisions; accepting one retires the others. Each answer is a `decision`, and the walk resumes after the `reconcile` pass that re-checks its scope. It ends with the recommended next step.
