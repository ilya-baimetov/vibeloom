# VibeLoom methodology (v04)

## M1. Purpose and principles

VibeLoom is a method of contract-driven agentic engineering (codæ). It keeps a product's contract, system design and code consistent for the product's whole life. Each tier is derived from the tier above it and checked against its neighbours, and a change that enters at any tier is reconciled in both directions. VibeLoom applies Design by Contract one level up, between tiers: every tier holds explicit obligations towards what derives from it, and every obligation has a check.

| Principle | Statement |
|---|---|
| Live contract | The contract stays current for the product's whole life and is the source of truth. |
| Contract as eval | The items that drive generation are also the basis for checking what was generated. |
| Bounded human surface | A human governs through review cuts; whole artifacts and code stay open for drilling down. The cognitive surface is the set of items a human holds in mind to govern a change. |
| Traceability by ID | Every item has a permanent ID and an explicit derivation basis. |
| Scoped generation | Every agent task works from a slice computed from the contract graph. |
| Traces are evidence | Records of past work inform proposals and change the contract only through a decision. |
| False positives beat false negatives | An item whose agreement is unconfirmed is flagged. |
| Executable evidence decides | Tests decide wherever they exist. Independent model judgment covers the rest, and a human settles what models leave open. |
| Code presumed wrong | When spec and code disagree, the code is presumed wrong, and a human may still rule for the code. |
| Climb the ladder | Each obligation is checked on the most rigorous rung available, and checks move up the ladder as the method matures. |

**Fit.** VibeLoom fits software that outlives one generation step, has several contributors or agents, or carries product, domain, UX or architecture decisions worth keeping. Throwaway prototypes and code that is faster to re-read than to govern fit prompt-only work. VibeLoom provides test evidence and independent review; formal proof, design tooling and deterministic compilation lie outside it. Its layered architecture with bounded contexts is VibeLoom's governance choice. The long-term direction is a dark factory, where the contract alone drives code generation; until then a human inspects code whenever they choose.

## M2. Concepts

Each concept below has one definition. Later sections give the rules that apply to it.

**Structure**

| Concept | Definition |
|---|---|
| Layer | One of contract, system design and code (M3). |
| Tier | A level inside a layer: intent, product, story map, domain and UX in the contract; system design; code. |
| Item | A governed unit of meaning: an ID, a kind, a text, its parents and the attributes its kind allows. |
| Kind | The closed type of an item. It fixes the item's tier, form, permitted parents and required realization (M3). |
| Form | An EARS statement for requirement kinds; a structured description for every other kind. |
| EARS statement | One requirement in the Easy Approach to Requirements Syntax: optional `Where`, `While` and `When` clauses, or an `If … then` unwanted-behaviour clause, followed by `{subject} shall {response}`. |
| ID | A permanent, human-readable identifier that VibeLoom mints when an item first enters. An ID names one item for ever. Identifiers from other tools are kept as aliases. |
| Relation | A typed link between an item and another item, a code element or evidence (M3). |
| Contract graph | All live items and their relations. |
| Evidence | Material that informs an item and stays unchecked: exemplars, mockups, decision records and import evidence. |
| Slice | The items, accepted decision records and design that one task needs, computed from the contract graph. |

**Change**

| Concept | Definition |
|---|---|
| Revision | One version of an item. A revision is pending until it becomes current, and a newer current revision supersedes it. |
| Removal | A revision that takes an item out of the contract graph. The item's ID stays reserved. |
| Change | One propagation pass that starts at an entry tier, and its record. |
| Entry tier | The tier where a change starts: any contract tier, system design, or code (a hot-fix). |
| Change class | Editorial, meaning, relation, addition or removal (M5). |
| Derivation | Creating or revising children from a current parent, downward. Derivation is basis-idempotent: the same current basis converges to equivalent output. |
| Reconciliation | Restoring agreement between neighbouring items after a change, in either direction (M5). |
| Status | `ok`, `unverified` or `drift` (M5). |

**Verification**

| Concept | Definition |
|---|---|
| Rule | One of the four obligations every project meets: `approved`, `traced`, `verified` and `reconciled` (M4). |
| Check | A named evaluation of an obligation on one rung of the ladder (M4). |
| Rung | Decidable (computation over the contract graph), mechanical (running code) or heuristic (independent model judgment). |
| Finding | A check's result for one subject: `block` (a violation) or `incomplete` (evidence missing). |
| Review | An independent model's judgment of one revision: whether it agrees, a note, and for an edit whether the meaning is unchanged. |
| Independence | A reviewer is a different model from the author, from a different family wherever another family is configured. Tests always come from a different family than the code they test. |
| Model round | One exchange in which the author answers a review and the reviewer reviews again or proposes a revision. |

**Human control**

| Concept | Definition |
|---|---|
| Role | A responsibility: analyst (intent), product manager (contract), designer (UX), product owner (plan), architect (system design), developer (code), reviewer (independent review). |
| Mode | A preset that names the tiers a human owns (M6). |
| Decision | A human's `accept`, `reject` or `defer` on named targets, with a reason. |
| Attention entry | Work waiting on a human: a dispute, a proposal or a problem report, with its targets, reasons and options. |
| Review cut | One attention entry as a human sees it: its targets with their basis, the evidence about them, their downstream impact and the options. |
| Attention view | The review cuts of everything waiting on a human, plus the digest. |
| Digest | The revisions made current under an upstream accept since a given change. |
| Review walk | The presentation of attention entries to a human, one at a time (M6). |

**Work**

| Concept | Definition |
|---|---|
| Host | The agent environment that generates code, tests and plans for VibeLoom. |
| Handoff | A task VibeLoom gives the host, stated as a contract (M7). |
| Submission | Work the host returns: artifacts with their authors, declared and extracted signatures, tests and runs. |
| Plan | An ordered list of work over the story map that cites contract items. |
| Signature | A public code element at C4 level 4 that realizes domain, UX or system-design items. |
| Binding | The rules for one programming language: how signatures are declared and extracted, and how code contracts and tests name items. |
| Test | Code that verifies EARS items and names them. A negative test triggers an unwanted condition and checks the required response. |
| Run | An execution of tests with its outcomes. |
| Validation runner | A named command that produces run evidence. |
| Problem report | An agent's report of a problem it cannot resolve. It becomes an attention entry. |

**Records and operations**

| Concept | Definition |
|---|---|
| Trace | An append-only record of revisions, changes, submissions and decisions (M8). |
| Decision record | Rationale kept as evidence: a product decision record for any contract tier, an architecture decision record for system design (M8). |
| Import | Proposing a contract and system design from existing code (M8). |
| Operations | Initialize a project, import, generate, check, reconcile, and query the attention view or status. |

## M3. Layers, tiers and kinds

| Layer | Tiers | Authority | Role |
|---|---|---|---|
| Contract | Intent → product (PRD) → story map (USM) → domain and, beside it, UX | Source of truth. Human-approved (M6) | Analyst, product manager, designer |
| System design | C4 levels 1–3. The system context (C1) is a view of the product tier; containers (C2) and components (C3) are declared | Agent-declared, independently reviewed, human-editable (M6) | Architect |
| Code | C4 level 4 signatures, the code behind them and tests | Produced by the host. Governed down to signatures | Developer |

The plan belongs to the product owner. It orders story-map work by citing contract items, and the requirements stay in the contract.

**Intent by patterns.** A human states intent as exemplars with contrasts, deltas and mockups. An agent distils them into capabilities, traits, constraints and scenarios, which become the contract once accepted. Exemplars and mockups stay as evidence: exemplars for traits, mockups for screens. Mockups may also inform the generation of product and story-map items, which then follow the kinds table like any other.

**Kinds.** "Exactly 1" and "≥1" count parents of the named kinds; "may add" lists further permitted parents. "Realized by" names what every current item of the kind needs below it: each part separated by a semicolon is required, and "or" separates alternatives. An item that lacks a required part is uncovered.

| Tier | Kind | Form | Parents | Realized by |
|---|---|---|---|---|
| Intent | capability | structured | root | functional requirement |
| Intent | trait | structured: a differentiating quality | root | any product kind |
| Intent | constraint | structured: a hard limit, default or stack mandate | root | product constraint or non-functional requirement |
| Intent | scenario | structured: a user-level situation | ≥1 capability or trait | story |
| Product | objective | structured | ≥1 capability or trait | key result |
| Product | key result | structured, measurable | exactly 1 objective | metric |
| Product | metric | structured, measurable | ≥1 key result, functional requirement or non-functional requirement | — |
| Product | functional requirement | EARS | ≥1 capability, trait or scenario; may add objective | story; tests |
| Product | non-functional requirement | EARS | ≥1 constraint, trait or objective | tests |
| Product | product constraint | EARS; a stack mandate may name the container layer it binds | ≥1 constraint | tests |
| Story map | epic | structured | ≥1 functional requirement; may add objective | story |
| Story map | flow | structured: a journey | exactly 1 epic | story |
| Story map | story | structured | ≥1 epic or flow; may add product kinds | acceptance criterion |
| Story map | acceptance criterion | EARS | exactly 1 story | tests |
| Story map | milestone | structured: a delivery grouping | ≥1 story | — |
| Domain | term | structured: ubiquitous language | ≥1 story or product requirement | — |
| Domain | bounded context | structured | ≥1 story or product requirement | aggregate; a hosting component |
| Domain | aggregate | structured | exactly 1 bounded context; may add stories | entity |
| Domain | entity | structured | exactly 1 aggregate; may add stories | — |
| Domain | value object | structured | exactly 1 aggregate | — |
| Domain | invariant | EARS; the subject is an aggregate or entity | exactly 1 aggregate; may add stories and product requirements | tests |
| UX | screen | structured; mockups attach as evidence | ≥1 story | interaction |
| UX | interaction | EARS; the subject is a screen or an actor on one | exactly 1 screen; ≥1 story or acceptance criterion | tests |
| UX | UX constraint | EARS | ≥1 product constraint, non-functional requirement or story | tests |
| System design | external system | structured | ≥1 product requirement | — |
| System design | trust boundary | structured | ≥1 non-functional requirement or product constraint | — |
| System design | container | structured, with a layer | ≥1 product, domain or UX item | component, except in the infrastructure layer |
| System design | component | structured, with owned code paths and dependencies; its text holds its local notes | exactly 1 container; ≥1 product, domain or UX item | — |
| System design | interface | structured | exactly 1 component | — |
| System design | system requirement | EARS; the subject is a component or container | ≥1 component or container; may add product, domain and UX items | tests |

"Product requirement" means a functional requirement, non-functional requirement or product constraint. Every EARS kind is a requirement kind, and its subject names something that exists at its own tier: "the system" or an actor in the product and story-map tiers.

**Layers of containers.** Every container has one layer, and its components share it.

| Layer | Holds | Bounded contexts |
|---|---|---|
| presentation | UI components: pages, layouts, widgets | none |
| application | API surfaces, orchestration and backend-for-frontend handlers | none |
| domain | Service-shaped components; one container per component, or all of them in one container | each component hosts exactly one |
| infrastructure | No components; the container declares the platform services it consumes | none |

A product constraint that names a layer binds every container of that layer.

**Relations.**

| Relation | From → to | Invariant |
|---|---|---|
| derives from | item → its parents | Parents follow the kinds table. Derivation is acyclic, and every item reaches an intent root through it. |
| hosts | domain-layer component → bounded context | A domain-layer component derives from exactly one bounded context, which it hosts. Each bounded context is hosted by exactly one component. Components of other layers host none. |
| owns | component → code paths | Each governed code path has exactly one owning component. |
| depends on | component → component or external system | Every target is live. |
| realizes | signature → aggregate, entity, value object, invariant, screen or interface | Every governed public signature realizes at least one live item. |
| verifies | test → EARS item | Every test names at least one live EARS item. A negative test also marks the items whose unwanted condition it triggers. |
| cites | plan entry → contract items; decision record → items | A plan entry cites at least one live contract item. A decision record cites known items. |
| evidence for | exemplar, mockup or import evidence → item | Evidence informs and stays unchecked. |

## M4. Rules, checks and the ladder

| Rule | Obligation | Evaluated by |
|---|---|---|
| `approved` | Every current contract and system-design revision became current through a human `accept`, given directly or under an upstream accept (M6). | The approval guard on every promotion |
| `traced` | Every item has an ID, a kind, a form and permitted parents, and its relations meet M3. | `graph`, `ears-form` |
| `verified` | Code agrees with the contract and system design: coverage, runs, independence and, in a language with a built binding, signatures. | `coverage`, `run`, `signatures`, `review` |
| `reconciled` | Every change ends with each affected item `ok` or waiting on a human, under the conditions of M5. | The reconciliation pass |

| Check | Rung | Obligation |
|---|---|---|
| `graph` | decidable | IDs are well formed and unique; kinds, parents, cardinalities, layers, hosting, ownership and dependencies follow M3; derivation is acyclic and reaches a root; plan entries and decision records cite valid items; every code path a submission changes has an owning component and lies inside the write scope of the handoff it answers. |
| `ears-form` | decidable | Every item of an EARS kind is exactly one EARS statement. |
| `coverage` | decidable | Every testable EARS item has at least one test that names it, and an item with an `If` clause also has a negative test. An item exempt from testing states its untestable reason. Every current item has the realization its kind requires. |
| `run` | mechanical | Every test that names an item runs and passes on the current revisions. Tests come from a different model family than the code they exercise. Code contracts stay active in the build that ran the tests. |
| `signatures` | mechanical | In a language with a built binding, the signatures declared before coding equal the signatures extracted from the code across the whole governed surface, and each one realizes live items. |
| `review` | heuristic | An independent model judges faithful refinement, restatement and leaks between tiers, naming against the ubiquitous language, EARS subjects, implicit dependencies, capability gaps, mismatches between product and UX, gaps in what mockups show, target-platform fit, design alignment, plan restatement, test adequacy, signature fit and every untestable reason. |

VibeLoom computes every decidable and mechanical check itself; meaning is judged only by `review` and by humans.

**Dispositions.** A decidable or mechanical check reports `block` for a violation and `incomplete` for missing evidence. A submission is rejected on any `block`, waits for evidence on any `incomplete`, and is accepted otherwise. `review` decides no submission: its disagreement sets the item to `drift` (M5).

**Ladder.** Every obligation sits on the highest rung that can decide it: compiler or type, code contract, test, then monitor in the code; decidable, mechanical, then heuristic in the checks. A heuristic dimension that becomes expressible as a runner moves to mechanical, and a runner that becomes a structural rule moves to decidable.

## M5. Change and reconciliation

**Entry.** A change can enter at any tier.
- A human may edit any contract or system-design item directly, removals included. The edit becomes a pending revision, and an `accept` makes it current.
- Agents change the contract and system design through generation.
- A hot-fix enters at code as a submission.

**Change classes.** A change counts as editorial only when an independent review finds its meaning unchanged.

| Class | Covers | Effect below |
|---|---|---|
| editorial | Typos, formatting and wording with unchanged meaning | Tests, runs and reviews below stay current; nothing is re-derived. |
| meaning | Any change of behaviour, kind or attributes, and every change whose class is unsettled | Children are re-derived; evidence below becomes unverified. |
| relation | A changed derivation basis | Both endpoints and their descendants are affected. |
| addition | A new item | The item's parents gain an obligation; the item stays uncovered until its realization exists. |
| removal | A deleted item | Everything that still cites the item fails its checks until it is re-derived or removed; obsolete descendants are proposed for removal. |

**Typical starts.** A new project enters at intent and generates each tier in turn. A brownfield project starts with an import. In the `ux` mode, design leads: mockups and UX come first and inform the product tier. Every later change, a hot-fix included, enters at its own tier.

**Propagation.** A change travels downward by derivation and upward by reconciliation. It ends when every affected item is `ok` or waiting on a human.

**Status.** Every item has exactly one status.

| Status | Meaning |
|---|---|
| `ok` | Current evidence confirms that the item agrees with its upstream and downstream. |
| `unverified` | Current evidence is missing: the item is new, uncovered or pending, or something it depends on changed. |
| `drift` | An upstream or downstream item disagrees with it: a dangling reference, a failing test, a blocking finding or a disagreeing review. |

Waiting on a human is recorded as an attention entry, separately from status.

**Reconciliation conditions.** Every reconciliation meets all of these:
1. Each item refines its parents at its own tier's level of detail. UX holds interaction rules, domain rules live in invariants, and system and API detail live in system design.
2. System design satisfies the product, domain and UX items it serves, and those items support its claims.
3. When spec and code disagree, the code is presumed wrong. A resolution that upholds the spec cites a current independent review, whoever makes it.
4. Executable evidence decides wherever it exists. A current failing test stays decisive until the code or the contract changes. Model agreement settles questions of judgment.
5. Models reconcile for a configured number of rounds. A dispute still open after the last round goes to a human.
6. Every review is independent of the author.

**Directions.** Each resolution takes one direction.

| Direction | Effect |
|---|---|
| Uphold upstream | The downstream item or code is repaired: code through a handoff, spec items through a replacement revision. |
| Amend upstream | An upward proposal that captures the downstream behaviour is accepted. |
| Human-defined | The human edits the items concerned and accepts the edit. |

## M6. Human control

**Modes.** A mode names the tiers a human owns. Intent is always human-owned.

| Mode | Lead | Human-owned tiers |
|---|---|---|
| `vibe` | solo builder | intent |
| `pm` | product | intent, product, story map, domain, UX |
| `ux` | design | intent, UX, product |
| `dev` | technology | intent, system design |
| `expert` | architect | every contract tier and system design |

`pm` is the default. A mode change is a decision and applies to promotions after it; items made current under the earlier mode stay current and appear in the digest.

**`approved`.** A contract or system-design revision becomes current through a human `accept` in one of two ways.
- **Directly:** the accept names the revision. Every human edit enters this way, and so does the first generation of each human-owned tier: the revisions created before the tier's first item is current.
- **Under an upstream accept:** open to every other downward derivation. All of these hold:
  - the revision was derived downward from a revision that the accept made current;
  - that upstream revision is still current;
  - the revision is the only open proposal for its item;
  - the latest current independent review of this exact revision agrees with it;
  - current executable evidence is consistent with it.

Upward and agent-initiated changes are proposals, and a human decides each one; model agreement only proposes. Promoting an agent-authored revision requires a known author model and family. An agent-authored system-design revision also needs a current independent review and a justification: for a downward derivation, an agreeing review whose note is the justification; for an agent-initiated change, the proposal's reason. A revision that `graph` or `ears-form` blocks stays pending until a later revision fixes it. Approval makes a revision current; status `ok` also needs current verification.

**Decisions.** Each decision has one action.
- `accept` on a pending revision makes it current through `approved`. On a dispute's attention entry it upholds the current revision and cites a current independent review.
- `reject` on a pending proposal retires it. On a dispute's attention entry it closes the entry, and a replacement is requested; the item stays `drift` until a newer revision is current. Every `reject` names the items where the next pass starts.
- `defer` postpones. The entry stays visible and returns whenever a pass touches its targets. A deferred revision waits for the human's next decision.
- On a problem report's entry, `accept` and `reject` only close the entry.

The decisions given together apply together: when any of them is invalid, all of them return to the human unapplied.

To overrule a revision made current under an upstream accept, the human edits it and accepts the edit, or accepts a replacement proposal.

**Attention.** The attention view shows every open attention entry, every pending or held revision and the digest since a chosen change. Agents working unattended report problems, and each report becomes an attention entry.

**Review walk.** An agent brings the attention entries to the human one at a time, highest impact first. Each entry comes as its review cut with a recommended resolution. Where the choice is genuinely ambiguous, the agent offers up to two alternatives as further pending revisions; accepting one retires the others. Each answer is a decision, and the human may add a note to it. The walk resumes after the reconciliation pass that re-checks the decision's scope, and it ends with the recommended next step.

## M7. Delegation and code

VibeLoom generates the contract and the system design and owns the checks. The host generates code, tests and the plan from handoffs. VibeLoom and the host exchange work only as handoffs, submissions and problem reports. Rules restated in a handoff help the host; the checks enforce them.

**Handoff.** A handoff is a contract with the host.

| Part | Content |
|---|---|
| Precondition | The governing revisions it names are current. |
| Slice | The governing items, design, declared signatures and accepted decision records whose scope meets the task. |
| Goal | The outcome, with the reasons behind it. |
| Write scope | The code paths owned by the components in the slice. |
| Completion criteria | The EARS items the work satisfies, each covered by tests that name it. |
| Invariants | The rules of M4: signatures declared first, independent test authorship, items named in tests and code contracts. |
| Result | A submission. |

**Code.** The coding agent first declares the public signatures, each realizing items, and then fills in the code. Tests may be written against the declared signatures in parallel, by a different model family. After the fill, the extracted signatures equal the declared ones. Code contracts carry the IDs of the EARS items they enforce. Code in a language without a built binding is verified through its tests.

**Plan.** The host returns the plan as ordered entries, each citing contract items. A milestone groups the stories it delivers.

**Submissions.** VibeLoom checks every submission after the fact and rejects it on any blocking finding. Run evidence names the validation runner that produced it.

## M8. Records

**Traces.** Every change, submission and revision is recorded append-only. A change record holds the statuses of the items it touched, findings with their checks, reviews, decisions, attention entries, model rounds and the cost of the pass. A revision record holds its author model and family. Traces are evidence: a proposal drawn from them reaches the contract through a decision.

**Decision records.** A decision record keeps rationale as evidence, in the Nygard form: context, decision and consequences.
- A product decision record concerns any contract tier, intent and UX included. An architecture decision record concerns system design.
- A record names the items it is about; a record about no item records a process decision.
- Records are append-only. A later record may supersede an earlier one; every other record is accepted.
- The accepted records about the items in a slice are part of the slice, in every generation and handoff.
- An architecture decision record is written wherever system design requires a justification. A product decision record is written wherever a human decision carries reasoning worth keeping.

**Import.** Import proposes a contract and system design from existing code and evidence, tier by tier from intent down. Each candidate is an agent-initiated proposal with its confidence, evidence references and stated uncertainty, and a human accepts candidates top-down.
