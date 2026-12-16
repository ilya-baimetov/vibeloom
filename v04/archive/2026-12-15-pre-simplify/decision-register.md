# VibeLoom v04 decision register

Resolves the `(Dn)`, `[PROPOSED Pn]` and `[OPEN On]` tags used in `vibeloom-methodology.md` and `vibeloom-implementation.md`.

## 1. Decision ledger (D1–D27)

Verbatim from Ilya's v04 decision ledger (2026-12-14/15 unless marked). Supersessions are noted inline: D12 is superseded in part by D13 (and D14); D17 supersedes the earlier rule "bring every disagreement to the human"; where two items conflict, the later one wins.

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

## 2. Proposed items (P1–P24)

Not yet Ilya decisions. Marked `[PROPOSED Pn]` inline.

| ID | Ledger | Statement | Used in |
|---|---|---|---|
| P1 | D7 | Reviewer/QA from a different model family. | M10, I3 |
| P2 | D8 | Tier-scoped subject. | M5, M15, I7, I11 |
| P3 | D8 | Refine, never restate. | M5, M15, I7, I11 |
| P4 | D8 | EARS-only. | M5 |
| P5 | D10 | Per-tier test kinds. | M8, I5 |
| P6 | D15 | Core, ports and one adapter. | I1, I3 |
| P7 | D19 | Review at gates and at end of build; goals plus completion criteria; report-problem tool; independence ≠ forced delegation. | M10, M12, M15, I1, I3, I8 |
| P8 | D21 | EARS→Rust mapping. | M9, I6 |
| P9 | D22 | Ladder and rung shares. | M9, M13, M15, I6, I10 |
| P10 | D23 | Only Rust built; the others as tables. | M9, I6 |
| P11 | D27 | JSON query API; shells are downstream. | M12, I9 |
| P12 | D25 | ID grammar sketch. | M3, I2, I5, I6 |
| P13 | D22, D26 | The split between rung and check class. | M9, M13, M15, I6, I7, I10 |
| P14 | OOS | The out-of-scope list. | M14 |
| P15 | D5, D10, D20, D25 | Item record, link kinds, traversal, no graph database, status enum. | M3, M11, M15, I2, I5 |
| P16 | D5, D14 | Declaration receipt, signature normalization and comparison. | I4 |
| P17 | D13, D14 | Handoff (contract slice, goals and completion criteria), per-artifact submission and provenance record, rejection return to the host. | I3, I5 |
| P18 | D26 | JSONL change log (findings[].check_class, items[].bindings[].rung, model_agreed), metric denominators, append-only corrections, Conduit replay protocol, small-model best-of-k protocol. | I1, I6, I7, I10 |
| P19 | D12, D13, D15, D27 | CLI and library operations (generate, check, reconcile, query), shared JSON results, and human-decision input through reconcile. | I9 |
| P20 | D2, D9, D10, D13, D14 | Dispositions beyond the ledger's blocks and flags (Measure, Escalate, Incomplete), the behavioural-coverage check, and handling of incomplete evidence. | I5, I6, I7 |
| P21 | D2, D3, D5, D6, D8–D10, D12–D18, D20–D22, D24–D27, OOS | Acceptance fixtures (I11). | I11 |
| P22 | D10, D14 | Test-tag syntax and routing record. | I5 |
| P23 | D27 | v04 core runs as a CLI and library, with no server. | I9 |
| P24 | D2, D5, D16–D20, D26 | Reconcile-loop records and rules (I8): model assignment, configurable round limit, accept/reject verdicts with redirect, a new pass after any human decision, single-valued outcome precedence, model_agreed, escalation and deferral records, and approval of contract items re-derived downward before they become current. | I1, I8, I9, I10, I11 |

## 3. Open questions (O1–O14)

Undecided. Marked `[OPEN On]` inline. O1–O6 and O14 close the methodology (M17); O7–O13 close the implementation (I12).

| ID | Ledger | Question | Used in |
|---|---|---|---|
| O1 | D4, D7 | Where does UX sit, and are mockups contract evidence? | M0, M2, M10, M17 |
| O2 | D5, D16, D17 | Can an upward reconciliation the models agree on change an approved contract item, or only propose the change? | M11, M17, I8 |
| O3 | D5, D9 | Where does the deployment tier sit, and who approves it? | M3, M5, M15, M17, I10 |
| O4 | D5 | The chain USM → domain is decided. Open: may a domain item also carry supplementary links to PRD items, such as data-residency constraints? | M3, M17, I2 |
| O5 | D5 | What counts as a "trivial" architecture change? | M6, M12, M17, I7, I8 |
| O6 | D3 | What is the code counting unit, and how is the budget judged before code exists? | M0, M3, M4, M13, M15, M17, I7, I10, I11 |
| O7 | D15 | Pin v04 to the BMad release available on Dec 21? | M0, M14, I1, I12 |
| O8 | D21, D25 | Exact grammar, namespaces, allocation. This includes UUIDs versus readable local IDs: EARS IDs appear in contract messages and test tags that humans read (D21). | M3, I2, I5, I6, I12 |
| O9 | D13 | How fine-grained is "untraced code"? | M10, I5, I7, I12 |
| O10 | D5, D14 | What evidence establishes declaration order and producer family when host records are incomplete? | I1, I3, I4, I7, I12 |
| O11 | D20 | Which status vocabulary separates stale evidence from confirmed drift? | M11, I2, I10, I12 |
| O12 | D26 | How do agreed-but-wrong cases get independent labels? | M13, I8, I10, I12 |
| O13 | D27 | Which queries are essential for dogfooding? | M0, I9, I12 |
| O14 | D2, D9, D10, D13 | Do leaks, untestable items and untraced code block (D2) or only flag? | M0, M4, M5, M8, M10, M17, I5, I7, I11 |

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
