# VibeLoom methodology (v04)

> Tags `(Dn)`, `[PROPOSED Pn]` and `[OPEN On]` resolve in [decision-register.md](decision-register.md).

## M0. Status and scope

- This document is normative. It says what VibeLoom is and what it does. `vibeloom-implementation.md` says how the v04 engine and tooling realize it, and it does not repeat this document.
- v04 is a standalone, pre-release learning iteration with one user, Ilya (D15). M14 has the roadmap.
- Scope is general-purpose commercial software: SaaS, enterprise and consumer. Regulated industries are out of scope. v04 is a clean break and is not compatible with v0.3 projects.
- The canon stays small. Every rule, artifact, state and section must justify its existence (D30).
- A named rule (written in `code`) is an obligation with at least one check in I7. Each named rule is defined once, here. Statements without a check are unnamed constraints [PROPOSED P33].
- Tags:
  - (Dn) is the ledger decision a statement rests on. An untagged normative statement rests on a decided ledger item.
  - [PROPOSED Pn] marks something that is not yet an Ilya decision.
  - [OPEN On] marks an undecided question. O1–O6 and O14 are in M17. O7–O13 are in I12.
- Section numbers M2, M4, M7 and M12 are retired. Their content is merged into M1, M3, M6 and M11.

## M1. What VibeLoom is

VibeLoom keeps specifications and code consistent across a product's whole lifecycle (D1). It has three parts: a persistent, tiered contract; drift detection; and reconciliation. The upper tiers act as evals and as the source of tests (M8), and they remain the source of truth. Consistency is achieved by derivation and kept by reconciliation (M11; D1, D20).

- **Novelty.** Specs are usually one-off snapshots that nobody reads. What is new is that VibeLoom *maintains* consistency. EARS is the notation, not the novelty (D1).
- **Lineage.** VibeLoom is openly inspired by Meyer's Design by Contract (M16). It applies DbC discipline one level up, between the spec tiers and AI-written code (D2; `tier-contract`, M3).
- **Long-term vision.** Specs become the input to "dark factory" coding. This is a vision, not a v04 goal (D1, M14).

**Intent by patterns.** Nobody starts from zero (D4). Intent is stated as exemplars with contrasts, plus deltas, plus mockups. For example: "an IDE more like Orca than Cursor, plus features a, b, c, plus a couple of mock screens."

At intent time, the agent unpacks the exemplar into a short list of differentiating traits plus scenarios. Once the human approves that list, it is the contract (`approved-contract`, M3). The exemplar is provenance only, because exemplars drift and cannot be checked (D4). Whether mockups are contract evidence is [OPEN O1].

## M3. Layers, tiers, derivation

VibeLoom organizes software artifacts into three layers (D5). Consistency is achieved by derivation downward and kept by reconciliation in both directions (D1, D20).

| Layer | Tiers and artifacts | Authority and governance | In 10x budget? |
|---|---|---|---|
| **CONTRACT** | Intent → PRD (functional requirements, NFRs, and constraints such as integrations, data residency, and stack mandates; all in EARS) → USM (user story map: epics and stories) → Domain model (aggregates and entities with EARS invariants) | Human-approved (`approved-contract`); source of truth (D5, D28) | Yes (numerator; D3) |
| **SYSTEM DESIGN** | C4 levels C1–C3 (M16); C1 is a view of PRD requirements, not a requirement itself (D5; v04 artifact scope in M6) | Agent-declared, cross-model reviewed, bidirectionally checked, stability-gated (M6) | No |
| **CODE** | C4 level 4 (code structure and signatures) plus implementation code; nothing deeper than C4-L4 is governed (D5) | Obligatory declare → fill → extract (M6) | No (code unit: extracted C4-L4 public signatures [PROPOSED P29]) |

An optional **deployment tier** is allowed (D9); not built in v04 [PROPOSED P31] (placement and approval remain [OPEN O3], LATER).

The **plan** is not a contract tier (D6): it is a derived, linearized execution order of the USM (the USM is the work-breakdown structure; the plan is order).

Three rules govern layer authority, tier contracts, and traceability [PROPOSED P33]:

- **`approved-contract`** (D1, D4, D5, D28): Contract tiers are human-approved and remain the source of truth. At intent time, the approved trait-and-scenario list is the contract (M1; D4). Downward re-derived contract items are auto-accepted under the upstream human approval when: (a) the upstream change was human-approved, (b) an independent reviewer model agrees (a different model family where available), and (c) no current executable evidence contradicts them (D28; digest, veto, and disagreement flow in M11). Auto-acceptance grants approval only; reaching `ok` still requires applicable verification evidence (D10, D29; I2, I8) [PROPOSED P26]. Upward changes to an approved contract item still require explicit human approval (D28; [OPEN O2] unchanged).
- **`tier-contract`** (D2) [PROPOSED P25, P26]: Applying Meyer's Design by Contract (M16) one level up, each tier defines explicit obligations on artifacts derived from it, each paired with a check (I7). D2's block on violation holds as a status block: a confirmed violation leaves the item `drift` and prevents `ok` until reconciled. Which predicates may also block delivery is set in I7 [PROPOSED P25]; promoting a heuristic check to `block` is [OPEN O14]. Deferring a reconciliation is an explicit, recorded human `defer` decision, never a default, and checks are never silently switched off (effects in I8).
- **`traced`** (D5, D6, D10, D20, D25) [PROPOSED P15, P28]: Every governed item—EARS item, intent/USM/domain/system element, C4-L4 signature, and test—has a stable, immutable ID (readable and prefixed [PROPOSED P28]) that is never reused; handles and display names are never keys. VibeLoom mints IDs where a host supplies none (such as system topology; domain and UX IDs are to be proposed upstream to BMad later). ID grammar and the prefix registry live in I2 and I13; host-native ID adoption and cross-host allocation remain [OPEN O8]. Non-root contract and system-design items carry acyclic `derives_from` links to the parent item(s) they refine; intent items are roots, the USM → domain chain is decided (D5), and whether domain items may also carry supplementary links to PRD items (such as data-residency constraints) is [OPEN O4]. Plan items cite contract IDs and restate no requirements (D6). Every test carries the ID of the EARS item it verifies (`verifies`, I5), and every C4-L4 signature links (`realizes`, I2) to domain items.

**Size constraint** (D3) [PROPOSED P29]: As a design constraint (not an empirical claim), the contract is at least 10x smaller than the code, counted in items. Rationale: agents keep improving at implementing from specs, specs exist to lower cognitive load, and people think in patterns. Only contract items count in the numerator; system design and code lie outside the budget (D3, D5). I10 logs the counts from which the ratio is derived (M13).

## M5. EARS at every tier; leaks

**`ears-in-tier`** (D8, D9) [PROPOSED P2, P3, P4, P25, P27, P31, P33]: Requirements and invariants at every requirement-bearing tier (PRD, domain, system; registry kinds marked `ears`, I13 [PROPOSED P27]) are written as EARS statements (M16) conforming to the I13 grammar; using EARS-only with no separate Gherkin layer is [PROPOSED P4] (Ilya leans EARS-only). A lower-tier item derives from and refines its parent (preserving the rule with a tier-appropriate owner and detail) and never restates it [PROPOSED P3]. The EARS `<system>` subject slot must name an entity that exists at that tier [PROPOSED P2]:

| Tier | Valid `<system>` subject [PROPOSED P2] |
|---|---|
| Product (PRD) | `"the system"` or an actor |
| Domain | An aggregate or entity |
| System (C2/C3) | A container or component ID [PROPOSED P31] |

Each tier adds detail for its own level and must not contain detail belonging to a lower tier (D9). Leaks impair reconciliation and constrain agent design freedom, so they `flag` (I7; [OPEN O14]). Detection is partly automated (D9): an out-of-tier `<system>` subject is decidably flagged, whereas misplaced detail inside a syntactically valid sentence requires semantic review (I7 `tier-scope`).

## M6. System design and code

**`design-checked`** (D5). The agent declares the design for independent review (M10). Check that it satisfies the PRD and domain model and that both support its claims. Justify every architecture change and escalate it to the human unless trivial [OPEN O5]. [PROPOSED P31] One artifact holds containers, components and their interactions (C2/C3). Generating the C1 context view from the PRD is LATER.

**`declare-extract`** (D5, D14). The coding agent first declares the C4-L4 signatures. Implementation begins only after successful validation against the domain model. Tests may be written against validated signatures alongside implementation. After implementation, extract the signatures and require them to match the declaration.

## M8. Tests as evals

Generate behavioural tests as soon as EARS items exist. They evaluate the coding agent against higher-tier obligations without relying on per-step TDD (D10, D11).

**`covered`** (D10, D13). Route each testable EARS item to property-based or example-based testing and require at least one test. Every testable item containing an `If … then` clause needs a negative test exercising the unwanted condition and checking the required response. Flag untestable items and code exercised by no requirement-linked test [OPEN O9]. [PROPOSED P22, P25] A reasoned `untestable` route exempts the item from test coverage (I7).

**`runs-green`** (D13, D21). All required tests must run and pass. Contracts must remain active in CI.

| Tier | Test kind [PROPOSED P5] |
|---|---|
| Product | End-to-end or acceptance tests |
| Domain | Property-based tests on pure domain code |
| System | Integration tests |

EARS supplies a test skeleton. Choosing instances, determining expected results and binding tests to code still require judgment. Tufano et al. (M16) reported detect@5 of 63.2% with spec-driven test generation versus 53.4% for the baseline across 90 historical Google bug fixes.

## M9. Verification ladder and bindings

**Verification ladder** (D21, D22) [PROPOSED P9, P26]: Push each EARS item as high on the ladder as the target language allows, and report the share of items per rung per binding (logged in I10; share computation moves downstream to `v04/experiments.md`). Rung is independent of check class (M15) [PROPOSED P13]. Full formal proof is future work (D21).

| Rung [PROPOSED P9, P26] | Role |
|---|---|
| `compiler-type` | Static enforcement via the type system or static proof; well-designed languages that make code fight the compiler act as extra validation (D22). Optional Rust Kani and Verus harnesses count here (D21) [PROPOSED P26]. |
| `contract` | Executable Design-by-Contract assertions embedded in code (D21); serve as the oracle for property-based tests (Meyer et al., 2009; M16) and stay active in CI (`runs-green`, M8). |
| `test` | EARS-derived behavioural tests (M8). |
| `monitor` | Runtime checks for obligations not established by higher rungs. |
| `none` | No qualifying verification rung (I6). |

**Language bindings** (D21, D23) [PROPOSED P8, P10]: v04 uses existing tooling; only the Rust reference binding (mapping and CI evidence in I6 [PROPOSED P8]) is built in v04, while the five other accepted bindings move downstream as mapping tables in `v04/bindings.md`. A dedicated `ears` Rust proc-macro crate (expanding to contracts and registering EARS IDs at compile time) is future work (D23).

**Bindings list** (D21, D23): reference — Rust (I6); accepted — Python (pragmatic, `icontract` + Hypothesis/CrossHair), Eiffel, Haskell (LiquidHaskell + QuickCheck), Scala, Dafny; tests-only — TypeScript, Go, Kotlin; rejected — C# Code Contracts (deprecated), C++26 contracts (no invariants, ignorable semantics).

## M10. Roles, delegation, enforcement

**Roles** are BMad-style roles, not agents (D7):
- intent and earlier: business analyst (+PM);
- contract: PM;
- plan: PO (D6);
- system design: architect;
- code (C4-L4 plus code): developer.

The independent reviewer/QA is a different model (`independent`, below). Where the UX designer sits is [OPEN O1].

**Delegation.** VibeLoom generates the contract tiers and the system design. BMad or the host agent receives the relevant contract slice and generates the code, the tests and the plan (D12, superseded in part by D13). VibeLoom owns the contract and the checks. It builds no planner, dispatcher, test writer, or subagent or wave machinery (D12, D13).

**`independent`.** Independence has three parts:
- Tests and the code they test come from different model families (D13, D14).
- A model other than the system design's author reviews the design (D5).
- Reviewers come from another model family wherever one is configured. For D28 auto-accept review this is decided (D28). For other reviews it is [PROPOSED P1].

**Enforcement after the fact** (D14).
- VibeLoom checks delegated output and rejects it on any blocking finding. I3 gives the verdict [PROPOSED P25].
- Three rules check D14's three grounds: `declare-extract`, `independent` and `traced`.
- Putting the rules into the delegate's prompt is best effort only.
- After-the-fact enforcement is compatible with a future module model (M14).

## M11. Change, drift, reconciliation

A change can enter at any tier: intent, PRD, USM, domain, system design, or a code hot-fix. It propagates down by derivation and up by reconciliation (D20).

**`item-status`** (D20, D29). Every item has exactly one status:
- `ok`: current evidence confirms that the item agrees with its upstream and downstream.
- status `check`: no current evidence confirms agreement, because the item is new or a dependency changed.
- `drift`: the item's upstream or downstream no longer agrees with it.

Whether an item is new or stale is read from its history (D29). Waiting on a human is never a status [PROPOSED P26]. I2 gives the evaluation.

**`reconciled`.** Every reconciliation obeys four constraints:

1. **No silent spec win** (D16). When spec and code disagree, the code is presumed to have implemented the spec wrongly. A semantic review of the code against the spec tests that presumption. The spec may itself be ambiguous or wrong, so a disagreement is never silently resolved in the spec's favour.
2. **Executable evidence decides** (D18). Executable tests derived from EARS items decide wherever possible. Model agreement covers only what cannot be executed. Agreement is not correctness: Wei et al. (M16) measured pairwise error correlation of 0.36–0.62 across models, in a setting where LLMs reviewed ML-conference papers. In that study, LLM discussion raised the correlation by +0.24 per round and did not improve accuracy.
3. **Bounded loop** (D17). Models reconcile whatever they can. For example, Opus writes the requirements, Astra (gpt-6.3-astra, the Codex default model) writes the code, and Neon finds inconsistencies; or Astra and Opus review each other. If the models do not agree within about 3 rounds, the item escalates to the human. This replaces the earlier rule of bringing every disagreement to the human.
4. **Downward auto-accept** (D28). A re-derived contract item that meets `approved-contract` (M3) becomes current without a separate human decision, because the approval of the upstream edit covers it. Auto-accepted items are listed in a digest that the human may veto. If the reviewer disagrees, the item enters the bounded loop and escalates under constraint 3. An upward change to an approved contract item still needs an explicit `decide` (D28; [OPEN O2]).

**Human decisions** [PROPOSED P26]. There are two kinds:
- `decide` answers an attention-queue entry. It accepts or rejects a proposal, an architecture change, an escalation, or a digest's revisions. A reject names a redirect, which says where the next pass starts. A veto is a reject against an already-current revision, and it starts a new pass with its redirect (D28).
- `defer` postpones a reconcile and references the finding it concerns (`tier-contract`, M3).

**Attention queue** [PROPOSED P26]. The queue is the only record of waiting on the human; I8 raises its entries. What the human may do:
- `approval`: `decide` on a contract edit (including the D4 trait list) or an upward change.
- `digest`: nothing is required; any current auto-accepted target may be vetoed (D28).
- `architecture`: `decide` on a design change not confirmed as trivial (D5; [OPEN O5]).
- `rounds`: `decide` an escalation the bounded loop could not settle (D17).
- `problem`: act on a report from an unattended agent [PROPOSED P7].
- `deferral`: revisit a deferred reconcile (D2).

Models reconcile everything else. Whether that is enough is a claim under test (D17, M13).

**Review placement** [PROPOSED P7] (D19):
- **Review at approval gates and at the end of a build, not at every step.** Martin (M16) reports that a reviewer on every tool call added about 89% to cost with no gain in accuracy. He recommends a single work-completion check at the end. "Approval gate" is VibeLoom's term, not his.
- **Goals, not steps.** Agents get the goal, the reasons and the completion criteria. EARS items work well as completion criteria.
- **Report-problem tool.** Unattended agents get a tool for reporting problems, and their reports go to the attention queue. Martin recommends such a tool but does not name it.
- **Independence does not mean forced delegation.**

**Workbench.** Ilya wants a workbench with tier panels, the USM, the domain model and the attention queue (D27). The engine exposes a JSON query API (I9); generated HTML views and VS Code or Orca shells are downstream, not v04 core [PROPOSED P11].

## M13. Claims under test

I10 defines the evidence recorded after each change (D26).

| Research question | Measure | Assessment [PROPOSED P32] |
|---|---|---|
| Does the contract meet the 10x design constraint (D3, M3)? | Contract:code item ratio derived from logged counts [PROPOSED P29] | exploratory |
| Can human review of inconsistencies be confined to unresolved cases, subject to M11's approval and deferral duties (D17)? | Escalation rate and rounds to agreement | exploratory |
| How reliable are automatic resolutions (D17, D18)? | Independently labelled resolution quality and agreed-but-wrong rate [OPEN O12] | exploratory |
| Which checks detect issues (D26)? | Findings by check class [PROPOSED P13] | exploratory |
| How much can each binding verify at each level (D22)? | Share of items per verification rung and binding [PROPOSED P9] | exploratory |
| How does reconciliation effort vary by direction (D20, D26)? | Tokens and wall time by direction | exploratory |

**Small models** (D24, exploratory [PROPOSED P32]). Can a local open-weights model implement the code tier from VibeLoom specs using EARS-derived tests as the verifier for best-of-k sampling? The target is Ilya's M1 Max with 32 GB, primarily Qwen3-Coder-30B-A3B, with Devstral Small 2 24B as a second candidate.

**January experiment** (D26). Replay 15–20 scripted changes across entry tiers on RealWorld/Conduit for VERIFAI 2027 Stage 1, due 15 January 2027.

## M14. Roadmap and non-goals

| Release | Form | Basis |
|---|---|---|
| v04 | Standalone, not a BMad module. A pre-release learning iteration with Ilya as the only user. Its delivery cut is in I14 [PROPOSED P31]. | D15 |
| v05 | A clean break again, and the first public release, as a BMad module. Ilya also wants an OpenSpec module; that is a stated wish, not a decision. | D15 |
| Long term | Specs as the input to "dark factory" coding. Vision only. | D1 |

**Dogfooding.** Ilya uses v04 for 4–6 weeks and keeps three logs: friction, radical ideas, and where BMad helps or hurts (D15). Whether to pin v04 to the BMad release available on 21 Dec is [OPEN O7].

**Non-goals for v04** [PROPOSED P14]: DDD context maps, compliance, slices, migration from v0.3, and any site work.

## M15. Glossary

Cross-cutting primitives shared by methodology and implementation (tier structure in M3, EARS in M5, reconciliation in M11):

| Term | Definition |
|---|---|
| **`item`** | Atomic governed unit with a stable, immutable ID (I2, I13) [PROPOSED P28]: an intent, PRD, USM, domain, or system element, a C4-L4 signature, or a test. Only contract items count in the D3 numerator (M3). (D20, D25) |
| **`status`** | Per-item agreement state: `ok`, status `check` or `drift` (D29). Defined by `item-status` (M11); evaluated in I2. |
| **`rung`** | Highest active, uncontradicted level on the D22 ladder: `compiler-type`, `contract`, `test`, `monitor`, or `none` (M9, I6) [PROPOSED P9, P26]. Independent of check class [PROPOSED P13]. |
| **`check class`** | How an I7 check predicate decides: `decidable` (structured inputs), `mechanical` (tool observation), or `heuristic` (semantic judgment) (D26, I7) [PROPOSED P13]. Independent of rung. |
| **`disposition`** | Finding outcome: `block`, `flag` or `incomplete`. Rules in I7, verdict in I3 [PROPOSED P25]; host evidence requirements remain [OPEN O10]. |
| **`attention queue`**, **`digest`** | The human's surface and its six entry kinds, including the D28 digest: defined in M11 (D19, D27, D28; I8, I9) [PROPOSED P26]. |

## M16. References

Sources on SDD or AI code generation are dated H2 2026 or later. General RE and CS sources have no date limit.

| Source | Used in |
|---|---|
| Tufano et al. (Google), "Grounding AI Agents in Contracts: An Empirical Evaluation of Spec-Driven Test Generation", arXiv:2608.17177, v1 2026-08-17. | M8 |
| Wei et al., "Second Opinions or Echoes? Measuring Shared Errors Across LLM Peer Review Stages", arXiv:2612.05742, v1 2026-12-03. | M11 |
| Lance Martin, "Unhobbling agent harnesses", claude.dev blog, 2026-12-08, https://claude.dev/blog/unhobbling-agent-harnesses | M11 |
| B. Meyer, A. Fiva, I. Ciupa, A. Leitner, Y. Wei, E. Stapf, "Programs That Test Themselves", *Computer* 42(9):46–55, Sept. 2009, doi:10.1109/MC.2009.296. | M9 |
| B. Meyer, "Applying 'Design by Contract'", *Computer* 25(10):40–51, Oct. 1992, doi:10.1109/2.161279. | M1, M3 |
| A. Mavin, P. Wilkinson, A. Harwood, M. Novak, "Easy Approach to Requirements Syntax (EARS)", 17th IEEE International Requirements Engineering Conference (RE'09), 2009, pp. 317–322, doi:10.1109/RE.2009.9. | M5, I13 |
| S. Brown, "The C4 model for visualising software architecture", https://c4model.com (accessed 2026-12-15). | M3 |

The bibliographic details of the four general sources above were checked against Crossref and c4model.com on 2026-12-15.

## M17. Open questions

The register has the ledger traces and the sections where each question is used.

| ID | Question [OPEN] |
|---|---|
| O1 | Where does UX sit, and are mockups contract evidence? |
| O2 | Can an upward reconciliation that the models agree on change an approved contract item, or only propose a change? Until this is decided, D28 requires explicit approval. |
| O3 | Deferred to LATER [PROPOSED P31]: where does the deployment tier sit, and who approves it? |
| O4 | Besides its USM parent, may a domain item link to PRD items, such as data-residency constraints? |
| O5 | What counts as a "trivial" architecture change? |
| O6 | What is the code counting unit, and how is the budget judged before code exists? Proposed answer: [PROPOSED P29]. |
| O14 | Should any heuristic check be promoted to block? Narrowed by [PROPOSED P25]. |
