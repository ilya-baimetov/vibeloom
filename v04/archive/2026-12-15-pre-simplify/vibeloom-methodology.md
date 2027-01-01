# VibeLoom methodology (v04)

> Tags `(Dn)`, `[PROPOSED Pn]` and `[OPEN On]` resolve in [decision-register.md](decision-register.md).

## M0. Status and scope

- This document is normative. It says what VibeLoom is and what it does. `vibeloom-implementation.md` says how the v04 engine and tooling realize it, and does not repeat it.
- v04 is a standalone, pre-release learning iteration with one user, Ilya (D15). The roadmap is in M14.
- Scope is general-purpose commercial software: SaaS, enterprise and consumer. Regulated industries are out of scope.
- v04 is a clean break and is not compatible with v0.3 projects.
- Tags used in this document:
  - (Dn) is the decision in Ilya's v04 decision ledger (2026-12-14/15) that a statement rests on. An untagged normative statement rests on a decided ledger item.
  - [PROPOSED Pn] marks something that is not yet an Ilya decision.
  - [OPEN On] marks an undecided question. O1–O6 and O14 are listed in M17. O7–O13 are listed in implementation I12.
  - A rule name in `code` is defined once, in this document. The implementation's check catalogue (I7) cites it verbatim.

## M1. What VibeLoom is

VibeLoom keeps specifications and code consistent across a product's whole lifecycle (D1).

| Part | What it does |
|---|---|
| Persistent, tiered contract | A set of human-approved tiers (M3) that last as long as the product. The upper tiers act as evals and as the source of tests (M8), and they remain the source of truth. |
| Drift detection | Finds items whose upstream or downstream no longer agrees with them (M11). |
| Reconciliation | Restores agreement in either direction (M11). |

- **Novelty.** Specs are usually one-off snapshots that nobody reads. What is new in VibeLoom is that it *maintains* consistency. Consistency is achieved by derivation and kept by reconciliation (D1, D20). EARS is the notation, not the novelty (D1).
- **Lineage.** VibeLoom is openly inspired by Meyer's Design by Contract (M16). It applies DbC discipline one level up, between the spec tiers and AI-written code (D2). M4 defines what a tier's contract is (`tier-contract`).
- **Size constraint.** The contract is at least 10x smaller than the code, counted in items. This is a design constraint, not an empirical claim. The rule and its rationale are in M4 (`size-budget`, D3). How the ratio is measured is in M13.
- **Long-term vision.** Specs become the input to "dark factory" coding (D1). This is a vision, not a v04 goal (M14).

## M2. Intent by patterns

Nobody starts from zero (D4). Intent is stated as exemplars with contrasts, plus deltas, plus mockups. For example: "an IDE more like Orca than Cursor, plus features a, b, c, plus a couple of mock screens."

**`traits-are-contract`.** At intent time, the agent unpacks the exemplar into a short list of differentiating traits plus scenarios. The human approves the list, and the list is the contract. The exemplar is provenance only, because exemplars drift and cannot be checked (D4).

Whether mockups count as contract evidence is [OPEN O1].

## M3. Layers, tiers, derivation

VibeLoom organizes software artifacts into three layers (D5). Consistency is achieved by derivation downward and kept by reconciliation in both directions (D1, D20).

| Layer | Tiers and artifacts | Authority and governance | In 10x budget? |
|---|---|---|---|
| **CONTRACT** | Intent → PRD (functional requirements, NFRs, and constraints such as integrations, data residency, and stack mandates; all in EARS) → USM (user story map: epics and stories) → Domain model (aggregates and entities with EARS invariants) | Human-approved; remains the source of truth | Yes (numerator; D3) |
| **SYSTEM DESIGN** | C4 levels C1–C3 (context, containers, components; M16); C1 is a view of requirements in the PRD, not a requirement itself | Agent-declared, cross-model reviewed, checked bidirectionally against PRD and domain model, stability-gated (M6) | No |
| **CODE** | C4 level 4 (code structure and signatures) plus implementation code; nothing deeper than C4-L4 is governed | Obligatory declare → fill → extract discipline (M7) | No (outside budget; code counting unit is [OPEN O6]; D3, D5) |

An optional **deployment tier** is allowed (D9); where it sits in the layer stack and who approves it remain [OPEN O3].

The **plan** is not a tier of the contract (D6). It is a derived, linearized view of the USM ("what are we doing next"): the USM is the work-breakdown structure (what), and the plan is execution order (D6).

- **`plan-cites-only`** (D6): Plan items cite contract item IDs and restate no requirements.

Traceability across layers rests on stable identity and explicit links:

- **`stable-id`** (D25): Every EARS item, test, and C4-L4 element has a stable ID; handles and display names are never used as keys. VibeLoom mints its own IDs where a host provides none, such as for system topology; domain and UX IDs are to be proposed upstream to BMad later (D25). The ID grammar is specified in I2 [PROPOSED P12] ([OPEN O8]).
- Non-root contract and system-design items carry `derives_from` links to the parent item(s) they refine so consistency can be checked across tiers (D20, D25). Intent items are roots. The USM → domain chain is decided (D5); whether a domain item may also carry supplementary links to PRD items (such as data-residency constraints) is [OPEN O4].
- Tests (D10) and C4-L4 elements (D5) carry their own trace links to the items they verify or implement; the concrete link kinds and traversal mechanics are specified in I2 [PROPOSED P15].

## M4. Tier contracts

VibeLoom applies Meyer's Design by Contract (M16) one level up, between specification tiers and what derives from them (D2).

- **`tier-contract`** (D2): Each tier defines explicit obligations between itself and every artifact that derives from it. Each obligation has a corresponding check and blocks on violation (check catalogue in I7; whether leaks, untestable items, and untraced code block or only flag is [OPEN O14]).
- **`recorded-deferral`** (D2): Deferring a reconciliation is an explicit, recorded human decision, never the default. Checks are never silently switched off, because a check that can be bypassed silently loses trust.
- **`size-budget`** (D3): As a design constraint (not an empirical claim), the contract must be at least 10x smaller than the code, counted in items. Rationale: agents keep improving at implementing from specs, specs exist to lower cognitive load, and people think in patterns. Only **contract** items count in the numerator; system-design elements are not contract items, and C4-L4 and code lie outside the budget (D3, D5). The actual contract:code item ratio is tracked as a metric (M13, I10). The counting unit for code items and how the budget is judged before code exists remain [OPEN O6].

## M5. EARS at every tier; leaks

- **`ears-everywhere`** (D8): Requirements and invariants are written as EARS statements (M16) at every requirement-bearing tier, down through the domain model and system design. Using EARS-only with no separate Gherkin layer is [PROPOSED P4] (Ilya leans toward EARS-only).
- **`tier-subject`** ([PROPOSED P2], D8): The EARS `<system>` subject slot must name an entity that exists at that tier:

| Tier | Valid `<system>` subject [PROPOSED P2] |
|---|---|
| Product (PRD) | `"the system"` or an actor |
| Domain | An aggregate or entity |
| System (C1–C3) | A component ID |
| Deployment (optional; [OPEN O3]) | An environment |

- **`refine-not-restate`** ([PROPOSED P3], D8): A lower-tier EARS item derives from and refines its parent item (preserving the rule while assigning a tier-appropriate owner and detail) and never restates its parent.
- **`no-leak`** (D9): Each tier adds detail appropriate to its level and must not contain detail belonging to a lower tier. Leaks are flagged because they impair reconciliation and constrain agent design freedom. Detection is *partly* mechanical: under `tier-subject` [PROPOSED P2], a `<system>` subject naming an entity from a lower tier is mechanically detectable (a higher-tier subject violates `tier-subject`, not `no-leak`), whereas leaks inside a syntactically valid sentence (such as an implementation detail in a product requirement) require semantic review (D9; check mechanics in I7). Whether a leak only flags or also blocks is [OPEN O14].

## M6. System design layer

The agent declares the C4 context (C1), containers (C2) and components (C3). Three rules govern the design (D5).

| Rule | Obligation |
|---|---|
| `design-bidirectional` | Check that the design satisfies the PRD and domain model, and that both support what the design claims about requirements and domain behaviour. |
| `design-cross-model-review` | A different model reviews the declared design. |
| `design-stability-gate` | Justify every architecture change. Escalate it to the human unless trivial. The threshold is [OPEN O5]. |

## M7. Code tier: declare → fill → extract

`declare-first` — The coding agent first declares the C4-L4 signatures. Validate them against the domain model before filling in the code. Tests may be written against the signatures in parallel with implementation. (D5, D14)

`extract-matches` — After implementation, extract the signatures from the code. They must match the declaration. (D5)

## M8. Tests as evals

Generate behavioural tests as soon as the EARS items exist. These tests evaluate the coding agent against obligations set above the code tier. The method does not depend on the agent practising TDD at each step. (D10, D11)

| Rule | Obligation |
|---|---|
| `test-per-item` | Every EARS item has at least one test. |
| `negative-for-if` | Every “If … then” item has a negative test that exercises the unwanted condition and checks the required response. |
| `test-tagged` | Every test carries the ID of the EARS item it checks. |
| `route-or-flag` | Route each item to property-based or example-based testing. Flag items that cannot be tested. Whether the flag also blocks is [OPEN O14]. |

[PROPOSED P5] Test kinds by tier follow the scope of the obligation.

| Tier | Test kind |
|---|---|
| Product | End-to-end or acceptance tests |
| Domain | Property-based tests on pure domain code |
| System | Integration tests |
| Deployment | Infrastructure checks |

EARS supplies a test skeleton. Choosing instances, determining the expected result and binding the test to code still require judgment. [Tufano et al. (2026)](https://arxiv.org/abs/2608.17177) reported detect@5 of 63.2% with spec-driven test generation versus 53.4% for the baseline across 90 historical Google bug fixes.

## M9. Verification ladder and bindings

**Verification ladder** ([PROPOSED P9], D22). Push each EARS item as high on the ladder as the target language allows, and report the share of items at each rung per binding (policy tracked in M13; per-binding computation in I6; logged in I10):

| Rung [PROPOSED P9] | Role |
|---|---|
| 1. Compiler / type | Static enforcement; well-designed languages that make code fight the compiler act as an additional validation mechanism (D22) |
| 2. Contract | Executable Design-by-Contract assertions embedded in code (D21) |
| 3. Test | EARS-derived behavioural tests (M8) |
| 4. Monitor | Runtime checks for obligations not established by higher rungs |

Rung is independent of check class (M15) [PROPOSED P13].

**Contract discipline** (D21):
- **`contracts-on-in-ci`** (D21): Contracts are never switched off in CI.
- Embedded contracts serve as the oracle for property-based tests (Meyer et al., 2009; full reference in M16).
- Kani and Verus are optional stronger rungs (D21). Full formal proof is future work (D21).

**Language bindings** (D21, D23). v04 uses existing tooling; only the Rust binding is built in v04, while the other accepted bindings are documented as mapping tables [PROPOSED P10] (Rust EARS→DbC mapping [PROPOSED P8] and all binding tables are in I6). A dedicated `ears` Rust crate (a proc macro expanding to contracts and registering EARS IDs at compile time) is future work (D23).

| Language | Status | Rationale / v04 scope |
|---|---|---|
| Rust | Reference binding (D21, D23) | Only binding built in v04 [PROPOSED P10]; EARS→DbC mapping in I6 [PROPOSED P8]; Kani and Verus are optional stronger rungs (D21) |
| Python | Accepted (D23) | Pragmatic binding; mapping table in I6 [PROPOSED P10] |
| Eiffel, Haskell, Scala, Dafny | Accepted (D23) | Mapping tables in I6 [PROPOSED P10] |
| TypeScript, Go, Kotlin | Tests-only (D23) | No contract rung; obligations map to tests (D23) |
| C# Code Contracts | Rejected (D23) | Deprecated |
| C++26 contracts | Rejected (D23) | No invariants; ignorable semantics |

## M10. Roles, delegation, enforcement

**Roles.** These are BMad-style roles, not agents (D7).

| Tier or activity | Role | Basis |
|---|---|---|
| Intent and earlier | Business analyst (+PM) | D7 |
| Contract | PM | D7 |
| Plan | PO | D6, D7 |
| System design (C1–C3) | Architect | D7 |
| Code (C4-L4 plus code) | Developer | D7 |
| Independent reviewer/QA | A model from a different model family | [PROPOSED P1] |
| UX designer | Placement not settled | [OPEN O1] |

**Who does what.** D13 partly supersedes D12.

| | VibeLoom | BMad or the host agent |
|---|---|---|
| Generates | Contract tiers and system design | Code, tests and the plan |
| Receives | — | The relevant slice of the contract |
| Output | Checks, findings and rejections | Checked by VibeLoom, and rejected if it breaks a rule (D14) |

VibeLoom builds no planner, no dispatcher, no test writer, and no subagent or wave machinery (D12, D13).

**Checks VibeLoom owns** (D13). One check is that every EARS item has tests (`test-per-item`, M8). VibeLoom also owns these:

- **`tests-pass`.** The tests run and pass.
- **`untraced-code`.** Code that no requirement exercises is flagged. How fine-grained this check is remains [OPEN O9]. Whether it also blocks is [OPEN O14].
- **`family-split`.** Code and its tests come from different model families (D13, D14).

**`reject-after-fact`.** Enforcement happens after the fact (D14). VibeLoom checks delegated output and rejects any output that breaks its rules. For example, it rejects output when:

- the C4-L4 signatures were not declared first (`declare-first`, M7);
- the tests come from the same model family as the code (`family-split`);
- the tests carry no EARS IDs (`test-tagged`, M8).

Putting these rules into the delegate's prompt is best effort only. After-the-fact enforcement is compatible with a future module model (D14, M14).

Independence does not mean forced delegation [PROPOSED P7].

## M11. Change, drift, reconciliation

A change can enter at any tier: intent, PRD, USM, domain, system design, or a hot-fix in the code (D20).

| Direction | Mechanism | Basis |
|---|---|---|
| Down | Derivation | D20 |
| Up | Reconciliation | D20 |

**`drift-status`.** Every item has a status. An item is in drift when its upstream or downstream no longer agrees with it (D20). The status vocabulary is defined in I2 [PROPOSED P15], and the choice of vocabulary is still [OPEN O11].

**`no-silent-spec-win`.** When spec and code disagree, the default presumption is that the code implemented the spec wrongly, and a semantic review of the code against the spec tests that presumption. The spec may itself be ambiguous or wrong, so VibeLoom never silently resolves a disagreement in the spec's favour (D16).

**`executable-decides`.** Agreement between models is not correctness (D18).

- Executable tests derived from EARS items decide wherever possible.
- Model agreement covers only what cannot be executed.
- Evidence: Wei et al. (M16) measured pairwise error correlation of 0.36–0.62 across models, in a setting where LLMs reviewed ML-conference papers. LLM discussion raised error correlation by +0.24 per round and did not improve accuracy.

**`bounded-loop`.** Models reconcile automatically whatever they can (D17).

- An example: Opus writes the requirements, Astra (gpt-6.3-astra, the Codex default model) writes the code, and Neon finds the inconsistencies. Alternatively, Astra and Opus review each other.
- If the models do not agree within about 3 rounds, the item escalates to the human (D17, D18).
- This replaces the earlier rule of bringing every disagreement to the human.
- Whether an upward reconciliation the models agree on can change an approved contract item, or can only propose the change, is [OPEN O2].

**Deferral.** A reconcile can be deferred only by a recorded human decision, never by default (`recorded-deferral`, M4).

## M12. Review placement and human attention

Beyond approving the contract tiers (including the D4 trait list), deciding architecture escalations and recording any deferral (D2), the human reviews only unresolved inconsistencies (D17; a claim under test, M13).

| Human touchpoint | Trigger | Basis |
|---|---|---|
| Approve the contract tiers, including the trait list | Each contract tier (M2, M3) | D4, D5 |
| Decide an architecture escalation | A non-trivial architecture change (`design-stability-gate`, M6). What counts as "trivial" is [OPEN O5]. | D5 |
| Record a deferral | A reconcile is deferred (`recorded-deferral`, M4) | D2 |
| Resolve an inconsistency | `bounded-loop` ran out of rounds without agreement | D17 |
| Act on a problem report | An unattended agent reports a problem | [PROPOSED P7] |

**Where review happens** [PROPOSED P7]:

- **At approval gates and at the end of a build, not at every step.** Martin (M16) reports that a reviewer on every tool call added about 89% to cost with no gain in accuracy. He recommends a single work-completion check at the end. "Approval gate" is VibeLoom's term, not his.
- **Goals, not steps.** Agents get the goal, the reasons and the completion criteria. EARS items work well as completion criteria.
- **Report-problem tool.** Unattended agents get a tool for reporting problems, and their reports go to the attention queue. Martin recommends such a tool but does not name it.

**Attention queue.** The attention queue is the human's surface (D19, D27). Ilya wants a workbench with tier panels, the USM, the domain model and the attention queue (D27). This document records the workbench as a need. Its JSON query API is in I9 [PROPOSED P11]. Generated HTML views and editor shells (VS Code, Orca) are downstream, not v04 core [PROPOSED P11].

## M13. Claims under test

Can human review of inconsistencies be confined to cases the models cannot resolve, subject to the approval and deferral duties in M12? A low escalation rate alone cannot establish this. Models may agree on a wrong resolution. (D17, D18)

| Measure | What it tests |
|---|---|
| Contract:code item ratio | Whether the contract meets the size budget in M4. The code counting unit is [OPEN O6]. |
| Escalation rate and rounds to agreement | How often reconciliation needs human judgment and how quickly models agree. |
| Quality of automatic resolutions and agreed-but-wrong rate | How often agreement conceals an error. Independent labelling remains [OPEN O12] (I12). |
| Check class that caught each issue | Which issues decidable, mechanical or heuristic checks detect. |
| Share of items per verification rung and binding [PROPOSED P9] | How much each binding can verify at each level of the M9 ladder. |
| Reconciliation direction, tokens and wall time | How effort varies with upward and downward changes. |

The distinction between rung and check class follows M9 and M15 [PROPOSED P13].

Can a small local open-weights model implement the code tier from VibeLoom specs, with EARS-derived tests selecting among *k* candidates? The target is Ilya’s M1 Max with 32 GB of memory, primarily Qwen3-Coder-30B-A3B, with Devstral Small 2 24B as a second candidate. This is a research question. (D24)

The January experiment replays 15–20 scripted changes across entry tiers on the RealWorld/Conduit spec. It supports the VERIFAI 2027 paper, whose Stage 1 deadline is 15 January 2027. (D26)

## M14. Roadmap and non-goals

| Release | Form | Basis |
|---|---|---|
| v04 | Standalone, not a BMad module. A pre-release learning iteration with Ilya as the only user. | D15 |
| v05 | A clean break again, and the first public release, as a BMad module. Ilya also wants an OpenSpec module; that is a stated wish, not a decision. | D15 |
| Long term | Specs as the input to "dark factory" coding. Vision only. | D1 |

**Dogfooding.** Ilya uses v04 for 4–6 weeks and keeps 3 logs (D15):

1. friction;
2. radical ideas;
3. where BMad helps and where it hurts.

Whether to pin v04 to the BMad release available on 21 Dec is [OPEN O7] (I12).

**Non-goals for v04** [PROPOSED P14]:

- DDD context maps;
- compliance;
- slices;
- migration from v0.3;
- any site work.

## M15. Glossary

- **layer / tier.** There are three layers: CONTRACT (tiers: intent, PRD, USM, domain), SYSTEM DESIGN (C1–C3) and CODE (C4-L4 plus code). An optional deployment tier is allowed; where it sits is [OPEN O3]. Plan is not a tier. (D5, D6, D9)
- **item.** An atomic unit with a stable ID: an EARS item, trait, scenario, epic, story, invariant, C4 element, C4-L4 element or test. Every item has a status (D20, D25). Only **contract** items make up the 10x numerator (D3). System-design elements are not contract items. C4-L4 and code are outside the budget (D5). The counting unit for code is [OPEN O6].
- **derivation.** A `derives_from` link from a lower-tier item to the parent it refines (D20, D25). Intent items are roots. "Never restates its parent" is [PROPOSED P3] (D8). Plan items cite IDs and restate nothing (D6). Tests (D10) and C4-L4 elements (D5) are traced by other link kinds, defined in I2 [PROPOSED P15].
- **drift.** An item whose upstream or downstream no longer agrees with it (D1, D20).
- **reconcile.** Bidirectional resolution of drift. Executable checks decide first, then about 3 model rounds, then the human. Deferral is a recorded human decision. (D1, D2, D16–D18, D20)
- **rung** [PROPOSED P9]. A level on the D22 ladder: compiler/type → contract → test → monitor. Kani and Verus are optional stronger rungs (D21); proof is future work (D21).
- **check class** [PROPOSED P13]. How the check that found an issue decides: decidable, mechanical or heuristic (D26; distinct from D22 ladder rungs).
- **leak.** Lower-tier detail in a higher tier (D9). A subject that names an entity from a lower tier is mechanically detectable under the tier-scoped subject rule [PROPOSED P2] (D8); a higher-tier subject violates `tier-subject`, not `no-leak`. Other leaks, such as an implementation detail in a valid product-tier sentence, need semantic review; the check is only *partly* mechanical (D9).
- **escalation.** Routing to the attention queue when the loop is still unresolved after about 3 rounds (D17), when an architecture change is non-trivial (D5), or when a report-problem call comes in [PROPOSED P7] (D19).
- **exemplar.** Provenance for the trait list; it is not contract (D4).
- **binding.** How one language maps EARS onto its mechanisms (D21, D23).
- **attention queue.** The human's surface (D19, D27).

## M16. References

Sources on SDD or AI code generation are dated H2 2026 or later. General RE and CS sources have no date limit.

| Source | Used in |
|---|---|
| Tufano et al. (Google), "Grounding AI Agents in Contracts: An Empirical Evaluation of Spec-Driven Test Generation", arXiv:2608.17177, v1 2026-08-17. | M8 |
| Wei et al., "Second Opinions or Echoes? Measuring Shared Errors Across LLM Peer Review Stages", arXiv:2612.05742, v1 2026-12-03. | M11 |
| Lance Martin, "Unhobbling agent harnesses", claude.dev blog, 2026-12-08, https://claude.dev/blog/unhobbling-agent-harnesses | M12 |
| B. Meyer, A. Fiva, I. Ciupa, A. Leitner, Y. Wei, E. Stapf, "Programs That Test Themselves", *Computer* 42(9):46–55, Sept. 2009, doi:10.1109/MC.2009.296. | M9 |
| B. Meyer, "Applying 'Design by Contract'", *Computer* 25(10):40–51, Oct. 1992, doi:10.1109/2.161279. | M1, M4 |
| A. Mavin, P. Wilkinson, A. Harwood, M. Novak, "Easy Approach to Requirements Syntax (EARS)", 17th IEEE International Requirements Engineering Conference (RE'09), 2009, pp. 317–322, doi:10.1109/RE.2009.9. | M5 |
| S. Brown, "The C4 model for visualising software architecture", https://c4model.com (accessed 2026-12-15). | M3, M6 |

The bibliographic details of the four general sources above were checked against Crossref and c4model.com on 2026-12-15.

## M17. Open questions

| ID | Question [OPEN] | Ledger |
|---|---|---|
| O1 | Where does UX sit, and are mockups contract evidence? | D4, D7 |
| O2 | Can an upward reconciliation that the models agree on change an approved contract item, or only propose a change? | D5, D16, D17 |
| O3 | Where does the deployment tier sit, and who approves it? | D5, D9 |
| O4 | The USM → domain chain is decided. Open: may a domain item also carry extra links to PRD items, such as data-residency constraints? | D5 |
| O5 | What counts as a "trivial" architecture change? | D5 |
| O6 | What is the counting unit for code, and how is the budget judged before any code exists? | D3 |
| O14 | Do leaks, untestable items and untraced code block (D2), or only flag (D9, D10, D13)? | D2, D9, D10, D13 |
