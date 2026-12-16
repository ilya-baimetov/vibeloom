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
| Traces inform, decisions change | Records of past work inform proposals and change the contract only through a decision. |
| False positives beat false negatives | An item whose agreement is unconfirmed is flagged. |
| Executable evidence decides | Tests decide wherever they exist. Independent model judgment covers the rest, and a human settles what models leave open. |
| Code presumed wrong | When the contract or system design and the code disagree, the code is presumed wrong, and a human may still rule for the code. |
| Climb the ladder | Each obligation is checked on the most rigorous rung available, and checks move up the ladder as the method matures. |

**Fit.** VibeLoom fits software that outlives one generation step, has several contributors or agents, or carries product, domain, UX or architecture decisions worth keeping. Throwaway prototypes and code that is faster to re-read than to govern fit prompt-only work. VibeLoom provides test evidence and independent review; formal proof, design tooling and deterministic compilation lie outside it. It requires verification evidence, not a development order: tests may be written before or after the code. Its layered architecture with bounded contexts is VibeLoom's governance choice. The long-term direction is a dark factory, where the contract alone drives code generation; until then a human inspects code whenever they choose.

## M2. Concepts

Each concept below has one definition. Later sections give the rules that apply to it.

**Structure**

| Concept | Definition |
|---|---|
| Layer | One of contract, system design and code, each with its own authority (M3). |
| Container layer | One of presentation, application, domain and infrastructure; every container has exactly one (M3). |
| Tier | A level inside a layer: intent, product, story map, domain and UX in the contract; system design; code. |
| Product requirement | A functional requirement, a non-functional requirement or a product constraint. |
| Item | A governed unit of meaning: an ID, a kind, a text, its parents, its provenance and the attributes its kind allows. |
| Kind | The closed type of an item. It fixes the item's tier, form, permitted parents and required realization (M3). |
| Form | An EARS statement for requirement kinds. Every other kind is a structured description: a plain-language text plus the attributes the kinds table gives it, such as a container's container layer or a component's owned code. |
| EARS statement | One requirement sentence in the Easy Approach to Requirements Syntax: optional preconditions (a feature, a state, a trigger) and at most one unwanted condition, then a subject and the response it shall give. An unwanted condition makes the requirement testable by a negative test. |
| ID | A permanent, unique, human-readable identity that VibeLoom gives an item. An ID names one item for ever, and identities that other tools give the same item map onto it. |
| Relation | A typed link from a permitted source to a permitted target: items, code, tests, plan entries, decision records and provenance. M3 lists every relation with both ends. |
| Live | An item whose current revision exists and is not a removal. |
| Contract graph | All live items and their relations. |
| Provenance | Material attached to an item that informs it and stays unchecked: exemplars, mockups, decision records and import evidence. |
| Slice | What one task needs, computed from the contract graph: the items it governs with their ancestors, every constraint that binds them, the system design they touch, the provenance of all of these and the accepted decision records about any of them. |

**Change**

| Concept | Definition |
|---|---|
| Revision | One version of an item. Its lifecycle state is pending, held, current, superseded or retired (below). |
| Base | The current revision that a pending revision revises. |
| Removal | A revision that takes its item out of the contract graph once current. The item's ID stays reserved. |
| Generation | An agent writing pending revisions from exact source revisions. Derivation is generation downward from current parents; it is basis-idempotent: the same current basis converges to equivalent output. A failed generation produces no revision; its outcome stays in the trace. |
| Revision origin | Human edit, downward derivation, upward proposal, agent-initiated proposal or import candidate (M6). |
| Proposal | A revision whose origin is upward, agent-initiated or import. |
| Change | Everything that follows from one entry: the revisions it causes and the passes that reconcile them. Each later pass records which change it continues. |
| Entry tier | The tier where a change starts: any contract tier, system design, or code (a hot-fix). |
| Change class | Editorial, meaning, relation, addition or removal (M5). |
| Pass | One run of reconciliation over the items a change affects, recorded as one entry in the trace. |
| Reconciliation | Restoring agreement between neighbouring items after a change, in either direction (M5). |
| Status | `ok`, `unverified` or `drift`, held by every evaluated revision (M5). |

| Lifecycle state | Meaning |
|---|---|
| pending | Written and awaiting a decision or approval. |
| held | Pending, and kept from becoming current by a condition of M6. |
| current | The item's revision in force. Becoming current is the only way a revision takes effect. |
| superseded | A current revision replaced by a newer current revision of its item. |
| retired | A pending revision that was rejected, replaced by a later human edit of its item, or whose base stopped being current. It stays in the trace only. |

**Verification**

| Concept | Definition |
|---|---|
| Rule | One of the four obligations every project meets: `approved`, `traced`, `verified` and `reconciled` (M4). |
| Check | A named evaluation of an obligation on one rung of the ladder (M4). |
| Rung | Decidable (computation over the contract graph), mechanical (running code) or heuristic (independent model judgment). |
| Evidence | What the checks evaluate: tests and their runs, runner outcomes, extracted signatures and reviews. Evidence is current while the revisions and code it was produced against are unchanged in meaning. |
| Finding | A decidable or mechanical check's result for the revisions, code or evidence it names: `block` (a violation) or `incomplete` (evidence missing). |
| Verdict | The outcome for one submission: accepted, rejected, or waiting for evidence (M4). |
| Review | An independent model's judgment of one revision against the review criteria of M4. It records whether it agrees; a note when it disagrees or concerns system design; and, for a revision with a base, whether the meaning is unchanged. A review stays current until its revision, the meaning of an item it rests on, or the code it covers changes. |
| Dispute | A revision whose latest current review disagrees with it and that no human has upheld since, or a current revision whose replacement a human requested. |
| Independence | A reviewer is a different model from the author, from a different family wherever another family is configured. Tests always come from a different family than the code they test. |
| Model round | One exchange in which the author answers a review and the reviewer reviews again or proposes a revision. |

**Human control**

| Concept | Definition |
|---|---|
| Role | A responsibility a human or an agent takes: analyst, product manager, designer, product owner, architect, developer or reviewer. M3 assigns the roles to layers; the reviewer gives independent reviews in every layer. |
| Mode | A project setting that names the tiers a human owns (M6). |
| Decision | A human's `accept`, `reject` or `defer`, with a reason, on pending revisions, on a disputed current revision through its attention entry, or on a problem report's attention entry. |
| Attention entry | Work waiting on a human: a dispute, a proposal, an accepted revision that is still held, a deferral or a problem report, with its targets, reasons and options. It closes when a human decides it or its cause is gone. |
| Review cut | One attention entry as a human sees it: its targets with their basis, the evidence about them, their downstream impact and the options. |
| Attention view | The review cuts of everything waiting on a human, plus the digest. |
| Digest | The revisions made current under an upstream accept since a given change. |
| Review walk | The presentation of attention entries to a human, one at a time (M6). |

**Work**

| Concept | Definition |
|---|---|
| Host | Whoever does delegated work under handoffs, in the developer and product-owner roles: generating code, tests and the plan. |
| Handoff | A task VibeLoom gives the host, stated as a contract (M7). |
| Submission | Work the host returns, with the evidence the checks need: who wrote each artifact, which items each test verifies, run outcomes, declared and actual signatures, and whether code contracts stayed active. |
| Plan | An ordered list of work over the story map that cites contract items. |
| Signature | A public code element at C4 level 4 that realizes domain, UX or system-design items. |
| Code contract | An executable assertion in the code, such as a precondition, postcondition or invariant, that enforces EARS items and names them. |
| Binding | The rules for one programming language: how signatures are declared and extracted, and how code contracts and tests name items. |
| Bound language | A language with a binding whose signatures VibeLoom can reliably extract. Code in any other language is verified through its tests. |
| Test | Code that verifies EARS items and names them. A negative test triggers an unwanted condition and checks the required response. |
| Run | An execution of tests with its outcomes. |
| Validation runner | A named means of evaluating an executable obligation, such as tests, type checks, linting, static analysis, security or smoke checks, that produces run evidence. |
| Problem report | A report, by an agent or a human, of a problem the reporter cannot resolve in place. It becomes an attention entry. |
| Request | What VibeLoom asks for to finish verifying a revision or code: a repair, a review, evidence, a reason or a fresh handoff. A request is open until a response answers it or its subject is superseded or retired. |

**Records and operations**

| Concept | Definition |
|---|---|
| Trace | An append-only record of revisions, changes, submissions and decisions (M8). |
| Decision record | Rationale kept as provenance, as a product or an architecture decision record (M8). |
| Operation | One of the six ways humans and agents use VibeLoom (below). |

| Operation | Purpose | Result |
|---|---|---|
| Initialize | Start governing a project | A configuration with its mode, and empty tiers; intent prose, when given, is kept as provenance |
| Import | Propose a contract and system design from existing code | Import candidates (M8) |
| Generate | Write pending revisions, or a handoff to the host | Pending revisions or a handoff |
| Check | Run the checks of M4 on items, or on a submission | Findings and statuses; for a submission, its verdict |
| Reconcile | Run one pass over a change with any human decisions | The pass recorded in the trace |
| Query | Read the attention view or the status of items | A read-only view |

## M3. Layers, tiers and kinds

| Layer | Tiers | Authority | Role |
|---|---|---|---|
| Contract | Intent → product → story map → domain and, beside it, UX | Source of truth. Human-approved (M6) | Analyst, product manager, designer |
| System design | C4 levels 1–3. The system context (C1) is a view of the product tier; containers (C2) and components (C3) are declared | Agent-declared, independently reviewed, human-editable (M6) | Architect |
| Code | C4 level 4 signatures, the code behind them, tests, and the migrations, build and deployment configuration that components own | Produced by the host. Governed down to signatures | Developer |

The plan belongs to the product owner. It orders story-map work by citing contract items, and the requirements stay in the contract.

**Intent by patterns.** A human states intent as exemplars with contrasts, deltas and mockups, and free prose. All of it is provenance until it is distilled. An agent distils them into capabilities, traits, constraints and scenarios, which become the contract once accepted. Exemplars and mockups stay as provenance: exemplars for traits, mockups for screens. Mockups may also inform the generation of product and story-map items, which then follow the kinds table like any other.

**Kinds.** "Exactly 1" and "≥1" count parents of the named kinds; "may add" lists further permitted parents. "Realized by" names what every current item of the kind needs below it: each part separated by a semicolon is required, and "or" separates alternatives. An item that lacks a required part is uncovered.

| Tier | Kind | Meaning | Form | Parents | Realized by |
|---|---|---|---|---|---|
| Intent | capability | Something the product lets its users do | structured | root | functional requirement |
| Intent | trait | A differentiating quality the product must have | structured | root | any product kind |
| Intent | constraint | A hard limit, a default or a stack mandate | structured, typed as one of the three | root | product constraint or non-functional requirement |
| Intent | scenario | A user-level situation the product must handle | structured | ≥1 capability or trait | functional requirement |
| Product | objective | An outcome the product pursues | structured | ≥1 capability or trait | key result |
| Product | key result | A measurable target for an objective | structured, measurable | exactly 1 objective | metric |
| Product | metric | A measured quantity | structured, measurable | ≥1 key result, functional requirement or non-functional requirement | — |
| Product | functional requirement | A behaviour the product shall show | EARS | ≥1 capability, trait or scenario; may add objective | epic; tests |
| Product | non-functional requirement | A quality the product shall have | EARS | ≥1 constraint, trait or objective | tests |
| Product | product constraint | A limit the product's realization shall respect; a stack mandate may name the container layer it binds | EARS | ≥1 constraint | tests |
| Story map | epic | A large body of user-facing work | structured | ≥1 functional requirement; may add objective | flow or story |
| Story map | flow | A user journey through an epic | structured | exactly 1 epic | story |
| Story map | story | One unit of user value | structured | ≥1 epic or flow; may add product kinds | acceptance criterion |
| Story map | acceptance criterion | A condition a story's delivery shall meet | EARS | exactly 1 story | tests |
| Story map | milestone | A delivery grouping of stories | structured | ≥1 story | — |
| Domain | term | A word of the ubiquitous language | structured | ≥1 story or product requirement | — |
| Domain | bounded context | A part of the domain with one consistent model | structured | ≥1 story or product requirement | aggregate; a hosting component |
| Domain | aggregate | A cluster of domain objects changed as one unit | structured | exactly 1 bounded context; may add stories | entity |
| Domain | entity | A domain object with identity | structured | exactly 1 aggregate; may add stories | — |
| Domain | value object | A domain object defined by its value | structured | exactly 1 aggregate | — |
| Domain | invariant | A rule that holds for an aggregate in every state | EARS; the subject is the aggregate or one of its entities | exactly 1 aggregate; may add stories and product requirements | tests |
| UX | screen | A place in the user interface | structured; mockups attach as provenance | ≥1 story | interaction |
| UX | interaction | A behaviour of a screen in response to a user | EARS; the subject is the screen or an actor on it | exactly 1 screen; ≥1 story or acceptance criterion | tests |
| UX | UX constraint | A rule every affected screen shall follow | EARS; the subject is "the user interface", a screen or an actor | ≥1 product constraint, non-functional requirement or story | tests |
| System design | external system | An actor or system outside the product that it interacts with | structured | ≥1 product requirement | — |
| System design | trust boundary | A line that data or control crosses under stated protections | structured, with the containers it separates | ≥1 non-functional requirement or product constraint | — |
| System design | container | A separately deployed unit | structured, with a container layer; its text names its deployment target | ≥1 product, domain or UX item | component, except in the infrastructure layer |
| System design | component | The unit of ownership for generation, communication and change | structured, with owned code and dependencies; its text holds its local notes | exactly 1 container; ≥1 product, domain or UX item | — |
| System design | interface | A surface a component exposes to others | structured | exactly 1 component | — |
| System design | system requirement | A behaviour or quality of the whole system, a container or a component | EARS; the subject is "the system", the container or the component | ≥1 product requirement, container or component; may add domain and UX items | tests |

A hard limit or a stack mandate binds every item below it, whether or not that item derives from it. A default binds the same way unless an item below departs from it; the departing item names the default, and a decision record about the item keeps the reason. A system requirement whose subject is "the system" binds every container and component. Where no stack mandate names a container layer, the architect chooses the stack and records the choice in an architecture decision record. Every EARS kind is a requirement kind, and its subject names something that exists at its own tier: "the system" or an actor in the product and story-map tiers, and the subject the kinds table names elsewhere.

**Container layers.** Every container has one container layer, and its components share it.

| Container layer | Holds | Bounded contexts |
|---|---|---|
| presentation | UI components: pages, layouts, widgets | none |
| application | API surfaces, orchestration and backend-for-frontend handlers | none |
| domain | Service-shaped components, which may share a container or have one each | each component hosts exactly one |
| infrastructure | No components; the container depends on the external systems that are its platform services | none |

A product constraint that names a container layer binds every container of that layer and its components.

**Relations.**

| Relation | From → to | Invariant |
|---|---|---|
| derives from | item → its parents | Parents follow the kinds table. Derivation is acyclic, and every item reaches an intent root through it. |
| hosts | domain-layer component → bounded context | Among components, exactly the domain-layer ones derive from a bounded context, each from exactly one; that derivation is hosting. Other kinds derive from bounded contexts as the kinds table allows. A bounded context without a host is uncovered; a second host is a violation. |
| owns | component → code | Each piece of governed code has exactly one owning component. |
| depends on | component → component or external system; infrastructure container → external system | Every target is live. |
| departs from | item → default constraint | Every target is a live default; a decision record about the item keeps the reason. |
| separates | trust boundary → container | Every target is a live container. |
| realizes | signature → aggregate, entity, value object, invariant, screen or interface | Every governed public signature in a bound language realizes at least one live item. |
| verifies | test → EARS item | Every test names at least one live EARS item. A negative test also marks the items whose unwanted condition it triggers. |
| enforces | code contract → EARS item | Every governed code contract names every item it enforces, and each is a live EARS item. |
| cites | plan entry → contract items; decision record → items | A plan entry cites at least one live contract item. A decision record cites known items. |
| informs | provenance → item | Provenance is attached to the items it informs and stays unchecked. |

## M4. Rules, checks and the ladder

| Rule | Obligation | Evaluated by |
|---|---|---|
| `approved` | Every current contract and system-design revision became current through a human `accept`, given directly or under an upstream accept (M6). | The approval guard on every promotion |
| `traced` | Every item has an ID, a kind, a form and permitted parents, and its relations meet M3. | `graph`, `ears-form` |
| `verified` | Code agrees with the contract and system design: coverage, runs, independence and, in a bound language, signatures and code contracts. | `coverage`, `run`, `signatures`, `review` |
| `reconciled` | Every pass ends with each affected item `ok`, waiting on a human or waiting on requested evidence, under the conditions of M5. | The reconciliation pass |

| Check | Rung | Obligation |
|---|---|---|
| `graph` | decidable | IDs are well formed and unique; kinds, parents, cardinalities, layers, hosting, ownership and dependencies follow M3; derivation is acyclic and reaches a root; plan entries and decision records cite valid items; every piece of code a submission changes has an owning component and lies inside the write scope of the handoff it answers, and a submission that is no hot-fix answers exactly one handoff on its governing revisions. |
| `ears-form` | decidable | Every item of an EARS kind is exactly one EARS statement. |
| `coverage` | decidable | Every testable EARS item has at least one test that names it, and an item with an `If` clause also has a negative test. An item exempt from testing states its untestable reason. Every current item has the realization its kind requires. |
| `run` | mechanical | Every test that names an item runs and passes on the current revisions, and every validation runner in scope passes. Tests come from a different model family than the code they exercise. Code contracts stay active in the build that ran the tests. |
| `signatures` | mechanical | In a bound language, the declared signatures equal the signatures extracted from the code across the whole governed surface, each one realizes live items, and every item that a code contract names is a live EARS item. |
| `review` | heuristic | An independent model judges each revision against the review criteria below. |

**Review criteria.** A review agrees with a revision when every applicable criterion holds.

| Criterion | Holds when |
|---|---|
| Faithful refinement | The revision carries its parents' meaning at its own tier's level of detail and adds no obligation they lack. |
| Tier boundary | The revision holds no detail that belongs to another tier and restates no item of another tier. |
| Completeness | Once downstream work exists, every obligation of the revision that needs further refinement is carried by a child. Until then, missing realizations are coverage findings, not reasons to disagree. |
| Dependencies | Every item the revision depends on is among its parents or relations. |
| Naming | Names follow the ubiquitous language and stay consistent across tiers. |
| EARS subject | The subject of an EARS item names something that exists at its tier. |
| Product and UX | Product items, UX items and the mockups they draw on agree, and the mockups' obligations appear as items. |
| Platform | The revision fits the constraints and stack mandates that bind it. |
| Design alignment | System design satisfies the items it serves, and those items support its claims. |
| Binding decisions | A decision record that binds future work is restated as an item. |
| Plan | Plan entries cite items and restate no requirement. |
| Purpose | A non-root item still serves a live parent, and a root item still serves the product; an item left with no purpose gets a removal proposal. |
| Measurable | A key result or metric states how it is measured. |
| Evidence | Tests verify what they name, signatures fit the items they realize, every untestable reason holds, and the slice sufficed for the task. |

VibeLoom computes every decidable and mechanical check itself; meaning is judged only by `review` and by humans.

**Dispositions.** A decidable or mechanical check reports `block` for a violation and `incomplete` for missing evidence. A submission is rejected on any `block`, waits for evidence on any `incomplete`, and is accepted otherwise. Submission verdicts rest on decidable and mechanical findings alone; a disagreeing review sets its revision to `drift` (M5).

**Ladder.** Every obligation sits on the highest rung that can decide it: compiler or type, code contract, test, then monitor in the code; decidable, mechanical, then heuristic in the checks. A heuristic dimension that becomes expressible as a runner moves to mechanical, and a runner that becomes a structural rule moves to decidable.

## M5. Change and reconciliation

**Entry.** A change can enter at any tier.
- A human may edit any contract or system-design item directly, removals included. The edit becomes a pending revision, and an `accept` makes it current.
- Agents change the contract and system design through generation.
- A hot-fix enters at code as a submission. Code changed outside any submission is detected against the last accepted submission and waits, as an attention entry, to be submitted.

**Change classes.** A change counts as editorial only when an independent review finds its meaning unchanged.

| Class | Covers | Effect below |
|---|---|---|
| editorial | Typos, formatting and wording with unchanged meaning | Tests, runs and reviews below stay current; nothing is re-derived. |
| meaning | Any change of behaviour, kind or attributes, and every change whose class is unsettled | Children are re-derived; evidence below becomes unverified. |
| relation | A changed derivation basis | Both endpoints and their descendants are affected. |
| addition | A new item | The item's parents gain an obligation; the item stays uncovered until its realization exists. |
| removal | A deleted item | Everything that still cites the item fails its checks until it is re-derived or removed; obsolete descendants are proposed for removal. |

**Typical starts.** A new project enters at intent and generates each tier in turn. A brownfield project starts with an import. In the `ux` mode, design leads: mockups come first and inform the product and story-map tiers, and UX items follow from the stories. In the `pm` and `ux` modes, product and UX items are refined together until they agree. Every later change, a hot-fix included, enters at its own tier.

**Propagation.** A change travels downward by derivation and upward by reconciliation, one pass at a time. A pass ends when every affected item is `ok`, waiting on a human or waiting on requested evidence; a response to a request starts the next pass. The change is resolved when every affected item is `ok`.

**Status.** Every evaluated revision has exactly one status; an item's status is that of its current revision.

| Status | Meaning |
|---|---|
| `ok` | Current evidence confirms that the revision agrees with its upstream and downstream. |
| `unverified` | Current evidence is missing or invalid: the revision is new, uncovered or pending, something it depends on changed, or its run evidence was rejected as invalid. |
| `drift` | Something disagrees with it: a dangling reference, a failing test, any other blocking finding except invalid run evidence, or a dispute. |

Waiting on a human is recorded as an attention entry, separately from status.

**Reconciliation conditions.** Every reconciliation meets all of these:
1. Every affected revision meets the review criteria (M4). UX holds interaction rules, domain rules live in invariants, and system and API detail live in system design.
2. When the contract or system design and the code disagree, the code is presumed wrong. A resolution that upholds the contract or design cites a current independent review, whoever makes it.
3. Executable evidence decides wherever it exists. A current failing test stays decisive until the code or the contract changes. Model agreement settles questions of judgment.
4. Models reconcile for a configured number of rounds. A dispute still open after the last round goes to a human.
5. Every review is independent of the author.

**Directions.** Each resolution takes one direction.

| Direction | Effect |
|---|---|
| Uphold upstream | The downstream item or code is repaired: code through a handoff, items through a replacement revision. |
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

`pm` is the default. VibeLoom recommends a mode with more human-owned tiers when a product outgrows its mode: components multiply, contributors join or disputes recur. A human changes the mode; the change is recorded in the trace and governs approvals from then on, while revisions already current stay current.

**`approved`.** A contract or system-design revision becomes current through a human `accept`, given in one of two ways. A **direct** accept names the revision. An **upstream** accept made current the revision it was derived from.

| Origin | Becomes current through |
|---|---|
| Human edit | A direct accept. |
| Downward derivation in the first generation of a tier that is human-owned when the revision would become current | A direct accept. The first generation is the revisions created before any item of that tier has first become current. |
| Any other downward derivation | A direct accept, or its upstream accept. |
| Upward proposal | A direct accept. Model agreement only proposes. |
| Agent-initiated proposal | A direct accept. |
| Import candidate | A direct accept, top-down (M8). |

A revision is current under its upstream accept when all of these hold:
- the exact revisions it was derived from are still current, or changed only editorially;
- it is the only pending revision of its item;
- the latest current independent review of this exact revision agrees with it;
- current executable evidence is consistent with it.

A pending revision is held, and no accept makes it current, while any condition below holds.

| Held while | Released by |
|---|---|
| The latest decision naming it is `defer`. | The human's next decision on it. |
| A blocking `graph` or `ears-form` finding names it. | The finding clearing: its parents becoming current, or the graph around it changing. Otherwise a corrected revision that becomes current retires it. |
| It is agent-authored and its author model or family is unknown. | Nothing. An attributed revision that becomes current retires it. |
| It is agent-authored system design without a current independent review and a justification. | The review and the justification. For a downward derivation, the justification is the note of an agreeing review; for an upward or agent-initiated proposal, it is the proposal's reason. |

A directly accepted revision that is still held keeps an attention entry open until the condition clears or the human rejects it or replaces it with an edit. Approval makes a revision current; status `ok` also needs current verification.

**Decisions.** Each decision records the human who made it and has one action.
- `accept` on a pending revision makes it current through `approved`. On a dispute's attention entry it upholds the current revision and cites a current independent review.
- `reject` on a pending revision retires it. On a dispute's attention entry it closes the entry, and a replacement is requested; the item stays `drift` until a newer revision is current. Every `reject` of a revision names the items where the next pass starts.
- `defer` postpones. The deferred revisions or entry stay visible as an attention entry, which returns whenever a pass touches its targets. A deferred revision waits for the human's next decision.
- On a problem report's entry, `accept` and `reject` only close the entry.

The decisions given together are validated as one unit: when any of them is invalid, or two of them name the same revision or accept competing revisions of one item, all of them return to the human unapplied. Each accepted revision then becomes current as soon as its own approval holds.

To overrule a revision made current under an upstream accept, the human edits it and accepts the edit, or accepts a replacement proposal.

**Attention.** The attention view shows every open attention entry, every pending or held revision and the digest since a chosen change. Agents working unattended report problems, and each report becomes an attention entry.

**Review walk.** An agent brings the attention entries to the human one at a time, highest impact first. Each entry comes as its review cut with a recommended resolution. Where the choice is genuinely ambiguous, the agent offers up to two alternatives as further pending revisions; accepting one retires the others. Each answer is a decision, and carries the human's reason. The walk resumes after the reconciliation pass that re-checks the decision's scope. It is complete when no entry it covers is open, and it ends with the recommended next step.

## M7. Delegation and code

VibeLoom generates the contract and the system design and owns the checks. The host generates code, tests and the plan from handoffs. VibeLoom and the host exchange work as handoffs, requests, submissions and problem reports. Rules restated in a handoff help the host; the checks enforce them.

**Handoff.** A handoff is a contract with the host.

| Part | Content |
|---|---|
| Precondition | The governing revisions it names are current. |
| Slice | The task's slice (M2), with the declared signatures it touches. |
| Goal | The outcome, with the reasons behind it. |
| Write scope | The code owned by the components in the slice. |
| Completion criteria | The EARS items the work satisfies, each covered by tests that name it. |
| Invariants | The rules of M4: declared signatures equal extracted ones, independent test authorship, items named in tests and code contracts. |
| Result | A submission. |

**Code.** The goal is that the public signatures, each realizing items, are declared before the code that fills them, so tests can be written against them in parallel by a different model family. The invariant is that, in a bound language, the extracted signatures equal the declared ones. Code contracts carry the IDs of the EARS items they enforce. Code in any other language is verified through its tests.

**Plan.** The host returns the plan as ordered entries, each citing contract items. A milestone groups the stories it delivers.

**Submissions.** VibeLoom checks every submission after the fact and rejects it on any blocking finding. A rejected submission changes nothing VibeLoom governs, and the host keeps rejected code out of its accepted code. Run evidence names the validation runner that produced it and the exact revisions and code it ran against.

## M8. Records

**Traces.** Every change, submission and revision is recorded append-only. A change record holds the statuses of the items it touched, its generations, findings with their checks, reviews, decisions, attention entries, open requests, model rounds and the cost of the pass. A revision record holds its origin, its exact sources and its author model and family. Traces are complete enough to reconstruct, for every revision, the generation and sources that produced it, the decision that made it current and the evidence that verified it. Traces are provenance: a proposal drawn from them reaches the contract through a decision.

**Decision records.** A decision record keeps rationale as provenance: its context, decision and consequences.
- A product decision record concerns any contract tier, intent and UX included. An architecture decision record concerns system design.
- A record names the items it is about; a record about no item records a process decision. A record written from a human decision names that decision.
- Records are append-only. A record is superseded once a later record declares that it supersedes it, and accepted otherwise.
- The accepted records about the items in a slice are part of the slice, in every generation and handoff; superseded records stay as history.
- A decision that must bind is also restated as an item, where the checks reach it.
- Every system-design revision promoted with a justification gets an architecture decision record that holds it. A product decision record is written wherever a human decision carries reasoning worth keeping.

**Import.** Import proposes a contract and system design from existing code and evidence, tier by tier from intent down. Each candidate is a proposal with its confidence, evidence references and stated uncertainty, which the human sees with it. A candidate whose parents are not yet current stays held, so candidates become current top-down.
