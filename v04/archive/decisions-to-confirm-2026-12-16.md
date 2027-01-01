# Decisions to confirm: first-principles pass (2026-12-16)

The run's 25 rows are listed below, with my recommendation for each. A "no" restores that part from `v04/archive/2026-12-15-pre-first-principles/`.

**Run outcome.**
- Step 1 (the cut list) was approved by Claude, Codex and Gemini.
- Steps 2–3 were reviewed by Claude and Codex only (Gemini ran out of credits) and closed "with-disputes". The two edge cases were then fixed and re-reviewed by Codex.
- Row 24 was never reviewed, and my read found that its code does not do what the row says.

**Sizes.**

| File | Before | After |
|---|---|---|
| Methodology | 17.3 KB | 9.0 KB (104 lines) |
| Implementation | 44.1 KB | 29.3 KB (556 lines) |
| Both files | 61.5 KB | 38.2 KB |

## Recommendations by row

| # | Change (short) | My call | Why |
|---|---|---|---|
| 1 | Rules 10 → 4 (`approved`, `traced`, `verified`, `reconciled`) | Yes | Each is one obligation the engine evaluates |
| 2 | Checks 13 → 6: five mechanical, plus one judgment check `review` that cannot block delivery | Yes | Every blocking check is now mechanical and fully specified |
| 3 | Dispositions `block` / `incomplete`; `flag` cut | Yes | A review disagreement sets `drift`, which is stronger than a flag |
| 4 | Novelty, lineage and vision prose, and `tier-contract`, leave the canon | Yes | These are for people; the register keeps them |
| 5 | `revisit_on` cut; deferrals resurface when touched | Yes | Simpler; `query attention` lists open deferrals |
| 6 | 10x constraint and all size and telemetry logging cut | **No, partly** | Keep the telemetry cut. Restore the 10x as one goal sentence in M2, e.g. "Contract items, written as patterns plus deltas, stay at most one tenth of the code, counted in items". It is your decided design requirement and part of what VibeLoom is. Under D37 it is a legitimate goal for agents writing the contract. No check is needed. |
| 7 | Research labels (`agreed_but_wrong` etc.) cut | Yes | These belong to the experiment harness, not the engine |
| 8 | `trivial` cut. Downward architecture changes apply after an independent review; agent-initiated design changes go to you | **Your call; I lean yes** | It weakens your stability gate. A contract change you approved can now reshape the architecture, and you see it afterwards in attention. HITL "at any level" is still possible: you can edit design at any time. |
| 9 | Declare-first ordering proof cut; declared = extracted still checked | Yes | Order was never provable from inside VibeLoom. A declaration is still required. |
| 10 | Roles table (incl. UX designer) → register | Yes | Role mapping belongs in the adapters |
| 11 | Mechanical out-of-tier subject check cut; `review` judges leaks | Yes | One judgment check |
| 12 | Test routing and per-tier test kinds cut | Yes | A capable agent picks the test kind; coverage and negative tests stay |
| 13 | `untraced` cut | Yes | Code-to-spec is still covered: every public Rust signature must `realizes` live domain or UX items (blocking) |
| 14 | v04.0/LATER table, fixtures and [OPEN] tags out of the canon | Yes | Build-plan material; the build thread re-derives the phasing |
| 15 | EARS→Rust cookbook and verification ladder → register | Yes | Ordinary implementation knowledge |
| 16 | `TST-CAS`, `L4-SIG`, `kind` cut | Yes | Nothing cites them |
| 17 | Workbench note → register | Yes | Downstream UI |
| 18 | D28 machinery → one `decision(accept/reject/defer)` plus an untyped queue | Yes, with a correction | The table says "a human edit is its own acceptance", but the text requires an explicit `accept`, which can ride in the same `reconcile` call. I'd keep the text as written (a file edit can be work in progress) and fix the table. Losing a recorded decider identity is fine while you are the only user. |
| 19 | Veto, digest acknowledgement and refusal of superseded vetoes move INTO v04 | **No: replace veto with edit** | First principles: you can already edit any item at any time, so a veto adds no capability. It costs a "retired but current" state and about six functions in I6 (`in_digest`, `is_veto`, `vetoed`, …). Proposal: the digest becomes a read-only view in `query attention` of recently auto-applied revisions. To overrule one, you edit it, or ask `generate` for a replacement. |
| 20 | First generation of a tier counts as downward derivation under the upstream accept | **No** | As written, approving the intent could auto-accept the whole PRD, USM, domain and UX, once a model agrees, before you ever read them. "Human-approved contract" would then mean acknowledgement after the fact. My recommendation: the first generation of each contract tier needs your direct accept, and later re-derivations auto-apply (D28 as you decided it). A first generation of system design may auto-apply after review. |
| 21 | Size: 38.2 KB, above the 28 KB target | Yes, and drop the target | The target has started to hurt clarity: the implementation prose is compressed to the point of being cryptic in places (see "Other findings") |
| 22 | ADR/PDR as append-only provenance in `spec/decisions.md` | Yes | As you asked |
| 23 | Problem reports raise targetless queue entries that resurface when cited items are touched | Yes | Simple, and safe on replay |
| 24 | Every agent-initiated proposal is queued so its reason is logged | Yes, but fix it | Unreviewed, and the code does not do this. In I6, `raise_queue` runs only when a proposal is not approved, so an agent proposal accepted directly in the same pass loses its reason. One-line fix: store `reason` on the pending `item_state`, or raise the entry before the approval check. |
| 25 | An invalid decision in a `reconcile` call refuses the whole batch | Yes | One simple rule that is safe on replay |

## Other findings from my read

1. **M1 has a garbled sentence:** "`approved` and `reconcile_pass` (I6) evaluate `approved` and `reconciled`". It should read: `approved()` evaluates the `approved` rule, and `reconcile_pass` evaluates `reconciled`.
2. **Independence is inconsistent.** Reviewers may share a family when only one family is configured (M5.6, `independent()`). Tests may not (the `run` check blocks on the same family, with no fallback). Decide whether the fallback applies to tests too.
3. **The implementation prose is now telegraphic.** Examples:
   - "Live IDs resolve with candidates substituted for bases."
   - "Each `code` line pairs by ordinal with one submission evaluated before its reviews."
   - "Either failure gives false, otherwise missing evidence gives unknown."

   These read as compression for the KB target rather than clarity. D37 asks for VibeLoom's logic to be spelled out, so a clarity pass on I2–I6 prose is worth more than more cuts.
4. **I6 has more complexity than the axioms need.** The replay machinery (`head`, `fresh` over open lines) and the decision state machine (17 functions) came from six adversarial review rounds; each fix added an edge case. Rows 19 and 20 are the cheapest ways to remove a large part of it.
5. **Codex's standing dissent:** `current_failure` counts failing test executions only, not failing contract assertions outside tagged tests. The text follows Codex. This is fine for v04.
