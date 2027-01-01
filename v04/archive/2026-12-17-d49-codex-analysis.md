# D49: analysis of the Codex diff check

2026-12-17. Subject of the check: the diff `f5e9664..535dbf5` of the methodology, the implementation and the cases file. Raw output: `2026-12-17-d49-codex-diff-check.md` (gpt-6.3-astra, extra high, read-only, the edge-case hunter and verification gap lenses of the BMad review skill, one call each). 56 rows: 24 edge-case (E1–E24), 32 verification gap (V1–V32). Author of this analysis: Claude. The canon text is unchanged by the check.

## 1. Verdict

| Question | Answer |
|---|---|
| Do the eleven D49 fixes stand? | Yes. No row shows one of them wrong. E3 narrows the fix of defect 4 by one predicate |
| New defects in the canon text that D49 changed | 4, all small (§3) |
| Do the cases pin the changed logic? | No. I ran 20 of the edits Codex describes: 17 pass all 65 cases |
| Is my D49 report accurate? | Two statements in it are wrong (§4) |

My sweep reports that no edit survives. That is true of its 21 token swaps and of nothing else. Codex wrote edits of another kind: narrowing a set, indexing a list, swapping two arguments, dropping the effect of a call. Those are the edits a real implementation error looks like.

## 2. The 56 rows

| Class | Rows | Distinct | Rows |
|---|---|---|---|
| A. Defect in canon text that D49 changed | 4 | 4 | E3, E4, E5, E7 |
| A′. Older conflict that a D49 sentence exposed | 1 | 1 | E6 |
| B1. Engine behaviour that no case pins | 31 | 22 | E12–E22, V1–V19, V30 |
| B2. Harness primitive or repair that no case pins | 5 | 5 | V23, V24, V25, V31, V32 |
| C. Fault in the harness or its report | 11 | 7 | E8, E10, E11, E23, E24, V21, V22, V26, V27, V28, V29 |
| D. False statement in my report | 2 | 1 | E9, V20 |
| E. Already listed | 2 | 2 | E1 (report §3, third row), E2 (defect 32) |

Codex marked 49 rows new and all 56 as caused by the diff. I agree with both counts.

On E2. Defect 32 is listed, but D49 changed how it bites. Before, a round with no dissent to answer was admitted. Now it is refused, and the request for the alternative stays open.

## 3. Defects in the canon text

"Run" means I executed it. "Read" means I checked the cited lines.

| # | Defect | Row | Checked | Fix |
|---|---|---|---|---|
| 1 | A round is admitted after a human has overruled the dissent it would answer. `generate` tests `not r.agrees`, and the engine's own test for an open dissent is `unresolved(r,"dispute")` | E3 | Read | Use `unresolved` in the round check |
| 2 | The M4 verdict sentence says "the items it affects". For a plan change the engine does not count a violation that names a story the plan newly covers | E4 | Read | Say "the items whose code or tests it changes". Whether the engine should count such a story is a question for the build |
| 3 | The subject key rule gives the empty string for a deleted artifact's hash only. A code reference whose assertion lacks an ID has a null target too | E5 | Read | "An absent part is the empty string" |
| 4 | A tab after a period still passes two sentences through the EARS check. D49 excluded the line break only | E7 | Run, in the harness parser | Exclude a period, "!" or "?" followed by any whitespace |
| 5 | I4 writes an item with fields at their defaults omitted. I3 requires `owns` and `depends_on` on a component, possibly empty | E6 | Read | Older. I4: omit defaults except the fields a kind requires |
| 6 | The sentence I added to I3 about omitted relation lists repeats a rule I3 already states for every optional array | Found while checking E10 | Read | Delete my sentence |

Row 6 is mine, not Codex's. I added the sentence to justify a harness default, without reading the paragraph above the record shapes. The harness default itself is wrong (class C, below).

## 4. The cases and the harness

**Edits I ran.** Each changes one expression of the pseudo-code.

| Edit | Rows | All 65 cases pass? |
|---|---|---|
| `cascade` waits only for parents written with it, not for every relative | V1 | Yes |
| `cascade` looks at the first revision of the generation only | E12, V2 | Yes |
| `cascade` compares the slice only for a removal | E13, V7 | Yes |
| A pending root with a live base is not projected into a revision's sources | E14, V8 | Yes |
| `import_ready` checks the first parent only | E15, V4 | Yes |
| Import evidence is dropped at creation | E16 | Yes |
| Departures are left out of a revision's sources | E17, V10 | Yes |
| `lineage` compares the author's model only | E18 | Yes |
| A gap alone admits a round | E19, V17 | Yes |
| A failed handoff draft with complete fields is published | E21, V19 | Yes |
| A handoff stores reasons and invariants swapped | E22, V18 | Yes |
| `cascade` compares against the current trigger's decision | V6 | Yes |
| Repair, upward and round revisions record the whole slice as sources | V9 | Yes |
| A human edit is created with the old empty-list sources | V12 | Yes |
| `separates` is not checked at admission | V13 | Yes |
| Repair, round and upward may relate to any live item | V14 | Yes |
| `in_force` looks at the latest revision's editorial flag only | V3 | Yes |
| A round answers any dissent in the history | E20 | No, one case fails |
| A round needs every supplied root to dissent | V15 | No in my wording, one case fails |
| Secondary roots are dropped from the generation's slice | V5 | No in my wording, one case fails |

The three that failed are my wording of the edit, not necessarily Codex's. I count them as pinned only in that wording.

**Faults in the harness or its report (class C and D).**

| # | Fault | Rows | Checked |
|---|---|---|---|
| 1 | The report says a case pins the EARS exclusions of defect 10. No case does: with both exclusions removed from the parser, 65 of 65 pass | E9, V20 | Run |
| 2 | The sweep counts 378 edits. 369 are distinct: overlapping operators produce the same line nine times | E23 | Run |
| 3 | A named edit that does not compile is counted as failing a case. All 26 current ones compile, so today's count is right | E24, V28 | Run |
| 4 | An omitted optional array is `None` in the harness. I3 says it is empty unless the engine tests it against `None`. `run` then fails on an omitted `runner_outcomes` | E10, V26 | Run |
| 5 | Code fingerprints include a plan under an owned path. M2 says plan edits preserve slices | E11, V22 | Read. Codex ran it |
| 6 | The parser treats only LF as a line break, and accepts a tab | E8, V21 | Run |
| 7 | The excuse for dropping `match_answers` on a handoff is wrong. A small submission history tells the edit apart | V27 | Read. Codex ran it |
| 8 | A passing case requires an unscoped product constraint in a design slice, which is listed defect 40. It belongs among the `known_` cases | V29 | Read |

## 5. What this means

| Review | Defects in the text just changed | Older engine defects newly found |
|---|---|---|
| D47, Codex ten lenses | 1 regression (7 rows) | 24 |
| D48, Codex four lenses | 11 | 20 |
| D49, Codex two lenses on the diff | 4 | Out of scope |

Working against executed cases cut the defects in new text from 11 to 4, and the 4 are one predicate and three sentences. That part worked.

The claim that the cases pin the logic did not survive. 22 engine behaviours and 5 harness behaviours are unpinned, and a further pass would find more, because the space of semantic edits has no end. The pseudo-code is a specification of about a thousand lines that nothing executes except this scaffold. Pinning it completely is the job of the engine's own tests.

My recommendation: fix the six rows of §3, repair the eight faults of §4 and correct the report, carry the 27 unpinned behaviours into the build list as test obligations (each row of the raw output holds a ready case), and stop reviewing the engine sections. No third Codex pass.

## Appendix: rows by class

| Class | Edge-case | Verification gap |
|---|---|---|
| A | E3, E4, E5, E7 | |
| A′ | E6 | |
| B1 | E12, E13, E14, E15, E16, E17, E18, E19, E20, E21, E22 | V1–V19, V30 |
| B2 | | V23, V24, V25, V31, V32 |
| C | E8, E10, E11, E23, E24 | V21, V22, V26, V27, V28, V29 |
| D | E9 | V20 |
| E | E1, E2 | |

The 22 distinct behaviours of B1: waiting for every co-written relative (V1); order among co-written revisions (E12, V2); several editorial revisions in a row (V3); every import parent (E15, V4); secondary roots (V5); the generating trigger's decision (V6); the slice comparison for design descendants, records and code (E13, V7); a pending root with a live base (E14, V8); sources of repair, upward and round revisions (V9); departures as sources (E17, V10); order of recorded sources (V11); a human edit's absent sources (V12); `separates` at admission (V13); an existing unread parent for repair, round and upward (V14); two dissenting roots (V15); agreement after dissent (E20, V16); a gap beside dissent (E19, V17); the stored fields of a handoff (E22, V18); a failed draft with complete fields (E21, V19); stored import evidence (E16); both author fields in `lineage` (E18); an ID collision in a rootless import (V30).
