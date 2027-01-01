# D49: analysis of the second Codex diff check (third Codex pass)

2026-12-17. Subject of the check: the diff `535dbf5..b8b74ac` of the methodology, the implementation and the cases file. Raw output: `2026-12-17-d49-codex-diff-check-2.md` (gpt-6.3-astra, extra high, read-only, the edge-case hunter and verification gap lenses of the BMad review skill, one call each). 66 rows: 28 edge-case (E1–E28, in the order of the raw file) and 38 verification gap (V1–V38). Codex's own total for the second lens says 37; the block holds 38. Author of this analysis: Claude. The canon text is unchanged by the check and by this analysis.

"Run" means I executed it. "Read" means I checked the cited lines.

## 1. Verdict

| Question | Answer |
|---|---|
| New defects in the engine's pseudo-code | None from Codex. Defect 43, which I found while writing the cases, stands |
| New defects in the canon's prose | 1: the M4 verdict sentence, in the wording I gave it in `03a0382` (§3). 2 older ambiguities in I5 |
| Do the numbers I reported at `b8b74ac` hold? | Yes. Codex reproduced all five on the Mac |
| Do the 102 cases pin the logic? | No. Codex wrote 44 further edits. I ran all 44: every one passes all 102 cases |
| Are the cases themselves sound? | Not all. 1 asserts the opposite of I9, 1 lost an assertion in my own diff, 10 rows show fixtures in states the canon forbids, 6 show harness primitives that depart from I5 (§4) |
| Is my report of `b8b74ac` accurate? | Three statements in it are wrong (§5) |

Two things are true at once. The canon text gets quieter with each pass: 31 defects, then 5, then 1. The list of what the cases miss does not shrink: 17 edits, then 27 behaviours, then 44 edits. The second number cannot reach zero by this method, because Codex reports only the edits that pass and the space of edits has no end.

## 2. The 66 rows

| Class | Rows | Which |
|---|---|---|
| A. Defect in canon prose that D49 changed | 1 | E21 |
| A′. Older ambiguity in an I5 primitive | 2 | E15, E18 |
| B. Engine behaviour that no case pins | 37 (43 edits) | V1–V37 |
| B′. Harness behaviour that no case pins | 1 (1 edit) | V38 |
| C. A case asserts against the canon, pins an internal or lost an assertion | 3 | E1, E2, E25 |
| D. Fixture in a state the canon forbids | 8 | E3, E4, E11, E12, E13, E14, E16, E17 |
| D′. The same, already listed | 2 | E5 (defect 30), E6 |
| E. Harness primitive departs from I5 or I9 | 6 | E7, E8, E9, E10, E19, E20 |
| F. Fault in the sweep, its excuses or my report | 6 | E22, E23, E24, E26, E27, E28 |

Codex marked 64 rows new and 64 as caused by the diff. I agree, with one remark: E19 and E20 sit in helpers older than the diff, as Codex says.

No row is wrong. Two (E15, E18) rest on a reading of I5 that the text allows and does not force.

## 3. The canon text

| # | Finding | Row | Checked | Fix |
|---|---|---|---|---|
| 1 | M4 says a submission answers for violations naming "the items whose code or tests it changes". I7 `impact` also takes the artifact of every test the submission supplies, changed or not. A submission that resupplies an unchanged test answers for older violations in that test's items | E21 | Read, against `impact`, `path_ids`, `scope` and `submission_findings` | "whose code or tests it changes, whose tests it submits or that it cites as inputs" |
| 2 | I5 `draft`: "a result that is not an I3 `draft_result` sets `ok` false". The I3 row for `draft_result` lists the same rules that `admissible` and `briefed` test. Read strictly, `draft` already refuses what those functions test, and their shape checks never fire | E15 | Read | For the build: `draft` checks that the result parses as the record, the engine checks the rules |
| 3 | I5 `paths_for`: a test tagged with an item is among the item's paths. Whether the code that test exercises is too depends on how "tests exercising them" is read. I7 `path_ids` takes it, for the mirror question | E18 | Read | For the build: decide, and word both alike |

Row 1 is the fourth correction of one sentence (D48 defect 8, D49, the first diff check's E4, now E21). Each rewrite restated a 20-line function in one clause and missed a branch. The fix above is a superset of the present wording and I checked it against every branch that adds a finding. It is the only canon edit this pass asks for.

Defects for the build stay 21–43. Rows 2 and 3 join the list as open questions 44 and 45.

## 4. The cases and the harness

### 4.1 The 44 edits

Each edit changes one expression of the pseudo-code (43) or of the harness's EARS parser (1). All 44 pass the 102 cases (run). For 16 of them, covering 14 rows, I also ran Codex's guard on the original text and on the edit: all 16 guards hold on the original and fail on the edit (run). I did not run the guards of the other 28.

| Area | Rows | Edits |
|---|---|---|
| Rounds and rulings | V1–V4 | 5 |
| The latest review and a review's context | V5–V10 | 6 |
| What a generation records, and the slice | V11, V12 | 2 |
| Inherited approval, editorial revisions, records, mode | V13–V18 | 6 |
| Admission: roots, draft shape, the trace of a failed attempt | V19–V24 | 7 |
| Import: parent order, scan count, empty scan, evidence, readiness | V25–V30 | 9 |
| Handoff: goal, signatures, criteria | V31–V33 | 3 |
| Packs: declarations, target order, siblings, review tier and bases | V34–V37 | 5 |
| The harness's EARS parser | V38 | 1 |

Neither sweep makes these edits. The token sweep swaps one operator for another from a list of 21. The node sweep removes: an operand, a filter, part of an iteration, a branch. Codex's edits add a condition, weaken a comparison (`!=` to `>`), or put a near-equal expression in place of the right one: an ID for a ref, a count for a content, `revision - 1` for `base`, the last element for all.

Read the count with care. Codex lists survivors only. 44 of 44 says the cases have holes of this kind. It does not say what share of such edits pass.

### 4.2 Cases that are wrong

| Row | Fault | Checked |
|---|---|---|
| E1 | `case_human_change_beside_a_pending_revision` asserts that the pending revision stays pending once the human's revision is current. I9 `promote` retires it. The harness has its own `promote`, which omits that line | Read |
| E2 | `case_pack_targets` asserts that a target is among its own near items before the pack removes it. That is an internal value with no effect on any pack | Read |
| E25 | When I moved the unscoped constraint to a `known_` case in `03a0382`, I dropped the assertion that it stays out of a handoff's slice. An engine that adds every unscoped product constraint to handoff slices passes all 102 cases | Run |
| E3, E4 | `case_round_stops_once_a_human_has_ruled` rules on a gap entry for a review that names no gap. `entry_open` is false for that entry, and I9 `valid` refuses two of the five decisions | Run |
| E11, E12 | Tests that exercise nothing, carry no tag, or sit in a code file. I7 refuses each | Read |
| E13, E14 | Declarations that realize a story, a requirement, a component, a container, a missing item or nothing. M3 allows six kinds | Read |
| E16, E17 | An intent constraint with a parent, and a scenario whose only parents are scenarios. M3 forbids both | Read |
| E5, E6 | Listed: a passing case pins defect 30, and a review with an empty snapshot confirms an editorial revision | Read |

One cause sits under D and E. The harness writes decisions, promotions and code snapshots straight into the store. It does not run I9 `decide`, I9 `promote`, the I6 graph check or I7 on what its fixtures build. I tried the graph check: it stops on a primitive the harness lacks (`valid_shape`). So a case can pass on a state the engine would never reach.

### 4.3 Harness primitives against I5

| Row | Primitive | I5 says | The harness does | Checked |
|---|---|---|---|---|
| E7 | `entry(id)` | a copy | the logged row itself | Read |
| E8 | `fresh_work_id()` | an ID unused across work files | `W-1` every time | Run |
| E9 | `edits()` | compares files against open edits | the same list on every call | Read |
| E10 | `links(a)` | derived from tags, signature targets and assertions | a stored list that the fixtures leave out of step | Read |
| E19 | `create` and promotion | first generation iff the tier has no promotion | its `promote` helper does not count | Read |
| E20 | a refused operation | writes nothing | leaves a change line in the log | Run |

None changes a result that I reported. Each is a way for a later case to pass or fail for the wrong reason.

### 4.4 The sweep

| Row | Fault | Checked | Effect |
|---|---|---|---|
| E26 | The excuse for `binds` without `component` is false. With the container removed, the original basis of the component keeps a system-wide requirement and its parents. The edited one loses them | Run | That clause has an effect. See §5 |
| E22 | An excuse is keyed by function and label. In `generate` the label "another string for `import`" fits two lines, 955 and 966. The second edit fails a case today. If it ever passed, the excuse would hide it | Run | Latent |
| E23 | `mutation_report` returns before the harness self-check when any other edit survives | Read | Latent |
| E24 | Multi-line `return` statements get no removal edit. There are 13 in the swept functions | Run: with each made to return nothing, all 13 fail a case | None |
| E27 | The sweep labels an edit by its first failing case. Of the 21 "only break the code", 1 also fails an assertion in a later case | Run | Wording |
| E28 | The harness's EARS parser strips a field before it looks for tabs and line breaks. `The system shall stop<tab>.` passes | Run | My report says the exclusion is unconditional |

## 5. Corrections to my report of `b8b74ac`

| I wrote | It should say |
|---|---|
| Eleven clauses have no observable effect and are candidates to cut | Ten. `component` in `binds` has an effect for a component whose container was removed (E26). Do not cut it. The other ten rest on an argument each, not on a run in every state |
| 21 node edits only break the code | 21 edits whose first failing case raised an error. 1 of them also fails an assertion |
| The EARS parser refuses whitespace other than a space | Inside a field. At a field's edge it still passes (E28) |

## 6. Three passes

| Pass | Head | Cases | Rows | Defects found in canon text | Edits shown to pass |
|---|---|---|---|---|---|
| Final review of D48, four lenses, whole canon | `f5e9664` | 28 | 121 | 31 (11 in D48's additions, 20 older) | 17 of 17 |
| Diff check 1, two lenses | `535dbf5` | 65 | 56 | 5 (4 in D49's text, 1 older) | 17 of the 20 I ran, 27 behaviours |
| Diff check 2, two lenses | `b8b74ac` | 102 | 66 | 1, and 2 ambiguities | 44 of 44 |

The last two passes read a diff, not the whole canon. The third column from the right says that what D49 changed is close to settled. It does not say the engine is free of defects: 23 are listed for the build (21–43), by decision.

## 7. What I recommend

Freeze the engine sections now.

1. Fix the M4 clause (§3, row 1).
2. Repair what is false in the cases and the report: E1, the decisions of E3 and E4, the assertion of E25, the excuse of E26 with a case in its place, the excuse key, the early return, the parser's strip, and the three statements of §5.
3. List the 44 edits, with Codex's guards, and the fixture rules of §4.2 as test obligations for the build. The raw file holds each guard in a form that runs.
4. No further Codex pass on the cases.

Why not write the 44 cases as well. It is two to three hours and I can do it. It buys a longer list in a Python harness that the build's own tests will replace, and the next pass would return another list. A mutation tool run on the real engine code measures the same thing for every edit of a class, not for the ones a reviewer thinks of.

Why not a fourth pass. The stop rule cannot be "Codex finds nothing". It has to be a rule about the canon: a pass that finds no defect in the pseudo-code and at most a sentence in the prose. This pass meets it.

Applied since, in the commit after this analysis: items 1 and 2, which every choice includes (report §9). Items 3 and 4 wait for Ilya's choice.

## Appendix: rows by class

Edge-case rows, numbered in the order of the raw file.

| Row | Location | Class | Checked |
|---|---|---|---|
| E1 | F:1914 human change beside a pending revision | C | Read |
| E2 | F:1169 a target among its own near items | C | Read |
| E3 | F:1442 a gap entry for a review with no gap | D | Run |
| E4 | F:1451 decisions that `valid` refuses | D | Run |
| E5 | F:1365 two records justify one revision | D′ (defect 30) | Read |
| E6 | F:1145 a confirming review with an empty snapshot | D′ | Read |
| E7 | F:378 `entry(id)` | E | Read |
| E8 | F:926 `fresh_work_id` | E | Run |
| E9 | F:388 `edits()` | E | Read |
| E10 | F:1875 links out of step with tags and declarations | E | Read |
| E11 | F:1876 an untagged test and a test exercising nothing | D | Read |
| E12 | F:1891 a test in a code file | D | Read |
| E13 | F:526 declarations with forbidden targets | D | Read |
| E14 | F:1180 signatures realizing a component and a container | D | Read |
| E15 | F:1034 a null evidence value in a draft reported as `ok` | A′ | Read |
| E16 | F:1820 an intent constraint with a parent | D | Read |
| E17 | F:1972 a scenario under two scenarios | D | Read |
| E18 | F:338 `paths_for` and a tagged test's exercised code | A′ | Read |
| E19 | F:444 promotions not counted | E | Read |
| E20 | F:1402 a refused operation leaves a change line | E | Run |
| E21 | M:267 the M4 verdict sentence | A | Read |
| E22 | F:2618 excuse key without a line | F | Run |
| E23 | F:2628 early return before the harness self-check | F | Read |
| E24 | F:2497 multi-line returns not edited | F | Run |
| E25 | F:1208 a dropped assertion | C | Run |
| E26 | F:2309 a false excuse | F | Run |
| E27 | F:2546 the crash label | F | Run |
| E28 | F:200 the parser strips first | F | Run |

Verification gap rows. Every edit passes the 102 cases (run). "Guard" marks the rows whose guard I also ran on both texts.

| Row | Location | Edit | Guard |
|---|---|---|---|
| V1 | I:965 | The round check ignores which entry a ruling answers | |
| V2 | I:965 | No round for a directly accepted revision | |
| V3 | I:1248 | A ruling resolves by target, not by the review it cites | |
| V4 | I:1248 | Compare the review's index only; count the last ruling only | |
| V5 | I:453 | The latest review of the ID, not of the revision | |
| V6 | I:452 | Search the latest change that holds a review | Run |
| V7 | I:453 | Exact equality in place of `same` | Run |
| V8 | I:453 | Compare items only, not records | |
| V9 | I:369 | A review's context takes children of its own tier only | Run |
| V10 | I:372 | A review's context takes test links only | |
| V11 | I:969 | A round is recorded as a repair | |
| V12 | I:364 | The slice stops at the roots' children | |
| V13 | I:1181 | `cascade` waits for the last co-written relative only | |
| V14 | I:306 | An earlier confirmation outlives a later review | |
| V15 | I:313 | `equivalent` walks revision numbers, not bases | |
| V16 | I:430 | A pack's base is the revision number before | |
| V17 | I:317 | Records compared by count | |
| V18 | I:1174 | Ownership fixed to the default mode | |
| V19 | I:958 | Two revisions of one item as roots | Run |
| V20 | I:958 | A root that never existed | Run |
| V21 | I:995 | Distinct records in place of distinct IDs | Run |
| V22 | I:993 | A whitespace reason; a round exempt from the reason | Run (both) |
| V23 | I:1014 | A derivation rewrites an unrelated existing item | Run |
| V24 | I:970 | A failed attempt leaves no generation line | |
| V25 | I:1004 | Import checks the first parent's order only | |
| V26 | I:999 | A scan that counts fewer candidates than drafted | Run |
| V27 | I:969, 978, 999 | An empty import: summary lost, refused, or admitted without one | |
| V28 | I:983 | Import evidence assigned by position | |
| V29 | I:1166 | Tier ranks of system and UX at import readiness | |
| V30 | I:1167 | A retired earlier candidate blocks the import | |
| V31 | I:951 | A handoff without a goal | Run |
| V32 | I:973 | A handoff keeps the pack's signatures | |
| V33 | I:974 | A handoff keeps the first criterion only | Run |
| V34 | I:423 | Declarations of common items join the pack | |
| V35 | I:432 | Targets in the order of the roots | Run |
| V36 | I:400 | Siblings at the root's tier, not the task's | Run |
| V37 | I:435, 431 | A review pack without its tier; a review without its base | Run (both) |
| V38 | F:224 | The EARS parser accepts a second sentence after a space | |
