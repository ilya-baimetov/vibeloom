# Checks of the direct-review trial

2026-12-25. Author: Claude (Opus 5.6), checks thread. Text checked: the trial `direct-review.md` that `2026-12-25-d57-trials.py` writes, with the repair of edc2c49. It is not canon, and Ilya has not ruled on it. No canon file was changed. The trial itself is described in its [own note](2026-12-25-d57-direct-review.md).

## 1. Result

- The first form of the trial had one defect, in `walk`. It is repaired (section 2). None is known in the repaired text.
- Ten cases are restated for the rule of the trial and six are new. The trial holds 388 of 388.
- Under the trial two more lines of the canon decide nothing and can go with it (section 4).
- Its price for forgotten links, in the first round of reviews, is that of the narrow context: 11 and 8 of 18 wrong items caught directly, where D57 catches 13 and 9 (section 5).

## 2. The defect, repaired

A component stands on its container and on the context it hosts. A human removes the context. The component then has a `hosting` finding and no longer realizes the container. The first form of the trial left the container at `ok` and asked nothing. A second pass over every item turned it to `unverified` and asked for a realization. The other way round, the removal of the container left the context stale.

The cause: `walk` answers two questions. An item's review rests on what its reviewer reads, and that is one step. An item's status also rests on whether its children stand, and that is a finding about the child, which can come from another parent. D57 reached the parents of every item it hit. The trial had dropped that.

The repair adds one line to `walk`: a change also reaches the other parents of its children. It ends no further review. `case_a_removal_reaches_the_other_parents_of_its_children` fails without it.

The [probe](2026-12-25-d57-reach-of-a-change-probe.py) makes 1,765 random changes on 30 random graphs. For every other item it compares the review context and the graph findings before and after with what `walk` reaches.

| Text | Items reached | Reviews ended | Changes that miss an item |
|---|---|---|---|
| Canon (D57) | 44,543 | 21,636 | 0 |
| Trial, first form | 21,564 | 10,067 | 19, each the removal of a context or a container, each a status and no review |
| Trial, repaired | 23,414 | 10,067 | 0 |

A scratch form of the probe, with other draws, gave the 15 of 1,761 that the trial's note quotes.

## 3. Runs

| Check | Result |
|---|---|
| Cases, `direct-review-fixtures.py` | 388 of 388 |
| Named edits, seeds 1 and 2 | 343 of 343 fail a case. 23 are new, 10 of the canon's went with the lines they edit |
| `rests`, `capture`, `context`, `walk`, seeds 1 and 2 | 37 token edits, none survives. 92 node edits, 2 excused, 1 survives |
| Every swept function, seed 1 | 699 token edits, 3 survive. 839 node edits, 4 survive |
| Edits of the harness itself, seed 1 | 159 of 159 |
| Canon at 79c3870, after the `hosts` clause was cut, seed 1 | 382 of 382 cases, 330 of 330 named edits. No edit of `realization` survives |

The survivors: three are argued in the [D55 note](2026-12-25-d55-order-and-dependencies.md) (`equivalent`, `generate`, and the first projection in `walk`). The other four are one clause of `pack_for`, which is section 4.

The new cases: a term in the four places of the term probe; a term behind each kind of item that a review reads; a parent component with its other interfaces and system requirements; a change that waits at the item between; a pass that asks for exactly the reviews that ended; and the removal of section 2.

## 4. Two lines that the trial makes superfluous

I6 `pack_for` holds `if task == "review": around |= ids_of(b.items)`, so that a review pack shows the whole basis. Under the trial everything a review rests on is in the pack without it.

1. Parents, dependencies, binders, children and what a dependency covers are near items by I6 `near`.
2. Terms are common items at every tier: all of intent for intent work, every term for the others.
3. A boundary, and the interfaces and system requirements that a design item brings, belong to system design. Only a system-design item relates to them, and for system work all of system design is common.

On 60 random graphs none of 2,544 items rests on anything outside its pack. Without the two lines the trial holds the same 388 cases. In the methodology the sentence "A review adds the revision's basis" (M2 Near items) would go as well, in place of being reworded. The trial would then be shorter than the canon in this place and not longer.

## 5. Forgotten links, first round

The measure is `omit` of `2026-12-25-d56-trials-measure.py`, on the project with five system requirements: C1, C2, C3 and C10, three draws for each share, 18 wrong items.

| Fine links left out | Measure | D57 | Narrow context | Trial |
|---|---|---|---|---|
| None (one draw, 6 wrong items) | Reviews ended | 96 | 88 | 75 |
| | Caught directly | 5 | 5 | 5 |
| A quarter | Reviews ended | 284 | 260 | 218 |
| | Caught directly | 13 | 11 | 11 |
| | Read by some review that runs again | 16 | 16 | 16 |
| Half | Reviews ended | 278 | 257 | 208 |
| | Caught directly | 9 | 8 | 8 |
| | Read by some review that runs again | 14 | 14 | 14 |

This counts the first round alone. The trial works in rounds, so the measure of its own note, which follows each change to its end, is the fairer one: equal at a quarter, 24 against 27 of 33 at half. Both measures agree that the same wrong items come before some reviewer.

The thirteen changes of `design` end as many reviews on the repaired text as the note says.

## 6. Reading

The trial holds up. It is the smaller rule, it asks for less than half of the reviews, and its one defect was in bookkeeping and not in the idea. I withdraw my advice to wait for a check of missing links before taking it: the measure to the end shows no loss at a quarter. The advice stands for the case in which half the links are missing, and there it holds for D57 too.

What no run here can show is whether the reviewer between two items notices a conflict that spans both steps. That is the one assumption the trial adds. The first real project should record how often a review one step down raises something that the review above it had passed.

Not run: a real model, a real project, the second hash seed on the functions that the trial leaves as they are. The reach of every single item and the draws of the trial's note were not rerun either.
