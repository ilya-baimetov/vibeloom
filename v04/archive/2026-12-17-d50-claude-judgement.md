# D50: Claude's judgement of Codex's rewrite of I5 to I9

2026-12-17. Subject: commit `ebe5939`, four files `2026-12-17-d50-codex-{implementation.md, fixtures.py, rewrite-notes.md, concept-cuts.md}`. Brief: `2026-12-17-d50-codex-rewrite-brief.md`. "Present" is `v04/vibeloom-implementation.md` with its harness `2026-12-17-d48-fixtures.py`. "Candidate" is Codex's text with its copy of the harness. Everything below was run unless it says read. No canon file was changed.

Codex numbers the issues it opened and closed during the rewrite 50 to 56. The build list already has a 50 and a 51 from the fourth diff check. Codex's rows are written C50 to C56 here.

## 1. Verdict

| Measure, fixed before the rewrite | Result | Basis |
|---|---|---|
| 1. Every case passes under the rules of the brief | Met | 203 of 203. 169 of my 173 cases are byte-identical in its copy. The other four are the `known_` cases for defects 30, 40, 43 and 49, turned into ordinary cases. Helpers, the closing check and the three tables of edits and excuses are unchanged |
| 2. It closes more of the build list than it opens | Met | Codex reports 33 closed, 11 open, 1 moot, 4 questions answered, 3 new open. For 23 of the 33 its closing case fails on the present text and passes on the candidate |
| 3. I5 to I9 are smaller | Not met | 57,951 to 57,513 bytes (0.8% less). 101 to 94 functions, 72 to 66 primitives. Lines of pseudo-code went up 4% |
| 4. On generated operation sequences the two texts differ only where its table says | Met, within what the runner sees | 260 sequences, 14,171 steps compared. 51 sequences part, in eight classes. Every class is a row of its table of intended differences, apart from one gap in my own harness. §4 |
| 5. Held out: the 20 engine guards of the fourth diff check, which neither text was written against | Met | 20 of 20 hold on the candidate, as on the present text |
| Defect 50 (`bound_path` without a graph) | Inherited | The sequence fails on both texts |

The candidate is the better engine. I gave it one chance in three, and I was wrong. It should be the base of the merged text. Three things from the present text should go into the merge (§6).

## 2. What the rewrite changed

| Change | Evidence |
|---|---|
| Six policies that I5 stated in prose, and that my harness therefore implemented in Python, are now pseudo-code in the candidate: intake of human edits, expansion of a decision's targets, the overlay of a submission on accepted code, the choice of code paths, parent validity, and the ancestry of a change line | The harness copy drops `edits`, `resolve`, `overlay`, `paths_for`, `live_artifact`, `system_subject`, `unwanted`. Its `Engine.primitives` is the only helper that changed |
| The reconcile pass runs. In my harness it is a stub | `full_pass` in its copy calls the candidate's real entry point. Seven of its 34 new cases use it |
| One capture operation serves a review, a generation and a submission | Read. `basis_inputs`, `surface`, `briefed`, `binds` are gone; `inputs`, `binders` replace them |
| An editorial promotion is decided once, at promotion, and recorded on the change line | Read and run: `editorial` reads the recorded evaluation. The present text searches the review history on every comparison |

Sizes by section, bytes: I5 8,065 to 5,011. I6 9,695 to 7,619. I7 16,874 to 19,553. I8 10,784 to 9,076. I9 12,529 to 16,250. Prose moved into pseudo-code; the total stayed.

## 3. Closures

Codex's notes give one case per closed item. I ran its 34 added cases in my harness on the present text. A closing case should fail there.

| Outcome on the present text | Cases | Items they close |
|---|---|---|
| Fails an assertion, as it should | 24 | 3, 4, 7, 8, 9, 12, 13, 15, 16, 19, 23, 27, 28, 30, 32, 35, 36, 37, 39, 40, 43, 47, 49, parts of 2 and 10, and C53 |
| Cannot run: needs the real pass | 6 | 5, 17, 20, 34, 38, 42 |
| Cannot run: needs a field or primitive my harness lacks | 3 | 1, 14 with 29, 33 |
| Passes on both | 1 | C52, a regression Codex made and repaired during the rewrite |

So 23 of the 33 closures are shown by a case that tells the two texts apart. Ten rest on Codex's cases alone. A failing assertion shows the texts differ where the case looks. It does not show the item is closed in every state.

Three closures I also probed with sequences of my own.

| Item | Present | Candidate |
|---|---|---|
| 49: an agent rewords a design item, a reviewer confirms the meaning, the item is promoted | A pending derivation that reads it loses inherited approval | It keeps inherited approval. It loses it after a meaning change, and after a human record about the item |
| 30: two justifications of one revision | The review reads neither | The review reads the second |
| 43: a round after a human rejected the revision through its dispute | Admitted | Refused (seen by the sequence runner) |

Still open by Codex's own count: 2, 6, 10, 18, 21, 22, 24, 25, 26, 31, 41. New and open: C54 (logs written before the rewrite lack the editorial evaluation; no such log exists for v04), C55 (the build-file trigger goes by file name), C56 (the scope of an evaluation is untyped in I3 and the candidate writes three shapes into it).

## 4. The side-by-side run

The runner generates a sequence of operations from the state of the present text and applies the same steps to both. It compares outcome, states, what each pending revision waits for, the log, the pack, work, records and recorded inputs after every step, and stops a sequence at its first difference.

Seven kinds of difference are part of the candidate's design and were masked so that the run could go past them: the ancestry field of a change line, the evaluation it records for an import and for an editorial promotion, record IDs on the promotion line, the order of findings where a check iterates a set, the reasons text of an attention entry, the recorded inputs of a generation, and the finding for a missing departure record.

| Class of first difference | Sequences | Row of Codex's table of intended differences |
|---|---|---|
| The candidate refuses a rewrite of an existing item that its pack does not show | 16 | Relation versus identity (item 2) |
| The candidate refuses an import that reuses a known ID | 7 | Relation versus identity (item 2) |
| The candidate holds or refuses a departure that has no record about the item | 13 | Shapes and records (47) |
| The candidate keeps inherited approval across the automatic record of an editorial promotion. Both texts call the promotion editorial | 6 | Editorial design promotion (49) |
| The candidate keeps inherited approval where the present slice held an item that does not bind what was written | 2 | Generation scope (23, 40) |
| The candidate records the redirect on a deferred entry | 4 | Deferral with redirect (34) |
| The candidate refuses a round after a human rejected the revision through its dispute | 2 | Alternative after agreement or ruling (43) |
| The present text raised an error: my harness lacks the primitive `parts` | 1 | None. A gap of my harness |

209 of the 260 sequences ran their 60 steps with no difference outside the masked kinds.

No class is unexplained. Limits, stated plainly:

- A sequence stops at its first difference, so the steps after it were not compared.
- The recorded inputs of a generation are masked whole. The candidate changes them by design (23, 40). A wrong change inside them would show only through its effect on approval, which is compared.
- Against the 161 named edits to the present text, the runner noticed 70 in 12 sequences of 40 steps each. Its sight is partial.
- The classes were assigned by rule. I read about 30 sequences by hand, at least one of each class.

One finding concerns both texts: where a check iterates a set, the order of its findings is not defined (I7 `coverage` in the present text, and the same loop in the candidate). The same sequence gave the two texts' findings in different orders in one run and in the same order in the next.

## 5. Against the candidate

| Point | Evidence |
|---|---|
| I5 is harder to read, not simpler. Several primitives share one table cell and are matched to their definitions by position: "`ref(x)`, `lookup(x)`, `state(x)`, `revision_view(x)` give item_rev, state or None, required state, joined view by pair" | Read and counted. In the present text 43 of 55 rows define one primitive and none more than three (72 primitives); in the candidate each of 19 rows defines two to six (66 primitives, 3.5 on average). Structured definitions are the first of the four criteria. Corrected on 2026-12-17: this cell first said "the present text has one row per primitive", which was false |
| New mechanisms are thinly pinned. In its own harness 11 token edits and 47 node edits pass every case; the present text has none in mine | Reproduced its mutation run. 18 of the 58 are in `same`, which carries the fix for 49; 9 in `generate`, 7 in `pack_for` |
| 127 of the 161 named edits no longer apply to its text, so they check nothing there | Its run: 34 of 161 |
| It writes three shapes into one untyped field, the scope of an evaluation (C56) | Read. I3 was outside its scope |
| It ends inherited approval less often, in two ways: the record of an editorial promotion no longer ends it (49), and a generation's slice has fewer members (23, 40) | Seen in the sequences. Both follow the methodology as written (M2's editorial rule; a slice holds what binds what the generation writes). Both change when a human is asked again |
| Defect 50 is in it | Run |

## 6. Proposal for the merged text

Mechanism by mechanism, never line by line.

| Mechanism | Take from | Reason |
|---|---|---|
| Capture and comparison of recorded inputs | Candidate | Closes 23, 40, 42, 49 with cases that tell the texts apart |
| Editorial decision recorded at promotion | Candidate | Closes 39 and 49 |
| Draft admission in one predicate | Candidate | Closes 19, 28; answers 44 |
| Packs and reading | Candidate | Closes 4, 30; all 9 held-out guards on packs hold |
| Import order and readiness | Candidate | Closes 27, 38 |
| Structural checks, parent groups as data | Candidate | Closes 16, 47; answers 46, 48 |
| Submission checks, one overlay in pseudo-code | Candidate, with `bound_path(p,g)` | Closes 8, 9, 12, 13, 15, 35 to 37. Fixes 50 |
| Requests, disputes, rounds, promotion, propagation, executable evidence | Candidate | Closes 3, 7, 32, 43 and, by its cases alone, 1, 5, 14, 20, 29, 33, 34, 38, 42 |
| The I5 tables | Candidate's set of primitives, one row each (stricter than either text) | Each primitive has its own definition, none matched by position |
| The scope of an evaluation | Neither: a typed field in I3 | C56. Needs a change outside I5 to I9, so it is Ilya's to allow |
| Cases | Both harnesses | The candidate's 203, the 20 guards and the G40 sequence, my three probes, and cases for the 58 surviving edits |

Then one Codex final review of the merged text, and the cards for Ilya's hand review.

## 7. Codex's concept cuts

Twenty-one proposals, each of which changes the methodology or I1 to I4. None is applied. They are Ilya's to rule on. My lean, for what it is worth:

| Cut | What it removes | Lean | Why |
|---|---|---|---|
| 1 | The whole generation snapshot as a veto on each child | Later | Codex itself keeps the conservative rule until every input of a child is identified |
| 2 | The automatic decision record as an input to currency | Take the half that matters | Keep the record as provenance, stop reading it as an input. That removes the cause of 49 instead of tolerating it in `same` |
| 3 | Slice membership as permission to name an item the pack does not show | Take | Closes 22. A generator cannot know an ID it was not shown |
| 4 | Permanent IDs chosen by the author of a draft | Take, at the build | The engine allocates. Closes 2. Changes the draft format |
| 5 | One currency for a whole submission's evidence | Later | Correctness would rest on complete exercise links |
| 6 | One-by-one promotion of mutually dependent new items | Later | Real (24), and rare |
| 7 | One import draft across all tiers | Take | Import becomes ordinary generation per tier on one scan. Retires 18, 23, 25, 27 |
| 8 | Two ways to start an import | Take | No loss |
| 9 | Requests as things that can go stale | Take | A request becomes a receipt; what is due is derived. Retires 7, 14, 32 |
| 10 | A retry that carries a second copy of the work | Take | Retires 13 |
| 11 | Separate scope tests for declarations and files | Take | The candidate already does most of it |
| 12 | The plan as a file in a submission | Later | Changes M2 |
| 13 | Stored reports of unsubmitted changes | Take | Derived from file differences |
| 14 | Deferral as its own attention entry | Take | Retires 34 |
| 15 | Decision records written by agents on their own | Take with 2 | Retires 6, 31 |
| 16 | The PDR and ADR prefixes | Keep the prefixes | Ilya chose PDR and ADR as provenance |
| 17 | A departure without a linked record | Take | Retires 47 |
| 18 | A runner scoped by a component that does not exist yet | Take | Scope by owned path. Retires 3 |
| 19 | The stored first-generation flag | Take | Derivable |
| 20 | Two eligibility tests for held and approval entries | Take | One evaluation |
| 21 | Stored item status as a second source | Later | Changes what a reader of the store sees |

## 8. What I did not check

- Ten closures (1, 5, 14, 17, 20, 29, 33, 34, 38, 42) beyond reading Codex's notes.
- The candidate's new pass, except through its own cases.
- The candidate's prose against the style rules, beyond I5 and a search for adapter, template and counter-instruction wording (none found).
- Whether the candidate's narrower slice ever keeps an approval that a real binder should end. The 169 unchanged cases and the held-out guards on binding hold; the sequences show no such case; neither is a proof.
