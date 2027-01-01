# D50: brief for Codex. Rewrite the engine sections of the v04 implementation

2026-12-17. One iteration, ordered by Ilya (decision card, 21:23Z: "Rewrite the engine, list concept cuts"). You write, Claude reviews by running your text. Afterwards the two texts are merged mechanism by mechanism, and Ilya reviews the result by hand.

## 1. Why

`v04/vibeloom-implementation.md` sections I5 to I9 hold the engine's logic as pseudo-code. Four review passes and four rounds of cases have not converged: each pass finds behaviour that no case pins, and 49 items wait on a build list. Ilya's question: can a different structure of the same engine make those edge cases impossible or obvious from the start, where the present text patches them one by one?

Restructure and cut. A rewording of the present functions is not the goal and will not score.

## 2. The four principles (Ilya's review criteria, in his words)

1. Structured definitions.
2. A minimal number of concepts and entities.
3. No references to downstream documents or concepts.
4. No leaky abstractions.

## 3. What you write

| File (new, under `v04/archive/`) | Content |
|---|---|
| `2026-12-17-d50-codex-implementation.md` | The whole implementation file, with sections I5 to I9 rewritten. Sections I1 to I4 byte-identical to `v04/vibeloom-implementation.md` |
| `2026-12-17-d50-codex-fixtures.py` | A copy of `v04/archive/2026-12-17-d48-fixtures.py`, changed only as §5 allows |
| `2026-12-17-d50-codex-rewrite-notes.md` | The structure you chose and why, and the tables of §6 |
| `2026-12-17-d50-codex-concept-cuts.md` | The concepts and entities you would cut, per §7. Listed, not applied to the methodology |

Change no existing file. In particular leave `v04/codæ.md`, `v04/vibeloom-methodology.md`, `v04/vibeloom-implementation.md`, `v04/decision-register.md` and the existing fixtures file as they are.

## 4. What binds you

| Source | How it binds |
|---|---|
| `v04/codæ.md` and `v04/vibeloom-methodology.md` (M1 to M8) | The specification. Your engine does what the methodology says. Where you think the methodology is wrong or heavier than it needs to be, say so in the concept cuts and implement it as written |
| `v04/decision-register.md`, D1 to D49 | Ilya's decisions. The later entry wins where two conflict |
| Sections I1 to I4 of the implementation | Unchanged: operations, identifiers and kinds, the I3 record shapes, the I4 formats. Where a rewritten function no longer reads or writes a field of an I3 record, leave the field in place and list it under "fields left unused" in the notes |
| Layering (D45) | The implementation cites only `codæ.md` and the methodology. It never mentions adapters, templates, hosts or any file that would be written from it |
| Style (D30, D33, D37) | A small set of rules, artifacts and states. The engine's own logic is spelled out in full, in Python-like pseudo-code inside ```pseudo blocks, each of which must execute under the harness. Placeholders are `{snake_case}`. Text an agent reads states goals, invariants, completion criteria and exact formats, positively: no step lists and no counter-instructions |
| D40 | No size or speed target shapes the text |

## 5. The acceptance test

`python3 v04/archive/2026-12-17-d48-fixtures.py v04/vibeloom-implementation.md` runs 173 cases on the present text. The harness executes every ```pseudo block as written and supplies the I5 primitives. Its docstring says what it runs and what it leaves out. Read it first.

Your text is run the same way, with your copy of the harness:

`python3 v04/archive/2026-12-17-d50-codex-fixtures.py v04/archive/2026-12-17-d50-codex-implementation.md`

Rules for your copy of the harness:

| You may | You may not |
|---|---|
| Change a primitive in `Engine.primitives` where you changed its I5 definition, and list each change | Weaken, delete or skip a case |
| Re-express a case's call to an internal function you removed or renamed through a function that survives, keeping what the case asserts about behaviour: what is admitted, what a pack or a review holds, what waits for a human, what a submission is refused for. List every such translation | Change what a helper of `Engine` stands for. The functions the helpers call keep their names and parameters: `generate`, `check_submission`, `reconcile`, `decide`, `approved`, `holds`, `promote`, `guards`, `structural`, `continue_work`, `settle`, and every operation I1 names |
| Rename a case to `disputed_…` where you hold that it asserts something the methodology does not say, with your reason in the notes. It still runs, and it still counts against you until Claude or Ilya agrees | Add to EXCUSED, EXCUSED_NODES or UNPINNED |
| Flip a `known_` case into a `case_` where your text closes its defect | Edit NAMED or HARNESS to make a number come out |
| Add cases | |

NAMED holds text replacements against the present pseudo-code, so most of it will not apply to yours. Do not port it. Update SWEPT to name your functions that do the work of the present ones, run `--mutate`, and report the token sweep and the node sweep with every survivor listed as it stands.

## 6. The tables your notes hold

1. **Structure.** The mechanisms of the present engine, one row each (at least: recorded inputs and what ends inherited approval; editorial equivalence; admission of a draft; packs and what a task reads; import order; disputes, rounds and rulings; approval and promotion; submission checks and evidence), with how the present text does it, how yours does, and which build-list items that closes or makes moot.
2. **The build list.** `v04/archive/2026-12-17-d49-report.md` §13 lists items 1 to 49. For each: `closed` (name the case that shows it), `open`, `moot` (the mechanism no longer exists; say what replaced it) or, for a question, your answer and where the text now states it. Anything your structure newly opens goes at the end as 50 onward.
3. **Intended differences.** Every place where your engine behaves differently from the present text on some input, with the build-list item or the methodology sentence that justifies it. Behaviour that differs and is not in this table counts as a regression.
4. **Translations, primitive changes, disputed cases, fields left unused**, as §5 and §4 ask.
5. **Size.** Bytes, lines, functions and I5 primitives of sections I5 to I9, present text against yours.

## 7. The concept cuts

One row per concept, entity, state, relation, record, field or rule that you would remove or merge, in the methodology or the implementation: what it is, where it is defined, what would replace it or absorb it, what behaviour is lost, which sections would change, and which build-list items it would close. Order by what the cut buys. Ilya rules on each. Do not apply a cut that changes the methodology or sections I1 to I4.

## 8. How the result is judged

Fixed before you start, so that it cannot be argued afterwards:

1. Every case passes on your text with your copy of the harness, under the rules of §5.
2. Your text closes more build-list items than it opens.
3. Sections I5 to I9 are smaller, and hold fewer functions and primitives.
4. On operation sequences that Claude generates and runs on both texts, behaviour differs only where your table of intended differences says so.

You are not the reviewer of your own text. Do not spend the budget on self-review reports. Spend it on the structure, on making the cases pass, and on the tables.
