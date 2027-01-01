# D49: analysis of the fourth Codex diff check

2026-12-17. Raw output: `2026-12-17-d49-codex-diff-check-4.md` (commit `ba4033e`), 84 rows: 44 from the edge-case lens (E1 to E44, in file order) and 40 from the verification-gap lens (G1 to G40). Codex reviewed the diff `afd5446..75c8495`, which holds the rebuilt fixture check and no change to the canon text. This file is Claude's reading of those rows. Nothing in the canon text was changed for it. It is the fifth Codex pass over the engine since D48.

## 1. Verdict

| Question | Answer | Basis |
|---|---|---|
| Does any row show a defect in the pseudo-code? | Yes, one: G40. Codex files it under the harness. Traced, it lies in the canon: I7 `replacements` tests the code binding without a graph. New build item 50, §3 | Run three ways |
| Do the harness's own numbers hold? | Yes. Codex reproduced 173 of 173 cases, 161 of 161 named edits, both sweeps and 116 of 116 harness edits | Codex's run and mine |
| Are the 44 engine edits of the previous check caught where intended? | Yes: 42 by a case assertion, 2 by an engine `require`. No new edit is caught only by an unrelated error | Codex's run, same as mine |
| Do the cases pin the logic? | No. Of 100 further edits, 53 pass every case (78 in the previous check). Codex reports 51 with a shown difference: 26 to the pseudo-code, 25 to the harness | I applied all 51: each passes the 173 cases. I ran the guard of every engine row (20 rows, 26 edits): each holds on the text and fails on its edit |
| How well are the functions pinned that the cases run and my sweeps leave out? | 314 of 795 token edits to 36 such functions pass every case | Codex's run. Not repeated by me |
| Is every fixture the helpers reach a state the canon allows? | No. The edge lens gives 44 rows on helpers, the closing check and single cases | Read all 44. Built and ran 4 (E2, E4, E7, E26): all as stated |
| Did I state something false at `75c8495`? | Yes, one thing in the brief. See §4 | Read |

Codex's summary: "The rebuilt fixtures substantially improve verification, especially around promotion and submission handling. They still leave gaps in review identity, import ordering, handoff completeness and the harness's own validation."

## 2. The rows by class

| Class | What the rows show | Rows | Count |
|---|---|---|---|
| A | The canon: accepted code is read again under today's design | G40 | 1 |
| C | The closing check or the shape rules admit a forbidden fixture, or refuse a lawful one | E1 to E6 | 6 |
| D | An operation that aborts leaves a change line behind, or a scripted input is consumed or reused wrongly | E7, E8, E10, E18, E19, E20 | 6 |
| E | A helper plays the human more loosely than the canon's intake | E9, E11, E16, E17, E21, E22, E25 | 7 |
| F | The pass is a stub: a helper promotes in an order, or leaves a state, that a real pass would not | E23, E24, E35, E36, E42 | 5 |
| G | `submit` plays the developer's tools loosely | E13, E26 to E33 | 9 |
| H | A primitive short of its definition in I4, I5 or I7 | E12, E14, E15 | 3 |
| I | A case asserts less, or more, than the canon says | E37 to E41 | 5 |
| J | The static check for hand-written state misses a write | E34, E43, E44 | 3 |
| K | An edit to the pseudo-code that passes every case | G1 to G20 | 20 rows, 26 edits |
| L | An edit to the harness that passes every case | G21 to G39 | 19 rows, 25 edits |

83 of the 84 rows are about the harness or about what its cases leave open. Three rows are marked `listed` by Codex (E3, E22, E40).

## 3. What the pass says about the canon

### Item 50: a deleted declaration returns when the design changes

Codex's G40, as it states it: a declared Rust file is deleted, its component later stops owning the path, a later accepted submission folds accepted code again, and the deleted signature is back with no file defining it. Codex locates the fault in the harness's `bound_path`, which reads the live graph.

Traced further, the harness only follows the canon here.

- I5: `overlay(a,s)` merges declarations with "`merge(s,a,g)` at the submission horizon", and `accepted()` folds the accepted submissions through `overlay` each time it is read.
- I7: `merge` calls `replacements(s,a,g)`, which keeps a changed path only if `bound_path(v.ref)` holds. `bound_path(p)` takes no graph. The Rust binding defines bound code as "every `.rs` file under a component's `owns[]`".
- So the owners of a path are read from the submission's graph, and whether the path is bound at all is read from the design in force when `accepted()` is called.

| Run | Declared after the deletion | Declared after the design change | Three later submissions |
|---|---|---|---|
| Canon and harness as committed, fold recomputed on each read as I5 defines it | none | `a::run`, defined in the deleted file | all three rejected: `signatures`, `mismatch` |
| Harness primitive given a graph argument, canon unchanged | none | `a::run` again | rejected |
| Harness primitive given a graph argument, and `replacements` passing `g` | none | none | all three accepted |

The three later submissions were a change to the same component, a file of another component and a plan. So under the committed text a narrowing of `owns` after a deletion changes accepted code without any submission, and every submission after it is rejected until the design owns the path again. The fix that the third run shows: `bound_path(p,g)`, with `g` passed at its three call sites (I7 `run`, `replacements`, `signatures`). Not applied: the implementation text is the baseline of D50's rewrite, and the fix belongs in the merged text.

The harness hid the timing. Its `accepted` caches the fold by the list of accepted submissions, which I5 does not, so the returned declaration showed only after the next accepted submission and that submission was accepted. With the cache off, the same state is reached by the design change alone.

### Question 51: a test file listed again without its tests

From E26, run. A submission lists an accepted test file at its accepted hash and names no tests for it. `overlay` replaces the tests of every supplied path, `changed_paths` does not count the file as changed, so no item needs coverage, and the verdict is `accept` with no run. Accepted code has lost the test. Whether a later pass then marks the item unverified is not shown, since the pass is a stub here. The question for the build: is the test inventory of an unchanged file the submission's to restate, or does it stand?

### Nothing else

No other row claims a canon fault. E4 says the closing check refuses what M6 permits, a plan that still cites a removed story, and that is a fault of the check, not of M6.

## 4. My faults

| Fault | Row | Kind |
|---|---|---|
| The brief said a decision record is "taken in by `reconcile`". The helper `record` appends to the decisions file directly, and `history("records")` stays empty | E21 | A false statement of mine, the third in this review |
| `accepted` caches the fold. I5 defines a fold on each read. The cache hid item 50's timing | G40 | A primitive that departs from I5 |
| The closing check accepts a missing relative, a hosting fault or a dangling code reference without asking for the removal that would explain it. The check at `afd5446` asked for it. I dropped it in the rebuild | E6 | A regression of mine |
| The closing check refuses a dangling plan citation that the canon permits after a removal | E4 | The check is stricter than the canon |
| An operation that aborts leaves its change line and uses up a change ID | E7, E8 | The harness opens the line before the `require` runs and does not roll back |
| A case's docstring claims more than it asserts | 19 rows of Codex's kind "broken verification" | 21 of the 40 gap rows cite a case I wrote in the last round |

## 5. The 51 edits

All 51 pass the 173 cases (run). For the 20 engine rows I ran Codex's guard on the text and on each of the 26 edits: 20 of 20 hold on the text, 26 of 26 fail on the edit. The 25 harness guards were not run.

| Shape of the gap, by my reading | Examples | Engine edits |
|---|---|---|
| A position in a list | G4 the second separated container, G8 the middle of three realized items, G10 a blank middle reason, G11 a superseded root between two live ones, G17 the middle of three parents | 8 |
| A second task, tier or mode | G2 a constraint binding at the story-map tier, G7 a domain invariant in a handoff, G14 a failed draft that is not an import, G19 a repair, proposal or round writing into another tier | 8 |
| A state the case does not reach | G1 two dissents on one change line, G5 a dependency at the same revision number, G9 a round on a revision after the first, G12 a live root beside a removed one, G16 an ID seen only in the near part of a pack, G18 zero confidence with no stated uncertainty | 10 |

The pattern is the one of the previous check. Where a case I wrote has two elements, Codex's edit reads the first and the last and drops the middle of three.

## 6. Five passes

| Pass | Commit reviewed | Rows | Cases at the time | New canon defects | Hand-written edits that passed every case |
|---|---|---|---|---|---|
| Final review of D48, four lenses | `f5e9664` | 121 | 28 | 31 | 17 of 17 |
| Diff check 1 | `535dbf5` | 56 | 65 | 5 | 27 behaviours |
| Diff check 2 | `b8b74ac` | 66 | 102 | 1 | 44 of 44 reported |
| Diff check 3 | `afd5446` | 105 | 143 | 0 in the diff | 78 of 100 tried, 71 reported |
| Diff check 4 | `75c8495` | 84 | 173 | 1 (item 50). Item 49 came from my own run during the rebuild | 53 of 100 tried, 51 reported |

Three things changed in this pass.

1. **The canon series did not end at zero.** After the previous check I wrote that the review of the engine text had converged, and recommended stopping. Reading had converged. Then the fixtures were rebuilt to go through the canon's own functions, and two defects appeared that four reading passes had not found: 49, from running I9 `promote`, and 50, from replaying accepted code after a design change. Both are interactions over time: a record appended by one operation that a later comparison reads, and a fold read again under a later design. The recommendation to stop would have missed both. Ilya's choice was the right one.
2. **The survivor series fell for the first time**, from 78 to 53 of 100. Codex notes that the samples differ. The split matters more than the total: 26 of 66 edits to the pseudo-code pass (39%), and 27 of 34 edits to the harness (79%).
3. **There is now a number for the functions the cases run and my sweeps leave out**: 314 of 795 token edits pass (39.5%), worst in `continue_work` (40 of 63), `run` (63 of 138), `scope` (34 of 69) and `holds` (21 of 46). `promote`, `verdict`, `coverage` and `slice_current` are fully pinned. Together with point 2: about six in ten of an adversary's single edits to the engine now fail a case, both in the functions I swept and in those I did not. My own token sweep says 372 of 378 for the swept functions. That figure measures my list of edits.

The harness is 4,900 lines against 1,467 for the implementation.

## 7. Opinion

1. **Do not write a sixth round of cases against the current text.** The reason is not the one I gave before. D50's rewrite of I5 to I9 is running and the synthesis will restructure those sections. The 26 engine edits are edits to lines that may not survive it. A round now takes about three hours and is partly thrown away.
2. **Use what carries over, and use it sooner.** Codex's 20 engine guards and the G40 sequence speak through the `Engine` helpers, so they run on any text that keeps the entry functions. They are 21 cases neither text was written against. I will run them on Codex's rewrite as a fifth measure, fixed here before I have seen that text.
3. **Put the effort where the last two defects came from: sequences.** The side-by-side runner generates operation sequences. It does not yet delete a file, change ownership and submit again, and it has no standing checks. Two checks are worth adding at every step: accepted code is the same before and after any operation that is not a submission, and every declaration has its defining file. Codex recommends the same ("an independent accepted-code replay check").
4. **Repair the harness once, on the merged text**: the cache, the closing check (E4, E6), roll-back on abort (E7, E8), the 25 harness edits as self-checks. Then one Codex final review of the merged text, which is the rule Ilya set for Codex.

## 8. For the build, added by this pass

| No. | Item |
|---|---|
| 50 | I7 `replacements` tests the code binding with `bound_path(v.ref)`, which takes no graph, while the owners of the path come from the graph of the submission. Read again after a design change, accepted code regains a deleted declaration and every later submission is rejected for a signature mismatch. Run. Fix shape: `bound_path(p,g)` |
| 51 (question) | A submission that lists an accepted test file at its accepted hash without its tests removes them from accepted code and is accepted with no run. Is the inventory of an unchanged file the submission's to restate |
| corpus | The 51 edits of this pass, with exact old and new text in the raw file. The 20 engine guards and the G40 sequence, as cases |

## Appendix: row map

Edge-case lens, in file order.

| Row | Class | Subject |
|---|---|---|
| E1 | C | A human file may carry an ID that I2 would never allocate |
| E2 | C | `owns` given as a string is taken, and owns by its characters. Run |
| E3 | C | One missing parent excuses both parent groups. Listed |
| E4 | C | The closing check refuses a plan citation left dangling by a removal. Run |
| E5 | C | Pending removals skip the shape check |
| E6 | C | A missing relative passes the closing check without any removal |
| E7 | D | An unknown mode aborts `reconcile` and leaves its change line. Run |
| E8 | D | A deletion and a replacement of one path raise an error in the digest and leave a line |
| E9 | E | An ingested file object can be edited in place |
| E10 | D | A scripted round reuses an already logged review |
| E11 | E | An empty attention ID passes as a direct decision |
| E12 | H | A test and a runner of one name collapse into one finding |
| E13 | G | A caller can change a returned submission before the first fold |
| E14 | H | An ID embedded in other letters counts as a plan citation |
| E15 | H | Normalization keeps whitespace next to punctuation |
| E16 | E | A mode switch rewrites the settings of the first change line |
| E17 | E | `item` and `add` cannot carry aliases or a title |
| E18 | D | A refused generation leaves its scripted draft for the next one |
| E19 | D | Reviews passed as a generator are consumed before the check |
| E20 | D | A refused batch clears fields of a decision accepted earlier |
| E21 | E | `record` goes round `reconcile` |
| E22 | E | A record outside its scope passes. Listed |
| E23 | F | `attend` holds a state that the reconcile before it retired |
| E24 | F | `write` promotes in an order I9 would not |
| E25 | E | An editorial rewrite drops title and aliases |
| E26 | G | A test file listed again without its tests. Run. Question 51 |
| E27 | G | A test file at the root of `tests/` is labelled code |
| E28 | G | A path with `..` is accepted under the wrong owner |
| E29 | G | Giving declarations drops assertions, and the reverse |
| E30 | G | A malformed signature is copied into the extraction |
| E31 | G | An empty work ID is replaced before I7 can refuse it |
| E32 | G | With two runners, the second reports a failure no test has |
| E33 | G | A failing test that is not in the suite is dropped |
| E34 | J | A case that opens its own line is not seen by the static check |
| E35 | F | A case leaves an accepted revision pending |
| E36 | F | An assertion on a ruling holds for the wrong reason |
| E37 | I | A refusal attributed to the model family comes from the model |
| E38 | I | A case requires one allocation order where I5 asks only for an unused ID |
| E39 | I | Evidence cites a file the scan summary does not list |
| E40 | I | An import in the wrong tier order must be admitted. Listed, item 25 |
| E41 | I | Two findings share a dictionary key in a case |
| E42 | F | A dispute opens on timeout before the scripted replies are read |
| E43 | J | The static check does not watch artifact fields |
| E44 | J | The static check misses a write through a local alias |

Verification-gap lens.

| Row | Class | Subject | Edits |
|---|---|---|---|
| G1 | K | `unresolved`: a ruling is matched by change ID alone | 1 |
| G2 | K | `binds`: a constraint binding at the middle tiers | 1 |
| G3 | K | `binds`: a component's layer comes from its container | 1 |
| G4 | K | `relatives`, `context`: the second separated container | 2 |
| G5 | K | `context`: a justification matched by revision number | 1 |
| G6 | K | `context`: the order of the snapshot's items | 1 |
| G7 | K | `pack_for`, `generate`: a domain invariant in a handoff | 2 |
| G8 | K | `pack_for`: the middle of three realized items | 1 |
| G9 | K | `pack_for`, `generate`: a round on a later revision, the seed of an intent round | 2 |
| G10 | K | `briefed`: a blank middle reason | 1 |
| G11 | K | `generate`: a superseded root between two live ones | 1 |
| G12 | K | `generate`: a live root beside a removed one in a handoff | 1 |
| G13 | K | `generate`: the second import path | 1 |
| G14 | K | `generate`: author and reason of a failed draft that is not an import | 2 |
| G15 | K | `generate`: the second answered request | 1 |
| G16 | K | `admissible`: an import reuses an ID seen only in the near part | 1 |
| G17 | K | `admissible`: the middle of three parents | 1 |
| G18 | K | `admissible`: zero confidence with no stated uncertainty | 1 |
| G19 | K | `admissible`: a repair, proposal or round writing another tier | 1 |
| G20 | K | `import_ready`: the story-map tier, acceptance before promotion, a later generation | 3 |
| G21 | L | The ID pattern: four digits, digits outside ASCII | 2 |
| G22 | L | Shape of the other relations | 2 |
| G23 | L | The constraint type `mandate` | 1 |
| G24 | L | The closing check: a superseded revision, a second project | 2 |
| G25 | L | The static check: four kinds of write | 4 |
| G26 | L | `put` twice on one line | 1 |
| G27 | L | `entries` returns copies | 1 |
| G28 | L | The change ID in a submission's subject | 1 |
| G29 | L | `names` compares the revision | 1 |
| G30 | L | A record about two items | 1 |
| G31 | L | `promote` reviews again after the earlier review lapsed | 1 |
| G32 | L | `promote` supplies no accept of its own for an import | 1 |
| G33 | L | `attend` asks for repair only where the finding names the revision | 1 |
| G34 | L | `write` promotes in ID order | 1 |
| G35 | L | `bound_path` asks for an owner | 1 |
| G36 | L | `overlay` merges on the graph of the submission | 1 |
| G37 | L | `normalized` drops repeated whitespace | 1 |
| G38 | L | One file content per path and hash | 1 |
| G39 | L | `submit` reports an extraction of its own | 1 |
| G40 | A | Item 50 | 0 |
