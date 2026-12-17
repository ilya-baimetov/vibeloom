# VibeLoom methodology (v04)

## M1. Purpose and principles

VibeLoom is a method that implements [codæ](codæ.md), contract-driven agentic engineering, throughout a product’s life. codæ defines the contract, the principles and the ladder. VibeLoom adds the tiers, kinds, rules and human control that make them operable.

| Principle (codæ §3) | Applied through |
|---|---|
| Explicit obligations | Kinds, relations and rules (M3, M4) |
| Live contract | Entry at any tier and reconciliation (M5) |
| Contract as eval | EARS items as completion and review criteria (M3, M4, M7) |
| Bounded human surface | Modes, review cuts and the review walk (M6) |
| Traceability by ID | Permanent IDs, derivation and traces (M2, M3, M8) |
| Scoped generation | Packs (M2, M7) |
| Traces inform, decisions change | Decisions and decision records (M6, M8) |
| False positives beat false negatives | The `unverified` status and attention entries (M5, M6) |
| Executable evidence decides | Checks, dispositions and model rounds (M4, M5) |
| Code presumed wrong | Resolution criteria, for the contract and the system design alike (M5) |
| Two-way reconciliation | Propagation and one direction per resolution (M5) |
| Climb the ladder | One rung per check (M4) |

**Fit.** VibeLoom suits long-lived software, shared work and decisions worth keeping. Prompt-only work suits throwaway prototypes. Verification requires evidence and allows any development order. Formal proof, design tooling and deterministic compilation lie outside the method. The long-term goal is a dark factory where the contract drives code generation. Humans retain access to the code.

## M2. Concepts

**Structure**

| Concept | Definition |
|---|---|
| Layer | One of contract, system design and code, each with its own authority (M3). |
| Container layer | Presentation, application, domain or infrastructure (M3). |
| Tier | A level within a layer (M3). |
| Product requirement | A functional requirement, a non-functional requirement or a product constraint. |
| Item | A governed unit with an ID, kind, text, parents, provenance and permitted attributes. |
| Kind | The closed type fixing tier, form, permitted parents and required realization (M3). |
| Form | EARS for requirements. Other items use plain language with the attributes required in M3. |
| EARS statement | One sentence in the Easy Approach to Requirements Syntax with optional feature, state and trigger conditions, at most one unwanted condition, a subject and its required response. |
| ID | A permanent, unique, human-readable item identity assigned by VibeLoom. External identities map to it. |
| Relation | A typed link between the sources and targets in M3. |
| Live | An item whose current revision exists and is not a removal. |
| Contract graph | All live items and their relations. |
| Provenance | Unchecked material that informs the project or its items, including seed prose, exemplars, mockups, decision records and import evidence. |
| Basis | All direct and indirect parents, dependencies, cited defaults, separated containers, applicable constraints, binding requirements, owned interfaces and local system requirements. |
| Slice | The governing items of a task, the system design they touch, their transitive basis, attached provenance and accepted decision records about any included item. A task stays current while its slice is unchanged. |
| Pack | Everything one agent task reads of the method, the contract and the system design: the rules for its task and tier; the items every task of that tier reads; each target’s parents, children, siblings at the task’s tier, dependencies with their interfaces, cited defaults, separated containers and binding items; the decision records about them; and, last, the targets with any revision they replace. Targets are the items a task is given and, for a derivation, their existing children at its tier. A review’s pack adds the revision’s basis, and a handoff’s pack its completion criteria. |

**Change**

| Concept | Definition |
|---|---|
| Revision | One version of an item with a lifecycle state below. |
| Base | The current revision that a pending revision revises. |
| Removal | A revision that takes its item out of the contract graph once current. The item's ID stays reserved. |
| Generation | Agent work that reads one pack. Downward derivation uses current sources. Failure leaves a trace and zero revisions. |
| Revision origin | Human edit, downward derivation, upward proposal, agent-initiated proposal or import candidate (M6). |
| Proposal | A revision whose origin is upward, agent-initiated or import. |
| Change | One entry and the passes that follow from it. A shared continuation retains each originating change. |
| Entry tier | The contract tier, system design or code where a change starts. |
| Change class | Editorial, meaning, relation, addition or removal (M5). |
| Pass | One run of reconciliation over the items a change affects, recorded as one entry in the trace. |
| Reconciliation | Restoring agreement between neighbouring items after a change, in either direction (M5). |
| Status | One of `ok`, `unverified` or `drift` (M5). Every new revision starts `unverified`. |

| Lifecycle state | Meaning |
|---|---|
| pending | Written and awaiting a decision or approval. |
| held | Pending, and kept from becoming current by a condition of M6. |
| current | The item's revision in force. Becoming current is the only way a revision takes effect. |
| superseded | A current revision replaced by a newer current revision of its item. |
| retired | A pending revision that was rejected, replaced by a later human edit of its item, or whose base stopped being current. Its history remains available. |

**Verification**

| Concept | Definition |
|---|---|
| Rule | One of the four obligations in M4. |
| Check | A named evaluation of one obligation on one rung (M4). |
| Rung | A rung of the codæ ladder: decidable (computation over the contract graph), mechanical (running code) or heuristic (independent model judgment). |
| Evidence | Tests, runs, runner outcomes, extracted signatures and reviews. Currency follows the table below. |
| Finding | A decidable or mechanical check result tied to exact subjects, with disposition `block` or `incomplete`. |
| Verdict | Acceptance, rejection or a wait for submission evidence (M4). |
| Review | Independent judgment of an exact revision against M4, its basis, existing realizations and relevant code. It records agreement, gaps, reasons for dissent and design judgments, and any change of meaning from the base. |
| Dispute | A revision with unresolved dissent in its latest current review, or a current revision whose replacement a human requested. |
| Independence | A reviewer is a different model from the author, from a different family wherever another family is configured. Tests always come from a different family than the code they test. |
| Model round | An author’s answer to dissent or a gap and the reviewer’s response. |

| Evidence input | Allowed differences |
|---|---|
| Applicable items, including bindings | Editorial revisions only, with identical membership. |
| Relevant decision records | Only the review’s own design justification may be added. A change to decision records alone leaves a confirmed failure decisive. |
| Accepted code | Identical relevant paths, contents, roles, authorship and links. Reviews use only directly linked tests, signatures and code contracts plus a component’s own paths. Plan edits preserve slices and executable evidence. |

**Human control**

| Concept | Definition |
|---|---|
| Role | A responsibility held by an analyst, product manager, designer, product owner, architect, developer or independent reviewer. |
| Mode | A project setting that names the tiers a human owns (M6). |
| Decision | A human's reasoned `accept`, `reject` or `defer` on pending revisions or an attention entry (M6). |
| Attention entry | A dispute, gap, proposal, pending approval, held accept, deferral or problem report awaiting a human, with targets, reasons and options. Closes on resolution or loss of cause. |
| Review cut | An entry with the basis, evidence, impact and options for its targets and cited items. |
| Attention view | The review cuts of everything waiting on a human, plus the digest. |
| Digest | The revisions made current under an upstream accept since a given change. |
| Review walk | The presentation of attention entries to a human, one at a time (M6). |

**Work**

| Concept | Definition |
|---|---|
| Delegated work | The developer and product owner generate code, tests and the plan under handoffs. |
| Handoff | A contract for delegated work (M7). |
| Evidence trust boundary | VibeLoom trusts developers and product owners to report work origin, complete changes, artifact roles, versions, authorship, test inventory, tags, exercised code, execution and build observations. It checks the reports against the contract, scope, accepted work and each other after delivery. |
| Submission | Returned work with its verification evidence. |
| Plan | A nonempty execution order over the story map, with contract citations. |
| Signature | A public code element at C4 level 4 that realizes domain, UX or system-design items. |
| Code contract | An executable assertion in the code, such as a precondition, postcondition or invariant, that enforces EARS items and names them. |
| Binding | Language-specific rules for signature declaration and extraction and for naming items in tests and code contracts. |
| Bound language | A language with a binding whose signatures VibeLoom can reliably extract. Code in any other language is verified through its tests. |
| Test | Code that verifies EARS items and names them. A negative test triggers an unwanted condition and checks the required response. |
| Run | An execution of tests with its outcomes. |
| Validation runner | A named means of evaluating an executable obligation, such as tests, type checks, linting, static analysis, security or smoke checks, that produces run evidence. |
| Problem report | A report, by an agent or a human, of a problem the reporter cannot resolve in place. It becomes an attention entry. |
| Request | An outstanding obligation for an exact subject and basis. A matching validated response fulfils it. Replacement of the subject, basis or obligation ends it. A response starts another pass. |

**Records and operations**

| Concept | Definition |
|---|---|
| Trace | An append-only record of revisions, changes, submissions and decisions (M8). |
| Decision record | Rationale kept as provenance, as a product or an architecture decision record (M8). |
| Operation | A way to use VibeLoom. |

| Operation | Purpose | Result |
|---|---|---|
| Initialize | Start governance | Configuration, empty tiers and any supplied intent provenance |
| Import | Propose a contract and system design from existing code | Import candidates (M8) |
| Generate | Write pending revisions or delegate work | Revisions or a handoff, with the generation outcome in the trace |
| Check operation | Evaluate items or submitted work | Findings and statuses for items, or a verdict for work |
| Reconcile | Run one pass over a change with any human decisions | The pass recorded in the trace |
| Query | Inspect attention, status or an import | A read-only view |

## M3. Layers, tiers and kinds

| Layer | Tiers | Authority | Role |
|---|---|---|---|
| Contract | Intent → product → story map → domain and, beside it, UX | Source of truth. Human-approved (M6) | Analyst, product manager, designer |
| System design | C4 levels 1–3. The system context (C1) is a product view. Containers (C2) and components (C3) are declared | Agent-declared, independently reviewed, human-editable (M6) | Architect |
| Code | C4 level 4 signatures, the code behind them, tests, and the migrations, build and deployment configuration that components own | Delegated. Governed down to signatures | Developer |

**Intent by patterns.** A human supplies prose, exemplars, contrasts, deltas and mockups. Agents distil these into capabilities, traits, constraints and scenarios for approval. Exemplars inform traits. Mockups inform screens and can guide product and story-map work.

**Kinds.** Counts apply to parents of the named kinds. “May add” allows optional parents. In both relationship columns, “+” joins required parts and “or” separates alternatives. A current item missing a required realization is uncovered.

| Tier | Kind | Meaning | Form | Parents | Realized by |
|---|---|---|---|---|---|
| Intent | capability | Something the product lets its users do | structured | root | functional requirement |
| Intent | trait | A differentiating quality the product must have | structured | root | any product kind |
| Intent | constraint | A hard limit, a default or a stack mandate | structured, typed as one of the three | root | product constraint or non-functional requirement |
| Intent | scenario | A user-level situation the product must handle | structured | ≥1 capability or trait | functional requirement |
| Product | objective | An outcome the product pursues | structured | ≥1 capability or trait | key result |
| Product | key result | A measurable target for an objective | structured, measurable | exactly 1 objective | metric |
| Product | metric | A measured quantity | structured, measurable | ≥1 key result, functional requirement or non-functional requirement | — |
| Product | functional requirement | A behaviour the product shall show | EARS | ≥1 capability, trait or scenario, may add objective | epic + tests |
| Product | non-functional requirement | A quality the product shall have | EARS | ≥1 constraint, trait or objective | tests |
| Product | product constraint | A limit on realization, optionally scoped to a container layer for a stack mandate | EARS | ≥1 constraint | tests |
| Story map | epic | A large body of user-facing work | structured | ≥1 functional requirement, may add objective | flow or story |
| Story map | flow | A user journey through an epic | structured | exactly 1 epic | story |
| Story map | story | One unit of user value | structured | ≥1 epic or flow, may add product kinds | acceptance criterion + plan citation (M4) |
| Story map | acceptance criterion | A condition a story's delivery shall meet | EARS | exactly 1 story | tests |
| Story map | milestone | A delivery grouping of stories | structured | ≥1 story | — |
| Domain | term | A word of the ubiquitous language | structured | ≥1 story or product requirement | — |
| Domain | bounded context | A part of the domain with one consistent model | structured | ≥1 story or product requirement | aggregate + a hosting component |
| Domain | aggregate | A cluster of domain objects changed as one unit | structured | exactly 1 bounded context, may add stories | entity |
| Domain | entity | A domain object with identity | structured | exactly 1 aggregate, may add stories | — |
| Domain | value object | A domain object defined by its value | structured | exactly 1 aggregate | — |
| Domain | invariant | A rule that holds for an aggregate in every state | EARS with subject the aggregate or one of its entities | exactly 1 aggregate, may add stories and product requirements | tests |
| UX | screen | A place in the user interface | structured with optional mockups | ≥1 story | interaction |
| UX | interaction | A behaviour of a screen in response to a user | EARS with subject the screen or an actor on it | exactly 1 screen + ≥1 story or acceptance criterion | tests |
| UX | UX constraint | A rule every affected screen shall follow | EARS with subject "the user interface", a screen or an actor | ≥1 product constraint, non-functional requirement or story | tests |
| System design | external system | An actor or system outside the product that it interacts with | structured | ≥1 product requirement | — |
| System design | trust boundary | A line that data or control crosses under stated protections | structured, with one or more containers it separates | ≥1 non-functional requirement or product constraint | — |
| System design | container | A separately deployed unit | structured, with a container layer and deployment target in text | ≥1 product, domain or UX item | component, except in the infrastructure layer |
| System design | component | The unit of ownership for generation, communication and change | structured, with owned code and dependencies and local notes in text | exactly 1 container + ≥1 product, domain or UX item | — |
| System design | interface | A surface a component exposes to others | structured | exactly 1 component | — |
| System design | system requirement | A behaviour or quality of the whole system, a container or a component | EARS with subject "the system", the container or the component | ≥1 product requirement, container or component, may add domain and UX items | tests |

Every EARS subject belongs to its tier. Product and story-map subjects are "the system" or an actor. Other tiers use the subjects in the kinds table. The architect records the stack choice for each layer left open by mandates in an architecture decision record.

**Container layers.** Every container has one container layer, and its components share it.

| Container layer | Holds | Bounded contexts |
|---|---|---|
| presentation | UI components such as pages, layouts and widgets | none |
| application | API surfaces, orchestration and backend-for-frontend handlers | none |
| domain | Service-shaped components, which may share a container or have one each | each component hosts exactly one |
| infrastructure | Platform services consumed through external dependencies, with zero components | none |

**Relations.**

| Relation | From → to | Invariant |
|---|---|---|
| derives from | item → its parents | Parents follow the kinds table. Derivation is acyclic, and every item reaches an intent root through it. |
| hosts | domain-layer component → bounded context | Among components, exactly those in the domain layer derive from a bounded context, each from one. Each context permits at most one such component. Only a structurally valid component supplies this realization. |
| binds | intent constraint → every item below intent | Limits and mandates always apply. A default applies except at an explicit departure. |
| binds | layer-specific product constraint → container and component | Applies throughout that container layer. |
| binds | system requirement with subject "the system" → container and component | Applies throughout the system. |
| owns | component → code | Each piece of governed code has exactly one owning component. |
| depends on | component → component or external system and infrastructure container → external system | Every target is live. |
| departs from | item → default constraint | Every target is a live default. A decision record about the item keeps the reason. |
| separates | trust boundary → container | Every target is a live container. |
| realizes | signature → aggregate, entity, value object, invariant, screen or interface | Every governed public signature in a bound language realizes at least one live item. |
| verifies | test → EARS item | Every test names at least one live EARS item. A negative test also marks the items whose unwanted condition it triggers. |
| exercises | test → code | Every test names the code it exercises. |
| enforces | code contract → EARS item | Every governed code contract names every item it enforces, and each is a live EARS item. |
| cites | plan entry → contract items and decision record → items | A plan entry cites at least one live contract item. A decision record cites known items. |
| informs | provenance → item | Provenance is attached to the items it informs and stays unchecked. |

## M4. Rules, checks and the ladder

| Rule | Obligation | Evaluated by |
|---|---|---|
| `approved` | Every current contract and system-design revision became current through a human `accept`, given directly or under an upstream accept (M6). | The approval guard on every promotion |
| `traced` | Every item has an ID, a kind, a form and permitted parents, and its relations meet M3. | `graph`, `ears-form` |
| `verified` | Code satisfies coverage, run and independence obligations, plus signatures and code contracts for bound languages. | `coverage`, `run`, `signatures`, `review` |
| `reconciled` | Each affected revision ends the pass `ok`, awaiting a human or requested evidence, or approved and awaiting the next Reconcile operation (M5). | The reconciliation pass |

| Check | Rung | Obligation |
|---|---|---|
| `graph` | decidable | M3 holds for identity, form, references, derivation, ownership and hosting. Delegated work answers one handoff on its governing revisions. Code, tests and declarations respect ownership and scope. A plan change leaves one valid plan. |
| `ears-form` | decidable | Every item of an EARS kind is exactly one EARS statement. |
| `coverage` | decidable | Each current item has its required realization. Each testable EARS item has a test naming it, including a negative test for an `If` clause. Exemptions explain infeasibility. Story coverage is `incomplete` unless the single valid accepted plan cites the story, its epic or its flow. |
| `run` | mechanical | All tests naming an item run and pass on current revisions. All scoped validation runners pass. Tests meet M2 independence. Code contracts stay active in the tested build. |
| `signatures` | mechanical | In a bound language, declared and extracted signatures match across the governed surface. Signatures and code contracts satisfy M3. |
| `review` | heuristic | An independent model judges each revision against the review criteria below. |

**Review criteria.** Agreement requires all applicable criteria except Completeness, which judges the children separately.

| Criterion | Holds when |
|---|---|
| Faithful refinement | Each refinement preserves its parents’ meaning and stays within their obligations. |
| Tier boundary | Each item holds only its tier's detail and refers to items of other tiers through relations. |
| Completeness | Children cover every obligation needing refinement. Any shortfall is a gap and leaves the revision uncovered until resolved. |
| Dependencies | All dependencies appear as parents or relations. A decision record explains each departure from a default. |
| Naming | Names follow the ubiquitous language and stay consistent across tiers. |
| EARS subject | The subject of an EARS item names something that exists at its tier. |
| Product and UX | Product items, UX items and the mockups they draw on agree, and the mockups' obligations appear as items. |
| Platform | The revision fits the constraints and stack mandates that bind it. |
| Design alignment | System design satisfies the items it serves, and those items support its claims. |
| Binding decisions | A decision record that binds future work is restated as an item. |
| Plan | Each entry orders work and refers to requirements by citation alone. |
| Purpose | A root serves the product. A refinement serves a live parent. A removal addresses lost purpose. Purpose is judged independently of missing children. |
| Measurable | A key result or metric states how it is measured. |
| Evidence | Tests verify what they name, signatures fit the items they realize, every untestable reason holds, and the pack sufficed for the task. |

**Dispositions.** Only decidable and mechanical findings determine submission verdicts. Any violation (`block`) rejects. Otherwise missing evidence (`incomplete`) means wait, and complete evidence means accept. Unresolved dissent causes `drift` (M5).

**Ladder.** Each check sits on the most rigorous rung that can settle its obligation and moves up as codæ §4 describes. Code evidence ranks compiler or type guarantees above contracts, tests and monitors, in that order.

## M5. Change and reconciliation

**Entry.** A human edit, including deletion, creates a pending revision. Agents write through generation. A hot-fix enters through a submission. An unsubmitted change relative to accepted code raises a problem report.

**Change classes.** Editorial classification requires unchanged structure and independent confirmation of unchanged meaning before promotion.

| Class | Covers | Effect below |
|---|---|---|
| editorial | Typos, formatting and wording with unchanged meaning | Tests, runs and reviews below stay current without re-derivation. |
| meaning | Any change of behaviour, kind or attributes, and every change whose class is unsettled | Children are re-derived. Evidence below becomes unverified. |
| relation | A changed basis | The former and new endpoints and their dependents are affected. |
| addition | A new item | The item's parents gain an obligation. The item stays uncovered until its realization exists. |
| removal | A deleted item | Everything that still cites the item fails its checks until it is re-derived or removed. Obsolete descendants are proposed for removal. |

**Typical starts.** New projects start at intent, existing ones with import. In `ux`, mockups lead product and story-map work. In `pm` and `ux`, product and UX evolve together until they agree.

**Propagation.** A change affects the changed items, those whose basis includes them and, one hop from either group, their parents and the containers they separate. Each affected current or pending revision ends `ok`, awaiting a human or requested evidence, or approved pending Reconcile. Only Reconcile promotes. Resolution requires `ok` for every surviving affected revision.

**Status.** Each evaluated revision has one status. The current revision sets the item's status.

| Status | Meaning |
|---|---|
| `ok` | Current evidence confirms that the revision agrees with its upstream and downstream. |
| `unverified` | The revision is pending, lacks coverage or needs current valid evidence. |
| `drift` | A dispute, a confirmed failure or a structural violation establishes disagreement. |

Attention entries track pending decisions separately from status.

**Resolution criteria**

| Concern | Invariant |
|---|---|
| Agreement | Resolution satisfies M4. UX holds interactions, domain invariants hold domain rules and system design holds system and API detail. |
| Conflict with code | Each decision that upholds a revision cites the current independent review. Once that revision is current and has code, a code repair the decision names stays due after later agreement. A confirmed test failure on accepted code remains decisive until relevant code or contract inputs change. |
| Model rounds | Gaps and dissent share a limit per revision. The count resets on gap-free agreement, a human decision on that revision or a change of review basis. Unresolved cases go to a human at the limit, alternatives immediately. |

**One direction per resolution**

| Direction | Effect |
|---|---|
| Uphold upstream | A handoff repairs code, by an accepted change to non-test code owned by the item, linked to it or exercised by its tests. A replacement revision repairs a downstream item. |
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

`pm` is the default. Growing component counts, more contributors or recurring disputes prompt a recommendation for broader human ownership. A human mode change enters the trace and immediately re-evaluates pending approvals. Current revisions keep their authority.

**Approval paths.** A direct accept names the revision. An upstream accept made its derivation source current.

| Origin | Becomes current through |
|---|---|
| Human edit | A direct accept. |
| Downward derivation in the first generation of a tier human-owned at promotion | A direct accept. First generation includes all revisions created before the tier’s first promotion. |
| Any other downward derivation | A direct accept, or its upstream accept. |
| Upward proposal | A direct accept. Model agreement only proposes. |
| Agent-initiated proposal | A direct accept. |
| Import candidate | A direct accept, top-down (M8). |

Upstream approval requires a sole pending revision, a current derivation basis allowing editorial changes, an agreeing current independent review and consistent executable evidence.

| Held while | Released by |
|---|---|
| The latest decision is `defer`. | A new decision on that revision. |
| The candidate has a structural violation or introduces one elsewhere, including on a plan or accepted code. | Repair or replacement. A removal may leave dangling citations, which require repair. Each code and test artifact must still have exactly one owner. |
| Agent attribution or generation lineage is incomplete. | An attributed replacement. |
| Agent-authored design lacks current independent review or justification. | For downward design, an agreeing review with its justification. For proposals, review and the proposal reason. Persistent dissent on accepted downward design calls for rejection or a human edit or reviewed alternative. |
| An import lacks its accepted basis or awaits an earlier tier. | Top-down resolution (M8). |

A held direct accept stays visible with its reason and correction options. Approval establishes authority. Verification determines status.

| Decision | Pending revision | Dispute on current revision | Gap on current revision | Report |
|---|---|---|---|---|
| `accept` | Authorize guarded promotion. Accepting through its dispute entry also upholds it against that dispute | Uphold, citing current review | Judge children complete while the cited review remains latest | Close |
| `reject` | Retire | Request replacement, retaining drift until replaced | Name items to derive or edit | Close |
| `defer` | Await another decision | Keep open | Keep open | Keep open |

Each revision rejection names the items to revisit. An accept through a dispute names what to repair: the item itself for its code, other items to revisit, or nothing, which overrules the dissent. Deferrals resurface in passes affecting their targets or cited items. Invalid decisions, repeated targets or entries, or competing accepts for one item invalidate the batch. The latest eligible direct accept wins per item. Guards apply after each promotion. A human can overrule upstream approval by accepting an edit or replacement.

**Attention.** The view includes every pending and held revision. Unattended agents report unresolved problems.

**Review walk.** An agent presents one cut at a time by descending impact, with a recommendation and, for genuine ambiguity, up to two alternative revisions. Promotion retires competing revisions. Each answer includes the human's reason. The walk resumes after reconciliation and ends with a recommendation once all covered entries close.

## M7. Delegation and code

The product owner orders the plan. VibeLoom generates the contract and system design. Delegated work returns through submissions and problem reports.

**Handoff obligations**

| Part | Content |
|---|---|
| Precondition | The governing revisions it names are current. |
| Slice | The task's slice (M2), which keeps the handoff current. |
| Pack | The task's pack (M2), with the declared signatures it touches and those of the interfaces it depends on. |
| Goal | The outcome, with the reasons behind it. |
| Write scope | The code and tests owned by components in the slice, including their signature declarations. |
| Completion criteria | Every EARS item in the slice. Verification also covers requirements affected by the actual changes, including removed links. |
| Invariants | M4 obligations including signature equality, independent test authorship and explicit test and code contract links. |
| Result | A submission. |

**Code.** Early signature declarations enable parallel test writing by an independent family. Completion requires equality with extraction across the governed surface.

**Submissions.** Runs name their runner, revisions and artifacts. Only accepted work advances the baseline. Submissions carry plan changes. If the latest attempt awaits evidence, unchanged work may reuse its work ID with revised evidence. Each attempt gets a full evaluation. Rejection requires a fresh handoff or hot-fix ID. Delegated work isolates rejected output.

## M8. Records

**Traces.** The append-only history reconstructs each revision's author, sources, generation, approval and verification. Each pass records scope, checks performed, findings, reviews, decisions, requests and responses, attention, statuses, model rounds and cost. Standalone item checks and queries are read-only.

| Decision record property | Invariant |
|---|---|
| Scope | Product for any contract tier, architecture for system design. Empty scope indicates a process decision. |
| Content | Context, decision and consequences. Human decisions link to their rationale. Every justified design promotion links its exact revision to an architecture record. |
| Currency | Records accumulate. A later record may supersede one. All others remain accepted. |
| Authority | Binding decisions also appear as items. |

**Import.** A scan retains its scope even with zero candidates. Each candidate shows confidence, evidence and uncertainty. Promotion requires direct acceptance, resolution of earlier tiers of the import and the exact parent revisions used, allowing editorial changes. A changed basis calls for a fresh candidate.
