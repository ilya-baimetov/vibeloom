# D50: the merged implementation text

2026-12-17 and 18. Ilya asked that Claude and Codex synthesize one text from today's implementation and Codex's rewrite of I5 to I9, which he then reviews by hand. This note says what the merged text is, what each of the two did, what was run on it and what waits for his ruling.

Status, 2026-12-18 03:41Z: Ilya chose to put the merged text in place of the canon file before his hand review. `v04/vibeloom-implementation.md` is now this text. Below, "today's canon" and "today's text" mean the implementation before that swap (the file as of commit dee957c, unchanged since 03a0382). The methodology and codæ are untouched.

Status, 2026-12-18 07:39Z: Ilya ruled on R1, R2 and R4 to R9 of §9, each as recommended (D51, `2026-12-18-d51-rulings.md`). The canon file has moved on from the merged text by those rulings. This note and the files of §1 describe the merged text as it was handed over.

## 1. Files

| File | Content |
|---|---|
| `2026-12-17-d50-merged-implementation.md` | The merged text. I1 to I4 are byte for byte those of `v04/vibeloom-implementation.md`. I5 to I9 are Codex's, with the changes of §2 |
| `2026-12-17-d50-merged-fixtures.py` | The harness of the merged text: 279 cases and four tables of edits (§4) |
| `2026-12-17-d50-merged-mutation.txt` | The mutation run on the final pair |
| `2026-12-17-d50-codex-synthesis-brief.txt` | What Codex was asked to do in its half |
| `2026-12-17-d50-codex-final-review.md` | Codex's half: its cases for the unpinned edits and its final review of the merged text (§5, §6) |

## 2. What was taken from which text

The rule was to choose mechanism by mechanism and never to merge line by line. The judgement (`2026-12-17-d50-claude-judgement.md`, §6) proposed Codex's version of every mechanism of the engine. Building the merged text did not change that. I looked for a mechanism where today's text does better and found none that a run supports: every difference the side-by-side run shows is a build item that Codex's text closes, or one of two changes in when inherited approval ends (§9, R6).

So the merged text is Codex's engine with these changes.

| Change against Codex's text | Why | Evidence |
|---|---|---|
| `bound_path(p,g)`: the binding is read on the graph a submission was evaluated on. Four call sites (I7 `run` twice, `replacements`, `signatures`) and the I5 row | Build item 50, which both texts had. After a declared file is deleted and its component's `owns` narrowed, accepted code regained the deleted declaration and every later submission was rejected | `case_deleted_declaration_stays_deleted` fails on Codex's text and passes on the merged text |
| I5: one primitive per row, in three columns (boundary, primitive, definition), 66 rows | Structured definitions. Codex's table had 19 rows with two to six primitives each, matched to their definitions by position. Today's text has one to three per row | Read. The definitions are Codex's words, split at the positions it matched |
| Seven fixes from Codex's final review of the merged text: E1, E2, E4, E5, E6, C1, C3 | Each is a defect that a run of mine reproduced on the merged text (§6) | Nine cases, at least one per fix. Without a fix, the case that states its defect fails |
| Five I5 definitions reworded: `draft`, `read_code`, `append_work`, `key`, `fingerprints`; and `tags` returns a set | Codex's findings C1, C2, C4, C5: the definition left out something the pseudo-code relies on | Read against the code and the harness |

## 3. Sizes

| Text | Whole file, bytes | I5 to the end, bytes | Functions in I5 to I9 | Primitives | Rows of the I5 table |
|---|---|---|---|---|---|
| Today's canon | 78,184 | 57,951 | 101 | 72 | 55 |
| Codex's rewrite | 77,746 | 57,513 | 94 | 66 | 19 |
| Merged, before Codex's final review | 79,330 | 59,097 | 94 | 66 | 66 |
| Merged, final | 80,659 | 60,426 | 96 | 66 | 66 |

From I5 on, the final merged text is 4.3% larger than today's. The one-primitive-per-row table costs 1,563 bytes, the seven fixes and five definitions 1,329 bytes. It has five functions and six primitives fewer than today's. The measure "smaller" of the judgement is not met. Cut 2 (§7) would take about 12 lines out of `same` and make fix E1 unnecessary.

## 4. What was run on the final pair

| Run | Result |
|---|---|
| The cases | 279 of 279 behave as stated |
| Each of the seven fixes left out in turn | The case that states its defect fails, for C1 both of its cases. No other case changes |
| Codex's edits E3 and E7, which were not taken, each applied alone | The case that states today's behaviour fails, so both choices are pinned |
| Generated sequences, the merged text before Codex's review against the final text | 0 of 260 sequences part, 15,600 steps. No generated sequence reaches a state where a fix matters (§8) |
| Generated sequences, today's canon against the final text | 51 of 260 part, 14,171 steps compared, in the same 12 classes with the same counts as before the fixes |
| Functions the cases call | 96 of the 96 top-level functions of the whole file (93 before; `digest`, `init` and `recommend_next` are now called) |
| `--mutate`: NAMED | 197 of 197 edits fail a case. None is stale |
| `--mutate`: token sweep | 447 of 451 edits fail a case, 1 excused, 0 listed as unpinned, 3 survive |
| `--mutate`: node sweep | 483 edits: 426 fail an assertion, 45 raise an error first, 2 excused, 10 survive |
| `--mutate`: HARNESS | 127 of 127 edits fail a case |
| The same under a second hash seed | Identical lines |

## 5. Codex's half: the unpinned and the stale edits

Commit 81f12ce. Codex edited only the harness.

| Part | Asked | Result | My check |
|---|---|---|---|
| A1 | A case for each of the 58 swept edits that passed every case | 22 cases pin 46 of them. For the other 12 it reports the attempt it ran and no difference | 246 of 246 cases on its harness (run). Its NAMED and token-sweep numbers reproduced under a third seed; that run was cut off before the node sweep |
| A2 | New strings or removal for the 146 stale edits | All 146 re-targeted, none removed. 15 moved from HARNESS to NAMED, because the text now has the function the harness used to supply | NAMED 176 of 176 (run) |
| B | Final review of I5 to I9 | 27 findings: 1 blocker, 19 major, 7 minor. Verdict: hold the hand-over until E1 is fixed | §6 |

The 12 edits with no difference found, by Codex's runs (§9, R5):

| Edits | Place | Why no case can tell |
|---|---|---|
| 1 | `roots[0]` against `roots[-1]` in `pack_for` for a round | A round has one root. Nothing to remove |
| 5 | The guard `if z.ok and task != "handoff"` in `generate` | It saves calls. The failure branch restores the inputs, and a handoff writes nothing |
| 1 | `b.id == a.id` in `equivalent` | It saves a walk. The last line compares the full ref |
| 3 | `& g.keys()` in `generation_basis`, `if answer_ids else []` in `generate`, `set(parents) <= intended.keys()` in `import_ready` | Another line already ensures it |
| 2 | Two clauses of `same` | The first promotion cannot lie above an earlier base. Both go with cut 2 (§7) |

## 6. Codex's final review, finding by finding

I ran each of its nine executable edits alone and all together on its harness (246 of 246 each time), then built each trigger myself on the merged text and on the text with the edit.

| ID | Codex's finding | My run on the merged text | Outcome |
|---|---|---|---|
| E1, blocker | `same` tells an automatic record by sharing a log line with its promotion. A human record that cites a decision and enters on the line of an editorial promotion is taken for automatic | Reproduced: the inherited accept survives and a pending child is approved. With the edit both end | Taken. Automatic records are paired with their promotions by position on the line |
| E2 | An editorial revision of an item drops the derivation its predecessor still owes | Reproduced: status `ok`, no request outstanding | Taken |
| E3 | A return may change a file whose declaration realizes an item beyond the slice. A parent of that item that neither pack nor slice shows can change meaning between handoff and return, and the return is accepted | Reproduced. With Codex's edit the return is refused, but so is the same return when nothing changed, and again after a refresh with the same governing items. It passes only once the caller adds the realized item to the governing items | Not taken. Ruling R2 |
| E4 | A return that lists one path twice, once without a hash, raises an error in `inputs_digest` | Reproduced: `TypeError`. With the edit: rejected as an inventory fault | Taken |
| E5 | When an input of a failed runner changes, the failure expires but the pass does not revisit the item, so its stored status stays `drift` | Reproduced: stored `drift`, recomputed `ok` | Taken |
| E6 | A deferral redirected a second time keeps its first redirect | Reproduced | Taken |
| E7 | A requirement that drops its unwanted condition is promoted although a live test carries a negative tag on it | Reproduced. But on the merged text the state repairs itself: the requirement becomes `unverified` with an evidence request, the stale tag is refused at the next return, and a return without it is accepted. With Codex's edit the human's edit is held, and a return that removes the negative test is rejected because the current revision still needs one: neither step can go first | Not taken. The contract leads and the evidence follows. Case `case_contract_edit_leads_a_negative_tag` |
| C1 | `generate` hands the draft every outstanding request named, also one about an item outside its roots, with that request's snapshot | Reproduced: the draft saw a decision record about an item outside its pack and slice | Taken in a shorter form: four lines instead of Codex's fourteen. Before the draft only the read boundary is checked (each subject of a named request is a root, or a return of a handoff whose governing items are all among the roots). Kind, tier and task stay with `matches`, which judges the result. Codex's version repeated those rules, and 12 single edits to it passed every case |
| C2 | `read_code` needs the bytes of replaced and deleted files, and nothing says they are kept | Read: the harness keeps them, I3 and I4 do not say so | Taken as wording of `append_work` and `read_code` |
| C3 | A report closes when its reasons no longer hold, and reasons accumulate, so a path named like the marker keeps a report open | Reproduced | Taken |
| C4 | `key` is defined "by occurrence", but a submission's key is used before its row is logged | Read | Taken as wording |
| C5 | `fingerprints` compares the path itself, and the definition does not say so | Read | Taken as wording |
| V1 to V15 | 15 places where a helper of the harness stood in for the text or no case looked. Ten cases proposed | All ten added. They pass. For each of the 15 rows I wrote an edit of the named line (16 edits): each fails one of the ten cases | Taken. 14 of the edits are in NAMED and the token sweep makes the other two |

Counts: of 12 findings on the text, 10 taken (7 as code, 3 as wording), 2 not taken with a case that states the choice. Of 15 findings on the harness, 15 taken.

## 7. Build item 52: an automatic record after an editorial promotion

Found while Codex worked. Both texts have it, because the methodology says two things.

| Methodology | Statement |
|---|---|
| M5, change classes | An editorial change leaves tests, runs and reviews below current without re-derivation |
| M4, evidence inputs | Relevant decision records are an input. Only the review's own design justification may be added |
| M2, slice | The slice includes the accepted decision records about its items |
| M8 | Every justified design promotion links its exact revision to an architecture record |

An agent's editorial promotion at the system tier writes an automatic architecture record. That record is new, it is about the item, and so it is a changed input for everything that read the item. What happens to a reader of the item after such a promotion (all run):

| Text | Inherited accept | Standing review | Passing tests |
|---|---|---|---|
| Today's canon | ends | ends | end |
| Merged (Codex's fix for item 49) | kept | ends, also a standing dissent | end |
| Merged, and reviews tolerate the record as `cascade` does | kept | kept | end |
| Merged with cut 2 | kept | kept | kept |

Cut 2 is the second of Codex's concept cuts: the automatic record stays as provenance of its promotion and is not read as an input. Tried on the merged text before Codex's review: `capture` leaves automatic records out, `same` shrinks from 15 lines to 3 and loses its `inherit` argument. 235 of 236 cases pass. The one that changes is Codex's `case_justification_is_local`, which states that a handoff ends on the new record. Behaviour differs in 12 of 260 generated sequences, each right after an editorial system promotion by an agent. 18 of the 58 edits that passed every case sit in the lines cut 2 deletes.

Cut 2 needs one sentence in the methodology (an automatic justification is provenance of its promotion, not an evidence input), which is Ilya's to write. It is not applied. With it, fix E1 has nothing left to fix in `same`; the pairing by position moves into `capture`.

## 8. What the runs do not show

- 13 swept edits pass every case (3 of the token sweep, 10 of the node sweep): the 12 that Codex's runs could not tell apart (§5), and one in the request check of fix C1. There a request with several subjects is a repair request about a graph finding that names no item, so a check of its first subject alone gives the same answer. That is an argument, not a run. The excuse tables were not extended, so each run reports all 13
- Ten of Codex's 33 closures of build items rest on its own cases (items 1, 5, 14, 17, 20, 29, 33, 34, 38, 42). They pass on the merged text. I did not show them failing on today's text, because my harness for today's text cannot run them.
- No generated sequence reaches a state where one of the seven fixes matters, and none deletes a declared file. The side-by-side runs show that nothing else moved, not that the fixes are right. The cases show that.
- Codex's final review found seven defects in a text that passed 246 cases and four earlier checks. Another review would find more. The trend of the five checks on today's text was the same.
- Wording changes to I5 are read, not run.

## 9. What waits for Ilya

| # | Subject | Question | My lean | Where |
|---|---|---|---|---|
| R1 | Item 52 | Is an automatic justification an input for what read the item? | No: cut 2, with one sentence in the methodology | §7 |
| R2 | E3 | May a return rely on a realized item whose parent, shown nowhere, changed meaning after the handoff? | Leave as is. The author works from the item it was shown, and that revision is still in force. The changed parent sends the item itself to re-derivation, and a new revision of it ends the evidence. Codex's edit refuses unchanged graphs too | §6 |
| R3 | The canon file | Should the merged text replace `v04/vibeloom-implementation.md` now, before the hand review? | Answered 2026-12-18: yes, replaced | Decision card |
| R4 | Codex's 21 concept cuts | Each changes the methodology or I1 to I4. None is applied | Per cut in the judgement, §7 | `2026-12-17-d50-codex-concept-cuts.md` |
| R5 | 12 edits with no difference found | Remove the clauses behind them? | Remove the three that repeat what another line ensures. Keep the two guards that save work. Two go with cut 2 | §5 |
| R6 | Inherited approval | The merged text ends it less often than today's: not on the automatic record of an editorial promotion (item 49), and on a smaller slice (items 23, 40). A human is asked again less often | Accept | Judgement §4, §5 |
| R7 | I3 | Two fields: a typed scope for an evaluation (C56: `evaluation(kind, subject, scope[], inputs[], checks[], findings[])`) and a mark on a decision record that it is automatic. The second replaces the pairing by position of fix E1 | Both, with the rest of the I3 changes | Codex's rewrite notes, C56 |
| R8 | Question 51 | A submission that lists an accepted test file again without its tests removes them, and the verdict is accept | Open | `2026-12-17-d49-codex-analysis-4.md` |
| R9 | E7 | Confirm that a contract edit is not held by a test below it | Confirm | §6 |
| R10 | Older rulings | The eight choices of the D47 analysis, the rows of register §9, items 47 and 48 | | Register |

Open for the build, unchanged by the merge: items 2, 6, 10, 18, 21, 22, 24, 25, 26, 31, 41, and Codex's C54 and C55.
