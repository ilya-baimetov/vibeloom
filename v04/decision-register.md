# VibeLoom v04 decision register

This register is the human-only companion to the canon (D31); agents never load it. The canon is three files in dependency order, `codæ.md`, `vibeloom-methodology.md` and `vibeloom-implementation.md` (D45). It holds the decision ledger and where each decision is used, the decisions to confirm from the first-principles pass (§7), the codæ reconciliation to confirm (§9), the proposed items and open questions tagged in `vibeloom-methodology.md` and `vibeloom-implementation.md`, the source verification, everything removed from or moved out of the canon (§5), and the claims under test (§6).

## 1. Decision ledger (D1–D53)

The entries are verbatim from Ilya's v04 decision ledger (2026-12-14/15 unless marked). Where two items conflict, the later one wins. Supersessions:
- D12 is superseded in part by D13.
- D17 supersedes the earlier rule "bring every disagreement to the human".
- D28 supersedes P24's downward-approval clause.
- D29 closes O11.
- D30 governs canon size.
- D31 amends D29's wording: status `check` is now `unverified`.
- D32 accepts 29 proposed items; P30 stays proposed.
- D37 governs how agent-facing canon text is written.
- D38 restores decision records as provenance.
- D39 settles §7 (all rows accepted; rows 6, 19 and 20 changed).
- D40 reads D3 as an unverified assumption and removes the M2 size sentence that D39 restored.
- D41 adds four v03 concepts that never reached v04 and records three as deliberate v04 cuts.
- D42 supersedes D41's three deliberate cuts and §7 rows 4, 6 (tokens and wall time only), 10, 15 and 16: every v03 concept is in v04 (§8).
- D43 supersedes D41's "first explicit review is final" for editorial classification (the latest review before promotion decides) and makes work IDs single-use except for evidence follow-ups.
- D45 amends D42's layering rule from "the methodology names no other document" to "no file names anything downstream of it", and supersedes §8's retirement of templates as a canon part: rule text is derived from the canon and kept outside it.
- D46 separates what a task reads (pack) from what keeps it current (slice). Narrowing the basis at dependencies was tried and reverted.
- D47 is a definitions pass over the three canon files. It changes names and where a definition lives, and one line of engine logic (I8 `admissible`). Where an earlier entry names a renamed term, read the D47 name: contract graph is graph, validation runner is runner, `rules(task,tiers)` is `method_text(task,tiers)`, the evidence trust boundary is reported evidence.
- D48 completes D47's change to `admissible`: a generation's recorded inputs cover what its revisions relate to, and an upstream accept requires the trigger to stay a parent. `item.layer` and `layer(i,g)` are `container_layer`.
- D49 replaces D48's recorded inputs. A generation records the task's slice again, each revision records the basis of what it relates to as its `sources`, and an upstream accept compares both. A round has one root, whose current review dissents.
- D50 is a one-iteration exception to "codex for final review only" (D48): Codex writes an alternative to the engine sections, Claude reviews it. It changed no canon file until Ilya chose on 2026-12-18 to put the merged text in place of the implementation before his hand review.
- D51 rules on the questions D50 left open. It narrows what counts as a relevant decision record (M2, M4): the record a promotion writes is provenance alone. It makes 14 of Codex's 21 concept cuts binding for the build and changes no canon text for them.
- D52 adds a seventh runner family, `mutation` (M2, I3), and no engine logic. It records two gaps as build items and settles that the first gets no rule of its own.
- D53 rules on R10 and puts into the canon text the cuts that D51 made binding for the build. Where an earlier entry says a cut is "binding for the build" with no change of text, read D53 for whether the text now has it.

Identity
- D1 VibeLoom is a persistent, tiered contract plus drift detection plus reconciliation that keeps specs and code consistent across the whole lifecycle. Novelty = MAINTAINING consistency (specs usually are one-off snapshots nobody reads); upper-tier specs act as evals and the source of tests and stay the source of truth. Long-term vision: specs as input to "dark factory" coding. EARS is not the novelty.
- D2 Lineage: openly inspired by Meyer's Design by Contract; "DbC discipline one level up, between spec tiers and AI code". A tier's contract = explicit obligations between it and what derives from it, each with a check and a block on violation. Deferring a reconcile is a recorded human decision, never the default (a check that can be switched off silently loses trust).
- D3 Assumption (design constraint, not empirical claim): the contract must be at least 10x smaller than the code, counted in items. Rationale: agents keep improving at implementing from spec; specs exist to lower cognitive load; people think in PATTERNS. Measure the actual ratio (contract:code item ratio) as a tracked metric.
- D4 Patterns: nobody starts from zero. Intent is stated as exemplars with contrasts plus deltas plus mockups ("an IDE more like Orca than Cursor, plus features a, b, c, plus a couple of mock screens"). At intent time the agent unpacks the exemplar into a short, human-approved list of differentiating traits plus scenarios; that list is the contract, the exemplar is provenance only (exemplars drift and can't be checked).

Three layers (D5, decided)
- CONTRACT (human-approved): intent -> PRD (functional requirements, NFRs and constraints such as integrations, data residency, stack mandates; all in EARS) -> USM (user story map: epics and stories) -> domain model (aggregates/entities with EARS invariants).
- SYSTEM DESIGN (C4 model levels C1-C3: context, containers, components): agent-declared, cross-model reviewed, checked bidirectionally against PRD and domain model, stability-gated (architecture changes need a justification and escalate to the human unless trivial). C1 is a view of requirements expressed in the PRD, not a requirement itself.
- CODE: C4 level 4 (code structure / signatures) plus the actual code. C4-L4 is code, not contract, outside the 10x budget, but OBLIGATORY: the coding agent's first step is to DECLARE the C4-L4 view (signatures), which is validated against the domain model; then it fills in code; tests can be generated in parallel against the signatures. After the fill, signatures are re-extracted and must match the declaration (declared = design step, extracted = verification). Nothing deeper than C4-L4 is governed.
- D6 PLAN is not a tier of the contract: it is a derived, linearized view of the USM ("what are we doing next"). The USM is the WBS (what); the plan is order. Plan items cite contract IDs and restate no requirements.
- D7 Role mapping (BMad-style ROLES, not agents): intent and earlier = business analyst (+PM); contract = PM; plan = PO; system design = architect; code = developer. Independent reviewer/QA = a different model family [PROPOSED]. UX designer placement [OPEN] (are mockups contract evidence?).

Requirements notation
- D8 EARS statements at every tier, down to domain and system (Ilya leans EARS-only, no separate Gherkin layer). [PROPOSED] tier-scoped EARS subject: the <system> slot must name an entity that exists at that tier (product tier: "the system" or an actor; domain tier: an aggregate/entity; system tier: a component ID; deployment tier: an environment). A lower-tier item derives from and refines a parent item (same rule, assigned owner), never restates it.
- D9 Leak check: each tier adds detail but must not contain detail that belongs to a lower tier; leaks are detectable, are flagged, and hurt reconciliation and agent creativity. With D8 the check is partly mechanical (subject names an entity not at this tier = leak). A deployment tier is allowed.
- D10 Tests derive from EARS items, each test tagged with its EARS ID. Per-tier test kind [PROPOSED]: product -> e2e/acceptance; domain -> property-based tests on pure domain code (Ilya: domain-level tests "very useful but never specified in real life"); system -> integration; deployment -> infra checks. Route each item to property-based or example-based tests; flag items that can't be tested. Coverage checks: >=1 test per item, a negative test for every "If ... then" item. Tests generated immediately, not "once the design stabilizes". EARS->test is NOT mechanical end to end: skeleton yes, instance selection/oracle/binding are hard (evidence: Google study arXiv 2608.17177, spec-driven test generation found 63.2% vs 53.4% of 90 bugs at k=5).
- D11 Behavioral tests derived from specs act as evals above the agent's level; per-step TDD by agents is not the mechanism.

Generation, delegation, enforcement
- D12 VibeLoom's `generate` reaches down to and including code (it runs inside an agent anyway). SUPERSEDED IN PART by D13: VibeLoom generates the contract tiers and system design, and DELEGATES code generation, test writing and planning to BMad (or the host agent), loaded with the relevant contract slice. VibeLoom builds no planner, dispatcher, test writer, or subagent/wave machinery.
- D13 (07:26Z) BMad does code gen, testing and planning. VibeLoom owns the contract and the CHECKS: every EARS item has tests, tests run and pass, untraced code (code no requirement exercises) is flagged, model-family independence holds.
- D14 ENFORCEMENT (07:27Z): after the fact. VibeLoom checks delegated output and REJECTS output that breaks its rules (no C4-L4 signatures declared first, tests written by the same model family as the code, tests without EARS IDs). Prompt injection of the rules is best effort only. Compatible with a future module model.
- D15 Roadmap: v04 is STANDALONE (not a BMad module), a pre-release learning iteration; Ilya is its only user; he dogfoods it 4-6 weeks keeping 3 logs (friction, radical ideas, where BMad helps/hurts). v05 = clean break again, first public release, a BMad module (and Ilya also wants an OpenSpec module). [PROPOSED] architecture: core (contract stack + checks) independent of host; host ports (plan, build, test, events, IDs) with thin adapters; v04 ships one adapter (BMad/host agent). [OPEN] pin v04 to the BMad release available on Dec 21.

Reconciliation and human-in-the-loop
- D16 When spec and code disagree, the default presumption is that the code implemented the spec wrongly (semantic code review against spec). But the spec may be ambiguous or wrong, so VibeLoom never silently auto-resolves in the spec's favor.
- D17 (supersedes "bring every disagreement to the human") Multi-model loop: e.g. Opus writes requirements, Astra writes code (Astra = Codex default model gpt-6.3-astra), Neon finds inconsistencies (or Astra and Opus cross-review). Models auto-reconcile what they can; if they don't agree within ~3 iterations, escalate to the human. HITL only for unresolved inconsistencies; the human does not review every artifact. "HITL only on unresolved" is itself a claim to be measured (escalation rate, quality of auto-resolved items, agreed-but-wrong rate).
- D18 Agreement is not correctness (Wei et al. arXiv 2612.05742: cross-family error correlation 0.36-0.62; debate raises it). Rule: executable EARS-derived tests decide wherever possible; model agreement covers only what can't be executed; debate rounds stay short (~3, then human).
- D19 Review placement [PROPOSED, from Lance Martin "Unhobbling agent harnesses", claude.dev, 8 Dec 2026]: semantic review at approval gates and at end of build, not per step (per-step reviewer: +89% cost, no accuracy gain); independence != forced delegation; give agents goals + completion criteria (EARS fits) not steps; give unattended agents a report-problem tool that feeds the human attention queue.
- D20 Reconciliation is bidirectional: changes can enter at any tier (intent, PRD, USM, domain, system, code hot-fix); VibeLoom propagates down by derivation and up by reconciliation; status per item; drift = an item whose upstream or downstream no longer agrees.

Code tier binding
- D21 Rust is the REFERENCE binding for the code tier. EARS -> DbC via the `contracts` crate (v0.6.11, stable: requires/ensures with old(), invariant; debug_/test_ variants; trailing message string carries the EARS ID). [PROPOSED] mapping: ubiquitous rule on an aggregate -> #[invariant]; "When X" -> #[ensures] on the method handling X, bound via the C4-L4 signatures; "While Z" -> implication in ensures/invariant; "If X then Y" -> postcondition on the Err path (NOT #[requires], because an If-item obliges the system to handle it); "Where F" -> #[cfg(feature)]; timing, sequence, cross-component, UX and NFR items -> tests or monitors, no contract. Contracts never switched off in CI. Contracts serve as oracle for property-based tests (Meyer et al. 2009 "Programs that test themselves"). Kani and Verus are optional stronger rungs; proof is future work. core::contracts is nightly-only, no invariants.
- D22 Ladder principle [PROPOSED]: push each EARS item as high as possible: compiler/type -> contract -> test -> monitor; report share of items per rung per binding. Well-designed languages that make code fight the compiler act as an additional validation mechanism (Ilya).
- D23 Bindings list: Rust (reference), Python (pragmatic, icontract + Hypothesis/CrossHair), Eiffel, Haskell (LiquidHaskell + QuickCheck), Scala, Dafny. v04 uses whatever exists today; [PROPOSED] only Rust is built in v04, the rest are documented mapping tables. A dedicated `ears` Rust crate (proc macro expanding to contracts and registering EARS IDs at compile time) is FUTURE WORK. Rejected: C# Code Contracts (deprecated), C++26 contracts (no invariants, ignorable semantics); TS/Go/Kotlin = tests only.
- D24 Small models: "cheap small models can do the code tier given VibeLoom specs" is a RESEARCH QUESTION; target = local open-weights model on Ilya's M1 Max 32 GB (Qwen3-Coder-30B-A3B primary, Devstral Small 2 24B). EARS-derived tests act as the verifier for best-of-k sampling.

Identifiers
- D25 [from v04/BMad discussion] Stable IDs, never handles as keys. VibeLoom mints its own IDs where hosts have none (system topology; domain and UX IDs are proposed upstream to BMad later). Every EARS item, test and C4-L4 element is addressable by ID; derivation links (derives_from) tracked so consistency can be checked. Exact ID grammar [OPEN, propose one].

Observability and experiment logging (needed for VERIFAI 2027 paper, Stage 1 due 15 Jan 2027)
- D26 After every change, the engine logs: per-item statuses, which verification rung caught each issue (decidable / mechanical / heuristic), reconcile direction (up/down), escalations and rounds to agreement, agreed-but-wrong cases, tokens, wall time. Tests carry EARS IDs. Logs are machine-readable (JSON/JSONL). The January experiment replays a scripted stream of 15-20 changes on the RealWorld/Conduit spec across entry tiers.
- D27 UX: Ilya wants a workbench (tier panels, USM, domain model, attention queue). [PROPOSED] the engine exposes a JSON query API (attention queue, graph cut); generated HTML views and VS Code/Orca shells are downstream, not v04 core.

Out of scope for v04 [PROPOSED]: DDD context maps, compliance, slices, migration from v0.3, any site work.

Simplification (Ilya, 2026-12-15)
- D28 (Ilya, 18:43Z; supersedes P24's downward-approval clause) Downward re-derived contract items are AUTO-ACCEPTED when: (a) the upstream change was human-approved, (b) an independent reviewer model agrees (cross-model review; different family where available), and (c) no current executable evidence contradicts them. Ilya's approval of the upstream edit covers its derived changes. Accepted items are listed in a DIGEST he can veto; a veto is a reject decision against an already-current revision and starts a new pass with a redirect. Disagreement goes to the bounded loop and escalates per D17. Upward changes to an approved contract item still need explicit approval (O2 unchanged).
- D29 (Ilya, 18:45-18:46Z) Simplify. Item status vocabulary is exactly 3 states: `ok` / `check` / `drift`. `check` = no current evidence confirms agreement (new item, or a dependency changed). Whether an item is new or stale is read from its history, not its status. This answers O11 (close it).
- D30 (Ilya, 18:47Z; design principle) "Small set of rules/artifacts/states and smaller canon are the key for reliable processing by the agents." Canon size and the number of rules, artifacts and states are first-class constraints. Every rule, state, record and section must justify its existence; when in doubt, cut or merge. Simplification is an acceptance criterion for every step: total canon size goes down, and the number of named rules, checks, records and enum values goes down. Every cut is recorded in the register ("removed/moved" list with reason) so nothing is lost silently.

Trim (Ilya, 2026-12-15)
- D31 (Ilya, 20:58Z; approves items 2–7 of the coordinator's seven-item trim list, recorded from the coordinator's brief and its amendments A and B) Trim pass:
  1. Split by kind. The methodology (what; host-independent; holds every named rule) and the implementation (how; the v04 engine) are both agent-loadable canon. Human-only content (claims under test, roadmap, bindings list, references and supporting evidence) lives in this register, which agents never load. `(Dn)` tags are stripped from both canon files, and the table below traces them in reverse. `[OPEN On]` tags stay.
  2. `status-log` becomes an engine invariant with unit tests, so item status becomes an engine guarantee rather than a named rule.
  3. Queue entries are persisted once, in the change log.
  4. Nine closed ID prefixes: INT-TRT, PRD-REQ, USM-STR, DOM-ENT, DOM-INV, SYS-CMP, SYS-REQ, L4-SIG, TST-CAS. A prefix distinction exists only where a check uses it; finer kinds go into an optional `kind` field.
  5. JAN3 keeps downward auto-accept and digest logging; digest veto, redirect on veto and superseded-veto refusal are LATER.
  6. Item status `check` is renamed `unverified` (amends D29's wording).
  Item 1 of the list (accept the live P items and strip `[PROPOSED]` tags) is pending.

- D32 (Ilya, 21:48:56Z, "Accept all 29" on the coordinator's P-card) The 29 live proposals P1–P11, P13–P17, P19, P21–P23, P25–P29 and P31–P34 are accepted. Their `[PROPOSED]` tags are stripped from the canon and the sentences read as decided. P30 (January provenance) stays proposed, parked in §6. Accepting P29 closes O6.

- D33 (Ilya, 21:50Z; canon style rule, verbatim) "do not be shy of using pseudo-code syntax for logic and variable names syntax $() or ${} or whatever is the common convention - if it makes the canon easier to process". Applied with one convention each: logic goes in fenced `pseudo` blocks in Python-like syntax with dotted field paths that match the record schemas; a block replaces the prose or table it encodes and never sits beside it. Amended (21:52Z, the coordinator, after Ilya pointed at BMad's `{project-root}`, `{output_folder}`, `{skill-root}`): every parameter, variable and placeholder in canon prose and future skill bodies is `{snake_case}`, reusing BMad names verbatim where they exist; entities are cited by ID in backticks and fields by dotted path; the I13 EBNF keeps its own notation; host substitution tokens (`$ARGUMENTS`, `${CLAUDE_*}`, `{{args}}`, `$()`) appear only in per-host skill wrappers.

- D34 (Ilya, 21:54:17Z, "ok" to the coordinator's open-question table) Decides the open questions: O1 mockups are provenance attached to intent, not contract items, and v04 has no UX tier; O2 model agreement on an upward change only proposes, and the human always decides; O4 a domain item may also derive from PRD items; O5 an architecture change is trivial iff it adds, removes or changes no SYS-CMP, no interaction and no SYS-REQ, otherwise it escalates (decidable); O7 moves out of the core to the build stage (§6); O8 host-native IDs are aliases stored on the item, and VibeLoom IDs are the keys; O9 untraced is counted per public C4-L4 signature; O10 missing host evidence for order or family stays `incomplete`; O12 a later human correction (a veto, or an upward fix touching the same item) labels an auto-resolution wrong, otherwise it stays unlabelled; O13 v04.0 needs only the attention-queue query; O14 no heuristic check blocks. O3 stays LATER.

- D35 (Ilya, 21:55:31Z, verbatim) "actually, ux tier needs to be in v04". Overrides D34's O1 answer. Applied with the coordinator's recommended design (placement being confirmed by Ilya on a card): UX is a CONTRACT tier, human-approved, refining USM stories alongside the domain tier (intent → PRD → USM → domain and UX); UX items derive from USM stories and optionally PRD items; prefixes `UX-SCR` (screen, structural) and `UX-REQ` (EARS interaction rule), so the EARS prefixes are PRD-REQ, UX-REQ, DOM-INV and SYS-REQ; the UX subject is a `UX-SCR` screen or an actor acting on one; UX items hold no domain rules and no system or API detail (`tier-scope`); mockups are optional, unchecked provenance on `UX-SCR`; UX tests are UI end-to-end tests under `TST-CAS`; `realizes` may target `UX-SCR`; UX items count in the contract numerator; the UX designer is a contract role beside the PM.

- D36 (Ilya, 21:57:49Z, verbatim) "perhaps implementation file should explain the overall logic, but there also should be adapters for bmad and openspec that explain how vibeloom integrates and how it maps to host IDs and other entities/objects". Applied: the implementation is host-neutral and ends at the two ports; I1 holds an adapter contract, (a)–(g), in the D33 style; per-host docs `v04/adapter-bmad.md` and `v04/adapter-openspec.md` (pattern `adapter-{host}.md`) are canon but not core, named and not yet written. Naming (Ilya, 21:59:10Z, verbatim): "no need to create folders w/o necessity. `adapter-bmad` and `adapter-openspec` are perfectly self-explaining". This adds to D30: no folders without necessity.

- D37 (Ilya, 22:42Z and 22:44Z; canon writing rule, verbatim) "an agent cannot guess the file format. but giving agents excessively detailed instructions (do 1, then 2 then 3) and especially especially counter-instructions (don't do 4 and 5) have proved to be increasingly redundant and in many cases harmful to the quality of the end result". Boundary (22:44Z, verbatim): "agree. when the logic is the logic of vibeloom itself (not the logic of agent interpreting the rules), it should be explicitly spelled out. that WILL actually help the agent". Applied: agent-facing text states goals, invariants, completion criteria and formats, phrased positively; each counter-instruction became a positive invariant or an engine check; ordered procedures became gates. VibeLoom's own logic (status, check predicates, verdict, approval, reconcile, veto) is complete `pseudo`. Measured result: zero negative phrasings outside code in both canon files.

- D38 (Ilya, 23:19Z, verbatim) "well at least ADR and PDR should be part of provenance - whey did they go ?" and (23:21Z) "ok" to folding IDR and UDR into PDR. Decision records were never in v04: the D1–D27 brief omitted them, and no pass cut them (v03 had IDR, PDR, UDR and ADR). Applied: one file `spec/decisions.md`, append-only; `PDR-{nnn}` records a decision on any contract tier, `ADR-{nnn}` one on system design; each record has `about` (item IDs, required), optional `supersedes` and context, decision, consequences; status `accepted`/`superseded` is derived from later `supersedes` citations; no `kind` field. Provenance: content is unchecked, `graph` checks the references. No promotion gate: the design justification stays the review note or proposal reason, and the engine may pre-fill an ADR or PDR from it.

- D39 (Ilya, 2026-12-16; verbatim) 00:23:29Z "accept all with your changes", then 00:23:59Z "yes, option 1". Supersedes his 00:22Z "ok, i approve all row, go ahead". The changes he accepted were proposed by the coordinator on a card; their content below is as the coordinator relayed it, and rows 6, 19 and 20 are flagged for his hand review. All 25 rows of §7 are accepted, with these changes: (row 6) the telemetry cut stands, and the 10x constraint returns as one goal sentence in M2, with no check and no logging; (row 19) the veto is removed: to overrule a revision made current under an upstream accept, the human edits it or accepts a replacement from `generate`; `reject` on a dispute entry closes the entry and requests a replacement, and the item stays `drift` until a newer revision is current; `query attention` gains a read-only digest since `{since_change_id}`; (row 20) the first generation of a contract tier (intent, PRD, USM, domain, UX: an item created while its tier is empty) needs a direct `accept`, while system design's first generation still promotes under an upstream accept after an agreeing review; (row 24) the code matches the row; (row 18) wording corrected; the M1 sentence on which block evaluates which rule is reworded; a clarity pass rewrites telegraphic prose in the implementation. The KB size target is dropped; D30 still applies (coordinator, 00:33Z).

- D40 (Ilya, 2026-12-16 01:08Z, verbatim) "the 10x is not a rule it's an observation or rather an unverified assumption - should have no effect on how the canon is constructed. it's an axiom/assumption, not a theorem or a constraint or a goal". Applied: the M2 size sentence that D39 restored (row 6) is removed, so the canon carries no size rule, goal or count. D3 is read as an unverified assumption and appears only in §6 as a claim under test. Supersedes D3's "design constraint" wording and D39's row-6 change.

- D41 (Ilya, 2026-12-16 03:21:56Z, verbatim) "go", to the coordinator's v03 sweep. The sweep compared 34 v03 concepts with v04: 26 were kept, merged or cut by a recorded decision, and 8 had never entered v04 because the D1–D27 brief omitted them. Applied: (D) item removal: deleting an item's section is a human edit that becomes a pending removal, and an accepted removal takes the item out of the graph while its ID stays reserved; (E) editorial edits: a review may record `same_meaning`, and an editorial revision keeps the tests, runs and reviews below it current; (F) the `accepted` PDR and ADR records about items in scope go into every `generate` call and handoff; (H) the review walk from v03's interactive loop, as an M5 goal. Recorded as deliberate v04 cuts (§5): (A) modes, (B) ubiquitous language, bounded contexts and container layers, (G) brownfield import. (C) v03's `uncovered` status stays covered by EARS test coverage and `review`.

- D42 (Ilya, 2026-12-16 09:18:06Z, verbatim) "unfortunately both methodology and implementation are poor qulity. please make sure that 1. all v03 concepts made it to v04 2. v04 is not leaky. for example even a cursory glance reveals that methodology mentions other documents (it should not, other documents may mention it, but not the vice versa). it also uses prefixes - it should only use concepts/entities by name. the prefixes are a matter of implementation. implementation doc mentions adapters - again, it should not. adapters should be transparent to it. do an adversarial review of these types of issues. pay special attention to * structured definitions * no references to downstream documents/concepts * no leaky abstractions then commit and push." Then (09:18:45Z) "do review/revise loop 3 times" and (09:19:31Z) "or until there are no more issues. if at the end of the 3rd round there are still issues. create a report and commit and push regardless". Applied (archive: `v04/archive/2026-12-16-pre-d42/`):
  - Dependency direction is one-way: the methodology names no other document, no ID prefix, file, port, engine function or language; the implementation cites the methodology and never adapters. Adapters map hosts onto the implementation's ports and records.
  - Every v03 concept has a v04 home (§8). This restores modes (as tier ownership; `pm` is the default and equals the D39 row 20 behaviour), the full v03 kind vocabulary as item kinds (ubiquitous-language terms, bounded contexts, aggregates, value objects, objectives, key results, metrics, flows, acceptance criteria, milestones, external systems, trust boundaries, containers with layers, interfaces, component ownership and dependencies), `uncovered` as a realization part of `coverage`, change classes, brownfield import with confidence, validation runners, write scope, roles, principles and fit, the verification ladder, process decision records, schema versions and pass cost.
  - Prefixes become one per tier (`INT`, `PRD`, `USM`, `DOM`, `UX`, `SYS`) with a required, closed `kind` field; the nine D31 prefixes and the `TST-CAS`/`L4-SIG` cut stay superseded.
  - Structured definitions: the methodology defines each concept once in M2 tables; the implementation defines every record in I3 and every non-pseudo function in the I5 glossary.
  - Engine changes beyond the vocabulary: spec passes now log `graph`, `ears-form` and realization findings (`item_findings`); submissions carry `tests[]` explicitly instead of host-specific accessors; a submission's code paths must have an owner and stay inside its handoff's write scope; `first_generation` follows the mode.
  - Review loop (2026-12-16): three adversarial Codex rounds (Gemini unavailable), each followed by a revision; the third review still found major issues, so the open items are reported in `v04/archive/2026-12-16-d42-review-report.md`. The loop added revision origin, exact sources, digests and lifecycle; projected graphs; typed findings, requests and attention entries; engine-computed changed artifacts; validated run evidence; per-component declarations; and dispositions for every v03 concept (§8).
- D43 (Ilya, 2026-12-16 17:36:29Z, verbatim) "let codex fix all the issues using Astra 6.3 / Extra High and you review the fixes". Applied: Codex (gpt-6.3-astra, reasoning effort xhigh) fixed the open D42 items in four rounds (b91686b, a7e2c0e, 7ab6a4b, f36db50), each reviewed by the ideation thread; fix log `v04/archive/2026-12-16-d43-fix-log.md`, report `v04/archive/2026-12-16-d43-review-report.md`. No ledger decision changed. Behaviour that differs from the D42 canon:
  - The evidence trust boundary is stated (M2, I1): VibeLoom trusts the host's reports and checks them against each other after delivery (D14).
  - A pass ends with each affected revision `ok`, awaiting a human, awaiting requested evidence, or approved and awaiting the next Reconcile; propagation reaches dependents and one hop up, not the whole graph.
  - Completeness is a review `gap`, separate from dissent; gaps and dissent share a per-revision round limit that resets on a human decision or a new review basis; a persistent gap reaches a human as a `gap` attention entry.
  - Work IDs are single-use except for a follow-up that resubmits unchanged work to answer an evidence request; a stale slice blocks.
  - Story coverage requires the single valid plan to cite the story, its epic or its flow; plan edits leave handoffs and evidence current.
  - After round 4 (Ilya "ok", 18:52Z): a decision made through a dispute or gap entry cites the latest review for pending revisions too (C4-01), and model rounds run in every pass type, Reconcile included. Each upheld dissent yields one code-repair request, whether ruled on while pending or current, and only for an item with code paths; only acceptance through the dispute entry upholds (Codex checks of f4d12ab and 4b17d6b).
- D44 (Ilya, 2026-12-16 19:56Z, card "When you accept a disputed item, should you name what gets repaired?" → "Yes, accept names what to repair"). An accept through a dispute entry names what to repair through its redirect list: the item's own ID requests its code repair (when it has code), other IDs are revisited, an empty list overrules the dissent. Applied in M5, M6, I3 `decisions`, I9 `valid`, `decide`, `continue_work`. Also from the C5 round (Ilya card 19:37Z "One more Codex fix round"): confirmed failures carry their own request identity, request dedup uses `same()`, and only non-test code discharges a code repair.
- D45 (Ilya, 2026-12-17). 05:49:32Z, verbatim: "i think it was my mistake to exclude codæ file from the canon. presumably, methodology should be generated with codæ in mind not vice versa." 09:17:32Z, verbatim: "yes, go ahead. you can even rewrite all 3 files. the 4th part of the canon used to be templates, but just as adapters of all sorts i think they should be outside of canon". Applied: the canon is three files in dependency order, `codæ.md` (why: the contract, the principles, the ladder), the methodology (what) and the implementation (how). Each file may cite the files above it and names nothing below it. Templates and adapters sit outside the canon: rule text per task and tier is derived from the canon (I6 `rules`), and adapters stay transparent to it. `codæ.md` is a new, tool-neutral page reconciled upward to D1–D44, not the v0.3 manifesto, which stays outside the canon at `v03/codæ-manifesto.html`; §9 lists every difference for Ilya to confirm. M1 cites codæ and maps each principle to the sections that apply it. The methodology was not regenerated.
- D46 (Ilya, 2026-12-17 09:17:32Z "yes, go ahead", on proposals 1–3 of the context-minimization memo of 05:21Z and the canon-slicing answer of 05:58Z). Applied: (1) a task reads a pack and stays current by its slice. The pack holds the rules for the task and tier, the items every task of that tier reads, each target's parents, children, dependencies, binders and siblings at the task's tier, their decision records, and the targets with any revision they replace; a review's pack adds its basis and a handoff's its completion criteria. (3) Rule text travels in the pack, so no agent loads the canon. Memo proposal 4 (byte-stable order) is in the pack format; 5–9 are not applied. NOT applied: (2) stopping a basis at a dependency's interfaces. The first attempt (1faa8ec) made `basis` non-idempotent, and a Codex check (gpt-6.3-astra, xhigh, read-only) found seven major faults in its consumers (`scope`, `applicable`, `applies`, `submission_findings`, `admissible`, `walk`); it was reverted, so basis, slice, propagation, write scope and completion criteria are as in D44. A handoff therefore still covers the components it depends on, and its pack carries their requirements. Narrowing that needs executable fixtures. Two Codex rounds on the pack (9 and 8 findings) are fixed; a third check verified the staleness revert and the layering. Two gaps that predate D46 stay open: a changed `depends on` edge does not make its former and new endpoints affected (M5 change class "relation" against I6 `walk`), and how an agent repairs a decision record through generation is unspecified.
- D47 (Ilya, 2026-12-17). 09:54:25Z, verbatim: "do an adversarial review/revise of the entire canon (3 files) - by yourself, 3 rounds or until no more issues - for these types of issues. pay special attention to structured definitions, minimal number of concepts/entities, no references to downstream documents/concepts, no leaky abstractions. then commit and push." 10:11:33Z: "actually do as many rounds as needed until all issues are resolved. reviews are multi-angle/multi-lense - right?" 10:12:49Z: "then when all issues are resolved on your part, run it through codex with the same lenses and report here with the analysis of its findings". Eight rounds by Claude alone through ten lenses (definition, concept count, layering, abstraction level, conformance, cold read, traceability, duplication, mechanical, style), with 67, 23, 3, 4, 8, 2, 3 and 0 revisions, counting one per changed definition, row or statement. Report: `v04/archive/2026-12-17-d47-review-report.md`.
  - `codæ.md`: §2 is one table of ten terms (contract, item, graph, obligation, check, tier, governed work, drift, mend, reconcile). The property table (tiered, authoritative, durable, whole-system) is folded into the Tier and Governed work rows and the "Live contract" and "Traces inform, decisions change" principles. §4 defines the ladder and states rung promotion with the defined rungs only. No claim was removed.
  - Methodology: M2 says codæ terms keep their meaning. "Contract graph" is "graph". The Layer row reads system design as governed work that is held as items (§9 row 4, to confirm). New rows: Task, which defines governing items, and a revision-origin table. Pack is a table of six parts that matches I6 `pack_for`, which closes the four findings left by the last Codex check of D46. Folded into other rows or sections: Entry tier, Change class, Attention view, Evidence trust boundary (now M7 "Reported evidence"), Bound language, Operation, Revision origin. "Validation runner" is "runner". Terms that were used without a definition are defined in place (promotion, direct and upstream accept, dissent, gap, confirmed failure, accepted code, governed code, hot-fix, artifact, held condition, resolution) or removed (structural violation, governed surface, work ID, approval guard, candidate, exemption, baseline). `verified` now names the review and the realization that its checks already evaluate. Verdicts and entry routes are tables. Bare "layer" for a container layer is gone. A generation's revisions relate only to items in its pack or slice.
  - Implementation: `rules(task,tiers)` and `# Rules` are `method_text(task,tiers)` and `# Method`, so "rule" means only an M4 rule. The method text now carries the definitions of the terms it uses, the shape of the task's result and of a problem report, and for a handoff all of M7. The I3 `pack` row is a field table that cites M2. Request kinds are enumerated. I1's trust paragraph is "Reported evidence". `layer` is stated to be the container layer. A `change` line is mapped to an M2 pass and task roots to M2 governing items. Two pure renames give each name one meaning: `change.roots` and `source_roots` are `change.continues` and `continued`, and I7 `targets()` is `path_ids()`.
  - One change to engine logic: I8 `admissible` lets a generation's output relate to the items in its pack as well as its slice. Since D46 a pack could show items, such as the rest of the system design, that the engine then refused as a parent or a dependency. A lint of calls, record fields and constructor arity gives the same result as at c3b7656.
  - Not done, with reasons in the report: no kind, criterion, mode or principle was cut (D42 requires every v03 concept; candidates are listed for Ilya), and no engine entity was cut (needs executable fixtures). The two pre-D46 gaps named in D46 stay open.
  - Codex review of `2aea714` through the same ten lenses (gpt-6.3-astra, extra high, read-only): 120 rows, 82 of them major by its own scale. Raw output: `v04/archive/2026-12-17-d47-codex-review.md`. Analysis: `v04/archive/2026-12-17-d47-codex-analysis.md`. Claude confirms 77 rows, leaves 15 to Ilya and rejects 28. The `admissible` change above is its top finding: an output may now relate to a pack item that `sources`, `lineage` and `cascade` never record, so an upstream accept can cover a draft whose parent changed. Open, awaiting Ilya. Nothing was fixed after the review.
- D48 (Ilya, 2026-12-17 10:46:40Z, card choice "Fix regression with fixtures + text gaps"; 10:53:45Z, verbatim: "and remember - codex for final review only"). Applied by Claude alone. Report: `v04/archive/2026-12-17-d48-report.md`. Cases: `v04/archive/2026-12-17-d48-fixtures.py`, which executes the `pseudo` blocks of the implementation file.
  - Engine: a generation's recorded inputs are its slice with the basis of every item its revisions relate to, besides one another (I6 `slice`, I8 `generation_basis` and `generate`). `admissible` applies one relation test to every task, and an import may relate to its own candidates with parents among the earlier ones. `cascade` requires the revision to keep the trigger as a parent or to be a removal. `design` is one function for `slice` and `pack_for`. 28 of 28 cases behave as stated, against 15 of 28 on `16a2562`.
  - Format: the pack carries `roots` and, for a round, `review`, and renders a `# Task` section with exact revisions. I3 states the fields of `draft_result`, `problem_report` and `snapshot`, subject keys and the redirect rule that `valid` enforces. The Rust binding is a table.
  - Text: the 46 rows marked T in the analysis of the Codex review, listed by section in the report. "Basis" keeps its M2 meaning throughout the methodology.
  - Found by running the cases and left for the build: at the system tier, two revisions of one derivation end each other's inherited approval, because the first promotion changes the slice. It predates D47.
  - Not done: the other 20 engine defects, the eight choices in §5 of the analysis, and a rename of the I3 record `change`.
  - Codex final review of `f5e9664` (gpt-6.3-astra, extra high, read-only; the adversarial, edge-case hunter, verification gap and structure lenses of the BMad review skill, one call each). Raw output: `v04/archive/2026-12-17-d48-codex-review.md`, 121 rows. Analysis: `v04/archive/2026-12-17-d48-codex-analysis.md`. No lens re-raised a regression row. By Claude's classification 25 rows are 11 defects in what D48 added, 33 show that the cases do not pin the changed logic (17 of 17 mutations Codex proposed pass all 28 cases), 26 repeat listed defects, 30 are 20 older engine defects new to the list (numbered 22–41 in the analysis), 5 propose restructuring and 2 are not defects. The canon text is unchanged by the review; what follows awaits Ilya.
- D49 (Ilya, 2026-12-17 12:44:53Z, card choice "Harden cases, fix, Codex diff check"). Applied by Claude alone. Report: `v04/archive/2026-12-17-d49-report.md`. Cases: `v04/archive/2026-12-17-d48-fixtures.py`, hardened, with a `--mutate` mode.
  - Cases: 65, of which 2 pin listed defects (21 and 22). All 26 named edits to the pseudo-code fail a case, against 3 of 20 for the D48 cases. Of 378 one-line operator edits over 26 functions, 372 fail a case, 6 are excused with a reason and none survives.
  - Engine: `generation.inputs` is the task's slice. `item_state.sources` is a snapshot, the basis of the items a revision relates to apart from those its generation also writes (I8 `revision_basis`), absent for humans. I9 `cascade` compares the slice and the sources, and requires each item that the revision relates to and that its generation also revised to be current at that revision (`in_force`). A round has one root with a current dissenting review. I8 `briefed` checks a handoff draft. `related` and `inputs_for` are gone.
  - Text: the reject rule and report decisions (I3), subject keys (I3), EARS exclusions and the round's `# Task` keys (I4), the `draft` primitive (I5), failed replies (M5), status counts and the upstream accept (M6), the verdict sentence (M4), the slice and generation rows (M2).
  - Cost stated in the report: a revision that relates to an item its generation also revised gets an approval entry until that other revision is current, and the entry then closes by itself.
  - Left for the build: defects 21–41 as numbered in the analysis of the Codex final review, and a new one, 42: a change to a slice member outside a pending revision's own basis ends its inherited approval without the pass revisiting it.
  - Codex diff check of `f5e9664..535dbf5` (gpt-6.3-astra, extra high, read-only; the edge-case hunter and verification gap lenses, one call each). Raw output: `v04/archive/2026-12-17-d49-codex-diff-check.md`, 56 rows. Analysis: `v04/archive/2026-12-17-d49-codex-analysis.md`. No row shows one of the eleven fixes wrong. By Claude's classification 4 rows are small defects in the text D49 changed, 1 is an older conflict that a D49 sentence exposed, 36 show behaviour that no case pins (22 engine behaviours and 5 of the harness; 17 of the 20 edits Claude ran pass all 65 cases), 11 are 7 faults in the harness or its report, 2 show a false statement in the D49 report (no case pins the EARS exclusions) and 2 are listed.
  - Applied after the check: the six text rows of the analysis (a round requires an unresolved dissent, I8 `generate`; the M4 verdict sentence; absent parts of a subject key, I3; whitespace in EARS fields, I4; required fields are written in item files, I4; one redundant I3 sentence removed) and the harness faults, with the false statements of the report corrected in its §7. 69 cases, of which 3 pin listed defects (21, 22, 40). 27 of 27 named edits and 360 of 366 distinct swept edits fail a case, 5 are excused, 1 is listed as unpinned, none survives. The 22 engine behaviours and 5 harness behaviours that no case pins are listed in the analysis.
  - Cases after the check (Ilya, 2026-12-17 17:47:36Z, card choice "Cases, then a third Codex pass"). The 27 behaviours are cases now, each checked against the edit it must catch: 32 edits that passed all 69 cases before now each fail the case written for it. Two wider checks were added to `--mutate`: a node sweep (a dropped operand or filter, an iteration cut short, a fixed branch, a replaced string) and edits to the harness's own primitives. On its first run 77 of 377 node edits passed every case, where the token sweep had reported no survivor. Now: 102 cases, of which 4 pin listed defects (21, 22, 40, 43); 71 of 71 named edits fail a case; token sweep 372 of 378 with 5 excused and 1 unpinned; node sweep 394 edits, of which 362 fail an assertion, 21 only break the code, 11 are excused as equivalent and none survives; 25 of 25 harness edits fail a case. Canon text unchanged since `03a0382`. New for the build, 43: a round is admitted after a human has rejected the revision through its dispute. The 11 excused node edits are clauses with no observable effect, listed in the report's §8 as candidates for a cut. Report §8.
  - Second Codex diff check, of `535dbf5..b8b74ac` (same model, effort and lenses). Raw output: `v04/archive/2026-12-17-d49-codex-diff-check-2.md`, 66 rows (28 edge-case, 38 verification gap). Analysis: `v04/archive/2026-12-17-d49-codex-analysis-2.md`. Codex reproduced the five numbers above. No row shows a defect in the pseudo-code. By Claude's classification 1 row is a defect in canon prose (the M4 verdict sentence as worded in `03a0382`: I7 `impact` also counts every test a submission supplies), 2 are older ambiguities in I5 (`draft` against `admissible`, `paths_for` against I7 `path_ids`; open questions 44 and 45 for the build), 38 show behaviour that no case pins (44 edits; Claude ran all 44 and each passes the 102 cases), 3 show a case that asserts against I9, pins an internal or lost an assertion, 10 show fixtures in states the canon forbids (2 listed), 6 show harness primitives that depart from I5 or I9, and 6 are faults in the sweep or the report. One excuse was false: `component` in `binds` has an effect for a component whose container was removed, so ten clauses, not eleven, are without a shown effect. Awaits Ilya (card of 19:02Z): freeze now, write the 44 edits as cases, or cases and a fourth Codex pass.
  - Applied after the second check, common to each choice: the M4 verdict clause now reads "whose code or tests it changes, whose tests it submits or that it cites as inputs"; the harness retires an item's pending revisions on promotion and counts the promotion for its tier; the round case rules only through decisions that I9 `valid` accepts, on a review that names a gap; the dropped handoff-slice assertion is back; the false `binds` excuse is replaced by a case; an excuse names its line; the harness self-check always runs; the EARS parser looks for tabs and line breaks before it trims. 103 cases, of which 4 pin listed defects; 71 of 71 named edits; token sweep 372 of 378 with 5 excused and 1 unpinned; node sweep 394 edits, of which 362 fail an assertion, 22 raise an error in their first failing case, 10 are excused and none survives; 25 of 25 harness edits. The same under two hash seeds. Report §9. The implementation is unchanged since `03a0382`.
  - The 44 edits as cases (Ilya, 2026-12-17 19:25:32Z, card choice "Cases, then a fourth Codex pass"). The 43 edits to the pseudo-code are 35 cases, each run on the text, where it holds, and on its edit, where it fails; the edit to the harness's EARS parser is six statements and two harness edits. Every case now ends with a check that refuses some of the states the canon forbids (the third check below shows which it lets through): the canon's own I6 graph check run on the live graph and the accepted code, with a finding allowed only where a removal explains it; the M3 parents table for pending revisions; the I7 rules for accepted tests. It faults 12 of the 103 earlier cases, each rewritten. The harness primitives `links`, `entry`, `fresh_work_id` and `edits` now do what I5 states. 143 cases, of which 5 pin listed defects (21, 22, 30, 40, 43); 114 of 114 named edits fail a case; token sweep 372 of 378 with 5 excused and 1 unpinned; node sweep 407 edits, of which 368 fail an assertion, 29 raise an error in their first failing case, 10 are excused and none survives; 59 of 59 harness edits. The same under two hash seeds. Not shown: the graph check is run as the check on fixtures and is not itself pinned (158 of 275 single edits to it pass every case). New for the build, question 46: I5 `valid_shape` does not say what holds for an item whose parent is no longer live. Canon text unchanged. Report §10. A fourth Codex check of this diff follows.
  - Third Codex diff check, of `b8b74ac..afd5446` (same model, effort and lenses). Raw output: `v04/archive/2026-12-17-d49-codex-diff-check-3.md`, 105 rows (45 edge-case, 60 verification gap). Analysis: `v04/archive/2026-12-17-d49-codex-analysis-3.md`. Codex reproduced the five numbers above. No row shows a defect in the pseudo-code, and none concerns the M4 clause. By Claude's classification 103 of the 105 rows are about the harness: 56 rows carry 71 further edits that pass every case (44 to the pseudo-code, 27 to the harness; Codex tried 100 and 78 passed; Claude ran all 71, and 17 of the engine guards), 23 show that the fixture check lets a forbidden state through or omits rules of I5 `valid_shape` and I7 (11 counter-examples run, all as stated), 21 show cases or primitives that I9, I6 or I5 would refuse, and 3 are single faults. Two rows are about the canon outside the diff: one listed since D47, and one new for the build, 47: M3 says a decision record keeps the reason for a departure from a default, and no check asks for the record. New question 48: may a revision change an item's kind (I2 and I3 are silent; `admissible` admits a derivation that rewrites a scenario into a parentless default). One statement of Claude's at `afd5446` was false: a default can be written in the same derivation as an item that departs from it. The dropped half of that case is back with a named edit, so 115 of 115 named edits fail a case; the other numbers are unchanged. The wording that every fixture is a state the canon allows is withdrawn in the harness, the report and this register. Over four passes the new canon defects were 31, 5, 1 and 0, and the hand-written edits that passed every case 17, 27, 44 and 71. Canon text unchanged. Report §11. Awaits Ilya: stop here, repair the fixture check, write the 71 as cases, or cases and a fifth pass.
  - The fixture check rebuilt, and the 71 edits as cases (Ilya, 2026-12-17 20:43:51Z, card choice "Cases, then a fifth Codex pass", against Claude's recommendation to stop). A case now changes its project only through the canon's own functions, run as written: a human edit enters through I9 `reconcile` (I5 `edits`, `create`) and I9 `decide` and becomes current through I9 `approved`, so the I7 `guards`, and I9 `promote`; reviews and decisions enter through `reconcile`; dispute rounds run through I9 `continue_work`; accepted code is the fold of hot-fix submissions judged by I8 `check_submission`. A static check fails a case that writes a state, a log row or accepted code itself, outside four declared places. The cases call 90 of the 103 functions in the pseudo-code; the reconcile pass is still a stub and twelve functions never run. 21 of the 143 earlier cases failed under the rebuilt helpers and were rewritten. The 44 engine edits of the third check are in NAMED, each failing a case (21 new cases, 9 extended, 4 caught by the rebuilt fixtures alone); of its 27 harness edits 16 have self-check edits, 2 are covered by others and 9 lost their target to the canon's functions. 173 cases, of which 6 pin listed defects (21, 22, 30, 40, 43, 49); 161 of 161 named edits fail a case; token sweep 372 of 378 with 5 excused and 1 unpinned; node sweep 407 edits, of which 368 fail an assertion, 29 raise an error in their first failing case, 10 are excused and none survives; 116 of 116 harness edits. The same under two hash seeds. Not shown: the functions run here for the first time are executed, not pinned. New for the build, 49, found by running I9 `promote`: the decision record it appends for a design revision an agent reworded joins the recorded inputs of every revision that reads the item and ends their inherited approval, which M2's editorial rule says stands. The build list, items 1 to 49, is one table in report §13. Canon text unchanged. Report §12. A fifth Codex check of the diff `afd5446..` follows.
  - Fourth Codex diff check, of `afd5446..75c8495` (same model, effort and lenses; the fifth Codex pass). Raw output: `v04/archive/2026-12-17-d49-codex-diff-check-4.md`, 84 rows (44 edge-case, 40 verification gap). Analysis: `v04/archive/2026-12-17-d49-codex-analysis-4.md`. Codex reproduced the five numbers. Of 100 further edits 53 pass all 173 cases (78 of 100 in the third check): 26 of 66 to the pseudo-code, 27 of 34 to the harness; 51 are reported with a shown difference and each passes the cases when applied (run). Of 795 token edits to the 36 functions the cases run and the sweeps leave out, 314 pass. 83 of the 84 rows are about the harness. One is about the canon, G40, which Codex files under the harness. New for the build, 50: I7 `replacements` tests the code binding with `bound_path(v.ref)`, which takes no graph, so accepted code read again after a design change regains a deleted declaration and every later submission is rejected for a signature mismatch (run; closed in a trial by passing the graph). Question 51: a submission that lists an accepted test file again without its tests removes them and is accepted with no run. One statement in the brief was false: `record` does not go through `reconcile`. Claude's earlier statement that the review of the engine text had converged is withdrawn: reading had converged, and running the canon's own functions then found 49 and 50. Canon text and harness unchanged. Report §14.
- D50 (Ilya, 2026-12-17; card choice at 21:23:37Z "Rewrite the engine, list concept cuts"; messages at 20:59:23Z, verbatim: "perhaps you let Codex take the lead and write the canon and you review its work? Just for one iteration - let's if it converges faster this way", at 21:19:05Z: "you can ask codex to do a revision based on the four "first principles" mentioned above. perhaps it can come up with different wording/formulation/structure/phrasing that would actually address the edge cases from the get go", and at 21:25:09Z: "and then you both collaboratively should synthesize the "best of both" version, and then I will review/revise it manually").
  - Scope: Codex (gpt-6.3-astra, extra high) rewrites sections I5 to I9 of the implementation against the runnable cases, from the four review criteria: structured definitions, a minimal number of concepts and entities, no references to downstream documents or concepts, no leaky abstractions. Sections I1 to I4 and the methodology stay. Codex lists the concepts it would cut, and Ilya rules on each.
  - Output: new archive files `v04/archive/2026-12-17-d50-codex-*` (the rewritten implementation, its copy of the harness, its notes, its concept cuts). Brief: `v04/archive/2026-12-17-d50-codex-rewrite-brief.md`. No canon file changes.
  - Measures, fixed before the rewrite: every case passes on its text; it closes more build-list items than it opens; sections I5 to I9 are smaller; on operation sequences Claude generates and runs on both texts, behaviour differs only where the rewrite says it should. Claude reviews by running. Codex does not review its own text.
  - Then: Claude and Codex merge the two texts into one, choosing mechanism by mechanism and never line by line; the merged text passes the cases and the side-by-side run again; Ilya reviews and revises it by hand.
  - Result (2026-12-17, Codex's commit `ebe5939`; Claude's judgement: `v04/archive/2026-12-17-d50-claude-judgement.md`). Codex's text passes 203 of 203 cases in its copy of the harness; 169 of the 173 earlier cases are unchanged there and the other four are `known_` cases for defects 30, 40, 43 and 49 turned into ordinary cases. Codex reports 33 of the 49 build items closed, 11 open, 1 moot, 4 questions answered, 3 new open; for 23 of the 33 its closing case fails on the present text and passes on its own (run). Size of I5 to I9: 57,951 to 57,513 bytes, 101 to 94 functions, 72 to 66 primitives, so the third measure is not met. Side by side on 260 generated sequences (14,171 steps): 51 part, each in a class that is a row of Codex's table of intended differences, apart from one gap in Claude's harness. The 20 held-out engine guards of the fourth diff check hold on its text. It inherits defect 50. In its own mutation run 58 swept edits pass every case (none on the present text). Six policies that I5 stated in prose are now pseudo-code, and the reconcile pass runs. Claude's guess that it had one chance in three was wrong: the judgement proposes Codex's text as the base of the merged text, with one row per primitive in I5 (the present text has one to three per row, Codex's two to six), `bound_path(p,g)`, a typed evaluation scope and the cases of both harnesses. Codex's 21 concept cuts wait for Ilya (`v04/archive/2026-12-17-d50-codex-concept-cuts.md`; Claude's lean on each is in the judgement, §7). Codex numbered its own rows 50 to 56; they are written C50 to C56, since the build list has a 50 and a 51 from the fourth diff check.
  - Merged text, Claude's half (2026-12-17; `v04/archive/2026-12-17-d50-merged-notes.md`). `v04/archive/2026-12-17-d50-merged-implementation.md` is Codex's I5 to I9 with two corrections: `bound_path(p,g)` at four call sites (build item 50) and one primitive per row in I5 (66 rows). I1 to I4 are unchanged. No mechanism was taken from the present text, since no run showed one where it does better. `v04/archive/2026-12-17-d50-merged-fixtures.py` is Codex's copy of the harness with 21 cases added (the 20 engine guards of the fourth diff check, both sides of item 49, the sequence for item 50) and accepted code folded again on every read. Run: 224 of 224 cases; the item-50 sequence fails on Codex's text; 0 of 260 generated sequences part against Codex's text, 51 of 260 against the present text in the same classes as before. Not pinned: the same 58 swept edits as in Codex's own run pass every case, and 146 named edits written against the present text no longer find their line. From I5 on the merged text is 2.0% larger than the present text. Codex is asked for cases on the 58 edits, for the stale edits and for the final review (`v04/archive/2026-12-17-d50-codex-synthesis-brief.txt`). Correction: the judgement and this entry first said the present text has one row per primitive in I5; it has one to three.
  - Merged text, final (2026-12-18; `v04/archive/2026-12-17-d50-merged-notes.md`). Codex's half is commit 81f12ce: 22 cases that pin 46 of the 58 swept edits, the 146 stale edits re-targeted, and `v04/archive/2026-12-17-d50-codex-final-review.md` with 27 findings (1 blocker, 19 major, 7 minor) and the verdict to hold the hand-over until E1 is fixed. Claude built each of its nine executable triggers on the merged text, and all nine reproduce. Taken as written: E1 (a human record that cites a decision and enters on the line of an editorial promotion was read as automatic and kept an inherited accept), E2, E4, E5, E6 and C3. Taken in four lines instead of fourteen: C1, as a check of the read boundary before the draft. Taken as wording: five I5 definitions. Not taken: E7 (run: the merged text repairs itself through an evidence request, while the edit leaves a contract edit and the return that would follow it each waiting for the other) and E3 (the edit also refuses a return on an unchanged graph; question 53). The ten cases Codex proposed are in the harness. Run on the final pair: 279 of 279 cases; without a fix the case that states its defect fails; NAMED 197 of 197; token sweep 447 of 451 with 1 excused and 3 surviving; node sweep 483 edits with 2 excused and 10 surviving; HARNESS 127 of 127; the same under a second seed; 0 of 260 generated sequences part from the merged text before the review and 51 of 260 from the present text, in the same classes as before. The 13 surviving edits are the 12 Codex's runs could not tell apart and one in the C1 check. Build item 52 (new, both texts): M5 says an editorial change leaves tests, runs and reviews below current, M2 and M4 make decision records about an item an input, and an agent's editorial promotion at the system tier writes one. Run: after such a promotion the present text ends a reader's inherited accept, standing review and passing tests, and the merged text keeps the inherited accept only. With Codex's concept cut 2 (the automatic record is provenance, not an input) all three stay and 235 of 236 cases pass; it needs one sentence in the methodology and is not applied. From I5 on the final text is 4.3% larger than the present text. The canon files are untouched. Ten rulings wait for Ilya (notes §9).
  - Applied (Ilya, decision card, 2026-12-18 03:41:29Z, chosen option "Replace now, review the canon card" over "Review first, replace after" and "Keep today's text, fix item 50 only"). `v04/vibeloom-implementation.md` is now the final merged text, byte for byte `v04/archive/2026-12-17-d50-merged-implementation.md` at dee957c. The text it replaces is the file as of commit dee957c (unchanged since 03a0382); the D47 to D49 reports, the harness `2026-12-17-d48-fixtures.py` and the words "the present text" in the D50 entries describe that earlier text. The harness of the canon is now `v04/archive/2026-12-17-d50-merged-fixtures.py`: 279 of 279 cases on the canon file. Ruling R3 of the notes is answered by this; the other nine are open. Ilya reviews the canon file by hand next.
- D51 (Ilya, 2026-12-18; decision card at 07:37:44Z, chosen option "Apply your leans, walk through cuts" over "Walk me through everything", "Apply all your leans" and "I rule in the notes myself"; message at 07:39:07Z, verbatim: "i agree with your recommendations. go ahead. finish by yourself, I'm afk"). Rulings on the questions that D50's merged text left open (merge notes §9: R1, R2, R4 to R9), each as Claude recommended in the thread at 07:38Z. Report: `v04/archive/2026-12-18-d51-rulings.md`. Claude applied them; Codex took no part.
  - R1. The record that a promotion writes for agent-authored design is provenance of that promotion. Packs show it, and no slice or evidence input holds it. An agent's rewording of a design item therefore leaves the inherited accepts, standing reviews and passing tests below it current, as M5 says of an editorial change. One sentence in M8; I6 `capture` leaves such records out, and I6 `same` is three lines. Closes build item 52.
  - R2. A return may rely on a realized item it was shown while a parent of that item, shown in neither pack nor slice, has changed meaning. The text stands. Closes question 53.
  - R4. Of Codex's 21 concept cuts, 14 are accepted and binding for the build (3, 4, 7, 8, 9, 10, 11, 13, 14, 15, 17, 18, 19, 20), 5 are deferred (1, 5, 6, 12, 21), 16 is rejected (the PDR and ADR prefixes stay, D38) and 2 is applied in part as R1 (the record itself stays). The canon text is not rewritten for the 14 now. It follows when the build changes it.
  - R5. Three clauses that another line already ensures are removed: one each in I6 `generation_basis`, I8 `generate` and I9 `import_ready`.
  - R6. Accepted: inherited approval ends less often than before D50.
  - R7. Two shapes in I3. A decision record carries `automatic` when the engine appended it for a promotion; the graph check refuses the mark on a record that justifies nothing or a human's revision. An evaluation carries `kind`, `target` and `scope` in place of one untyped field. Closes C56.
  - R8. A submission that removes the only test of a requirement is refused, also when it lists the test file again at its accepted bytes. The recommendation was to allow that case if the requirement then showed as unverified. Run before applying: the requirement kept a stored `ok`, and the same removal by a changed or a deleted file was already refused. So the condition failed and the three routes now give one verdict. One line in I7 `impact`. Closes question 51.
  - R9. A human's edit of a requirement is not held by a test below it. The requirement is unverified until the tests follow. Codex's E7 stays out.
  - Not ruled: R10 (the eight choices of the D47 analysis §5 and the rows of §9 below). It stood in the list without a recommendation. The report's §7 gives one for each, and none is applied.
  - Run on `v04/vibeloom-implementation.md` with `v04/archive/2026-12-18-d51-fixtures.py`: 282 of 282 cases; 205 of 205 named edits fail a case, each ruling taken back among them; token sweep 415 of 419 with 1 excused and 3 surviving; node sweep 463 edits with 2 excused and 5 surviving; 128 of 128 harness edits; the same under a second seed. Eight swept edits pass every case (13 before): seven of the twelve that Codex's runs could not tell apart, and the one in the request check of fix C1. Side by side with the canon before the rulings, 12 of 260 generated sequences part, each right after the promotion of a design revision that an agent wrote and a review confirmed as editorial: the standing review of another design revision now survives it. From I5 on the text is 60,035 bytes (60,426 before). The harness of the merged text is unchanged and runs the merged text in the archive. The methodology changes for the first time since `ada9d88`.
- D52 (Ilya, 2026-12-19; message at 06:36:02Z passing two points of an outside research brief to this work; decision card at 06:47:04Z, chosen option "Log both for build week" over "Add the runner kind now", "Also add a rule for old tests now" and "Drop both"; message at 06:48:00Z, verbatim: "if you need to change the canon - do it now"). Applied by Claude alone. Probes: `v04/archive/2026-12-19-d52-probes.py`.
  - Canon change. The runner families gain `mutation` (I3, Settings), and the methodology's Runner row names mutation checks beside the other six (M2). No pseudo-code changes: I7 `run` reads the family only to tell `tests` from the rest, so a failed mutation run is `runner failed` and rejects the work like a failed lint. A separate `incomplete` disposition was weighed and left out: by I7 `supplements` an attempt that waits for evidence may change its evidence alone, and a mutation result changes only with the tests or the code, so the attempt could never complete. The replacement comes under a fresh handoff or as a new hot-fix, as for any rejected work (M7).
  - Item 54. After a requirement changes its meaning or is removed, no check asks for the code of the earlier behaviour to go. Run: the old code with the old test run again is accepted with no finding, and the test counts for the new revision; after a removal the test must go and the code may stay. The independent review is the only gate. The item gets no rule of its own. The brief's fix, a negative test for the dropped behaviour, is refused by I7 `tagged` on a requirement with no `If` clause (run). A rule that a displaced test must fail on the new code was weighed and left out: it needs a new field in I3, about ten engine lines and a new kind of reported evidence, and the runner of item 55 fails on the same code.
  - Item 55. No check shows that tests pin the code they exercise. The build adds a mutation runner to the Rust binding, scoped by component. Run with the probe playing the runner: where it reports a failure for code that no test exercises, the submission that deletes the test of a removed requirement and leaves the code is rejected, and the one that deletes both is accepted.
  - Not run: the mutation tool itself. That it fails on code no test pins rests on its documentation. An old test kept beside the old path passes the runner and the checks and stays with the review.
  - Run on `v04/vibeloom-implementation.md` with `v04/archive/2026-12-18-d51-fixtures.py`: 282 of 282 cases. No case and no sweep reads the Settings row, so none bears on the new family; the four probes ran on the changed text.
- D53 (Ilya, 2026-12-20; "show me R10 and R8" at 01:03:03Z and "what's your recommendation?" at 01:45:56Z; message at 01:47:46Z, verbatim: "go", in answer to the recommendation to apply the accepted cuts to the text now, the small ones first; decision card at 01:47:52Z, chosen option "Keep R8, take all of R10" over "Keep R8, rule R10 by row" and "Revert R8, take all of R10"). Applied by Claude alone, cut by cut. Cases from here on: `v04/archive/2026-12-20-d53-fixtures.py`, a copy of the D51 harness that changes with each cut.
  - R8 stands as applied in D51. R10 rows 7 to 9 change nothing: "product requirement" stays an alias, a review stays valid when a common item changes, and the rows of §9 stand.
  - R10 row 1. `codæ.md`, Tier row: "Contract tiers run from intent down to where governed work begins." M2 may therefore call system design and code tiers (§9 row 4).
  - R10 row 5. The Plan review criterion is removed (M4). No review targets a plan. The decidable checks on a plan stay (M2 Plan, M3 cites, M4 `graph`). No engine text named the criterion.
  - R10 row 2. The kind `milestone` is removed (M3). No engine text and no case named it.
  - R10 row 3. The relation row `hosts` is removed (M3). Its rule stands word for word in the Container layers paragraph, and I7 `structural` checks it as before.
  - R10 row 6. `submission.extracted` is removed (I3). A submission no longer reports an extraction. I7 `signatures` compares the engine's own extraction (I5 `extract`) with the declarations and looks for duplicate paths in it, and I7 `supplements` no longer compares the field. Lost on purpose: a submission whose reported extraction differs from the engine's was a mismatch for that reason alone.
  - **Cut 19, the first-generation flag is derived.** I3 `item_state` loses the stored `first_generation` and the I5 `create` row loses its sentence. I9 gains `first_generation(x)`, three lines that read the trace: the lines before the first one that holds the revision promoted nothing in its tier, and a revision no line holds yet was created in the line being written. This equals the stored flag for the engine as written, because a line creates its revisions before it promotes anything (a generation's line promotes nothing, and a reconcile takes the human's edits in first). M4 already defines the first generation this way and is unchanged. Harness: the helpers' stand-in for the pass left `items` empty, so it now records the states a line changed, and the closing check of every case holds each revision to a change line as I4 `verify_store` does. Two cases and six named edits added, two harness edits moved to the list of edits to the text, four harness edits added. Run: 284 of 284 cases, 6 of 6 new named edits and the four older ones on `cascade` fail a case, 130 of 130 harness edits fail a case. No sweep yet.
  - **Cut 20, one eligibility test.** I9 gains `eligibility(x)`: for a pending revision it returns whether the revision may become current, the entry that is due (`held`, `approval`, `proposal` or none) and the reasons. `approved` reads the first, `entry_open` the second, `continue_work` the second and third, so the three copies of the test are gone. Behaviour is the same. Two clauses were dropped because no state reaches them. (a) `failures(x)` on a pending revision: a failing run counts only from a submission whose basis still applies, a valid run's test names only live items and every item a test names is in the submission's basis, and the projection that puts a pending revision at its item's head never equals that basis. Argued from I7, checked on two built states, and the edit that removes the clause passed every case. (b) The accept decision in the inherited branch: `cascade` already requires the root's approval, and `decision_for` returns only accepts. **Finding.** `approved`, `holds`, `entry_open` and `continue_work` were outside the 28 functions the D51 sweep changes, so the old test was pinned only where a case happened to pass through it. Swept for the first time, `eligibility` showed 17 one-edit variants that no case noticed, among them an inherited approval without an agreeing review. Four cases added (`case_one_evaluation_approves_and_asks`, `case_a_direct_accept_is_held_or_free`, `case_a_deferred_revision_asks_nothing`, `case_a_revision_is_dated_inside_its_line`); `first_generation`, `eligibility` and `approved` join the swept functions (31). Run: 288 of 288 cases; token sweep of the three functions 30 of 30; node sweep 39 noticed (36 by an assertion, 3 by an error) and 2 excused (the init line holds no items and promotes nothing); 130 of 130 harness edits. `holds`, `entry_open` and `continue_work` stay unswept.

**Where each decision is used.** Canon sections whose text rested on the decision when the `(Dn)` tags were stripped (D31); §6 is in this register. Section numbers in this table are the pre-first-principles ones (M0–M17, I1–I14), archived at `v04/archive/2026-12-15-pre-first-principles/`; §5 maps them to the current M1–M5 and I1–I8.

| Decision | Used in |
|---|---|
| D1 | M1, M3 |
| D2 | M1, M3, M11, I7, I8 |
| D3 | M3, I10, §6 |
| D4 | M1, M3, M11, I13 |
| D5 | M3, M6, M10, M11, I3 |
| D6 | M3, M10 |
| D7 | M10 |
| D8 | M5, I13 |
| D9 | M3, M5 |
| D10 | M3, M8, I5, I8 |
| D11 | M8 |
| D12 | M10 |
| D13 | M8, M10, I5, I8 |
| D14 | M6, M10, I1, I3, I5 |
| D15 | M0, I1 |
| D16 | M11, I8 |
| D17 | M11, I8, §6 |
| D18 | M11, I8, §6 |
| D19 | M11, M15 |
| D20 | M1, M3, M11, M15, I2, I10, §6 |
| D21 | M8, M9, I5, I6 |
| D22 | M9, I6, §6 |
| D23 | M9 |
| D24 | §6 |
| D25 | M3, M15, I2, I13 |
| D26 | M15, I10, I13, I14, §6 |
| D27 | M11, M15 |
| D28 | M3, M10, M11, M15, I2, I7, I8, I14 |
| D29 | M3, M11, M15, I2, I8, I10 |
| D30 | M0 |
| D31 | M0, M11, M15, I10 |
| D32 | M0, M17, I12 (tags stripped; O6 closed) |
| D33 | M0, M3, I header, I2, I3, I7, I8 |
| D34 | M0, M1, M3, M5, M6, M8, M10, M11, M15, M17, I header, I1, I2, I5, I6, I7, I8, I9, I10, I11, I12 |
| D35 | M1, M3, M5, M8, M10, M15, I2, I3, I6, I7, I10, I13 |
| D36 | M0, I1, I14 |
| D37 | All current sections (M1–M5, I1–I8) |
| D38 | M2, I2, I5, I6, I8 (current numbering) |
| D39 | §7; M1, M2, M5, I2–I8 (current numbering) |
| D40 | M2 (sentence removed); §6; §7 row 6 |
| D41 | M2, M5, I2, I3, I5, I6, I7; §5 |
| D42 | Every section of both files (rewritten); §8 |
| D43 | M2, M3, M4, M5, M6, M7; I1, I3, I5–I9; §6, §8 |
| D44 | M5, M6; I3, I5, I6, I8, I9 |
| D45 | `codæ.md` (new); M1, M2, M4; I6 method text; §8, §9 |
| D46 | M2, M4, M7; I1, I3, I4, I5, I6, I8 |
| D47 | `codæ.md` §2–§4; M1–M7; I1, I3, I4, I5, I6, I7, I8, I9; §8, §9 |
| D48 | M2–M8; I1, I3–I9 |
| D49 | M2, M4–M6; I3–I6, I8, I9 |
| D50 | Implementation I5 to I9 (the merged text, since 2026-12-18) |
| D51 | M8; I3 to I9 |
| D52 | M2 (Runner); I3 (Settings) |
| D53 | `codæ.md` §2; M3, M4 |

## 2. Proposed items (P1–P34)

D32 accepted 29 of these; only P30 is still a proposal, and the canon carries no `[PROPOSED]` tags. A superseded item is no longer used in the canon. The "Used in" column lists the sections that carried the tag when D32 stripped it.

| ID | Ledger | Statement | Status | Used in |
|---|---|---|---|---|
| P1 | D7 | The reviewer/QA is a different model, from another family wherever one is configured. | Accepted (D32) | M10 |
| P2 | D8 | Tier-scoped EARS subject. | Accepted (D32); deployment row removed (P31) | M5, I13 |
| P3 | D8 | Refine, never restate. | Accepted (D32) | M5 |
| P4 | D8 | EARS-only, with no Gherkin layer. | Accepted (D32) | M5 |
| P5 | D10 | Per-tier test kinds. | Accepted (D32); deployment row removed (P31) | M8, I5 |
| P6 | D15 | Core independent of the host; one thin adapter with no orchestration. | Accepted (D32); five-port wording superseded by P26 | I1, I3 |
| P7 | D19 | Review at gates and at the end of a build; goals plus completion criteria; report-problem tool; independence ≠ forced delegation. | Accepted (D32) | M11, I1, I3, I8 |
| P8 | D21 | EARS→Rust `contracts` mapping. | Accepted (D32); readable IDs in message strings (P28) | M9, I6 |
| P9 | D22 | Verification ladder; one rung logged per item. | Accepted (D32); rung list per P26; rung-share formula moved (§5) | M9, M15, I6, §6 |
| P10 | D23 | Only Rust is built in v04. | Accepted (D32); non-Rust tables moved (§5) | M9, I6 |
| P11 | D27 | JSON query API; shells are downstream. | Accepted (D32); `query graph-cut` is LATER (P31) | M11, I9 |
| P12 | D25 | ID grammar sketch (UUID form). | **Superseded** by P28 | — |
| P13 | D22, D26 | Rung and check class are distinct; `check_class` records D26's "rung that caught each issue". | Accepted (D32) | M9, M15, I6, I7, I10, §6 |
| P14 | OOS | The out-of-scope list. | Accepted (D32); the non-goals list now lives only here (D31) | — |
| P15 | D5, D10, D20, D25 | Link kinds, traversal, in-memory index, no graph database. | Accepted (D32); status enum superseded by D29; record fields by P26 | M3, I2, I5 |
| P16 | D5, D14 | Signature normalization and comparison. | Accepted (D32); declaration receipt folded into `submission` (P26) | I3 |
| P17 | D13, D14 | Handoff with the contract slice, goals and completion criteria; per-artifact submission with provenance; rejection returned to the host. | Accepted (D32) | I3 |
| P18 | D26 | JSONL change log, metric denominators, append-only corrections, Conduit replay protocol, best-of-k protocol. | **Superseded** by P26 (schema; corrections become `label` lines); protocols and denominators moved (§5) | — |
| P19 | D12, D13, D15, D27 | CLI and library operations, shared JSON results, human decisions through `reconcile`. | Accepted (D32) | I9 |
| P20 | D2, D9, D10, D13, D14 | Extra dispositions (Measure, Escalate, Incomplete), behavioural coverage, incomplete evidence. | **Superseded** by P25 and P26 | — |
| P21 | D2, D3, D5, D6, D8–D10, D12–D18, D20–D22, D24–D29, OOS | Acceptance fixtures (I11) and the catalogue-validation unit test. | Accepted (D32); 46 → 19 → 18 rows (§5) | I7, I11 |
| P22 | D10, D14 | Test tags `ears:{id}` and `negative:{id}`. | Accepted (D32); routing record moved onto `item` (P26) | M8, I5 |
| P23 | D27 | v04 core runs as a CLI and library, with no server. | Accepted (D32) | I9 |
| P24 | D2, D5, D16–D20, D26 | Reconcile-loop records and rules. | **Superseded**: the downward-approval clause by D28; outcome precedence and the escalation and deferral records by P26. P26 carries over the round limit, verdicts with redirect, a new pass after a decision, and `model_agreed`. | — |
| P25 | D2, D9, D10, D13, D14 | Blocking policy. Only decidable and mechanical predicates block; heuristic predicates flag. A confirmed violation keeps the item out of `ok` until it is reconciled (D2 read as a block on status). `incomplete` never passes. Submission verdict: any `block` gives `reject`, even alongside `incomplete`; otherwise any `incomplete` withholds the verdict (no value); otherwise `accept`. A `defer` keeps status and disposition. Narrows O14. | Accepted (D32) | M3, M5, M8, M10, M15, M17, I2, I3, I5, I6, I7, I8, I11 |
| P26 | D2, D5, D14, D16–D20, D26, D28, D29 | Simplified state space. Details below the table. Partly supersedes P6, P15–P18, P20, P22 and P24. | Accepted (D32) | M3, M9, M11, M15, I1, I2, I3, I5, I6, I7, I8, I9, I10, I11 |
| P27 | D8, D25, D26, D31 | On-disk layout: `spec/` Markdown with YAML frontmatter, and `.vibeloom/` state and append-only JSONL. The change log is the single store for reconcile, decision and queue records; `items.json` keeps revision sequences, pending proposals and a rebuildable open-queue cache. EARS grammar: 5 forms plus compound, with a `has_if` output, applied to the EARS prefixes PRD-REQ, UX-REQ (D35), DOM-INV and SYS-REQ; intent traits and USM stories are not EARS (reading of D5/D8). Condition phrases and subjects contain no commas; responses may. | Accepted (D32) | M5, I13 |
| P28 | D21, D25 | Readable, prefixed, immutable IDs that are never reused; eleven closed prefixes (nine under D31, plus `UX-SCR` and `UX-REQ` under D35; P34); `ears:{id}` tags and Rust message strings. Supersedes P12; narrows O8. | Accepted (D32) | M3, M15, I2, I5, I6, I12, I13 |
| P29 | D3 | Code counting unit = extracted C4-L4 public signatures. The ratio is unknown before code exists. Conduit may fall well under 10x, and the paper reports it either way. Proposed answer to O6. | Accepted (D32) | M3, M17, I3, I10, §6 |
| P30 | D5, D14, D26 | January provenance: the harness calls the models directly and records model, family and the revision-bound events declared → validated → filled → extracted. The calls alone establish neither order nor family. BMad provenance is a v05 question. | Proposed (new); moved from I10 to §6 (D31) | §6 |
| P31 | D5, D9, D15, D26 | v04.0 / LATER scope (I14; called JAN3 before D31); restricted `syn` extractor with an `incomplete` fallback; deployment tier deferred (O3 LATER); one C2/C3 artifact, with C1 as a generated view (LATER). | Accepted (D32) | M3, M5, M6, M17, I3, I6, I8, I11, I13, I14 |
| P32 | D17, D24, D26 | M13 claims are labelled exploratory. | Accepted (D32) | §6 |
| P33 | D2, D30 | A named rule is an obligation with at least one check; the canon has 10 named rules (11 before D31 made item status an engine guarantee). | Accepted (D32) | M0, M3, M5, I7 |
| P34 | D25, D31, D35 | The prefixes (nine under D31, eleven after D35) are a closed list for v04; adding a prefix is a canon change. This removes `.vibeloom/id-registry.yaml`: the EARS flag per prefix lives in the I13 table, and finer kinds go into an optional, non-key, unchecked `kind` field. | Accepted (D32) | I2, I13 |

**P26 details:**
- 31 enum values in 9 groups.
- 6 records:
  - `item`, with `route`, `aliases[]` and `approval(decision, via?)`;
  - `submission`, with `declaration`;
  - `reconcile`, with `participants`;
  - `decision`;
  - a `queue_entry`, persisted only in the change log, with per-target openness; a targetless `problem` stays open until decided;
  - `change_log`, with `label` lines.
- 2 ports: `in` and `out`.
- 2 human decision kinds. `decide` answers a queue entry; `defer` references a finding.
- 6 queue kinds.
- D28 mechanics:
  - revision-bound affirmative agreement from a model other than the author;
  - that model is from another family wherever one is configured, and a same-family fallback flags;
  - one digest per approval root per pass;
  - selective veto (LATER, I14).
- Item statuses `ok` / `unverified` / `drift` (D29, D31); status consistency is an engine invariant (D31).
- Confirmed violations are distinguished from permitted exceptions.
- Each reconcile has one outcome and one direction. Problem reports create queue entries only. Rejected proposals retire. Accepting an escalation or due deferral without a proposal rechecks its targets. Deferrals append decisions and one reconcile per originating direction without rewriting findings.

## 3. Open questions (O1–O14)

D34 decided every open question except O3, which stays parked for LATER and is the only `[OPEN]` tag left in the canon. The "Used in" column lists where each tag stood before it was closed.

| ID | Ledger | Question | Status | Used in |
|---|---|---|---|---|
| O1 | D4, D7 | Where does UX sit, and are mockups contract evidence? | **Closed by D34**; the no-UX-tier part reversed by D35 (UX is a contract tier; mockups are unchecked provenance on `UX-SCR`) | M1, M10, M17 |
| O2 | D5, D16, D17 | Can an upward reconciliation that the models agree on change an approved contract item, or only propose a change? | **Closed by D34** | M3, M11, M17, I8 |
| O3 | D5, D9 | Where does the deployment tier sit, and who approves it? | LATER (P31) | M0, M3, M17, I header, I12, I13 |
| O4 | D5 | The USM → domain chain is decided. May a domain item also link to PRD items, such as data-residency constraints? | **Closed by D34** | M3, M17, I2 |
| O5 | D5 | What counts as a "trivial" architecture change? | **Closed by D34** | M6, M11, M17, I8 |
| O6 | D3 | What is the code counting unit, and how is the budget judged before code exists? | **Closed by D32** (P29 accepted) | — |
| O7 | D15 | Pin v04 to the BMad release available on Dec 21? | Moved out of the core to the build stage (§6) by D34 | I1, I12 |
| O8 | D21, D25 | Are host-native IDs adopted or aliased, and how are IDs allocated across hosts? | **Closed by D34** | M3, I2, I5, I6, I12 |
| O9 | D13 | How fine-grained is "untraced code"? | **Closed by D34** | M8, I5, I12 |
| O10 | D5, D14 | What evidence establishes declaration order and producer family when host records are incomplete? | **Closed by D34** | M15, I1, I7, I12 |
| O11 | D20 | Which status vocabulary separates stale evidence from confirmed drift? | **Closed by D29** | I12 |
| O12 | D26 | Outside the scripted Conduit run, how do reconciles get independent correctness labels? | **Closed by D34** | I10, I12, §6 |
| O13 | D27 | Which queries are essential for dogfooding? | **Closed by D34** | I9, I12 |
| O14 | D2, D9, D10, D13 | Should any heuristic check be promoted to block? | **Closed by D34** | M3, M5, M17, I7, I12 |

## 4. Source verification (web, 2026-12-15)
- Wei et al., "Second Opinions or Echoes? Measuring Shared Errors Across LLM Peer Review Stages", arXiv 2612.05742 (v1 2026-12-03). Pairwise error correlation across models 0.36-0.62 (across models in general, not broken out by family; one cross-family pair 0.48 vs 0.64 same-model); setting is LLMs reviewing ML-conference papers. LLM discussion raises error correlation (+0.24 per round) without improving accuracy. Cite as "across models", not "cross-family".
- Tufano et al. (Google), "Grounding AI Agents in Contracts: An Empirical Evaluation of Spec-Driven Test Generation", arXiv 2608.17177 (v1 2026-08-17). detect@5 63.2% vs 53.4% on 90 historical Google bug fixes (+9.8 pp, p=0.0352).
- Lance Martin, "Unhobbling agent harnesses", claude.dev blog, 2026-12-08, https://claude.dev/blog/unhobbling-agent-harnesses. A per-tool-call reviewer added ~89% cost with no accuracy gain; recommends a single work-completion check at the end, not intermediate review steps (the post does not use the word "gates"); give agents the goal, reasons and completion criteria; a report-problem tool for unattended runs (tool not named).
- Rust `contracts` crate 0.6.11 (latest stable, 2026-10-05): requires, ensures (old() only in ensures), invariant, debug_*/test_* variants, trailing message string. Confirmed.
- Rust core::contracts: nightly-only experimental (tracking issue rust-lang/rust#128044), requires/ensures only, no invariants. Confirmed.
- Meyer, Fiva, Ciupa, Leitner, Wei, Stapf, "Programs That Test Themselves", IEEE Computer 42(9):46-55, 2009, doi:10.1109/MC.2009.296 (author order confirmed via Crossref).
- Meyer, "Applying 'Design by Contract'", IEEE Computer 25(10):40-51, 1992, doi:10.1109/2.161279 (Crossref).
- Mavin, Wilkinson, Harwood, Novak, "Easy Approach to Requirements Syntax (EARS)", RE'09, pp. 317-322, doi:10.1109/RE.2009.9 (Crossref).
- S. Brown, "The C4 model for visualising software architecture", https://c4model.com (read 2026-12-15).
- Vasilopoulos arXiv 2602.20478 v1 2026-02-24: excluded (before July 2026). Do not cite.

## 5. Removed / moved (simplify run, 2026-12-15; D30)

The pre-run text of all three files is archived at `v04/archive/2026-12-15-pre-simplify/`. Nothing was deleted. No downstream documents are written for v04 (D31 scope, 21:45Z), so the content listed below as moved out of the canon stays in that archive unless a row names another home.

**Rules: 28 → 11 (P33), then 10 (D31).**

| Old rule(s) | Now | Reason |
|---|---|---|
| `traits-are-contract` | `approved-contract` (M3) | Same obligation: human approval |
| `tier-contract`, `recorded-deferral` | `tier-contract` (M3) | D2 states both together |
| `stable-id`, `plan-cites-only`, `test-tagged` | `traced` (M3) | All are trace-graph obligations |
| `ears-everywhere`, `tier-subject`, `refine-not-restate`, `no-leak` | `ears-in-tier` (M5) | All constrain the EARS text of one tier |
| `design-bidirectional`, `design-stability-gate` | `design-checked` (M6) | Same artifact and gate |
| `declare-first`, `extract-matches` | `declare-extract` (M6) | One code-tier discipline |
| `test-per-item`, `negative-for-if`, `route-or-flag`, `untraced-code` | `covered` (M8) | All are coverage obligations |
| `tests-pass`, `contracts-on-in-ci` | `runs-green` (M8) | Both need execution evidence |
| `family-split`, `design-cross-model-review` | `independent` (M10) | Both are producer-independence obligations |
| `drift-status` | Item status (M11), an engine guarantee since D31 | Renamed for D29; D31 made it an engine invariant because no project check remained |
| `no-silent-spec-win`, `executable-decides`, `bounded-loop` | `reconciled` (M11) | Always applied together in one pass |
| `size-budget` | Unnamed D3 constraint (M3). The ratio's inputs `contract_items` and `code_items` are logged (I10). | D3 is a design constraint, not a pass/fail obligation. Its old `Contract size` check became logging. |
| `reject-after-fact` | Unnamed D14 principle (M10) plus the I3 verdict | Named only the verdict |

**Checks: 34 → 14 (I7), then 13 (D31).** One reason covers every merge: there is one check per rule family. Each predicate keeps its own class and disposition, so findings stay distinguishable for D14 and D26.

| Family | Old checks merged |
|---|---|
| `graph` | Identity, Derivation integrity |
| `authority` | Intent approval, Deferral (plus the new D28 approval and veto) |
| `ears-form` | EARS form |
| `test-trace` | Test trace |
| `coverage` | Coverage, Behavioural coverage, Negative case, Test routing |
| `run` | Execution, CI contracts |
| `independence` | Producer independence |
| `signatures` | Declaration order, Domain alignment, Signature equality |
| `status-log` (removed by D31) | Change impact, Change logging; now an engine invariant with unit tests (I7) |
| `reconciliation` | Disagreement review, Evidence precedence, Round limit |
| `plan` | Plan references, Plan prose |
| `tier-scope` | Subject scope, Subject leak, Refinement, Semantic leak |
| `design` | Design alignment, Design review, Architecture change |
| `untraced` | Execution trace |

Three old checks were folded into other parts:
- `Obligation coverage` checked the engine's own catalogue, not a project. It became catalogue validation, an engine unit test (P21).
- `Contract size` was a project-level measure of a design constraint (D3), not a pass/fail obligation. It became logging: I10 records `contract_items` and `code_items`, and the ratio is derived from them.
- `Submission verdict` only aggregated the other findings. It became the I3 verdict (P25).

**Records, enums and ports (P26).**

| Removed or changed | Now | Reason |
|---|---|---|
| `correction` record | `label` line in `change_log` | D26 still needs agreed-but-wrong; a line is enough |
| `declaration receipt` record | `submission.declaration` | Same producer and event |
| `routing record` | `item.route` / `route_reason` | A route belongs to an item, not a submission |
| `escalation` record and its 3 triggers | `queue_entry` kinds | D17's escalation rate stays readable from the log |
| 4-value status vocabulary | `ok` / `unverified` / `drift` | D29; renamed by D31 |
| 8-value reconcile outcome and its precedence | 4 outcomes plus `settled_by`; one outcome per reconcile | Precedence existed only to pick one value per record |
| 4 decision kinds and the redirect enum | `decide` / `defer` plus a `redirect[]` target list | A veto keeps its redirect (D28) without an enum |
| Dispositions Measure and Escalate | Plain logging; the loop outcome `escalated` | Measure was logging; escalation is a loop outcome, not a finding |
| Separate Kani and Verus rungs (7 rungs) | Counted under `compiler-type`; 5 rungs including `none` | Both are static proof |
| `items[].bindings[].rung` | `items[].rung`, with `binding` in the header | v04 builds one binding |
| 5 ports (plan, build, test, events, IDs) | `in` and `out` | The plan and IDs travel in the two directions |
| "Waiting on a human" as a status | Only in `queue_entry` | D29 has three states |
| `repair_ref` as the lineage key | `approval(decision, via?)` plus the digest's `refs[]` | A cascade spans several reconciles |
| UUID IDs (P12); `TST-NEG` prefix; `case:negative` tag | Readable prefixed IDs; `negative:{id}` | Humans read IDs in tags and contract messages |
| `.vibeloom/reconciles.jsonl`, `decisions.jsonl` | `change-log.jsonl` as the single store | Two copies could diverge |

**Sections and content.**

| Removed or moved | Now | Reason |
|---|---|---|
| M2, M4, M7, M12, I4 | Merged into M1, M3, M6, M11, I3; numbers retired | Same owner and topic; fewer sections |
| M1 parts table and size restatement | Pointers to M3 | Duplicated M3 |
| M6, M7, M8 rule tables | One paragraph per rule | The tables added structure without adding content |
| M5 higher- vs lower-tier subject nuance | One sentence in M5; mechanics in I7 `tier-scope` | Implementation detail |
| M9 language-status table | One-line D23 list in M9 | Only Rust is built in v04 |
| M10 roles table and "Who does what" table | One short list and one paragraph in M10 | A mapping of a few entries fits in prose |
| M10 "Checks VibeLoom owns" list and D14 rejection bullets | `covered`, `runs-green`, `independent`, plus one sentence mapping D14's grounds to `declare-extract`, `independent` and `traced` | They restated rules defined elsewhere |
| M12 human-touchpoint table; M11 direction table | `decide`/`defer` and the queue-kind list in M11; one sentence on direction | The touchpoints are the queue kinds |
| Trigger conditions for each queue kind in M11 | I8 outcome table. M11 keeps only the kind names and what the human may do with each. | One home for triggers (I8 also escalates a missing or disputed triviality classification, and repeated agreement against unchanged failing evidence). |
| M15 long glossary | Short primitives table | It restated M3, M5 and M11 |
| M17 and I12 ledger columns | Kept in this register | One home for traces; each doc keeps a compact [OPEN] table, as the writing rules require |
| I5 EARS-form table | I13 | One home for the grammar |
| I5 tag-rejection and coverage wording; M5 subject-leak parenthetical; M10 duplicate reviewer-family sentence | I7 `test-trace`, `coverage`, `tier-scope`; M10 `independent` | Repetition between docs (integration) |
| CI profile flags as activation evidence | I6 violation probe | Configuration does not show that contracts executed |
| Content-hash revision identity and problem-report reconciles | Fresh persisted revisions (I2, I13) and queue-only reports (I8) | Prevent revived approvals and invented reconciliation directions |
| I2 identity, I6 binding scope, M15 Kani/Verus parenthetical, I1 release-pinning bullet and M8 inline source URL | M3 `traced`; M9 (binding scope and Kani/Verus); I1 port sentence with M14/I12; M16 | One home per statement |
| I7 Owner and Input columns; I9 JSON example | Removed | Derivable from the rule column and I10 |
| Deployment tier in the enums, the subject table and the test-kind table | One sentence in M3; O3 LATER | Not needed for the Conduit experiment |
| C1 as a separate artifact | View generated from the PRD, LATER | D5: C1 is a view, not a requirement |
| Non-Rust binding tables (Python, Eiffel, Haskell, Scala, Dafny) | Kept only in the pre-simplify archive; the D23 list is in §1 | Not built in v04 (P10) |
| Conduit replay script, small-model best-of-k protocol and fixtures, rung-share formula, metric denominators | Kept only in the pre-simplify archive; D24 and D26 are in §1, the claims in §6 | Experiment protocol, not engine behaviour |
| 46 fixture rows (31 per-rule, 15 end-to-end) | 19 rows: 14 families plus 5 JAN3 end-to-end | One row per check family plus the JAN3 set |

**Trim pass (D31).** The pre-trim text is archived at `v04/archive/2026-12-15-pre-trim/`.

| Removed or moved | Now | Reason |
|---|---|---|
| `(Dn)` tags in both canon files | The "Where each decision is used" table in §1 | Agents need what is decided, not its trace |
| M13 claims under test, small-model question and January experiment | §6 | Research framing is for people |
| M14 roadmap and non-goals | D15, P14; delivery cut in I14; O7 in I12 | Already carried by the ledger |
| M9 bindings list and future-work lines | D23 | Only Rust is built in v04 |
| M16 references; evidence sentences (Tufano in M8, Wei in M11, Martin in M11, Meyer in M9); size rationale in M3; "fight the compiler" in M9; workbench wish in M11; `rust-lang/rust#128044` in I6 | §4, D3, D22, D27 | A rule keeps its normative sentence; its supporting evidence is for people |
| Concrete model names in the M11 loop example | Generic roles | D17 keeps the names |
| `status-log` check and the `item-status` named rule; its I11 fixture | I7 engine invariants and unit tests | A guarantee of the engine, not a property of a project. Checks 14 → 13, JAN3 checks 10 → 9, rules 11 → 10, fixtures 19 → 18 |
| `.vibeloom/queue.jsonl` and the duplicate stored queue | The change line's `queue[]`; a rebuildable cache in `items.json` | One store |
| 18 ID prefixes and `.vibeloom/id-registry.yaml` | 9 closed prefixes in the I13 table (P34); optional `kind` field | A prefix exists only where a check uses it, and the only distinction a check uses is EARS versus not |
| Digest veto, redirect on veto and superseded-veto refusal in JAN3; the veto steps of the downward-cascade fixture | LATER (I14) | Not needed for the January replay |
| Status name `check` | `unverified` | Avoids a clash with the `check` operation |
| Dates, the one-implementer assumption, the Conduit and VERIFAI references and the JAN3 label in I14; January provenance (P30) and the Conduit label note in I10; the I3 pointer to January provenance; "Conduit mini-replay" | §6 "Delivery plan"; the scope is now "v04.0"; the fixture is "change-stream replay" | Content that goes stale within a month does not belong in the canon (D30); the engine's scope and fixtures stay |
| Prose and tables encoding logic: I2 status table and evaluation paragraph; I3 verdict sentence; I7 disposition paragraph, `coverage` and `signatures` predicate text and the signatures order paragraph; I8 pass steps 1–6; the (a)–(c) sentence in M3 `approved-contract` | `pseudo` blocks `status`, `verdict`, `disposition`, `coverage`, `signatures`, `reconcile_pass` and `auto_accept` | D33: one machine-readable home per piece of logic |
| `<ID>`, `<X>`, `<F>`, `<pred>`, `<system>` and other angle-bracket placeholders in both canon files and this register (except verbatim ledger text) | `{id}`, `{x}`, `{f}`, `{pred}`, `{system}` and so on; one I1 sentence on host tokens | D33 as amended: one placeholder convention, BMad-style |
| `[PROPOSED Pn]` tags for the 29 accepted items; hedges such as "is [PROPOSED P4]" and "Proposed answer"; M17 row O6 | Plain decided text; O6 closed | D32 |
| Open questions O1, O2, O4, O5, O8–O10, O12–O14 and their M17/I12 rows; O7 in I1 and I12 | Decided text (D34); `item.aliases[]` added to the item shape; the `design` triviality predicate is now decidable (`trivial()` in M6); M17 and I12 are one line each (only O3); O7 in §6 | D34 |
| "v04 has no UX tier" (D34's O1 answer) | UX contract tier: `ux.md`, `UX-SCR`, `UX-REQ`, a UX subject row, a UX test-kind row, UX designer role, `realizes` to `UX-SCR`, UX in the size numerator | D35. D30 accounting: +1 tier, +2 prefixes, no new rules, checks or records |
| "Domain and UX IDs are to be proposed upstream to BMad later" (M3); "BMad or the host agent" (M10); M9's doubled Rust sentence; "about 3 rounds" (M11) and `ROUND_LIMIT` (I8); the M8 untestable sentences; the auto-accept condition names in I7 and I8 | §6 v05 note; "the host (for example BMad)"; one sentence; `max_rounds` (default 3) in both; one sentence; `auto_accept(rev)` and its three predicate names in M3, I7 and I8 | Host independence, one statement per fact, names an agent can follow |
| I1 "adapter duty" and "host tokens" bullets; "one thin adapter, for BMad or the host agent"; "BMad integration" in I14 | I1 adapter contract `adapter_conforms()` (a)–(g); "one thin adapter per host (for example BMad or OpenSpec)"; "host adapters (`adapter-{host}.md`)" | D36: the implementation is host-neutral; host mapping lives in per-host adapter docs |
| `signatures` on code outside a built binding; `coverage` accepting any negative test; ID/item mix-up and step numbers in I8; the `design` row's missing disposition; `auto_accept` without `def` | `in_built_binding()` guard (tests only, rung `test`; per D23); `negative_for(t, item.id)`; `item_by_id()`, phases 1–5; no finding plus an `architecture` entry; `def auto_accept(rev)` | Final-read fixes: UI code in non-built bindings would otherwise stay `incomplete` forever |
| References to `v04/experiments.md` and `v04/bindings.md` (M9, I10, §5) | Removed; the content stays in the pre-simplify archive | Ilya, 21:45Z: only the two canon files are in scope, and neither document will be written |

**Line targets** (methodology ≤230, implementation ≤380):
- These are targets from the cut table, not acceptance criteria. D30's criterion is that the total size and every count fall below the baseline.
- Final, measured after integration:
  - methodology 236 lines (baseline 324; misses the ≤230 target by 6);
  - implementation 416 lines (baseline 515; misses the ≤380 target by 36); I8 44/52, I10 42/66, I11 28/58;
  - this register 258 lines (baseline 118; allowed to grow). All three files: 910 lines (baseline 957).
- I12 moved to the end of the implementation as its closing [OPEN] section; section numbers are not ordinal.
- After the trim (D31): methodology 186 lines; implementation 405 (I8 44, I10 31, I11 27); the two canon files 591 (was 652; baseline 839). This register grew to 349 because it now holds the claims under test, the delivery plan, the decision-use table and the trim rows.
- After D32 and D33: methodology 194 lines, implementation 482 (I2 41, I3 35, I7 69, I8 67). Pseudo-code is vertical, so the implementation gained 79 lines but only about 4% in characters (40.5 KB → 42.0 KB). Line targets now track characters better than lines.
- After D34–D36 (open questions closed, UX tier, adapter contract): methodology 199 lines (16.8 KB), implementation 496 lines (42.6 KB). The two canon files are 59.5 KB, against 64.7 KB before the trim and 85.7 KB before the simplify run.

**First-principles pass (2026-12-15, 22:19Z onwards; D37, D38).** Ilya (22:19Z, verbatim): "do one more pass (agent-collab) that would attempt to further simplify both methodology and implementation. assume that execution agents are pretty smart. challenge the need for every single concept/entity/id/instruction. work from the first principles of vibeloom - we need to keep contract, system design and code consistent, allowing HITL at any level of contract and system design". The pre-pass text of all three files is archived at `v04/archive/2026-12-15-pre-first-principles/`. Every change to an earlier decision is listed in §7 for a yes or no.

- **Axioms used.** A1: three layers (contract, system design, code). A2: consistency both ways after a change at any tier. A3: a human can step in at any contract tier and in system design; a human edit is a first-class entry. A4: agents are capable; the canon keeps only obligations, machine-compared formats and exact blocking-check semantics.
- **Process.**
  - Step 1 (inventory and cut list): Claude, Codex and Gemini, run `55dc5abad02d`. Closed at the 3-round cap, then the post-cap fixes were approved by all three.
  - Gemini ran out of credits during step 2. Ilya (23:08Z): "Continue with Claude and Codex". Steps 2–3 ran as run `d87cba75fe65` with two model families (Claude and Codex), seeded with the cut list, the step-2 draft and the open findings.
  - Revise: 3 rounds, closed at the cap; ten findings were carried into the final step as exact replacements. Final: 3 rounds; the controller closed the run `with-disputes` (Claude approved round 3; Codex held two edge cases open). The coordinator then fixed both and made two follow-up one-line fixes; Codex approved those in a compact re-review limited to them, and Claude's compact check asked only for the host measurements, which are in the table below. The last edit (queueing a directly accepted agent proposal so its reason is logged) was made after both reviews and is unreviewed. Run report: `~/.local/state/agent-collab/d87cba75fe65/report.md`.
- **Section map (old → new).**

| Old | New |
|---|---|
| M0 (canon split, retired numbers), M1 intent by patterns, M3 layers and plan, M3 `approved-contract` | M1 Scope and canon; M2 Layers and authority (`approved`) |
| M3 `traced`, M5 EARS form and subject table | M3 Traceability and form (`traced`) |
| M6 `declare-extract`, M8 `covered` and `runs-green`, M9 Rust scope, M10 delegation and `independent` (test side) | M4 Verification and delegation (`verified`) |
| M5 refine/restate/leak, M6 design alignment, M10 `independent` (reviewer side), M11 entry, statuses, decisions and queue | M5 Reconciliation and human control (`reconciled`) |
| I1 | I1 Boundary and adapters |
| I2, I13 prefix and parent tables | I2 Items, IDs, status |
| I3 | I3 Submissions and verdict |
| I5, I6 | I4 Test evidence and Rust |
| I7 | I5 Checks |
| I8 | I6 Reconciliation and decisions |
| I9, I10 | I7 Interface and change log |
| I13 | I8 Files and EARS grammar |
| M15, M17, I11, I12, I14; parts of M1, M3, M8–M11, I5–I7, I10 | Cut or moved to this register; see §7 |

- **Counts (before → after).**

| List | Before → after |
|---|---|
| Rules | 10 → 4 (`approved`, `traced`, `verified`, `reconciled`) |
| Checks | 13 → 6 (5 mechanical, 1 judgment: `review`) |
| Statuses | 3 → 3 |
| Dispositions | 3 → 2 |
| Check classes / rungs | 3 → 0 / 5 → 0 |
| Item prefixes | 11 → 9 |
| Record prefixes | 5 → 3, plus `PDR` and `ADR` (D38) = 5 |
| Record types | 6 → 5 (`item`, `submission`, `change`, `decision`, `queue_entry`); D38 adds the decision-record format |
| Log line types | 3 → 1 |
| Queue kinds | 6 → 0 |
| Decision kinds | 2 kinds + verdicts → 1 `action` (3 values) |
| Fields | 114 → 66, plus `about` and `supersedes` (D38) = 68 (each named nested shape counted once) |
| Enum values | 77 → 28, plus derived `accepted`/`superseded` (D38) = 30 (a null verdict counts as absence) |
| Pseudo blocks | 9 → 6 |
| Fixtures | 18 → 0 |
| Sections | 24 → 13 (M1–M5, I1–I8) |
| Negative phrasings outside code | many → 0 (D37) |
| Lines | 698 → 661 (methodology 200 → 104; implementation 498 → 557, because pseudo is vertical) |
| Bytes | 61,451 → 38,399 (−38%; methodology 17,332 → 9,003, implementation 44,119 → 29,396; after the post-delivery fixes). |

- **Moved here from the canon** (content in the archive): the roles table and review-placement guidance (D7, D19, D35); the EARS→Rust mapping table, the verification ladder and Kani/Verus (D21, D22); automated review-quality assessment, `query graph-cut`, `untraced`, general Rust extraction, the generated C1 view and the deployment tier as later work (D31(5), D34 O9, O13); the workbench note (D27).
- **Post-delivery fixes (2026-12-16).** (1) I6: `reconcile_pass` raises the queue entry for every agent-initiated, non-downward pending revision before checking `approved`, so its reason is logged even when a direct accept promotes it in the same pass (promotion closes the entry); human edits and downward cascades are queued only as before. This makes the code match row 24. (2) M1: the sentence naming which block evaluates which rule now reads "`approved()` (I6) evaluates `approved`, and `reconcile_pass` (I6) evaluates `reconciled`". Both files: 38,239 → 38,399 B.
- **Standing dissents** (from the run, for the record):
  - Codex: `current_failure` means a current failing execution only; other blocking findings reach `drift` and repair through `confirmed_mismatch` and `contested`. The text follows this.
  - The final step closed at its 3-round cap with two Codex edge cases open (head of a pending-only parent on replay; persistence of an agent proposal's reason under a same-pass direct accept). The coordinator fixed both afterwards; Codex approved the fixes in a compact re-review limited to them; Claude had approved round 3 and proposed one of the fixes.

**D39 edit (2026-12-16).** The pre-edit text of all three files is archived at `v04/archive/2026-12-16-pre-d39/`.
- **Process.** A two-model run with Claude and Codex (`5ea32c7aa3d1`; Gemini still out of credits): one step, three rounds, closed `with-disputes`. The coordinator then fixed Codex's five open findings and added helper meanings it asked for; a full compact re-review followed. Claude approved. Codex approved everything except one non-blocking point, a few missing helper meanings, which the coordinator then added. That last addition is unreviewed.
- **What changed.**
  - M2 gains the 10x size goal sentence and the first-generation rule.
  - M5 replaces the veto with overrule-by-edit and a read-only digest.
  - I6 drops `in_digest`, `is_veto`, `vetoed` and acknowledgement. It gains `first_generation` (checked in `derive_children`), `replacement_requested` (a `reject` on a dispute entry), `digest` and `promoted_on` (log-derived, from the I2 repeated-pair convention), and `raise_queue`, `entry_open` and `derive_children` in pseudo.
  - I7's `query attention` takes `{since_change_id}`.
  - Every implementation section has its telegraphic prose rewritten. Helpers that are not self-evident have one-line meanings.
- **Sizes (bytes, before → after).**
  - Methodology: 9,003 → 9,525 (M2 +321, M5 +197).
  - Implementation: 29,396 → 37,834 (I1 +48, I2 +1,156, I3 +299, I4 +517, I5 +1,144, I6 +4,676, I7 +434, I8 +165).
  - Total: 38,399 → 47,359.
  - Above the coordinator's 40–42 KB band. I6 grew by the new first-generation, dispute-rejection and digest logic and the queue rules now in pseudo; I2 and I5 by the clarity pass and helper meanings.
  - Pseudo blocks: 6 → 5.
- **Noted, unchanged.** A first-generation child gets its queue entry from the pre-approval branch rather than the not-approved branch. It is one entry either way; both models judged it outcome-neutral. Codex's `current_failure` dissent stands.

**D40 edit (2026-12-16).** The M2 size sentence is removed (methodology 9,525 → 9,386 B). No other canon text referred to it.

**D41 edit (2026-12-16, v03 sweep).** Drafted by the coordinator. Two Codex reviews before it was applied found five major issues, all fixed: a removal's derived child repair competing with a second repair proposal (`settle` defers to a pending downward revision, and `generate_children` folds outstanding repair requests into the derivation), removal candidates inheriting checks meant for live items, a restored section leaving its pending removal open, an undone restoration staying open, and editorial classification changing when later reviews arrive (the first explicit `same_meaning` review is final). Methodology 9,386 → 10,367 B; implementation 37,834 → 40,733 B. No new rules, checks, records or prefixes: one new item field (`removed`), one new review field (`same_meaning`) and two pseudo helpers (`editorial`, `equivalent`).

v03 concepts left out of v04 on purpose (D41):

| v03 concept | Why it stays out of v04 | Revisit |
|---|---|---|
| Modes (`vibe`, `pm`, `dev`, `ux`, `expert`), delegated tiers, upgrade | One user; every contract tier's first generation already needs a direct accept (D39 row 20) | v05, for BMad users |
| Ubiquitous language (`TERM`), bounded contexts, value objects, container layers | Conduit and the dogfood project are small; `review` judges naming | v05, or when a project needs it |
| Brownfield import with confidence scores | v04 is a clean break and the dogfood project is greenfield; code hot-fixes are covered | v05 |
| `uncovered` (approved item without downstream realization) | Kept in substance: EARS test coverage catches unrealized behaviour end to end, and `review` judges design alignment. A "≥1 child" check would be wrong for many NFRs and constraints | — |

## 6. Claims under test (moved from M13 by D31)

The change log (I3) records checks, findings, reviews, escalations and pass totals (D26). Labels and direction-specific measures require separate analysis. Every claim is exploratory (P32).

| Research question | Measure |
|---|---|
| Does the 10x assumption hold (D3, D40)? | Contract items against extracted public signatures (P29); v04 logs neither count |
| Can human review of inconsistencies be confined to unresolved cases, subject to the human's approval and deferral duties (D17)? | Escalation rate and rounds to agreement or gap closure. Count gap entries separately from disputes. Both share a per-revision limit across passes. Agreement without gaps, a human decision on the revision or a changed review basis resets the count |
| How reliable are automatic resolutions (D17, D18)? | Independently labelled resolution quality and agreed-but-wrong rate (O12) |
| Which checks detect issues (D26)? | Findings per check and evaluation scope, including clean checks. Count review gaps separately from dissent and coverage findings. M4 gives the rung |
| How much can each binding verify at each level (D22)? | Share of items per verification rung and binding (P9) |
| How does reconciliation effort vary by direction (D20, D26)? | Pass totals for tokens and wall time. Mixed passes require external attribution by direction |

**Small models** (D24). Can a local open-weights model implement the code tier from VibeLoom specs using EARS-derived tests as the verifier for best-of-k sampling? The target is Ilya's M1 Max with 32 GB, primarily Qwen3-Coder-30B-A3B, with Devstral Small 2 24B as a second candidate.

**January experiment** (D26). Replay 15–20 scripted changes across entry tiers on RealWorld/Conduit for VERIFAI 2027 Stage 1, due 15 January 2027. In that run, correctness labels come from the scripted expected outcomes (O12).

**Delivery plan** (moved from I14 and I10 by D31; not fixed by Ilya):
- Build-stage question (O7, moved here by D34): pin v04 to the BMad release available on 21 Dec?
- v05 note (moved from M3 `traced`): domain and UX IDs are to be proposed upstream to BMad.
- Adapters (D36): `v04/adapter-bmad.md` and `v04/adapter-openspec.md` come in the next stage. The BMad adapter waits for the 19 December BMad re-check; the mapping research is in the vl+bmad thread.
- v04.0 (I14) was called JAN3: it targets the Conduit replay and change logging by 3 January 2027, a fallback date from the paper plan, so the experiment can run before 15 January (results frozen 8 January).
- It assumes one implementer working 21–27 December. If the restricted extractor is not ready on 27 December, I7's `incomplete` result stands and the missing measurement is reported.
- January provenance [P30]: in the Conduit run, a direct-call harness acts as the adapter and calls the models directly (for example Opus for tests and Astra for code). For each `work_id` it distinguishes evidence follow-ups by `change_id` and records each artifact's model and family and the revision-bound events declared → validated → filled → extracted. Direct calls make this record possible but do not establish order or family on their own. Getting the same provenance from BMad is a v05 question.

## 7. Decisions to confirm (first-principles pass, 2026-12-15)

The first-principles pass (D37, D38; Ilya, 22:19Z: "challenge the need for every single concept/entity/id/instruction") changed or dropped parts of earlier decisions. Each row names the decision it touches, the change, why, and what is lost. **Status: settled by D39** (Ilya, 2026-12-16 00:23:29Z and 00:23:59Z). The last column records the outcome. The pre-D39 text is archived at `v04/archive/2026-12-16-pre-d39/`.

| # | D | Change | Why | What is lost | D39 |
|---|---|---|---|---|---|
| 1 | D31 | Rules 10 → 4: `approved`, `traced`, `verified`, `reconciled`. The other rules become parts of these four or engine checks | Each remaining rule is one obligation the engine evaluates | Separate named rules such as `ears-in-tier`, `design-checked`, `independent` | Accepted |
| 2 | D31, D34 O14 | Checks 13 → 6: `graph`, `ears-form`, `coverage`, `run`, `signatures` (mechanical) and `review` (judgment, non-blocking; a disagreement makes the item `drift`). `authority`, `test-trace`, `independence`, `plan`, `tier-scope`, `design`, `reconciliation` merge into these; `untraced` is cut | One judgment check; every blocking check is mechanical and spelled out | Separate findings per concern (for example a decidable leak warning) | Accepted |
| 3 | D34 O14 | Dispositions 3 → 2 (`block`, `incomplete`); `flag` and `check_class` are cut | The binary split is what enforces "no heuristic blocks" | Machine-classified informational findings | Accepted |
| 4 | D1, D2 | Novelty, lineage and vision prose, and `tier-contract` as a rule, leave the canon. Deferral stays a recorded `defer` | Pitch; meta-rule | The DbC framing in the canon | Accepted |
| 5 | D2 | `revisit_on` and `FND-` are cut. A deferred entry stays visible and resurfaces when its targets are touched | Simpler | Scheduled revisit dates | Accepted |
| 6 | D3, D26 | The 10x size constraint and ratio counting (`contract_items`, `code_items`), `tokens`, `wall_time`, the `header` line, `direction`, per-reconcile rounds, `settled_by`, participant roles and the `RCN-` record are cut; only `change.rounds?` remains | No check reads them | The size target, experiment telemetry, and effort and rounds by direction | **Changed:** telemetry cut stands; the 10x constraint is back as one goal sentence in M2 (no check, no logging). **Superseded by D40:** the sentence is removed; 10x is an assumption only (§6) |
| 7 | D17, D18, D34 O12 | `label`, `model_agreed` and `agreed_but_wrong` are cut | Research only | In-log agreed-but-wrong analysis and correction labels | Accepted |
| 8 | D5, D34 O5 | `trivial` is cut. Human edits to design are a first-class entry. Downward design re-derivation applies after an independent review whose note carries the justification. Agent-initiated design changes are proposals whose queue `reason` carries the justification. A missing review or justification holds them | A3; `trivial` was vacuous | Human approval of non-trivial downward architecture changes; the separate `design` finding. Also: your direct accept of an agent-authored design revision stays held until a current independent review (and its justification) exists; your own edits to design are never held | Accepted |
| 9 | D5, D14, D34 O10 | The declaration-order proof, the host timestamps and "declare before filling" are cut. Declared = extracted is checked over the full public surface, with a persisted hot-fix baseline | Order can't be proven from inside VibeLoom, and consistency doesn't need it | Rejection for "not declared first"; `incomplete` for missing order evidence | Accepted |
| 10 | D7, D19, D35 | The roles table (including the UX designer) and review-placement guidance go to the register. The problem-report channel stays | Host-specific or ordinary practice | Roles in the canon | Accepted |
| 11 | D9 | The mechanical out-of-tier subject finding is cut; `review` judges leaks | One judgment check | A decidable leak warning | Accepted |
| 12 | D10, D11, D35 | Property/example routing, per-tier test kinds (including UX → UI end-to-end) and the tests-as-evals rationale are cut. Coverage, negative tests and a reasoned `untestable_reason` stay | No check reads them | Recorded test strategy and per-tier test kinds | Accepted |
| 13 | D13, D34 O9 | `untraced` is cut | Reachability proves no requirement | The public-signature reachability report | Accepted |
| 14 | D15, D31(1,2,5), D34 O3 | The v04.0/LATER table, fixtures (18 → 0), unit-test recipes and the [OPEN O3] tags leave the canon | Roadmap or test recipes; agents can't act on O3 | In-canon phasing, the fixture list, open-question tags | Accepted |
| 15 | D21, D22 | The EARS→Rust mapping table, the verification ladder and Kani/Verus go to the register. Active contracts and "unwanted behaviour = response, not precondition" stay | Ordinary implementation; nothing decides by rung | The binding cookbook and the rung metric | Accepted |
| 16 | D25, D31(4), D35 | `TST-CAS`, `L4-SIG` and `kind` on items are cut (item prefixes 11 → 9) | Nothing cites them | Identity across renames for tests and signatures; finer item labels | Accepted |
| 17 | D27, D34 O13 | The workbench note and `query graph-cut` go to the register | Downstream UI | A named future query | Accepted |
| 18 | D28, D32 | `approval`, `via`, `approval_root`, `refs[]`, the `reconcile` record, the digest queue kind and `decided_by` are replaced by one `decision(action: accept/reject/defer)` and an untyped `queue_entry` (queue kinds 6 → 0). Decisions are human-only by obligation. A human edit becomes current through an explicit `accept`, which can ride in the same `reconcile` call. The digest is derived by `query attention`. Condition (c) and the required `redirect` on reject stay | Every human action is accept, reject or defer on targets; the differences go in `reason` and `options[]` | Separate digest acknowledgement records, structured lineage reconstruction, a recorded identity of the decider | Accepted; wording corrected |
| 19 | D31(5), D34 O9, O13 | **Now in v04:** digest veto with redirect; superseded-veto refusal; semantic coverage, signature fit, plan restatement, tier scope and design alignment, all inside `review`; general `generate`. **To the register:** automated review-quality assessment, `query graph-cut`, `untraced`, general Rust extraction, the generated C1 view, the deployment tier. Adapters stay named and unwritten (D36) | Cutting the old LATER section would otherwise be invisible | The phased scope; v04 carries more semantic-review work | **Changed:** veto removed; overrule by editing or by accepting a replacement; `reject` on a dispute entry requests a replacement; digest is a read-only view in `query attention` |
| 20 | D28 (a reading, not a change) | First generation of a tier counts as downward derivation under the upstream accept | — | You may want a per-tier gate on first generation | **Changed:** the first generation of each contract tier needs a direct `accept`; system design unchanged |
| 21 | D30 | Size: the two files were 38.4 KB after the first-principles pass (61.5 KB before it). That size kept complete definitions for every blocking predicate and VibeLoom's own approval and dispute logic (D37) | Ilya, 23:08Z: size is a target, not a gate | — | Accepted; the KB target is dropped (D30 still applies) |
| 22 | D38 | Decision records come back as provenance: `spec/decisions.md`, append-only; `PDR-{nnn}` for any contract tier, `ADR-{nnn}` for system design (IDR and UDR fold into PDR; no `kind` field). Each record has `about` (item IDs, required) and optional `supersedes`; status `accepted`/`superseded` is derived. Content is unchecked; `graph` checks the references. Humans or agents (through `generate`) write them; the engine may pre-fill an ADR from a promoted design justification and a PDR from a decision's reason. Not a promotion gate | Ilya, 23:19Z and 23:21Z | — (additions: record prefixes 3 → 5, one file, two fields) | Accepted |
| 23 | D28 (problem reports) | A problem report raises a queue entry with no targets; its reason cites the item IDs, and it resurfaces when a pass touches a cited item. A decision on a report entry closes that entry and acts on nothing else | A decision on a report could otherwise acknowledge or veto unrelated revisions | A report's items as structured targets | Accepted |
| 24 | D28 (agent proposals) | `reconcile_pass` raises a queue entry for every agent-initiated proposal it examines, before promotion, so its reason is in the log even when you accept it directly in the same call; promotion closes the entry (added after the last model review; pseudo aligned in the post-delivery fixes) | Keeps the proposal's justification across restarts | — | Accepted; code aligned with the row |
| 25 | D28 (refusal) | If any decision in one `reconcile` call is invalid, or two accepts name competing revisions of one item, every decision in that call is refused and returned to you; the rest of the pass still runs | One simple, replay-safe rule | Partial application of a batch of decisions | Accepted |

## 8. v03 concept map (D42)

Every v03 concept, what happened to it, and its v04 home. "M" sections are in the methodology, "I" sections in the implementation. Sources: `v03/vibeloom-methodology.md` (vM), `v03/vibeloom-implementation.md` (vI) and `v03/vibeloom-templates.md` (vT).

Dispositions: **retained** (same guarantee, v04 home given); **changed** (the guarantee survives in a different mechanism, and the change is named); **delegated** (the host or a downstream document owns it; VibeLoom checks only the outcome); **retired** (deliberately dropped, with the decision); **deferred** (out of v04, kept for later).

| v03 concept | v03 source | Disposition | v04 home |
|---|---|---|---|
| codæ paradigm; VibeLoom as its instantiation | vM §1 | retained | `codæ.md`; M1 maps each principle to the sections that apply it (D45) |
| Principles 1–8 (live contract, contract as eval, human-mendable surface, traceability by ID, scoped generation, traces are evidence, false positives beat false negatives, decidability) | vM §2 | retained | M1 principles ("traces are evidence" renamed "Traces inform, decisions change", since evidence now means verification evidence) |
| When to use / not to use; non-goals (incl. "not a TDD methodology") | vM §3, §17 | retained | M1 fit, including freedom of development order |
| Contract, context, code, traces | vM §4 | changed | M3 layers (contract, system design, code); context became the computed slice (M2) and the handoff (M7); traces M8 |
| Governed code: source, tests, runtime, deployment, migrations, operational wiring | vM §4.3 | retained | M3 code layer: migrations, build and deployment configuration that components own; the deployment tier itself stays deferred (O3) |
| Lifecycle `draft` / `approved` | vM §4.1 | changed | M2 lifecycle states (pending, held, current, superseded, retired); M6 `approved` |
| Modes `vibe`, `pm`, `dev`, `ux`, `expert`; leads | vM §5 | retained | M6 modes; I2 `MODES` |
| Delegated auto-advance "only when structural eval passes and no semantic judgment requires escalation" | vM §5 | changed | M6, I9. Upstream approval requires sole candidacy, current sources, agreement and consistent executable evidence. The structural gate below covers both paths. Approved revisions await explicit reconciliation for promotion |
| vibe compact surface; private scaffolding | vM §5.1, vI §2.2 | changed | M6 `vibe` owns intent only and every other tier is delegated; the compact file layout is retired (one layout, I4) |
| Upgrade path between modes; upgrade heuristics | vM §5.2 | changed | M6 mode recommendation and recorded change. I1 counts and I9 reconsideration of pending revisions replace one-way migration. Existing promotions stand |
| ux mode: designer-led, PM peer, mockups drive product; product + UX co-synthesis | vM §5.3, §16 | changed | M5, M6. Mockups lead in `ux`. Both `pm` and `ux` allow co-synthesis. Tier ownership replaces separate peer approval |
| `intent` (`CAP`, `CST`); `defaults`, Tech Stack per layer (`DEF`), per-container overrides; free intent prose | vM §6.1 | changed | M3 capability; constraint typed `limit`, `default` or `mandate` (I3 `constraint_type`); an override is an item that `departs from` a default with a decision record; a product constraint may name a container layer; free prose is provenance |
| PRD `OBJ`, `KR`, `MET`, `FR`, `NFR` | vM §6.2 | changed | M3 objective, key result, metric, functional and non-functional requirement. Vocabulary retained, derivation changes below |
| USM `EPIC`, `FLOW`, `STORY`, `ACC`, `MS` | vM §6.2 | changed | M3 epic, flow, story, acceptance criterion, milestone. Vocabulary retained, derivation changes below |
| Domain `TERM`, `BC`, `AGG`, `ENT`, `VO`, `INV` | vM §6.2 | changed | M3 term, bounded context, aggregate, entity, value object, invariant. Vocabulary retained, derivation changes below |
| EARS as a structured field | vM §6.2 | changed | M2 EARS statement; EARS is the form of every requirement kind (D8) |
| UX `VIEW`, `INT`, `UXC`, `MOCK`; mockups as evidence | vM §6.3 | changed | M3 screen, interaction, UX constraint; mockups as provenance on screens. Vocabulary retained, derivation changes below |
| System `EXT`, `TB`, `SNFR`, `CONT`, `CMP`, `IF`, `DEP`, `BEH`, `NOTE` | vM §6.4, vI §5.1 | changed | M3 external system (actors included), trust boundary (`separates` its containers), container, component, interface, `depends on`, system requirement (subject "the system" for system-wide NFRs and behaviours, or a container or component), component text (notes) |
| Container `layer`; one bounded context per domain component; monolith vs multi-service | vM §6.5, vI §6.3–6.4 | retained | M3 container layers and `hosts`; domain components may share a container or have one each; I7 `graph` |
| Component `owned_paths`, `owned_interfaces`, `bounded_context`; component as the unit of ownership | vI §6.4, vM §8.1 | retained | M3 component meaning, `owns`, interface, `hosts`; I3 `owns[]` |
| Context artifacts (`AGENTS.md`, `CLAUDE.md`) as derived generation guidance; BDD scenarios | vM §4.2, §7 | changed | M2 slice, M7 handoff. I7 `slice_current` recomputes membership, bindings, records, signatures, criteria and scope. Stale work requires a fresh handoff. EARS replaces Gherkin (D8) |
| Decision context = load-bearing decisions; `load_bearing` flag | vM §7, §11.1 | changed | M8: accepted records enter every slice as provenance; superseded records stay as history; a binding decision is restated as an item (review criterion Binding decisions) |
| Contract Graph, derivation DAG, roots; knowledge graph with provenance in traces | vM §8, §8.2, §11 | retained | M2 graph; M3 `derives from`; M8 traces |
| Statuses `current`, `stale`, `uncovered`, `dangling`, `drifted`, `obsolete` | vM §9, vI §10 | changed | M5 status (`ok`, `unverified`, `drift`, D29). Checks report missing realizations and dangling links. An unresolved review gap also leaves the revision uncovered. Purpose review can propose removal |
| Cognitive surface | vM §10 | retained | M1 bounded human surface (definition only; D40) |
| Trace families `approval`, `generation`, `eval`, `code-sync`, `decision`, `import`; `trace_id`, `kind`, `timestamp` | vM §11, vI §8 | changed | I3 `change` records pass evaluations including successful checks and exact scope, generations, lifecycle, approvals, requests and validated answers. `roots` links shared continuations. Submissions retain code evidence. Standalone item checks and queries remain read-only and their historical eval traces are retired |
| Reconstructability principle | vI §8 | changed | M8 and I3–I6 reconstruct recorded passes using versioned authoritative history, immutable revisions, configuration, snapshots and accepted code. Standalone inspections and delegated execution internals are outside the log |
| Late-fetch events | vI §8.3 | changed | M4 review criterion Evidence (the reviewer's pack sufficed); a host that lacks context files a problem report. Event logging retired |
| Trace-derived proposals | vI §8.8 | deferred | M8: traces inform proposals only through a human decision; automatic proposal generation stays future work |
| Graph cache and `trace_index` | vI §9 | changed | I4. Queries use all authoritative files, including work histories and decision records, accepted code and working paths. The stored index is retired |
| Decision records `IDR`, `PDR`, `UDR`, `ADR`, `general`; dual-ID model; markdown as a derived view | vM §11.1, vI §8.5 | changed | M8, I3–I4. IDR and UDR fold into PDR (D38). Empty `about` denotes process. The append-only file is authoritative. `decision_id` identifies a human decision and `justifies` the exact design revision |
| ID registry, retired IDs, dated trace IDs, parent-scoped IDs, packet-local finding IDs | vI §5 | changed | M2, I2–I3. Global next-unused allocation per prefix replaces scoped and dated IDs. The store retains item history. Check, typed subjects, detail and evaluation locate findings. CHG IDs distinguish attempts. Unchanged work may reuse its ID to answer the latest waiting attempt’s evidence request. I7–I8 re-evaluate all evidence |
| Operations `init`, `import`, `generate`, `eval`, `review`, `reconcile`, `approve`, `status` | vM §12, vI §15 | changed | M2 operations table; I1 `init`, `import`, `generate`, `check`, `reconcile` (with `accept`), `query` |
| Init writes the initial mode | vI §15.7 | retained | I1 `init`: the first change line records the mode |
| Review and reconciliation packets; write-capable user notes | vM §13, vI §11 | changed | M2 review cuts include cited items on reports. M6 and I3 require the human decision reason |
| `review` fixes its target and does not propagate | vM §12, vI §15.3 | retired | D20. Changes reach transitive dependents and one review hop to parents and separated containers, including former endpoints (M5, I6, I9). The review walk ends when its entries close (M6) |
| Reconcile as a user-initiated operation; directions (preserve contract, amend contract, user-defined) | vM §12, vI §15.4 | changed | D17/D20. Every pass reconciles, and only `reconcile` promotes. Approved work can await the next such pass (M4–M5, I9). Decisions determine direction (uphold, accept an upward proposal or edit) |
| Structural eval, semantic eval dimensions | vM §14.1–14.2 | changed | M4 six checks. Review judges tier boundaries and citation-only plan references. An unresolved refinement gap calls for realization or human judgment independently of dissent (I6, I8–I9). The single valid plan must cite the story, its epic or its flow for story coverage. I7 blocks invalid plan changes |
| Context sufficiency (a structural check in v03) | vM §14.1 | changed | Moved to the heuristic rung: review criterion Evidence, because sufficiency is a judgment |
| Verification ladder; promotion of checks up the ladder | vM §2 p8, §14.3 | retained | M4 ladder |
| Change classification | vM §15 | changed | M5 change classes. Editorial requires unchanged structure and independent confirmation of unchanged meaning before promotion (I6) |
| Workflow shapes | vM §16 | changed | M5 typical starts (goals, not step lists, D37) |
| Cache, state, runs split; recovery from traces | vI §3 | changed | I4: every stored file is authoritative, `query` views are rebuilt, operations commit atomically, missing history stops the engine |
| Engine vs skill responsibilities | vI §1, §4 | changed | M4: VibeLoom computes decidable and mechanical checks; meaning is judged by `review` and humans. Routing and decomposition are delegated to the host (M7) |
| Validation registry and runner families | vM §14.3, vI §7 | changed | I3 scoped runner IDs and I7 validated results. Invocation is delegated. Family changes below |
| Schema versions and extension policy (major opt-in; older traces readable forever) | vI §8.7 | changed | I3 `schema` accepts additive minor changes and ignores unknown fields within the current major. Readers refuse every other major with file and version |
| Generation cost | vI §8.3 | changed | I3 `change.cost` per pass (tokens and wall time); per-generation and monetary cost retired |
| Approval units | vI §6.1 | changed | M6, I9. Decisions in a batch stand or fall together. Promotion is per revision. Across batches the latest eligible direct accept wins per item. Structural units retired with per-file approval |
| Multi-basis staleness lookup | vI §10 | changed | I6 recomputes the transitive item basis. Review code inputs cover only directly linked tests, signatures and assertions plus component-owned paths. Plan edits preserve handoff slices and executable evidence. I8–I9 check derivation sources and import parents |
| Task templates (Design-by-Contract structure), versioning | vI §12 | changed | M7 handoff as a contract for delegated work; internal generation reads a pack (M2, I6) and is governed by the review criteria and the checks. Template versioning retired |
| Dispatch plans, waves, subagent header, budgets, read boundaries, no direct subagent communication | vI §13 | delegated | D12, D13: the host plans and dispatches; VibeLoom sees only handoffs, submissions and problem reports, and checks write scope after the fact (M7) |
| Patch staging, write-scope validation, atomic apply | vI §14 | changed | Pending revisions for spec; M4 `graph` write scope and I7 `scope` for code; I4 atomic commits for the engine's own files. Working-tree isolation of rejected code is delegated to the host (M7) |
| Import with per-candidate confidence; evidence scan | vI §8.6, §15.8 | changed | M8, I8–I9. Earlier tiers in the scan resolve first and intended parents must be current or editorially equivalent. The review cut carries candidate evidence. Mode-specific inference emphasis retired |
| Templates as canonical source; extraction and round-trip checks | vI §17 | changed | Templates are outside the canon (D45). I6 `method_text(task,tiers)` fixes what each holds, derived from the canon; I4 file formats are the canonical v04 formats. Extraction is a build concern |
| Approver identity on approval traces | vI §8.1 | retained | M6 decisions record the human; I3 `decision.by` |
| Amending the contract to preserve downstream behaviour | vM §12 | retained | M5 direction "Amend upstream"; upward proposals need a direct accept (M6) |
| Code edited outside the workflow (code-sync drift) | vI §8.2 | retained | M5, I5 `unsubmitted` and I9 report entries |
| Promote binding decisions to IDed items | vM §7, vI §8.5 | retained | M4 review criterion Binding decisions; M8 |
| Deployment target per container | vM §6.4 | retained | M3 container text names its deployment target |
| Ambient defaults reaching every layer | vM §6.1 | retained | M2 slice: every constraint that binds the items; M3 binding of limits, mandates and defaults |
| Reconciliation oscillation (loop detection) | vT, reconcile task | changed | M5–M6, I6, I8–I9. Fixed pass population and bounded rounds replace loop detection. Dissent and gap responses share a per-revision count until agreement without gaps, a human decision or a changed review basis. Persistent gaps target the revision. Acceptance confirms child completeness while the cited review remains latest. Rejection redirects derivation or editing to named items. Requested alternatives enter later passes and go directly to a human |
| Implementation acceptance criteria (conformance) | vI §16 | deferred | Executable acceptance tests belong to the build stage; the canon states invariants that they will test |
| Addressable mockups (`MOCK`) cited by several items | vI §5.1 | changed | Mockups are provenance attached to each item they inform (I3 `provenance[]`); they have no IDs of their own |
| Import-wide aggregate (scan results, counts, confidence distribution); candidate ranking | vI §8.6, §15.8 | changed | I1 `query import` projects the I3 scan summary, candidates and confidence counts per import, including zero candidates. Ranking is delegated |
| Explicit user marking of obsolete items | vI §10 | changed | A human removes the item directly (a removal revision); review criterion Purpose proposes removals |
| Mode-specific status presentation ("one-screen report" in `vibe`) | vI §15.6 | delegated | `query status` returns one result; its presentation belongs to whatever shows it |
| Current mode in `status` | vI §15.6 | retained | I1 `query status` returns the mode in force |
| Optional intent seed at `init` | vI §15.7 | changed | I1 and I8. Initial seed includes prose and provenance paths and enters intent generation |
| Review ranking by severity, then upstream depth | vI §15.4 | changed | I1 `query attention` orders entries by impact, then by tier from intent down |
| Runner inputs and outputs declared in the registry | vI §7 | changed | I3 runner identity, family and scope. I7 binds reported results to work, revision and artifact inputs. Invocation stays outside the engine |
| Editable recommendations in review packets | vM §13 | changed | Recommendations are made by the review walk when it presents an entry and are not stored; the human's reasoning is the decision's reason, and alternatives are pending revisions |
| Approval traces as the non-regenerable approval baseline, with content fingerprints | vI §8.1 | retained | I3, I4. The promotion line pins the digest of the immutable item. Loads compare content with the store and log |
| "Requires structural eval pass" before approval | vM §12, vI §15.5 | changed | M6, I7 `guards`. Both paths hold on candidate structural blocks and newly introduced blocks anywhere, including neighbours, plan and code links. Deliberate removals expose dangling links for repair and retain ownership checks |
| Artifact identity and scope metadata (`artifact_id`, `scope_kind`, `scope_id`, `timestamp`) | vI §6.1–6.2 | changed | Item identity (I2), component ownership (M3 `owns`) and `change.at` |
| User-added findings in review packets | vM §13 | changed | A human files a problem report (M2); findings come only from checks |
| Advisory findings | vM §14.2 | retired | Only `block` and `incomplete` exist (§7 row 3); advisory judgment is the review's note |
| Version mismatch surfaced as a status finding | vI §8.7 | changed | I3 refuses any other major with the file and version (I4 durability) |
| Status per tier and per scope | vI §10 | changed | I1 `query status` accepts item IDs, tier or component. Component scope is its computed slice |
| A failed task does not block its wave | vI §13.3 | delegated | Dispatch belongs to the host; VibeLoom evaluates each submission on its own |
| Failed output kept for inspection | vI §14 | delegated | Rejected code stays with the host; the submission record and its findings stay in the trace |
| Generated BDD or contract tests, interface conformance, smoke or deployment checks | vI §7 | changed | EARS-derived tests use `tests`. Interface conformance uses signature comparison and tests. Smoke uses `smoke`. Deployment checks remain deferred (O3) |
| Import evidence scan | vI §15.8 | retained | I3 `scan` on `generation.summary`, including files, languages, tests and candidate count |

**Derivation changes from v03.** Permitted derivation edges are defined by the M3 kinds table. The changes below are deliberate; the vocabulary survived, but these guarantees changed.

| Kind | v03 permitted basis | v04 basis | What replaces the dropped edge |
|---|---|---|---|
| Default | Capability or constraint | Root (a typed intent constraint) | Defaults are intent constraints; their reach comes from binding, not lineage |
| Functional requirement | Capability, optionally objective or story | Capability, trait or scenario, optionally objective | Stories derive from requirements through epics; a requirement never rests on a story |
| Epic | Capability or objective | Functional requirement, optionally objective | Every epic carries at least one requirement, so coverage is checkable |
| Milestone | Stories, optionally objective | Stories | Objectives are reached through the stories' requirements |
| Term, bounded context | Capability or story | Story or product requirement | Capabilities reach the domain through product requirements |
| Screen | Capability, story or flow | Story | Flows and capabilities reach screens through stories |
| UX constraint | Constraint or default | Product constraint, non-functional requirement or story | Intent constraints bind UX through binding and product constraints |
| External system | Capability or functional requirement | Product requirement | Capabilities reach design through product requirements |
| Trust boundary | Constraint, system NFR or NFR | Non-functional requirement or product constraint | System-wide qualities are system requirements with subject "the system" |
| Container | Functional requirement, story or capability | Product, domain or UX item | Capabilities and stories reach design through product, domain and UX items |
| Objective | Capability | Capability or trait | Traits can motivate objectives |
| Non-functional requirement | Constraint or objective | Constraint, trait or objective | Traits can motivate qualities |
| Story | Epic or flow | Epic or flow; may add product kinds | A story may cite the requirements it delivers |
| Invariant | Scoped to an aggregate | Exactly one aggregate; may add stories and product requirements | An invariant may cite where its rule comes from |
| Component | Belongs to exactly one container | Exactly one container and at least one product, domain or UX item | Every component states what it serves, so coverage and purpose are checkable |
| System-wide requirement | NFR or constraint | Product requirement, container or component, optionally domain and UX items (subject "the system" when system-wide) | The system subject binds all containers and components (M3, I6) |
| Aggregate, entity | Bounded context or aggregate respectively | Same single parent, optionally stories | Stories add semantic context |
| Mockup | Capability or constraint | Provenance on the items informed | A shared path replaces an independent item |
| Dependency, local behaviour, note | Structured component content | Dependency relation, system requirement or component text | The behaviour gains an item and explicit derivation |
| Interface | Not a graph node | Exactly one component | Interfaces became items so signatures can realize them |

## 9. codæ reconciliation (D45, to confirm)

`codæ.md` was written from the v0.3 manifesto (`v03/codæ-manifesto.html`, May 2026) and reconciled upward to D1–D44. Each row is a difference Ilya can overrule.

| # | Manifesto v0.3 | v04 decisions | `codæ.md` |
|---|---|---|---|
| 1 | "Industry-promised 10×–100× productivity gain"; the contract is "~24% of code"; "small enough for humans to mend" | D40: size is an unverified assumption with no effect on the canon. The 24% source (Vasilopoulos, Feb 2026) fails the citation rule | No size or productivity claim. The control surface is "bounded enough for a human to mend". Say so if the assumption should appear, labelled as one |
| 2 | The atoms are "specs" | v04 calls them items | "Item" |
| 3 | Tiers are intent, product, UX, system, runtime | Intent, product, story map, domain, UX; system design is its own layer; no runtime tier | Tiers are not named: they "run from intent down to the boundary where generated work begins". Naming them is the method's job |
| 4 | The contract includes the system tier | System design is agent-declared, human-editable and approved under an upstream accept | "An item takes effect only under a human decision". Which layers count as contract is left to the method. D47: design stays an example of governed work, and M2 Layer reads system design as governed work that is held as items. D53: codæ's Tier row speaks of contract tiers, so M2 may call system design and code tiers |
| 5 | "Drift returns to the contract — never to the factory floor"; humans stay out of generated code | Changes enter at any tier, hot-fixes included, and propagate both ways. Humans keep access to the code | Principle "Two-way reconciliation"; "Humans keep access to everything generated" |
| 6 | "Humans mend. Agents compile." | M1 Fit: deterministic compilation lies outside the method | "Agents derive, generate, verify and repair". The compiler stays as a precedent, with checks standing in for its determinism |
| 7 | Ladder numbered from semantic eval (rung 1) up to structural checks (rung 3) | Rungs are decidable, mechanical and heuristic | The three rungs by those names. The ranking of code evidence stays in M4 |
| 8 | "Many agents" in specialized roles | Roles are responsibilities; author and reviewer are independent | Not in codæ. Roles and independence stay in the methodology |
| 9 | An evidence essay with citations, most from H1 2026 or 2025 | Citation rule; the canon holds no evidence | No citations and no numbers. The essay stays outside the canon |
| 10 | Ends by naming `vibeloom-methodology.md` | No file names anything downstream | Names no other document and no tool |
| 11 | Positions codæ against spec-first, spec-anchored and spec-as-source | Not decided | Left to the essay. The "Whole-system" property keeps the substance |
| 12 | Principles are spread through the prose | M1 listed ten | §3 lists twelve: M1's ten plus "Explicit obligations" and "Two-way reconciliation", which were M1's opening sentences |
| 13 | A definition, then four parts (specs, graph, obligations, checks) | D47: structured definitions and fewer concepts | §2 is one table of ten terms. The four properties added in D45 (tiered, authoritative, durable, whole-system) are folded into the Tier and Governed work rows and two principles |
