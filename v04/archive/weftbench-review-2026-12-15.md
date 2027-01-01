# WeftBench design review: three-way adversarial report (2026-12-15)

This is a copy of `/tmp/weftbench-review/report.md` from Ilya's Mac. The run was `/agent-collab --all`, run ID 8fb47a73e1c6, with Claude (claude-opus-5-5), Codex (gpt-6.3-astra) and Gemini (gemini-4-neon-high). The full 342-line review is on the Mac at `/tmp/weftbench-review/final-review.md`, and the controller record is at `~/.local/state/agent-collab/8fb47a73e1c6/`.

**Terminal state: `with-disputes` (3-round cap).**
- In round 3, Claude approved, Codex asked for 6 narrow fixes, and Gemini's input was truncated.
- The coordinator applied the fixes after the cap. Codex and Gemini then approved the final text outside the controller.
- A later correction about Yeung (it does have a baseline) has not been seen by any agent.

## Consensus findings

### Critical
- **B1. Test knowledge leaks into the VibeLoom arm through the human.** The author writes the changes and the hidden tests, picks the PRs, derives S0, answers escalations, and approves contracts. 12 of the 20 changes pass through an approval gate that only VibeLoom has. Fix (4–8 d):
  - a frozen clarification bank, exposed to all arms through `ask_human`;
  - rubric-only accept/reject, with its cost charged to VibeLoom;
  - S0 hash-deposited before the PR list is drawn;
  - hidden tests drafted by a second model family and reviewed blind;
  - human minutes logged per arm.
- **B2. The treatment is bundled.** VibeLoom bundles six things: initial spec, maintenance, approval, extra reconciliation compute, runtime DbC, and the EARS/USM/C4 hierarchy. Fix:
  - drop the BMad and OpenSpec arms;
  - add a persistent-context arm and a DbC-only arm;
  - give every arm the same round budget and the same in-loop property-testing tool;
  - label every contrast as a difference between bundles.
- **B3. H2 can't be confirmed with 6 events, and it isn't comparative.** Even 6/6 detected gives an exact lower bound of 0.541. A hash diff trivially catches spec mutations and dropped requirements. Fix: a checkpoint fault-injection study with:
  - 40–50 injections plus at least 30 clean controls, split into shared drift and VibeLoom-only drift;
  - a one-change detection deadline;
  - repair-direction scoring;
  - a trivial diff-plus-tests baseline.

  Recall sizing: 17/17 is needed to clear 0.8, or about 70 events at 90% observed recall. With the budgeted scope, H2 is exploratory.
- **B4. Historical PR tests are invalid oracles, and "inherited defect" was defined loosely.** Fix:
  - black-box tests only;
  - parent/child validation with 5 reruns;
  - a versioned obligation inventory;
  - an explicit definition of a failure episode;
  - "noticed" requires evidence visible to the arm itself.
- **B5. Contracts can be vacuous or weakened.** Fix:
  - gated mutation analysis;
  - a differential refinement audit in both directions;
  - blinded review of EARS diffs;
  - the contract:code ratio treated as descriptive only.

### Major
- **B6.** Path dependence: the trajectory is the unit of analysis, so report descriptively with 3 seeds.
- **B7.** Contamination is set by training cutoff, not by calendar date. Pin the model snapshot, run a memorisation probe, and split Conduit changes into canonical and deviating.
- **B8.** H3 rewards silence. Run the calibration items outside the ceiling's denominator, and count total human minutes.
- **B9.** H1's metric is undefined. Report delivery, regression-free transitions, joint success, and defect burden.
- **B10.** H4 has no stratum. Pre-label trivial fixes, and require both a cost ratio above 1 and a pre-registered quality condition (TOST).
- **B11.** A matched budget is not matched spend. Meter everything and report Pareto charts.
- **B12.** The Rust/Python binding confounds Track R. Use Rust only.
- **B13.** Infrastructure is flaky. Never rescue a scored trajectory with upstream code.
- **B14.** Removals are scored as regressions.

### Minor
- **B15.** Hot-fixes and out-of-band edits may be counted twice.
- **B16.** Keep a disjoint dev set for prompt tuning.
- **B17.** Valid trace links don't mean the semantics are right.
- **B18.** File all changes as pre-registration amendments before the January runs.

## Verdicts
| Hyp | Verdict |
|---|---|
| H1 | Can be estimated but not confirmed with 3 seeds (smallest exact p = 0.25). Confirmation needs at least 6 paired trajectories. |
| H2 | Exploratory only (B3). |
| H3 | The literal cap is testable; the "low human cost" claim isn't, without B8. |
| H4 | Partially testable: needs both the cost condition and the quality condition. |

Track R is not a dependable May 2027 commitment for one person: 45–125 transitions means 270–1,125 executions.

## Disputes left open
| # | Topic | Claude | Codex | Gemini |
|---|---|---|---|---|
| D1 | Primary subject | Keep Conduit, split canonical/deviating | Keep Conduit if it is stateful enough | Conduit as smoke test only; use a Rust kernel built from an RFC |
| D4 | DbC-only arm | Longitudinal | Checkpoints first | Longitudinal |
| D7 | Oracle cost | Measure it | 1–3 d per feature | 2–4 h per PR |
| D8 | Track R-lite arms | 3 | 2 | 3 |
| D9 | Can minimum Track R fit? | Possibly, at the low end | Not dependable | Not viable |

## Recommended design (reduced)
- **Headline metric:** the share of steps in inherited failure episodes that the arm didn't notice, plus distinct adjudicated defects. FeatureArc is context only, never a baseline.
- **Drop the SlopCodeBench erosion slope.** The arXiv v1 is from March 2026, which fails the citation rule, and the paper has no slope metric.
- **SpecMut + EARS:** call it our own adaptation. SpecMut doesn't use EARS.
- **Arms:** plain, persistent-context, DbC-only, VibeLoom. The BMad and OpenSpec comparison arms are dropped. BMad stays inside the VibeLoom arm as its code generator, held fixed.
- **Studies:** a controlled longitudinal study; checkpoint studies (drift, at least 12 calibration items, at least 6 trivial fixes); and Track R-lite, which is one post-cutoff Rust crate with 8–12 black-box PRs.
- **Gates:**
  - early January: freeze S0, then draw the PRs;
  - late January: time the first 3 PRs;
  - mid-March go/no-go: at least 8 qualified PRs at no more than 1 d per PR, or Track R-lite becomes a case study.
- **Budget estimates:** 56–130 researcher-days against about 100 d of capacity. The cut order is:
  1. second repo and extra seeds;
  2. shrink R-lite;
  3. move DbC-only to checkpoints;
  4. drop the persistent-context arm.

  Independent oracle validation is never cut.
- **For the formal-methods audience:**
  - contracts as oracles, checked with gated mutation analysis;
  - three layers kept separate: static traceability, runtime verification of the process trace, and runtime verification of the running system;
  - an ablation ladder.
- **Position against Yeung.** It has a baseline, but covers one rules engine and only 4 changes.

## Prior-art corrections
- **FeatureArc** (2610.37434): 94.9% is the share of stages after a failure where the agent never notices the earlier error. It is NOT "94.9% of inherited defects go unnoticed". 72.9% of failed later stages contain an inherited defect. Its specs are LLM-written from the reference patch and never maintained, and it has no no-spec control.
- **SlopCodeBench** (2603.24755): v1 is dated 2026-03-25, which fails the H2-2026 rule. Whether a NeurIPS 2026 version exists is unverified, and the paper has no slope metric.
- **SpecMut** (2612.16085, Kim & Tonella): mutates natural-language function specs and does not mention EARS.
- **Yeung** (2612.01657): DOES have a baseline (conventional AI-assisted development with the same model, rules and tests), on 4 maintenance changes.

## New H2-2026 prior art (opened on arXiv by the Mac session)
- StateHarness 2610.17616: a maintained state record moved ChainSWE from 35.1% to 39.5%, but regressions rose. This is the persistent-context baseline.
- "Verified but Vacuous" 2611.05590: 99.1% verifier acceptance, but only 1.9% of results carry a certificate tied to the spec.
- VerusEval 2610.26464: only 42.3% of LLM Verus contracts the verifier accepts pass the semantic checks.
- SDD as Prescribed and as Practiced 2608.25202. Grounding AI Agents in Contracts 2608.17177. Abdo et al. 2611.05094.
- Change2Task 2607.28591. LoopsBench 2608.00267. WorkBuddy Bench 2607.20911.
- Banerjee 2611.09162. RepoTrace 2610.35333 (requirement tracing across rounds cut regressions by 56.78%). Maddila 2607.29516 (intent drift).
- Unverified, seen only in search results: VerusWeave 2611.00287, EA-Graph 2608.04278.

**Gap:** no prior work combines a maintained, human-approved spec, about 20 dependent changes, a plain-agent control, and drift detection.

## Missing inputs (for Ilya)
- The workshop deadline type.
- The model snapshot and its training cutoff.
- The token and money budget, and the researcher-days actually available.
- Whether the January run is pre-registered.
- Whether the hot-fixes and out-of-band edits are the same events.
- The scope of the reconciliation trigger.
- Rust contract semantics: runtime only, or Kani/Verus too.

## Process notes
- Gemini's review input was truncated in rounds 2 and 3. The payload was about 270 KB, against an agy limit of about 187 KB. Compact earlier-round drafts to fix it.
- Claude's round-1 reply failed the format check 3 times before passing.
