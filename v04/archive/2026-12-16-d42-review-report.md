# D42 review report (2026-12-16)

Ilya asked (D42, 09:18–09:19Z) for the v04 core canon to carry every v03 concept, to be free of leaks (the methodology names no other document and no ID prefix; the implementation never mentions adapters), and to have structured definitions; then for a review and revise loop of three rounds, ending with a report and a push if issues remained. Issues remain, so this report records them.

## Rounds

| Round | Head reviewed | Reviewer | Findings | Verdict | Revision |
|---|---|---|---|---|---|
| 0 | D41 canon | Claude audit plus the Mac session's 122-concept audit | Leaks, missing v03 concepts, prose definitions | — | 1f6da0f, 80a9c65 (rewrite) |
| 1 | 1f6da0f and 80a9c65 | Codex (gpt-6.3-astra, high) | 24 major, 80 minor, 12 nits on 1f6da0f; 13 more majors on 80a9c65 | MAJOR ISSUES | d6a0a4b |
| 2 | d6a0a4b | Codex | 15 R1 majors fixed, 28 partly; 30 new | MAJOR ISSUES | 285c023 |
| 3 | 285c023 | Codex | 15 R2 items fixed, 48 partly or not; 25 new | MAJOR ISSUES | this commit (not reviewed) |

Gemini (agy) produced no review in any round: empty output twice, refused file reads in plan mode once, and ran out of credits in round 3. Every review therefore comes from one model family, which falls short of the canon's own independence rule. Codex's counterexamples come from running isolated pseudo functions with stand-in helpers; they are not tests of an engine.

## Ilya's explicit criteria

| Criterion | State after round 3 | Evidence |
|---|---|---|
| Methodology names no other document | Met | R3 strict scan: no document references, file paths, prefixes, engine functions, ports or languages in the methodology. The EARS citation moved to register §4 |
| Methodology uses concepts, not prefixes | Met | Same scan; ID prefixes appear only in the implementation (I2) |
| Implementation never mentions adapters | Met | R3 scan: no adapter or host-product names; runner `command` removed as a host concern |
| All v03 concepts in v04 | Met at the level of named concepts; guarantees mapped one by one | Register §8: every v03 concept with a disposition (retained, changed, delegated, retired or deferred), plus a derivation-change matrix. R3's last omissions were added in this commit and are unreviewed |
| Structured definitions | Mostly met | M2 concept tables, M3 kinds table with a meaning column, operations table; I3 records and the I5 glossary cover every pseudo function. R3-25 found a few split or duplicated definitions; most are fixed here |

## Fixed in this commit, not yet reviewed

R3-01 hosting invariant, R3-02 completeness circularity, R3-03 revision digest, R3-04 `justifies`, R3-05 init seed, R3-06 import scan summary, R3-08 code contract relation, R3-09 read-only evaluation no longer requests repairs, R3-10 the `promote` name collision, R3-11 entry predicates read states, R3-12 missing handoff handled, R3-13 the code line opens before evaluation, R3-14 subject conversions, R3-15 and R3-16 one validated outcome per runner, R3-17 and R3-18 per-component declarations inside the write scope, R3-19 slice recomputed from the governing revisions, R3-20 code changes between accepted snapshots only, R3-21 `root` links later passes to their change, R3-22 to R3-25 register and definition fixes.

## Open issues

Codex rated these partly fixed or not fixed on 285c023, and this commit does not address them.

| Area | Open items | What is missing |
|---|---|---|
| Pass postcondition | A-12, B-15, B-16 | `reconcile_pass` does not assert that every affected revision ended `ok`, waiting on a human or waiting on requested evidence, and termination is argued in a comment, not enforced |
| Host-reported evidence | A-06, A-13, A-14, B-21, B-22 | Artifact roles, test inventory and exercised code are reported by the host; the engine cannot prove completeness. This follows the decision to enforce after the fact (2026-12-14); it is a trust boundary, and the canon should say so explicitly |
| Approval edge cases | R2-09, R2-19, R2-20, R2-22, A-23, B-01, B-13, B-27 | Entry types for human edits, deferrals that outlive a later decision, pending disputes closing early, persistent design disagreement after a direct accept, promotion order among incompatible candidates, mode-only calls not revisiting waiting revisions |
| Evidence freshness | A-18, B-18, B-19, B-25, R2-05 | Reviews fix their basis at review time; newly binding constraints and system-wide requirements do not invalidate older evidence |
| Request and generation records | R2-02, R2-07, R2-08, A-19, B-28 | Which checks ran when nothing failed, some retirements, validation of answers, a change line for standalone generation, and checking lineage against generation inputs |
| Coverage | A-16, A-17, B-07, B-08 | Negative-test coverage in spec-side realization; handoff criteria versus every requirement a change affects; an empty plan passes |
| Ownership | A-05, B-04, B-20 | Existing code losing its owner after an ownership change, hosts that have other violations, work-ID reuse |
| Definitions | R2-28, R2-30, R3-25 | A few helpers with loose types, the constructor described in two places |

## Assessment and advice

The leak and v03-coverage criteria are met. The engine pseudo-code is not ready to generate an engine from: each round fixed most of what it was given and exposed a similar number of edge cases, because each fix added mechanism. Codex's recommendation, which I agree with, is to stop adding prose and write the counterexamples as executable conformance fixtures, then let the fixtures decide the remaining questions. That belongs to the build stage, which Ilya has sequenced after the rest of the canon.

The canon grew: methodology 10.4 KB → 39 KB, implementation 40.7 KB → 70 KB, against D30 ("small set of rules/artifacts/states and smaller canon"). Most of the methodology growth is structured definitions and the restored v03 vocabulary, which Ilya asked for. Most of the implementation growth is edge-case machinery. My advice is to hand-review the methodology as the stable layer, and treat the implementation as a draft to settle with fixtures rather than another prose review round.
