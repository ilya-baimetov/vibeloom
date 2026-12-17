# D50: the merged implementation text

2026-12-17. Ilya asked that Claude and Codex synthesize one text from today's implementation and Codex's rewrite of I5 to I9, which he then reviews by hand. This note is Claude's half: what the merged text is, what was run on it, and what is still open. The canon files are untouched.

## 1. Files

| File | Content |
|---|---|
| `2026-12-17-d50-merged-implementation.md` | The merged text. I1 to I4 are byte for byte those of `v04/vibeloom-implementation.md`. I5 to I9 are Codex's, with the two changes of §2 |
| `2026-12-17-d50-merged-fixtures.py` | Codex's copy of the harness, with 21 cases added and one check made stricter (§4) |
| `2026-12-17-d50-merged-mutation.txt` | The mutation run on the pair |
| `2026-12-17-d50-codex-synthesis-brief.txt` | What Codex is asked to do next (§6) |

## 2. What was taken from which text

The rule was to choose mechanism by mechanism and never to merge line by line. The judgement (`2026-12-17-d50-claude-judgement.md`, §6) proposed Codex's version of every mechanism of the engine. Building the merged text did not change that. I looked for a mechanism where today's text does better and found none that a run supports: every difference the side-by-side run shows is a build item that Codex's text closes, or one of two changes in when inherited approval ends that follow the methodology as written (§7).

So the merged text is Codex's engine with two corrections.

| Change against Codex's text | Why | Evidence |
|---|---|---|
| `bound_path(p,g)`: the binding is read on the graph a submission was evaluated on. Four call sites (I7 `run` twice, `replacements`, `signatures`) and the I5 row | Build item 50, which both texts had. After a declared file is deleted and its component's `owns` narrowed, accepted code regained the deleted declaration and every later submission was rejected | `case_deleted_declaration_stays_deleted` fails on Codex's text (203 of 204 cases) and passes on the merged text |
| I5: one primitive per row, in three columns (boundary, primitive, definition), 66 rows | Structured definitions. Codex's table had 19 rows with two to six primitives each, matched to their definitions by position. Today's text has one to three per row | Read. The definitions are Codex's words, split at the positions it matched |

Nothing else in the pseudo-code differs from Codex's text. A file comparison shows the table and four lines.

## 3. Sizes

| Text | Whole file, bytes | I5 to the end, bytes | Functions in I5 to I9 | Primitives | Rows of the I5 table |
|---|---|---|---|---|---|
| Today's canon | 78,184 | 57,951 | 101 | 72 | 55 |
| Codex's rewrite | 77,746 | 57,513 | 94 | 66 | 19 |
| Merged | 79,330 | 59,097 | 94 | 66 | 66 |

From I5 on, Codex's text was 0.8% smaller than today's, which the judgement counted as "smaller: not met". The merged text is 2.0% larger than today's (1,146 bytes): the one-primitive-per-row table costs 1,563 bytes against Codex's. It has seven functions and six primitives fewer than today's.

## 4. What was run

| Run | Result |
|---|---|
| The cases, on the merged pair | 224 of 224 behave as stated |
| The sequence for item 50, on Codex's text with the stricter check | Fails: "accepted code, folded again, differs with no submission between" |
| Generated sequences, Codex's text against the merged text | 0 of 260 sequences part, 15,600 steps. No generated sequence reaches the path of item 50, so this shows only that nothing else moved |
| Generated sequences, today's canon against the merged text | 51 of 260 part, 14,171 steps compared, in the same classes with the same counts as against Codex's text (judgement §4) |
| The 20 engine guards of the fourth diff check, and G14 | Now cases of the merged harness. All hold |
| Functions the cases call | 93 of the 96 top-level functions of the whole file. Not called: `digest`, `init`, `recommend_next` |
| `--mutate`: NAMED | 34 of 161 edits fail a case. The other 127 were written against today's text and no longer find their line |
| `--mutate`: token sweep | 430 of 444 edits fail a case, 2 excused, 1 listed as unpinned, 11 survive |
| `--mutate`: node sweep | 475 edits: 383 fail an assertion, 43 raise an error first, 2 excused, 47 survive |
| `--mutate`: HARNESS | 98 of 117 edits fail a case. The other 19 no longer find their line |

Changes to the harness against Codex's copy:

- `accepted()` folds the accepted submissions again on every read and compares the result with the fold it keeps. Codex's copy and mine before it kept the fold and so hid item 50 until the next submission. A negative fixture in `case_fixture_check` and a HARNESS edit show that the new check is live.
- `bound_path(p, g)` as a primitive with a graph.
- A section "the fourth Codex diff check": 20 cases, one per row G1 to G13 and G15 to G20 of that check and one for both sides of item 49, then the sequence for item 50. G14 is an assertion in an existing case.
- The docstring says what is true of this file.

## 5. What the runs do not show

- The 58 surviving swept edits are the same 58 as in Codex's own run. My 21 new cases removed none of them. They sit in the functions the rewrite added or reshaped: `same` 18, `generate` 9, `pack_for` 7, `generation_basis` 5, `promote` 4, `design` 3, `capture` 3, `replacing` 2, `binders` 2, and one each in `unresolved`, `near`, `import_ready`, `equivalent` and `editorial`. `same` carries the fix for item 49. Until a case tells each edit apart, those lines are not pinned, and some of them may have no observable effect at all.
- Ten of Codex's 33 closures rest on its own cases (items 1, 5, 14, 17, 20, 29, 33, 34, 38, 42). They pass on the merged text. I did not show them failing on today's text, because my harness for today's text cannot run them.
- The tables of excuses were written for today's text and were not extended.
- The generated sequences are drawn from what my runner can do. It does not delete declared files, so it cannot meet item 50.

## 6. What Codex is asked to do

One job, in `2026-12-17-d50-codex-synthesis-brief.txt`.

| Part | Task | Output |
|---|---|---|
| A1 | For each of the 58 surviving edits: a case that fails on the edit, or a report that no reachable state tells it apart, with the attempt it ran. No entry in the tables of excuses | Cases in the merged harness |
| A2 | For each of the 146 stale edits: new strings on the merged text, or removal with the reason | NAMED and HARNESS without a stale line |
| B | Final review of I5 to I9 of the merged text as a whole, with the edge-case and verification-gap lenses and Ilya's four criteria. The text is not edited | `2026-12-17-d50-codex-final-review.md` |

I then run its cases against its edits, check each finding by a run, apply what holds to the merged text, and hand the text to Ilya as cards.

## 7. What waits for Ilya

| Subject | Question | Where |
|---|---|---|
| Codex's 21 concept cuts | Each changes the methodology or I1 to I4. None is applied | `2026-12-17-d50-codex-concept-cuts.md`; my lean on each in the judgement, §7 |
| Inherited approval after an editorial promotion | The merged text keeps it: the automatic record of an editorial promotion no longer ends it (item 49). A human is asked again less often | Judgement §5; case `case_inherited_approval_ends_on_meaning_and_on_a_human_record` shows what still ends it |
| Inherited approval and the slice | A generation's slice has fewer members than today, so fewer later changes end the approval (items 23, 40) | Judgement §4 |
| The scope of an evaluation (C56) | I3 leaves `scope` untyped. Today's text writes two shapes into it, the merged text four: `(ref or "current", ids)`, `"submission"`, `("import", paths)`, `(ref, review key)`. A typed field is a change to I3, which was outside the rewrite. Proposal, not applied: `evaluation(kind, subject, scope[], inputs[], checks[], findings[])` with `kind` one of `graph`, `submission`, `import`, `editorial` | Codex's rewrite notes, C56 |
| Question 51 | A submission that lists an accepted test file again without its tests removes them, and the verdict is accept | `2026-12-17-d49-codex-analysis-4.md` |
| Older rulings | The eight choices of the D47 analysis, the rows of register §9, items 47 and 48 | Register |

Open for the build, unchanged by the merge: items 2, 6, 10, 18, 21, 22, 24, 25, 26, 31, 41, and Codex's C54 and C55.
