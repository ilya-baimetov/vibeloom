# Independent review of the v04 core canon (ideation thread, 2026-12-15)

I reviewed vibeloom-methodology.md (324 lines), vibeloom-implementation.md (515 lines) and decision-register.md (118 lines), as produced by agent-collab run 2512c1ecf0d7. The method's lineage is sound: the decision ledger is respected, tagging is disciplined, citations are verified, and the reconcile state machine is careful. The findings below are about buildability and gaps, not fidelity.

## Findings, ranked

1. **Critical. The engine is not thin, and it does not fit Dec 21–27.** The implementation specifies:
   - 5 ports;
   - per-artifact provenance;
   - 34 checks;
   - a 6-step reconcile loop with 4 decision kinds, redirects, append-only corrections, and an 8-value precedence order for `agreement_outcome`;
   - rung-share computation that includes Kani and Verus;
   - a best-of-k protocol;
   - about 30 unit fixtures and 15 end-to-end fixtures.

   That is a multi-week build for one person, and the Conduit run needs it working by about Jan 3. **Fix:** add a "v04.0 cut" that tiers every check and fixture into Jan-3 (needed for the Conduit replay plus the paper metrics) versus dogfood (needed later). My Jan-3 proposal:
   - stable-id, derivation integrity, EARS form, test-tagged, test-per-item, negative-for-if, tests-pass, drift-status / stale propagation, bounded-loop with escalation, the change log, and the Rust contracts mapping;
   - everything else after.

2. **Critical. There is no on-disk format.** Nothing says where the contract lives:
   - no project layout;
   - no artifact file format (Markdown with frontmatter? YAML?);
   - no way to write an EARS item with its ID and `derives_from` in a file;
   - no EARS grammar for the "EARS form" mechanical check.

   I listed these in the brief, but the run dropped them. Without them, nothing can be built or authored. **Fix:** add an I-section for the governed project layout, artifact formats and the EARS grammar.

3. **Major. Seven heuristic checks block.** These are Plan prose, Design alignment, Domain alignment, Behavioural coverage, Negative case, Disagreement review, and Architecture change. They are routed through I8 for confirmation, so in practice model agreement decides a block. That is exactly what D18 warns against, and false blocks will cost Ilya the most time in dogfooding. **Fix:** heuristic checks flag by default, and only decidable or mechanical checks block. That would also go some way toward settling O14.

4. **Major. `family-split` and `declare-first` will mostly return `Incomplete` under BMad delegation.** BMad doesn't record producer model, family or event order (O10), so the two headline enforcement rules (D14) can't fire against it. **Fix:** for the January experiment, the harness calls the models directly (Opus for tests, Astra for code), so provenance is known by construction. BMad provenance is a vl+bmad question for v05.

5. **Major. D3 is unmeasurable until O6 is decided.** Proposal: code items = extracted C4-L4 elements (public signatures). They are already extracted (I4), they're stable, and they're language-neutral. Risk to state plainly: on Conduit the ratio of contract items to signatures may come out well under 10x, which would falsify D3 on day one. Better to know before the paper.

6. **Major. Readable IDs are needed (O8).** UUIDs inside Rust contract messages and test tags (`ears:vl:ears:550e8400-...`) are unreadable for a human-facing method. BMad uses CAP-N, REQ-xx and similar. **Fix:** readable prefixed IDs (e.g. `PRD-REQ-012`, `DOM-INV-004`), immutable once minted, with an optional internal UUID.

7. **Minor. M13 has measures but no pass/fail thresholds.** The implementation thread asked for hypotheses with thresholds, and the WeftBench review asked for them too (H1–H4). **Fix:** add thresholds, or label every claim as exploratory.

8. **Minor. There is no workflow walkthrough.** Neither document says what Ilya actually does on day 1 of a new project, or when a change lands. Fine to leave downstream, but the dogfooding friction log needs it as a baseline.

## Decisions Ilya needs to make
- P24: approval for downward re-derivation (decision card posted).
- O14: block or flag. Recommended: decidable and mechanical checks block, heuristic checks flag (finding 3).
- O6: code counting unit (finding 5).
- O8: readable IDs (finding 6).
- Approve adding the "v04.0 cut" and the on-disk format sections (findings 1–2).
