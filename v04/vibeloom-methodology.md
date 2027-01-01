# VibeLoom methodology (v04)

## M1. Purpose and principles

- **For** software builders that rely on coding agents for long-lived software
- **Who** need to put codæ into practice without inventing its kinds, rules and records
- **VibeLoom** **is** a methodology that implements [codæ](codæ.md), contract-driven agentic engineering, throughout a product’s life
- **That** turns codæ’s tiers and principles into kinds of requirement, checks and human decisions
- **Unlike** writing a separate specification for every change
- **VibeLoom** keeps one contract for the whole product and reconciles it with the code after a change to either

| Principle (codæ §3) | Applied through |
|---|---|
| Explicit obligations | Kinds, relations and rules (M3, M4) |
| Live contract | Entry at any tier and reconciliation (M5) |
| One language | Terms and the requirements they bind (M3, M4, M5, M6) |
| Contract as eval | EARS requirements as completion and review criteria (M3, M4, M7) |
| Bounded human surface | Modes, the attention view and the review walk (M6) |
| Traceability by ID | Permanent IDs, derivation and traces (M2, M3, M8) |
| Scoped generation | Packs (M2, M7) |
| Traces inform, decisions change | Decisions and decision records (M6, M8) |
| False positives beat false negatives | The `unverified` status and attention entries (M5, M6) |
| Executable evidence decides | Checks, dispositions and model rounds (M4, M5) |
| Code presumed wrong | Resolution criteria, for the contract and the system design alike (M5) |
| Two-way reconciliation | Propagation and one direction per resolution (M5) |
| Climb the ladder | One rung per check (M4) |

**Fit.** VibeLoom suits long-lived software, shared work and decisions worth keeping. Prompt-only work suits throwaway prototypes. Verification requires evidence and allows any development order. Formal proof that code meets its requirements, design tooling and deterministic compilation lie outside the methodology.

## M2. Concepts

Terms defined in codæ keep their meaning. A row that repeats a codæ term refines it for VibeLoom.

**Structure**

| Concept | Definition |
|---|---|
| Layer | One of contract, system design and code, each with its own authority (M3). System design and code are the work the contract governs. System design is held as requirements, so the graph, the rules and reconciliation cover it as well. |
| Container layer | Presentation, application, domain or infrastructure (M3). |
| Tier | An area of concern, as codæ defines it. The contract holds intent, product and domain. System design is the system tier, and code is the code tier. The product tier has three parts: product requirements, story map and UX. Each part has its own kinds and its own place in the order of derivation (M3), so what the methodology says of a tier holds for each part by itself. |
| Requirement | A governed unit of the contract or the system design, with an ID, kind, optional title, text, parents, provenance and permitted attributes. After the name of a layer, a tier or a part the word means any requirement there, such as a system-design or a story-map requirement. A product requirement is any requirement of the part of that name. A kind goes by its full name in M3, as a system requirement does. |
| Kind | The closed type fixing tier, form, permitted parents and required realization (M3). |
| Form | EARS or structured. A structured requirement is plain language with the attributes M3 requires of its kind. Its one obligation is that the requirements and code below it realize what it states. An EARS requirement is a requirement of a kind whose form is EARS. |
| EARS statement | One sentence in the Easy Approach to Requirements Syntax with optional feature, state and trigger conditions, at most one unwanted condition, a subject and its required response. |
| ID | A permanent, unique, human-readable requirement identity assigned by VibeLoom. External identities map to it. |
| Relation | A typed link between the sources and targets in M3. |
| Live | A requirement whose current revision exists and is not a removal. |
| Graph | All live requirements and their relations. |
| Provenance | Unchecked material that informs the project or its requirements, including seed prose, exemplars, mockups, decision records and import evidence. |
| Basis | Everything a requirement's meaning depends on: transitively, its parents, the requirements it depends on, departs from or separates and the requirements that bind it. Each system-design requirement among these, the requirement itself included, brings its child interfaces and system requirements as written: what those rest on does not follow. So nothing in system design stands in the basis of a contract requirement. |

**Change**

| Concept | Definition |
|---|---|
| Revision | One version of a requirement, with a lifecycle state and an origin from the tables below. |
| Base | The current revision that a pending revision revises. |
| Removal | A revision that takes its requirement out of the graph once current. The requirement's ID stays reserved. |
| Proposal | A revision of any origin other than human edit and downward derivation. |
| Change | One entry (M5) and the passes that follow from it. Its entry tier is the contract tier, system design or code where it starts. A shared continuation retains each originating change. |
| Pass | One run of reconciliation over the requirements a change affects, recorded once in the trace. |
| Reconciliation | Restoring agreement among requirements, and between requirements and their code, after a change, in either direction (M5). Each disagreement ends in one resolution. |
| Status | One of `ok`, `unverified` or `drift` (M5). Every new revision starts `unverified`. |

| Lifecycle state | Meaning |
|---|---|
| pending | Written and awaiting a decision or approval. |
| held | Pending, and kept from becoming current by a held condition (M6). |
| current | The requirement's revision in force. Promotion, a revision becoming current, is the only way it takes effect. |
| superseded | A current revision replaced by a newer current revision of its requirement. |
| retired | A pending revision that was rejected, replaced by a later human edit of its requirement, or whose base stopped being current. Its history remains available. |

| Revision origin | Meaning |
|---|---|
| Human edit | A human's change to a requirement, including its deletion. On a contract requirement it is a codæ mend. |
| Downward derivation | An agent's refinement of current requirements into their children. |
| Upward proposal | An agent's change to an upstream requirement that captures downstream behaviour. |
| Agent-initiated proposal | Any other change an agent proposes, such as a repair or an alternative from a model round. |
| Import candidate | A requirement an agent proposes from existing code (M8). |

**Verification**

| Concept | Definition |
|---|---|
| Rule | One of the four obligations in M4. |
| Check | A named evaluation of one obligation on one rung (M4). |
| Evidence | Tests, runs, runner outcomes, extracted signatures, reviews and readings. Currency follows the table below. |
| Finding | A decidable or mechanical check result tied to exact subjects. Its disposition is `block` for a violation or `incomplete` for missing evidence. |
| Verdict | Acceptance, rejection or a wait for submission evidence (M4). |
| Review | Independent judgment of an exact revision against the review criteria (M4), what it rests on, existing realizations and relevant code. A review rests on its requirement and on the requirement's inputs: its parents, the requirements it depends on, departs from or separates and the requirements that bind it. It also rests on the requirement's children, on the requirements that separate it, and on the interfaces of its dependencies and their children in the domain tier. Each system-design input brings its child interfaces and system requirements. Each of these requirements is read with the terms it uses. What they rest on in turn does not follow. A review records agreement or reasoned dissent, any gap (an obligation the children leave unrefined or overstep), design judgments and any change of meaning from the base. |
| Contradiction | Two or more EARS requirements, of any tiers and related or not, such that some situation triggers them all and no system could satisfy them all in it. Obligations whose triggers never occur together do not contradict each other, and neither do two things the product lets its users do. |
| Reading | One model's search for contradictions among all EARS requirements at once, as they will stand once the pending revisions are in force. The model names those it finds in the text, and translates the requirements into formulas over one vocabulary, drawn from the contract's own terms, in which a formal solver finds those the translation implies (M4). Each comes with one concrete situation and what each requirement asks for in it. |
| Dispute | A revision with unresolved dissent in its latest current review, or a current revision whose replacement a human requested. |
| Independence | A reviewer is a different model from the author, from a different model family wherever another is configured. Each review starts in a fresh context and draws on its pack and the code alone. Readings come from two model families, or from one where no other is configured, each in a fresh context. Tests always come from a different model family than the code they test. Models and families are told apart by name, exactly as configured and reported. |
| Model round | An author’s answer to dissent or a gap and the reviewer’s response. |

| Evidence input | Allowed differences |
|---|---|
| Applicable requirements, including bindings | Editorial revisions only, with identical membership and identical uses of each term's words. For a review these are the requirements it rests on, for a passing test the requirements that make up what its requirement says, as below, and for a reading those that make up what each EARS requirement says. |
| Decision records relevant to a review or a reading | Only the justification recorded with a design promotion may be added. |
| Accepted code | Identical relevant paths, contents, roles, authorship and links. Reviews use only directly linked tests, signatures and code contracts plus a component’s own paths. Plan edits preserve slices and executable evidence. |

A test's outcome rests on its requirement and on what was run. A test runs its own file, the code it exercises and the code within the basis of the components that own that code. A runner runs the code under it that the basis of the failed submission owns.

A passing outcome rests as well on what its requirement says: its statement with what the statement refers to, which is the aggregate, screen, container or component it derives from, the requirements it depends on and the terms all these use. A dependency that is a statement brings what it says in turn. A pass counts for a requirement its test names where that requirement is a completion criterion of the submission (M7). It counts while what the requirement says differs only as the table allows and until accepted work changes what was run. Work that changes what was run keeps the pass by running the test again.

A failing outcome counts against accepted code where its submission changed none of what was run. It stays decisive until the requirement changes meaning or accepted work changes what was run.

**Human control**

| Concept | Definition |
|---|---|
| Role | A responsibility held by an analyst, product manager, designer, product owner, architect, developer or independent reviewer. |
| Mode | A project setting that names the human-decided tiers (M6). |
| Decision | A human's reasoned `accept`, `reject` or `defer` on pending revisions or an attention entry (M6). A direct accept names the revision. An upstream accept is the accept that made a derivation's source current. |
| Attention entry | A dispute, gap, contradiction, proposal, pending approval, held accept or problem report awaiting a human, with targets, reasons and options. The attention view shows it with the near requirements, evidence and impact of its targets and cited requirements. Closes on resolution or loss of cause. |
| Digest | The revisions made current under an upstream accept since a given change. |
| Review walk | The presentation of open attention entries to a human, one at a time (M6). |

**Work**

| Concept | Definition |
|---|---|
| Task | One unit of work on its governing requirements, the requirements it is given: a generation, a review or delegated work. A reading is a task on all EARS requirements. Each task reads one pack. |
| Slice | A task's governing requirements, the system-design requirements that descend from them, the basis of all of these, the accepted decision records about any of them and the accepted code and tests owned by or linked to them. A generation's slice adds the requirements that bind what it writes. A handoff's slice adds the requirements that realize its governing requirements and the requirements those depend on, with the basis of both. A handoff stays current while its slice is unchanged. A downward derivation keeps its upstream accept at most while its slice changes only by revisions of its own generation taking force (M6). |
| Pack | Everything a task reads of the methodology, the contract and the system design, in the parts below. |
| Generation | A task that writes pending revisions or a handoff. Downward derivation uses current sources. Each revision relates only to requirements in the task's pack, and a task that needs one more takes it among its governing requirements. An import candidate may also relate to the candidates written with it, taking parents from the earlier ones. Each revision records its sources: the basis of the requirements it relates to, apart from those the same generation also writes, with the decision records and code that a slice would hold for them. Failure leaves a trace and zero revisions. |
| Delegated work | Code, tests and the plan, which the developer and the product owner produce under handoffs. |
| Handoff | A contract for delegated work (M7). |
| Submission | Returned work, as artifacts (code, tests or the plan), with its verification evidence. Accepted submissions, in order, make up the accepted code, which includes its tests and the plan. |
| Plan | A nonempty ordered list of entries over the story map. Each entry cites contract requirements. |
| Signature | A public code element at C4 level 4 that realizes domain, UX or system-design requirements. |
| Code contract | An executable assertion in the code, such as a precondition, postcondition or invariant, that enforces EARS requirements and names them. |
| Binding | Language-specific rules for signature declaration and extraction and for naming requirements in tests and code contracts. A bound language has a binding whose signatures VibeLoom can reliably extract. Code in any other language is verified through its tests. |
| Test | Code that verifies EARS requirements and names them. A negative test triggers an unwanted condition and checks the required response. |
| Run | An execution of tests with its outcomes. A confirmed failure is a failing outcome in valid run evidence. |
| Runner | A named means of evaluating an executable obligation, such as tests, type checks, linting, static analysis, security, smoke or mutation checks. It produces run evidence. A project configures its runners at initialization, each for the whole workspace or for the artifacts under one path. |
| Problem report | A report, by an agent or a human, of a problem the reporter cannot resolve in place. It becomes an attention entry. |
| Request | The receipt of an obligation issued for an exact subject, as of a snapshot of its inputs. What a subject owes follows from the current checks, reviews, rulings and unanswered requests. A pending revision of a requirement stands in for a repair the requirement owes, and a pending derivation from it for a realization that derivation could supply, until that revision is decided. A request is outstanding while its obligation still holds on those inputs, and a matching validated response fulfils it. A response starts another pass. |

| Pack part | Holds |
|---|---|
| Method | What the methodology requires of the task at its tier. |
| Common requirements | The requirements every task of the tier reads: intent constraints and terms, or the whole intent tier for intent work. Story-map, UX and system-design work also read the bounded contexts. System-design work also reads the system design, the non-functional requirements and the product constraints. |
| Targets | The task's governing requirements in their order, with the base of each pending one and of a revision under review. A derivation adds their existing children at its tier. A handoff adds the system-design requirements that descend from them. A round adds the review it answers. A reading has the EARS requirements with everything that makes up what they say, and its family's last translation. |
| Near requirements | Each target's parents, its children, its siblings at the task's tier, its dependencies with their interfaces and their children in the domain tier, the defaults it departs from, the containers it separates and the requirements that bind it. A handoff adds the requirements that realize its governing requirements, the requirements those depend on and the requirements that the signatures in its write scope realize. |
| Decision records | The accepted decision records about any requirement in the pack. |
| Signatures | The declared signatures that realize a target. A generation adds those of the near requirements of its tier, and system-design work and a handoff those of every near requirement. A handoff also adds those in its write scope. |

**Records and operations**

| Concept | Definition |
|---|---|
| Trace | An append-only record of revisions, changes, submissions and decisions (M8). |
| Decision record | Rationale kept as provenance, as a product or an architecture decision record (M8). |

| Operation | Purpose | Result |
|---|---|---|
| Initialize | Start governance | Configuration, empty tiers and any supplied intent provenance |
| Import | Propose one tier of a contract and system design from existing code | Import candidates (M8) |
| Generate | Write pending revisions or delegate work | Revisions or a handoff, with the generation outcome in the trace |
| Check operation | Evaluate requirements or submitted work | Findings and statuses for requirements, or a verdict for work |
| Reconcile | Run one pass over a change with any human decisions | The pass recorded in the trace |
| Query | Inspect attention, status or an import | A read-only view |

## M3. Layers, tiers and kinds

| Layer | Tiers | Authority | Role |
|---|---|---|---|
| Contract | Intent, product and domain, derived in the order intent → product requirements → domain → story map → UX | Source of truth. Human-approved (M6) | Analyst, product manager, designer |
| System design | System, at C4 levels 1–3. The system context (C1) is a product view. Containers (C2) and components (C3) are declared | Agent-declared, independently reviewed, human-editable (M6) | Architect |
| Code | Code: C4 level 4 signatures, the code behind them, tests, and the migrations, build and deployment configuration that components own | Delegated. Governed down to signatures | Developer |

**Intent by patterns.** A human supplies prose, exemplars, contrasts, deltas and mockups. Agents distil these into terms, capabilities, traits, constraints and scenarios for approval. Exemplars inform traits. Mockups inform screens and can guide work on the product requirements and the story map.

**Kinds.** Counts apply to parents of the named kinds. “May add” allows optional parents. In both relationship columns, “+” joins required parts and “or” separates alternatives. A current requirement missing a required realization is uncovered. A child supplies a realization while it is structurally valid. A relation to a removed requirement leaves the child its place under the parents that stay and calls for the child's own repair. A stated reason why an EARS requirement is untestable stands in for its tests.

| Tier or part | Kind | Meaning | Form | Parents | Realized by |
|---|---|---|---|---|---|
| Intent | term | One meaning in the ubiquitous language, the vocabulary of every tier | structured, with every word or phrase that carries the meaning, at least one | root | — |
| Intent | capability | Something the product lets its users do | structured | root | functional requirement |
| Intent | trait | A differentiating quality the product must have | structured | root | any kind of product requirement |
| Intent | constraint | A hard limit, a default or a stack mandate | structured, typed as one of the three | root | product constraint or non-functional requirement |
| Intent | scenario | A user-level situation the product must handle | structured | ≥1 capability or trait | functional requirement |
| Product requirements | objective | An outcome the product pursues | structured | ≥1 capability or trait | key result |
| Product requirements | key result | A measurable target for an objective | structured, measurable | exactly 1 objective | metric |
| Product requirements | metric | A measured quantity | structured, measurable | ≥1 key result, functional requirement or non-functional requirement | — |
| Product requirements | functional requirement | A behaviour the product shall show | EARS | ≥1 capability, trait or scenario, may add objective | epic + tests |
| Product requirements | non-functional requirement | A quality the product shall have | EARS | ≥1 constraint, trait or objective | tests |
| Product requirements | product constraint | A limit on realization, optionally scoped to a container layer for a stack mandate | EARS | ≥1 constraint | tests |
| Domain | bounded context | A part of the domain with one consistent model | structured | ≥1 EARS product requirement | aggregate + a hosting component |
| Domain | aggregate | A cluster of domain objects changed as one unit | structured | exactly 1 bounded context | entity |
| Domain | entity | A domain object with identity | structured | exactly 1 aggregate | — |
| Domain | value object | A domain object defined by its value | structured | exactly 1 aggregate | — |
| Domain | invariant | A rule that holds for an aggregate in every state | EARS with subject the aggregate or one of its entities | exactly 1 aggregate, may add EARS product requirements | tests |
| Story map | epic | A large body of user-facing work | structured | ≥1 functional requirement, may add objective | flow or story |
| Story map | flow | A user journey through an epic | structured | exactly 1 epic | story |
| Story map | story | One unit of user value | structured | ≥1 epic or flow, may add product requirements | acceptance criterion + plan citation (M4) |
| Story map | acceptance criterion | A condition a story's delivery shall meet | EARS | exactly 1 story | tests |
| UX | screen | A place in the user interface | structured with optional mockups | ≥1 story | interaction |
| UX | interaction | A behaviour of a screen in response to a user | EARS with subject the screen or an actor on it | exactly 1 screen + ≥1 story or acceptance criterion | tests |
| UX | UX constraint | A rule every affected screen shall follow | EARS with subject "the user interface", a screen or an actor | ≥1 product constraint, non-functional requirement or story | tests |
| System design | external system | An actor or system outside the product that it interacts with | structured | ≥1 EARS product requirement | — |
| System design | trust boundary | A line that data or control crosses under stated protections | structured, with one or more containers it separates | ≥1 non-functional requirement or product constraint | — |
| System design | container | A separately deployed unit | structured, with a container layer and deployment target in text | ≥1 product, domain or UX requirement | component, except in the infrastructure container layer |
| System design | component | The unit of ownership for generation, communication and change | structured, with owned code and dependencies and local notes in text | exactly 1 container + ≥1 product, domain or UX requirement | — |
| System design | interface | A surface a component exposes to others | structured | exactly 1 component | — |
| System design | system requirement | A behaviour or quality of the whole system, a container or a component | EARS with subject "the system", the container or the component | ≥1 EARS product requirement, container or component, may add domain and UX requirements | tests |

Every EARS subject belongs to its tier. Product and story-map requirements have "the system" or an actor as subject. The others use the subjects in the kinds table.

**Language.** A term gives one meaning to its words, and each word belongs to one term. A term binds every other requirement that uses one of its words, at every tier, intent included, and so belongs to the basis of each. Its words are naming data: a revision that changes only them is editorial once its meaning is confirmed unchanged (M5), and the term then binds the requirements that use its words as they stand. Each use of a term's word by a requirement is an evidence input (M2), so whatever rests on the requirement ends where such a use appears or disappears.

**Model, story map and UX.** The domain tier holds the model: what the business is, whatever the order of delivery. It derives from the product requirements alone. The story map holds what users do, slice by slice, and UX how they do it. A story-map or UX requirement derives from its parents and depends on each domain requirement it relies on: typically an epic on bounded contexts, a story or a screen on aggregates, and an acceptance criterion or an interaction on the invariants, entities and value objects it speaks of. A dependency belongs to the basis and, for a statement, to what it says. So a change of meaning in a domain requirement ends the test evidence of the statements that refer to it (M2) and has the requirements that depend on it reviewed again. What lies below them stands until one of them is revised (M5). A dependency also covers its target's children in the domain tier: work on the dependent reads them, its review judges it against them, and that review ends when one of them arrives, changes meaning or leaves. A requirement that depends on one invariant answers to that invariant alone. The model depends on nothing below it, and what a story or a screen shows it to lack goes up as a proposal. A handoff reads the domain requirements its governing requirements depend on and holds the work to the invariants among them. It takes among its governing requirements the bounded contexts whose code it changes.

**Container layers.** Every container has one container layer, and its components share it. Among components, exactly those in the domain container layer derive from a bounded context, each from one, and so host it. Each context permits at most one such component. An architecture decision record keeps the stack choice for each container layer left open by stack mandates.

| Container layer | Holds | Bounded contexts |
|---|---|---|
| presentation | UI components such as pages, layouts and widgets | none |
| application | API surfaces, orchestration and backend-for-frontend handlers | none |
| domain | Service-shaped components, which may share a container or have one each | each component hosts exactly one |
| infrastructure | Platform services consumed through external dependencies, with zero components | none |

**Relations.**

| Relation | From → to | Invariant |
|---|---|---|
| derives from | requirement → its parents | Parents follow the kinds table. Derivation is acyclic, and every requirement reaches an intent root through it. |
| binds | term → every other requirement that uses it | A requirement uses a term when its title, its text or a reason it states, for being untestable or for not being realized yet, contains one of the term's words as a whole word, with no letter, combining mark, number or underscore beside it. Case and Unicode normal form are ignored, and each run of whitespace reads as one space. Each word belongs to one live term. |
| binds | intent constraint → every requirement below intent | Limits and mandates always apply. A default applies except at an explicit departure. |
| binds | product constraint scoped to a container layer → container and component | Applies throughout that container layer. |
| binds | system requirement with subject "the system" → container and component | Applies throughout the system. |
| owns | component → code | Every code and test artifact has exactly one owning component, which makes it governed code. |
| depends on | component → component or external system, infrastructure container → external system, and story-map or UX requirement → domain requirement | Every target is live. A dependency on a domain requirement covers that requirement's children in the domain tier. |
| departs from | requirement → default constraint | Every target is a live default. Each departure names the accepted decision record about the requirement that gives the reason. |
| separates | trust boundary → container | Every target is a live container. |
| realizes | signature → aggregate, entity, value object, invariant, screen or interface | Every governed public signature in a bound language realizes at least one live requirement. |
| verifies | test → EARS requirement | Every test names at least one live EARS requirement. A negative test also marks the requirements whose unwanted condition it triggers. |
| exercises | test → code | Every test names the code it exercises. |
| enforces | code contract → EARS requirement | Every governed code contract names every requirement it enforces, and each is a live EARS requirement. |
| cites | plan entry → contract requirements and decision record → requirements | A plan entry cites at least one live contract requirement. A decision record cites known requirements. |
| informs | provenance → requirement | Provenance is attached to the requirements it informs and stays unchecked. |

## M4. Rules, checks and the ladder

| Rule | Obligation | Evaluated by |
|---|---|---|
| `approved` | Every current contract and system-design revision became current through a human `accept`, given directly or under an upstream accept (M6). | The held conditions of M6, at every promotion |
| `traced` | Every requirement has an ID, a kind, a form and permitted parents, and its relations meet M3. | `graph`, `ears-form` |
| `verified` | Each revision has a current independent review and each current requirement its required realization. All EARS requirements together have current readings and hold no open contradiction. Code satisfies coverage, run and independence obligations, plus signatures and code contracts for bound languages. | `coverage`, `run`, `signatures`, `review`, `contradictions` |
| `reconciled` | Each affected revision ends the pass `ok`, awaiting a human, requested evidence or the decision on a pending revision of its requirement or of a derivation from it, or approved and awaiting the next Reconcile operation (M5). | The reconciliation pass |

| Check | Rung | Obligation |
|---|---|---|
| `graph` | decidable | M3 holds for identity, form, terms, references, derivation, ownership and hosting. Delegated work answers one handoff on its governing revisions. Code, tests and declarations respect ownership and scope. A plan change leaves one valid plan. |
| `ears-form` | decidable | Every requirement of an EARS kind is exactly one EARS statement. |
| `coverage` | decidable | Each current requirement has its required realization. Each EARS requirement has a test naming it, including a negative test for an `If` clause, or states why it is untestable. Story coverage is `incomplete` unless the single valid accepted plan cites the story, its epic or its flow. A requirement that states why it is not realized yet is parked, and so is every requirement whose parents are all parked. A parked requirement owes no realization, plan entry or test, and a gap named for it waits while it is parked. |
| `run` | mechanical | All tests naming a requirement run and pass on current revisions. All runners in scope pass. Tests meet M2 independence. Code contracts stay active in the tested build. |
| `signatures` | mechanical | In a bound language, declared and extracted signatures match across all governed code. Signatures and code contracts satisfy M3. |
| `review` | heuristic | An independent model judges each revision against the review criteria below. |
| `contradictions` | heuristic | No EARS requirements contradict each other, at one tier or across tiers, system design included. |

**Review criteria.** Agreement requires all applicable criteria except Completeness, which judges the children separately. An accepted decision record about the requirement settles the point it decides.

| Criterion | Holds when |
|---|---|
| Faithful refinement | Each refinement preserves its parents’ meaning and stays within their obligations. |
| Tier boundary | Each requirement holds only its tier's detail and refers to requirements of other tiers through relations. |
| Completeness | Children cover every obligation needing refinement and stay within what the requirement rests on. Any shortfall or overstep is a gap, which keeps the revision `unverified` until resolved. |
| Dependencies | All dependencies appear as parents or relations. A decision record explains each departure from a default. |
| Naming | Each use of a meaning that a term defines is written in one of the term's words. Each use of such a word for a concept of the domain carries that meaning, except inside a longer phrase of another term, where the longest phrase governs. Names stay consistent across tiers. |
| EARS subject | The subject of an EARS requirement names something that exists at its tier. |
| Model | A story-map or UX revision agrees with the domain requirements it depends on and with their children in the domain tier. |
| Product and UX | Product requirements, UX requirements and the mockups they draw on agree, and the mockups' obligations appear as requirements. |
| Platform | The revision fits the constraints and stack mandates that bind it. |
| Design alignment | System design satisfies the requirements it serves, and those requirements support its claims. |
| Binding decisions | A decision record that binds future work is restated as a requirement. |
| Purpose | A root serves the product. A refinement serves a live parent. A removal addresses lost purpose. Purpose is judged independently of missing children. |
| Measurable | A key result or metric states how it is measured. |
| Evidence | Tests verify what they name, signatures fit the requirements they realize, every reason a requirement states, for being untestable or for not being realized yet, holds, and the reviewer's pack sufficed to judge them. |

**Contradictions.** A review reads a requirement with what it rests on, so two requirements that share no relation may never meet in one. The `contradictions` check reads all EARS requirements together, in two complementary ways. A model's plain reading judges what the words intend. A formal solver, such as an SMT solver, works out what amounts, limits, times and combinations of several requirements imply. A solver is as reliable as the translation it is given, so what it finds counts where the translation of every reading implies it. What a model finds in the text counts at once. Neither way shows that no contradiction is left. The check asks a human and decides nothing itself.

**Verdicts.** Only decidable and mechanical findings determine a submission's verdict, and only those the submission answers for: its scope, its test tags, tests for the EARS requirements it must verify, its runs, its signatures, every violation that it introduces or that names a requirement it cites as input, and every violation in the code references and, where it changes the plan, the plan entries of the code as it would stand. A requirement's other required realization and its plan citation count toward requirement status alone. A review's unresolved dissent causes `drift` (M5).

| Findings on the submission | Verdict |
|---|---|
| Any `block` | Reject |
| No `block`, any `incomplete` | Wait for evidence |
| No finding | Accept |

**Ladder.** Each check has the one rung in the table above and moves up as codæ §4 describes. Code evidence ranks compiler or type guarantees above contracts, tests and monitors, in that order.

## M5. Change and reconciliation

**Entry**

| Entry | Starts as |
|---|---|
| A human edit of a requirement, including its deletion | A pending revision |
| Agent work on requirements | A generation |
| A hot-fix, a code change made without a handoff | A submission |
| An unsubmitted change relative to accepted code | A line of the attention query, until the change is submitted or undone |
| A decision record appended by a human | A pass over the requirements it is about |
| A human mode change | A pass over every pending revision |
| Initialization | The first change, holding the settings and any seed |

**Change classes.** Editorial classification requires unchanged structure and independent confirmation of unchanged meaning before promotion. A revision that keeps the structure of the current one takes force with its review: as editorial where the review confirms the meaning, as a change of meaning otherwise.

| Class | Covers | Effect below |
|---|---|---|
| editorial | Typos, formatting and wording with unchanged meaning. A term's words count as wording, and so does the reason why a requirement is not realized yet | Tests, runs and reviews below stay current without re-derivation. Those that rest on a requirement whose use of a term's word appears or disappears are established again. |
| meaning | Any change of behaviour, kind or attributes, and every rewording whose review does not confirm the meaning | Children are re-derived. Evidence that rests on the requirement becomes unverified (M2). |
| relation | A changed parent or other relation of a requirement | The former and new endpoints and their dependents are affected. |
| addition | A new requirement | The requirement's parents gain an obligation. The requirement stays uncovered until its realization exists. |
| removal | A deleted requirement | Everything that still cites the requirement fails its checks until it is re-derived or removed. Obsolete descendants are proposed for removal. |

**Typical starts.** New projects start at intent with its terms, existing ones with import. Below the product requirements the model comes first, then the story map, then UX. In `ux`, mockups lead work on the product requirements and the story map. In `pm` and `ux`, product requirements and UX evolve together until they agree.

**Propagation.** A change affects the changed requirements, every requirement whose review rests on one of them (M2) and the other parents of their children, whose realization is judged again. A reason that is stated or withdrawn also affects every requirement it parks or frees. Where such a review leads to a revision of its requirement, that revision is a change in turn, so a change travels as far as it changes meaning. `reconciled` (M4) applies to each affected current or pending revision. Only Reconcile promotes. Resolution requires `ok` for every surviving affected revision and a current reading of all EARS requirements.

**Status.** Each evaluated revision has one status. The current revision sets the requirement's status.

| Status | Meaning |
|---|---|
| `ok` | Current evidence confirms that the revision agrees with its upstream and downstream, and no open contradiction names it. |
| `unverified` | The revision is pending, lacks coverage, needs current valid evidence or stands in an open contradiction. |
| `drift` | A dispute, a confirmed failure or a violation establishes disagreement. |

Attention entries track pending decisions separately from status.

**Resolution criteria**

| Concern | Invariant |
|---|---|
| Agreement | Resolution satisfies M4. UX holds interactions, domain invariants hold domain rules and system design holds system and API detail. |
| Conflict with code | Each decision that upholds a revision cites the current independent review and binds that review alone. A decision record about the requirement carries its point to later reviews (M4). Once that revision is current and has code, a code repair the decision names stays due after later agreement. A confirmed failure on accepted code remains decisive until its requirement changes meaning or accepted work changes what was run (M2). |
| Model rounds | Gaps and dissent share a limit per revision, three unless configured otherwise. The count resets on gap-free agreement and on a human decision on that revision. Dissent on changed inputs starts it again, while gaps count on, since every answer to a gap changes them. Unresolved cases go to a human at the limit. An alternative, or a reply to dissent that fails or times out, goes to a human at once. A failed response to a gap leaves the gap open and counts no round. |
| Contradictions | Readings are due whenever what the EARS requirements say, or a decision record about them, changes by more than an editorial revision, and the promotion of a revision already read changes neither. Each contradiction found goes to a human as one question, with its situation, such as “a booking of 100 is cancelled: pay back 100 or 50?”. The question stays open until the human rules or one of its requirements changes meaning. Meanwhile it holds no direct accept and rejects no work, while an upstream accept waits for it. A pending revision in it leaves the status of the current requirements as it is. Where the requirements above leave the point open, the ruling becomes a requirement there, typically an invariant of the domain tier, so that every later requirement answers to it. |

**One direction per resolution.** Upholding upstream is the default. Either other direction takes a direct human accept.

| Direction | Effect |
|---|---|
| Uphold upstream | An accepted submission repairs code, by a change to non-test code owned by the requirement, linked to it or exercised by its tests. A replacement revision repairs a downstream requirement. |
| Amend upstream | An upward proposal that captures the downstream behaviour is accepted. |
| Human-defined | The human edits the requirements concerned and accepts the edit. |

## M6. Human control

**Modes.** Intent is always human-decided, and with it every term.

| Mode | Lead | Human-decided tiers |
|---|---|---|
| `vibe` | solo builder | intent |
| `pm` | product | intent, product requirements, domain, story map, UX |
| `ux` | design | intent, UX, product requirements |
| `dev` | technology | intent, system design |
| `expert` | architect | every contract tier and system design |

`pm` is the default. A query for status reports the counts of components, of humans who have decided and of disputes, which inform a human's choice of a broader mode. A human mode change enters the trace and immediately re-evaluates pending approvals. Current revisions keep their authority.

**Approval paths.** In a human-decided tier, a human decides each new requirement. What follows from a change a human accepted takes force once an independent review agrees. Everything else an agent writes is a proposal.

| Origin | Becomes current through |
|---|---|
| Human edit | A direct accept. |
| Downward derivation of a new requirement in a tier that is not human-decided at promotion | A direct accept, or the accept of the parent it was derived from. |
| Any other new requirement an agent writes | A direct accept. |
| A rewrite or a removal, by downward derivation or agent-initiated proposal | A direct accept, or the accept of a change of meaning directly upstream of the requirement that no agreeing review of the replaced revision has met. |
| Upward proposal | A direct accept. Model agreement only proposes. |
| Import candidate | A direct accept, top-down (M8). |

An upstream accept applies only to a sole pending revision with an agreeing current independent review, consistent executable evidence and no open contradiction. Directly upstream of a requirement is what the replaced revision related to, what bound it and what its dependencies covered. In a tier that is not human-decided, what the rewrite newly relates to counts as well. No upstream accept covers a revision that states, changes or withdraws the reason why a requirement is not realized yet. It holds while the slice of its generation and its own sources differ only as evidence inputs may (M2) or by revisions of that generation taking force, and each requirement it relates to that the same generation also revised is current at that revision.

**Held conditions**

| Held while | Released by |
|---|---|
| The latest decision is `defer`. | A new decision on that revision. |
| The revision has a violation or introduces one elsewhere, including on a plan or accepted code. | Repair or replacement. A removal may leave dangling citations, which require repair. Each code and test artifact must still have exactly one owner. |
| Agent attribution or generation lineage is incomplete. | An attributed replacement. |
| Agent-authored design lacks current independent review or justification. | For downward design, an agreeing review with its justification. For proposals, review and the proposal reason. Persistent dissent on accepted downward design calls for rejection or a human edit or reviewed alternative, and its dispute offers rejection and deferral. |
| An import awaits an earlier tier, or a revision it used of a parent or of an earlier-tier requirement it depends on. | Top-down resolution (M8). |

A held direct accept stays visible with its reason and correction options. Approval establishes authority. Verification determines status.

| Decision | Pending revision | Dispute on current revision | Gap on current revision | Contradiction | Report |
|---|---|---|---|---|---|
| `accept` | Authorize promotion once nothing holds the revision. Accepting through its dispute entry also upholds it against that dispute | Uphold, citing current review | Judge children complete while the cited review remains latest | Rule that its requirements hold together, for as long as none of them changes meaning | Close |
| `reject` | Retire | Request replacement, retaining drift until replaced | Name requirements to derive or edit | Name at least one of its requirements to replace, and any requirement above that is to gain a child stating the ruling | Close |
| `defer` | Await another decision | Keep open | Keep open | Keep open | Keep open |

Each revision rejection names the requirements to revisit, and a deferral may. A requirement named to be replaced in a contradiction is in `drift` until its replacement is in force, or retires where it is still pending, and the repair and the new child both answer to the ruling. Ruling on a contradiction leaves the approval of its pending revisions to their own decisions. An accept through a dispute names what to repair: the requirement itself for its code, other requirements to revisit, or nothing, which overrules the dissent. Deferrals resurface in passes affecting their targets or cited requirements. Invalid decisions, repeated entries, and, apart from rulings on contradictions, repeated targets or competing accepts for one requirement invalidate the batch. The latest eligible direct accept wins per requirement. The held conditions apply again after each promotion. A human can overrule upstream approval by accepting an edit or replacement.

**Attention.** A query for attention returns every open attention entry as the attention view shows it, every pending and held revision, every unsubmitted change, and the digest. Unattended agents report unresolved problems.

**Review walk.** An agent presents one entry at a time by descending impact, with a recommendation and, for genuine ambiguity, up to two alternative revisions. Promotion retires competing revisions. Each answer includes the human's reason. The walk resumes after reconciliation and ends with a recommendation once all covered entries close.

## M7. Delegation and code

The product owner orders the plan. VibeLoom generates the contract and system design. Delegated work returns through submissions and problem reports.

**Handoff obligations**

| Part | Content |
|---|---|
| Precondition | The governing revisions it names are current. |
| Slice | The task's slice (M2), which keeps the handoff current. |
| Pack | The task's pack (M2). |
| Goal | The outcome, with the reasons behind it. |
| Write scope | The code and tests owned by components in the slice, including their signature declarations. The work changes files, authorship, declarations and tests on these paths alone. Its links name requirements of the slice or its near requirements (M2). |
| Completion criteria | The EARS requirements among the governing requirements, the requirements that realize them and the requirements those depend on. A hot-fix has the EARS requirements whose tests or links it changes. The work also runs again, as it stands, every accepted test that runs on the code it changes, and it changes the tests and links of no other EARS requirement. |
| Invariants | M4 obligations including signature equality, independent test authorship and explicit test and code contract links. |
| Result | A submission. |

**Reported evidence.** VibeLoom trusts developers and product owners to report work origin, complete changes, artifact roles, versions, authorship, test inventory, the requirements each test names, exercised code, execution and build observations. It checks the reports against the contract, scope, accepted code and each other after delivery.

**Code.** Early signature declarations enable parallel test writing by an independent family.

**Submissions.** Runs name their runner, revisions and artifacts. Submissions carry plan changes. While the latest attempt awaits evidence, a supplement adds observations and unknown author names to it, and the same work gets a full evaluation again. Rejected work is replaced under a fresh handoff or as a new hot-fix. Delegated work isolates rejected output.

## M8. Records

**Traces.** The append-only history reconstructs the author, sources and generation of each agent-written revision, the decision that accepted each human edit, and every revision's approval and verification. Each pass records scope, checks performed, findings, reviews, readings with their translations, decisions, requests and responses, attention, statuses, model rounds and cost. Standalone requirement checks and queries are read-only.

| Decision record property | Invariant |
|---|---|
| Scope | Product for any contract tier, architecture for system design. A record about no requirement is a process decision, kept as a product decision record. |
| Content | Context, decision and consequences, as free prose that stays unchecked like all provenance. Human decisions link to their rationale. Every justified design promotion links its exact revision to an architecture record. The record written with such a promotion is provenance of that promotion: packs show it, and no slice or evidence input holds it. |
| Authorship | Humans append and supersede records. An agent gives its rationale with its proposal, and the justification of a design promotion is recorded with that promotion. |
| Currency | Records accumulate. A later record may supersede one. All others remain accepted. A record that breaks an invariant is shown to a human until a later record supersedes it. |

**Import.** An import drafts one tier at a time on that tier's pack, with the earlier candidates it builds on among its governing requirements. A scan retains its scope even with zero candidates. Each candidate shows confidence, evidence and uncertainty. Promotion requires direct acceptance, resolution of the import candidates at earlier tiers and the exact revisions used of its parents and of the earlier-tier requirements it depends on, allowing editorial changes. A change of one of these calls for a fresh candidate.
