# VibeLoom v04 decision register

This register resolves the `(Dn)`, `[PROPOSED Pn]` and `[OPEN On]` tags used in `vibeloom-methodology.md` and `vibeloom-implementation.md`. It also records everything removed from or moved out of the canon (§5).

## 1. Decision ledger (D1–D30)

The entries are verbatim from Ilya's v04 decision ledger (2026-12-14/15 unless marked). Where two items conflict, the later one wins. Supersessions:
- D12 is superseded in part by D13.
- D17 supersedes the earlier rule "bring every disagreement to the human".
- D28 supersedes P24's downward-approval clause.
- D29 closes O11.
- D30 governs canon size.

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

## 2. Proposed items (P1–P33)

These are not yet Ilya decisions. They are marked `[PROPOSED Pn]` inline. A superseded item is no longer cited in the canon. The "Used in" column lists every section that cites the tag.

| ID | Ledger | Statement | Status | Used in |
|---|---|---|---|---|
| P1 | D7 | The reviewer/QA is a different model, from another family wherever one is configured. | Proposed | M10 |
| P2 | D8 | Tier-scoped EARS subject. | Proposed; deployment row removed (P31) | M5, I13 |
| P3 | D8 | Refine, never restate. | Proposed | M5 |
| P4 | D8 | EARS-only, with no Gherkin layer. | Proposed | M5 |
| P5 | D10 | Per-tier test kinds. | Proposed; deployment row removed (P31) | M8, I5 |
| P6 | D15 | Core independent of the host; one thin adapter with no orchestration. | Proposed; five-port wording superseded by P26 | I1, I3 |
| P7 | D19 | Review at gates and at the end of a build; goals plus completion criteria; report-problem tool; independence ≠ forced delegation. | Proposed | M11, I1, I3, I8 |
| P8 | D21 | EARS→Rust `contracts` mapping. | Proposed; readable IDs in message strings (P28) | M9, I6 |
| P9 | D22 | Verification ladder; one rung logged per item. | Proposed; rung list per P26; rung-share formula moved (§5) | M9, M13, M15, I6 |
| P10 | D23 | Only Rust is built in v04. | Proposed; non-Rust tables moved (§5) | M9, I6 |
| P11 | D27 | JSON query API; shells are downstream. | Proposed; `query graph-cut` is LATER (P31) | M11, I9 |
| P12 | D25 | ID grammar sketch (UUID form). | **Superseded** by P28 | — |
| P13 | D22, D26 | Rung and check class are distinct; `check_class` records D26's "rung that caught each issue". | Proposed | M9, M13, M15, I6, I7, I10 |
| P14 | OOS | The out-of-scope list. | Proposed | M14 |
| P15 | D5, D10, D20, D25 | Link kinds, traversal, in-memory index, no graph database. | Proposed; status enum superseded by D29; record fields by P26 | M3, I2, I5 |
| P16 | D5, D14 | Signature normalization and comparison. | Proposed; declaration receipt folded into `submission` (P26) | I3 |
| P17 | D13, D14 | Handoff with the contract slice, goals and completion criteria; per-artifact submission with provenance; rejection returned to the host. | Proposed | I3 |
| P18 | D26 | JSONL change log, metric denominators, append-only corrections, Conduit replay protocol, best-of-k protocol. | **Superseded** by P26 (schema; corrections become `label` lines); protocols and denominators moved (§5) | — |
| P19 | D12, D13, D15, D27 | CLI and library operations, shared JSON results, human decisions through `reconcile`. | Proposed | I9 |
| P20 | D2, D9, D10, D13, D14 | Extra dispositions (Measure, Escalate, Incomplete), behavioural coverage, incomplete evidence. | **Superseded** by P25 and P26 | — |
| P21 | D2, D3, D5, D6, D8–D10, D12–D18, D20–D22, D24–D29, OOS | Acceptance fixtures (I11) and the catalogue-validation unit test. | Proposed; 46 → 19 rows (§5) | I7, I11 |
| P22 | D10, D14 | Test tags `ears:<ID>` and `negative:<ID>`. | Proposed; routing record moved onto `item` (P26) | M8, I5 |
| P23 | D27 | v04 core runs as a CLI and library, with no server. | Proposed | I9 |
| P24 | D2, D5, D16–D20, D26 | Reconcile-loop records and rules. | **Superseded**: the downward-approval clause by D28; outcome precedence and the escalation and deferral records by P26. P26 carries over the round limit, verdicts with redirect, a new pass after a decision, and `model_agreed`. | — |
| P25 | D2, D9, D10, D13, D14 | Blocking policy. Only decidable and mechanical predicates block; heuristic predicates flag. A confirmed violation keeps the item out of `ok` until it is reconciled (D2 read as a block on status). `incomplete` never passes. Submission verdict: any `block` gives `reject`, even alongside `incomplete`; otherwise any `incomplete` withholds the verdict (no value); otherwise `accept`. A `defer` keeps status and disposition. Narrows O14. | Proposed (new) | M3, M5, M8, M10, M15, M17, I2, I3, I5, I6, I7, I8, I11 |
| P26 | D2, D5, D14, D16–D20, D26, D28, D29 | Simplified state space. Details below the table. Partly supersedes P6, P15–P18, P20, P22 and P24. | Proposed (new) | M3, M9, M11, M15, I1, I2, I3, I5, I6, I7, I8, I9, I10, I11 |
| P27 | D8, D25, D26 | On-disk layout: `spec/` Markdown with YAML frontmatter, and `.vibeloom/` state and append-only JSONL. The change log is the single store for reconcile and decision records; `items.json` keeps revision sequences and pending proposals. EARS grammar: 5 forms plus compound, with a `has_if` output, applied to registry kinds marked `ears` (PRD-REQ/NFR/CON, DOM-INV, SYS-REQ); intent traits and USM stories are not EARS (reading of D5/D8). Condition phrases and subjects contain no commas; responses may. | Proposed (new) | M5, I13 |
| P28 | D21, D25 | Readable, prefixed, immutable IDs that are never reused; 18 starter prefixes; `ears:<ID>` tags and Rust message strings. Supersedes P12; narrows O8. | Proposed (new) | M3, M15, I2, I5, I6, I12, I13 |
| P29 | D3 | Code counting unit = extracted C4-L4 public signatures. The ratio is unknown before code exists. Conduit may fall well under 10x, and the paper reports it either way. Proposed answer to O6. | Proposed (new) | M3, M13, M17, I3, I10 |
| P30 | D5, D14, D26 | January provenance: the harness calls the models directly and records model, family and the revision-bound events declared → validated → filled → extracted. The calls alone establish neither order nor family. BMad provenance is a v05 question. | Proposed (new) | I10 |
| P31 | D5, D9, D15, D26 | v04.0 JAN3/LATER cut (I14); restricted `syn` extractor with an `incomplete` fallback; deployment tier deferred (O3 LATER); one C2/C3 artifact, with C1 as a generated view (LATER). | Proposed (new) | M3, M5, M6, M14, M17, I3, I6, I8, I11, I13, I14 |
| P32 | D17, D24, D26 | M13 claims are labelled exploratory. | Proposed (new) | M13 |
| P33 | D2, D30 | A named rule is an obligation with at least one check; the canon has 11 named rules. | Proposed (new) | M0, M3, M5, I7 |

**P26 details:**
- 31 enum values in 9 groups.
- 6 records:
  - `item`, with `route` and `approval{decision,via}`;
  - `submission`, with `declaration`;
  - `reconcile`, with `participants`;
  - `decision`;
  - a stored `queue_entry` with per-target openness; a targetless `problem` stays open until decided;
  - `change_log`, with `label` lines.
- 2 ports: `in` and `out`.
- 2 human decision kinds. `decide` answers a queue entry; `defer` references a finding.
- 6 queue kinds.
- D28 mechanics:
  - revision-bound affirmative agreement from a model other than the author;
  - that model is from another family wherever one is configured, and a same-family fallback flags;
  - one digest per approval root per pass;
  - selective veto.
- Confirmed violations are distinguished from permitted exceptions.
- Each reconcile has one outcome and one direction. Problem reports create queue entries only. Rejected proposals retire. Accepting an escalation or due deferral without a proposal rechecks its targets. Deferrals append decisions and one reconcile per originating direction without rewriting findings.

## 3. Open questions (O1–O14)

Undecided questions are marked `[OPEN On]` inline. M17 lists O1–O6 and O14. I12 lists O7–O13.

| ID | Ledger | Question | Status | Used in |
|---|---|---|---|---|
| O1 | D4, D7 | Where does UX sit, and are mockups contract evidence? | Open | M1, M10, M17 |
| O2 | D5, D16, D17 | Can an upward reconciliation that the models agree on change an approved contract item, or only propose a change? | Open. D28 leaves it unchanged and requires explicit approval in the meantime. | M3, M11, M17, I8 |
| O3 | D5, D9 | Where does the deployment tier sit, and who approves it? | LATER (P31) | M3, M17, I13 |
| O4 | D5 | The USM → domain chain is decided. May a domain item also link to PRD items, such as data-residency constraints? | Open | M3, M17, I2 |
| O5 | D5 | What counts as a "trivial" architecture change? | Open | M6, M11, M17, I8 |
| O6 | D3 | What is the code counting unit, and how is the budget judged before code exists? | Open; proposed answer P29 | M17 |
| O7 | D15 | Pin v04 to the BMad release available on Dec 21? | Open | M14, I1, I12 |
| O8 | D21, D25 | Are host-native IDs adopted or aliased, and how are IDs allocated across hosts? | Narrowed by P28 (readable prefixed IDs) | M3, I2, I5, I6, I12 |
| O9 | D13 | How fine-grained is "untraced code"? | Open | M8, I5, I12 |
| O10 | D5, D14 | What evidence establishes declaration order and producer family when host records are incomplete? | Open | M15, I1, I7, I12 |
| O11 | D20 | Which status vocabulary separates stale evidence from confirmed drift? | **Closed by D29** | I12 |
| O12 | D26 | Outside the scripted Conduit run, how do reconciles get independent correctness labels? | Narrowed: Conduit labels come from scripted outcomes (P26) | M13, I10, I12 |
| O13 | D27 | Which queries are essential for dogfooding? | Open | I9, I12 |
| O14 | D2, D9, D10, D13 | Should any heuristic check be promoted to block? | Narrowed by P25 | M3, M5, M17, I7, I12 |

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

The pre-run text of all three files is archived at `v04/archive/2026-12-15-pre-simplify/`. Nothing was deleted. `v04/experiments.md` and `v04/bindings.md` are named downstream docs. Neither has been written yet.

**Rules: 28 → 11 (P33).**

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
| `drift-status` | `item-status` (M11) | Renamed for the D29 vocabulary |
| `no-silent-spec-win`, `executable-decides`, `bounded-loop` | `reconciled` (M11) | Always applied together in one pass |
| `size-budget` | Unnamed D3 constraint (M3). The ratio's inputs `contract_items` and `code_items` are logged (I10). | D3 is a design constraint, not a pass/fail obligation. Its old `Contract size` check became logging. |
| `reject-after-fact` | Unnamed D14 principle (M10) plus the I3 verdict | Named only the verdict |

**Checks: 34 → 14 (I7).** One reason covers every merge: there is one check per rule family. Each predicate keeps its own class and disposition, so findings stay distinguishable for D14 and D26.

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
| `status-log` | Change impact, Change logging |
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
| 4-value status vocabulary | `ok` / `check` / `drift` | D29 |
| 8-value reconcile outcome and its precedence | 4 outcomes plus `settled_by`; one outcome per reconcile | Precedence existed only to pick one value per record |
| 4 decision kinds and the redirect enum | `decide` / `defer` plus a `redirect[]` target list | A veto keeps its redirect (D28) without an enum |
| Dispositions Measure and Escalate | Plain logging; the loop outcome `escalated` | Measure was logging; escalation is a loop outcome, not a finding |
| Separate Kani and Verus rungs (7 rungs) | Counted under `compiler-type`; 5 rungs including `none` | Both are static proof |
| `items[].bindings[].rung` | `items[].rung`, with `binding` in the header | v04 builds one binding |
| 5 ports (plan, build, test, events, IDs) | `in` and `out` | The plan and IDs travel in the two directions |
| "Waiting on a human" as a status | Only in `queue_entry` | D29 has three states |
| `repair_ref` as the lineage key | `approval{decision,via}` plus the digest's `refs[]` | A cascade spans several reconciles |
| UUID IDs (P12); `TST-NEG` prefix; `case:negative` tag | Readable prefixed IDs; `negative:<ID>` | Humans read IDs in tags and contract messages |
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
| Non-Rust binding tables (Python, Eiffel, Haskell, Scala, Dafny) | `v04/bindings.md`; the D23 list stays in M9 | Not built in v04 (P10) |
| Conduit replay script, small-model best-of-k protocol and fixtures, rung-share formula, metric denominators | `v04/experiments.md`; D24, D26 and the M13 claims stay | Experiment protocol, not engine behaviour |
| 46 fixture rows (31 per-rule, 15 end-to-end) | 19 rows: 14 families plus 5 JAN3 end-to-end | One row per check family plus the JAN3 set |

**Line targets** (methodology ≤230, implementation ≤380):
- These are targets from the cut table, not acceptance criteria. D30's criterion is that the total size and every count fall below the baseline.
- Final, measured after integration:
  - methodology 236 lines (baseline 324; misses the ≤230 target by 6);
  - implementation 416 lines (baseline 515; misses the ≤380 target by 36); I8 44/52, I10 42/66, I11 28/58;
  - this register 258 lines (baseline 118; allowed to grow). All three files: 910 lines (baseline 957).
- I12 moved to the end of the implementation as its closing [OPEN] section; section numbers are not ordinal.
