# VibeLoom methodology (v04)

> Decision traces are in [decision-register.md](decision-register.md).

## M0. Status and scope

- The canon is split by kind:
  - this methodology says what VibeLoom is and requires. It holds every named rule and does not depend on the v04 engine;
  - `vibeloom-implementation.md` says how the v04 engine and tooling realize it, and it does not repeat this document;
  - `adapter-{host}.md` (for example `adapter-bmad.md` and `adapter-openspec.md`) map VibeLoom onto one host each. They are canon but not core, and are written in the next stage;
  - `decision-register.md` is the human-only companion: decision traces, proposals, open questions, claims under test, sources and everything removed or moved. Agents never load it.
- v04 is a standalone, pre-release learning iteration with one user, Ilya.
- Scope is general-purpose commercial software: SaaS, enterprise and consumer. Regulated industries are out of scope. v04 is a clean break and is not compatible with v0.3 projects.
- The canon stays small. Every rule, artifact, state and section must justify its existence.
- A named rule (written in `code`) is an obligation with at least one check in I7. Each named rule is defined once, here. Statements without a check are unnamed constraints.
- Logic is written once, as a short `pseudo` block (Python-like) that replaces the prose it encodes. Placeholders are `{snake_case}`, and braces mean nothing else; record shapes are written `name(field, …)`; entities are cited by ID in backticks, fields by dotted path.
- Every statement is decided. The one parked question, the deployment tier, is tagged [OPEN O3] and is LATER.
- Section numbers M2, M4, M7, M12–M14 and M16 are retired.

## M1. What VibeLoom is

VibeLoom keeps specifications and code consistent across a product's whole lifecycle. It has three parts: a persistent, tiered contract; drift detection; and reconciliation. The upper tiers act as evals and as the source of tests (M8), and they remain the source of truth. Consistency is achieved by derivation and kept by reconciliation (M11).

- **Novelty.** VibeLoom *maintains* consistency; EARS is the notation, not the novelty.
- **Lineage.** VibeLoom applies Design by Contract one level up, between the spec tiers and AI-written code (`tier-contract`, M3).
- **Vision.** Specs become the input to "dark factory" coding. This is not a v04 goal.

**Intent by patterns.** Nobody starts from zero. Intent is stated as exemplars with contrasts, plus deltas, plus mockups. For example: "an IDE more like Orca than Cursor, plus features a, b, c, plus a couple of mock screens."

At intent time, the agent unpacks the exemplar into a short list of differentiating traits plus scenarios. Once the human approves that list, it is the contract (`approved-contract`, M3). The exemplar is provenance only, because exemplars drift and cannot be checked. Mockups are provenance in the same way: optional attachments on `UX-SCR` screens (I13), never checked; the approved UX rules are the contract.

## M3. Layers, tiers, derivation

VibeLoom organizes software artifacts into three layers. Consistency is achieved by derivation downward and kept by reconciliation in both directions.

| Layer | Tiers and artifacts | Authority and governance | In 10x budget? |
|---|---|---|---|
| **CONTRACT** | Intent → PRD (functional requirements, NFRs, and constraints such as integrations, data residency, and stack mandates; all in EARS) → USM (user story map: epics and stories) → Domain model (aggregates and entities with EARS invariants) and, beside it, UX (screens with EARS interaction rules) | Human-approved (`approved-contract`); source of truth | Yes (numerator) |
| **SYSTEM DESIGN** | C4 levels C1–C3; C1 is a view of PRD requirements, not a requirement itself (v04 artifact scope in M6) | Agent-declared, cross-model reviewed, bidirectionally checked, stability-gated (M6) | No |
| **CODE** | C4 level 4 (code structure and signatures) plus implementation code; nothing deeper than C4-L4 is governed | Obligatory declare → fill → extract (M6) | No (code unit: extracted C4-L4 public signatures) |

An optional **deployment tier** is allowed; not built in v04 (placement and approval remain [OPEN O3], LATER).

The **plan** is not a contract tier: it is a derived, linearized execution order of the USM (the USM is the work-breakdown structure; the plan is order).

Three rules govern layer authority, tier contracts, and traceability:

- **`approved-contract`**: Contract tiers are human-approved and remain the source of truth. At intent time, the approved trait-and-scenario list is the contract (M1). Downward re-derived contract items are auto-accepted under the upstream human approval when this holds (digest, veto and disagreement flow in M11):

  ```pseudo
  def auto_accept(rev):
      return (upstream_change_human_approved(rev)                    # (a)
              and independent_reviewer_agrees(rev)                   # (b) another family wherever configured
              and not current_executable_evidence_contradicts(rev))  # (c)
  ```

  Auto-acceptance grants approval only; reaching `ok` still requires applicable verification evidence (I2, I8). When models agree on an upward change to an approved contract item, they only propose it; the human always decides.
- **`tier-contract`**: Each tier defines explicit obligations on artifacts derived from it, each paired with a check (I7). The block on violation holds as a status block: a confirmed violation leaves the item `drift` and prevents `ok` until reconciled. Which predicates may also block delivery is set in I7; no heuristic check blocks. Deferring a reconciliation is an explicit, recorded human `defer` decision, never a default, and checks are never silently switched off (effects in I8).
- **`traced`**: Every governed item—EARS item, intent/USM/domain/UX/system element, C4-L4 signature, and test—has a stable, immutable, readable and prefixed ID that is never reused; handles and display names are never keys. VibeLoom mints IDs where a host supplies none (such as system topology). ID grammar and the closed prefix list live in I2 and I13. Host-native IDs are aliases: VibeLoom IDs are the keys, and host IDs are stored in `item.aliases[]`. Non-root contract and system-design items carry acyclic `derives_from` links to the parent item(s) they refine; intent items are roots; a domain or UX item derives from USM items and may also derive from PRD items, such as data-residency constraints. Plan items cite contract IDs and restate no requirements. Every test carries the ID of the EARS item it verifies (`verifies`, I5), and every C4-L4 signature links (`realizes`, I2) to domain items or UX screens.

**Size constraint**: As a design constraint (not an empirical claim), the contract is at least 10x smaller than the code, counted in items. Only contract items count in the numerator; system design and code lie outside the budget. I10 logs the counts from which the ratio is derived.

## M5. EARS at every tier; leaks

**`ears-in-tier`**: Requirements and invariants at every requirement-bearing tier (PRD, UX, domain, system; the EARS prefixes in I13) are written as EARS statements conforming to the I13 grammar; EARS is the only notation, with no separate Gherkin layer. A lower-tier item derives from and refines its parent (preserving the rule with a tier-appropriate owner and detail) and never restates it. The EARS `{system}` subject slot must name an entity that exists at that tier:

| Tier | Valid `{system}` subject |
|---|---|
| Product (PRD) | `"the system"` or an actor |
| UX | A `UX-SCR` screen, or an actor acting on a screen |
| Domain | An aggregate or entity |
| System (C2/C3) | A container or component ID |

Each tier adds detail for its own level and must not contain detail belonging to a lower tier; UX items hold no domain rules (those are `DOM-INV`) and no system or API detail. Leaks impair reconciliation and constrain agent design freedom, so they `flag` (I7); no heuristic check blocks. Detection is partly automated: an out-of-tier `{system}` subject is decidably flagged, whereas misplaced detail inside a syntactically valid sentence requires semantic review (I7 `tier-scope`).

## M6. System design and code

**`design-checked`**. The agent declares the design for independent review (M10). Check that it satisfies the PRD and domain model and that both support its claims. Justify every architecture change and escalate it to the human unless it is trivial:

```pseudo
def trivial(design_change):     # decidable
    return not (design_change.adds_or_removes_or_changes("SYS-CMP")
                or design_change.adds_or_removes_or_changes("interaction")
                or design_change.adds_or_removes_or_changes("SYS-REQ"))
```

One artifact holds containers, components and their interactions (C2/C3). Generating the C1 context view from the PRD is LATER.

**`declare-extract`**. The coding agent first declares the C4-L4 signatures. Implementation begins only after successful validation against the domain model and UX screens. Tests may be written against validated signatures alongside implementation. After implementation, extract the signatures and require them to match the declaration. This applies only to code in a built binding (Rust in v04); other code is verified by its tagged tests alone.

## M8. Tests as evals

Generate behavioural tests as soon as EARS items exist. They evaluate the coding agent against higher-tier obligations without relying on per-step TDD.

**`covered`**. Route each testable EARS item to property-based or example-based testing and require at least one test. Every testable item containing an `If … then` clause needs a negative test exercising the unwanted condition and checking the required response. An item routed `untestable` needs a reason; it is then exempt from coverage and flagged (I7). Flag every public C4-L4 signature that no requirement-linked test executes (the same unit as the size count).

**`runs-green`**. All required tests must run and pass. Contracts must remain active in CI.

| Tier | Test kind |
|---|---|
| Product | End-to-end or acceptance tests |
| UX | UI end-to-end tests |
| Domain | Property-based tests on pure domain code |
| System | Integration tests |

EARS supplies a test skeleton. Choosing instances, determining expected results and binding tests to code still require judgment.

## M9. Verification ladder

Push each EARS item as high on the ladder as the target language allows. Rung is independent of check class (M15). Full formal proof is not required.

| Rung | Role |
|---|---|
| `compiler-type` | Static enforcement via the type system or static proof. Optional Rust Kani and Verus harnesses count here. |
| `contract` | Executable Design-by-Contract assertions embedded in code; they serve as the oracle for property-based tests and stay active in CI (`runs-green`, M8). |
| `test` | EARS-derived behavioural tests (M8). |
| `monitor` | Runtime checks for obligations not established by higher rungs. |
| `none` | No qualifying verification rung (I6). |

Rust is the reference binding and the only one built in v04 (mapping and CI evidence in I6).

## M10. Roles, delegation, enforcement

**Roles** are BMad-style roles, not agents:
- intent and earlier: business analyst (+PM);
- contract: PM, with the UX designer for the UX tier;
- plan: PO;
- system design: architect;
- code (C4-L4 plus code): developer.

The independent reviewer/QA is a different model (`independent`, below).

**Delegation.** VibeLoom generates the contract tiers and the system design. The host (for example BMad) receives the relevant contract slice and generates the code, the tests and the plan. VibeLoom owns the contract and the checks. It builds no planner, dispatcher, test writer, or subagent or wave machinery.

**`independent`.** Independence has three parts:
- Tests and the code they test come from different model families.
- A model other than the system design's author reviews the design.
- Reviewers come from another model family wherever one is configured. This holds for every review, including downward auto-accept review.

**Enforcement after the fact**.
- VibeLoom checks delegated output and rejects it on any blocking finding. I3 gives the verdict.
- Three rules check the three rejection grounds: `declare-extract`, `independent` and `traced`.
- Putting the rules into the delegate's prompt is best effort only.

## M11. Change, drift, reconciliation

A change can enter at any tier: intent, PRD, USM, domain, UX, system design, or a code hot-fix. It propagates down by derivation and up by reconciliation.

**Item status**. Every item has exactly one status. The engine guarantees it (I7 engine invariants); it is not a named rule.
- `ok`: current evidence confirms that the item agrees with its upstream and downstream.
- `unverified`: no current evidence confirms agreement, because the item is new or a dependency changed.
- `drift`: the item's upstream or downstream no longer agrees with it.

Whether an item is new or stale is read from its history. Waiting on a human is never a status. I2 gives the evaluation.

**`reconciled`.** Every reconciliation obeys four constraints:

1. **No silent spec win**. When spec and code disagree, the code is presumed to have implemented the spec wrongly. A semantic review of the code against the spec tests that presumption. The spec may itself be ambiguous or wrong, so a disagreement is never silently resolved in the spec's favour.
2. **Executable evidence decides**. Executable tests derived from EARS items decide wherever possible. Model agreement covers only what cannot be executed, because agreement is not correctness.
3. **Bounded loop**. Models reconcile whatever they can: for example, one model writes the requirements, another writes the code and a third finds inconsistencies, or two models review each other. If the models do not agree within at most `max_rounds` rounds (default 3), the item escalates to the human.
4. **Downward auto-accept**. A re-derived contract item that meets `approved-contract` (M3) becomes current without a separate human decision, because the approval of the upstream edit covers it. Auto-accepted items are listed in a digest that the human may veto. If the reviewer disagrees, the item enters the bounded loop and escalates under constraint 3. An upward change to an approved contract item always needs a human `decide`; model agreement only proposes it.

**Human decisions**. There are two kinds:
- `decide` answers an attention-queue entry. It accepts or rejects a proposal, an architecture change, an escalation, or a digest's revisions. A reject names a redirect, which says where the next pass starts. A veto is a reject against an already-current revision, and it starts a new pass with its redirect.
- `defer` postpones a reconcile and references the finding it concerns (`tier-contract`, M3).

**Attention queue**. The queue is the only record of waiting on the human; I8 raises its entries. What the human may do:
- `approval`: `decide` on a contract edit (including the intent trait list) or an upward change.
- `digest`: nothing is required; any current auto-accepted target may be vetoed.
- `architecture`: `decide` on a design change that is not `trivial` (M6).
- `rounds`: `decide` an escalation the bounded loop could not settle.
- `problem`: act on a report from an unattended agent.
- `deferral`: revisit a deferred reconcile.

Models reconcile everything else.

**Review placement**:
- Review at approval gates and at the end of a build, not at every step.
- Agents get the goal, the reasons and the completion criteria, not steps. EARS items serve as completion criteria.
- Unattended agents get a tool for reporting problems, and their reports go to the attention queue.
- Independence does not mean forced delegation.

**Workbench**. The engine exposes a JSON query API (I9); generated HTML views and VS Code or Orca shells are downstream, not v04 core.

## M15. Glossary

Cross-cutting primitives shared by methodology and implementation (tier structure in M3, EARS in M5, reconciliation in M11):

| Term | Definition |
|---|---|
| **`item`** | Atomic governed unit with a stable, immutable ID (I2, I13): an intent, PRD, USM, domain, UX, or system element, a C4-L4 signature, or a test. Only contract items count in the size numerator (M3). |
| **`status`** | Per-item agreement state: `ok`, `unverified` or `drift`. Defined in M11; evaluated in I2. |
| **`rung`** | Highest active, uncontradicted level on the ladder: `compiler-type`, `contract`, `test`, `monitor`, or `none` (M9, I6). Independent of check class. |
| **`check class`** | How an I7 check predicate decides: `decidable` (structured inputs), `mechanical` (tool observation), or `heuristic` (semantic judgment) (I7). Independent of rung. |
| **`disposition`** | Finding outcome: `block`, `flag` or `incomplete`. Rules in I7, verdict in I3; missing host evidence for order or family stays `incomplete`. |
| **`attention queue`**, **`digest`** | The human's surface and its six entry kinds, including the digest: defined in M11 (I8, I9). |

## M17. Open questions

Only [OPEN O3] remains, parked for LATER: where the deployment tier sits and who approves it.
