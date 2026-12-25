# D57: system design stays below the contract

2026-12-25. Author: Claude (Fable 5.2), ideation thread. The finding is the checks thread's ([D56 checks](2026-12-25-d56-checks.md)). Its figures for today's text were rerun here before anything was changed. No other model reviewed this text.

## 1. The defect

M2 defined the basis of an item as everything its meaning depends on, transitively, "and its child interfaces and system requirements". The clause was meant for design: a component means what its interfaces and its requirements say. It was written for every item.

A system requirement may take a contract item as a further parent (M3). With that clause it stood in the basis of the contract item, and the closure went on through it: to the component it holds for, the container, the components that one depends on, and whatever binds the design. All of this then stood in the basis of everything that rests on the contract item.

| Measured on | Change | Reviews of other items ended |
|---|---|---|
| The D55 shop, 116 items, no system requirement | An invariant changes its number | 18 |
| The same with one system requirement on the ordering service and that invariant | The same | 42 |
| The same with five system requirements, each on a component and a contract item | The same | 86 of 120 |
| | A component is described anew | 86, of them 68 in the contract |

So the figure given to Ilya for D55, 18 reviews for a changed rule, held only for a project whose design has no requirement of its own. Every real design tier has them.

## 2. Three forms of the repair

Each form was run on the project with five system requirements (`2026-12-25-d56-trials-measure.py design`). Reviews of other items ended by one change:

| Text | C1 invariant changes | C4 hub aggregate changes | C9 product requirement changes | C11 component changes | C12 system requirement changes | C13 new system requirement | Contract reviews among C11, C12, C13 |
|---|---|---|---|---|---|---|---|
| D56 | 86 | 86 | 86 | 86 | 86 | 87 | 68, 68, 68 |
| A. The child of any item, as written (the checks' first trial; their figures) | 20 | 64 | 83 | 32 | 47 | 50 | 14, 29, 31 |
| B. The child of a design item only, with what it rests on | 47 | 79 | 83 | 32 | 32 | 34 | 14, 14, 15 |
| **C. The child of a design item only, as written (D57)** | **20** | **64** | **83** | **32** | **32** | **34** | **14, 14, 15** |

Review pack, items as median and maximum:

| Text | Domain | Story map | UX | System |
|---|---|---|---|---|
| D56 | 35, 39 | 38, 50 | 39.5, 45 | 15, 48 |
| A | 14, 22 | 18, 33 | 20.5, 42 | 10, 47 |
| B | 13.5, 23 | 16, 30 | 18, 45 | 15, 48 |
| **C (D57)** | **13.5, 21** | **16, 30** | **18, 42** | **10, 47** |

- The other changes do not differ between the forms: C2 15, C3 26, C5 0, C6 9, C7 1, C8 4, C10 35.
- All four texts catch the same 9 of 10 wrong items of C1 to C10. The one they miss, they all miss.
- C is the only form that is never worse than another. It also has the story-map pack of the project without system requirements, 16 and 30.
- A keeps one hop of the leak: a contract item still holds the system requirements below it. A changed requirement of one component ends 29 contract reviews, and it stands in the basis of every other component under the same contract item, so a delivery to one of those owes its tests (run on the standard project).
- B keeps the tier order and follows a system requirement on to the contract item behind it. A changed invariant then ends the review of every design item that relies on the component, 27 more, before anything they read has changed.

## 3. The rule now

**M2 Basis.** Everything an item's meaning depends on: transitively, its parents, the items it depends on, departs from or separates and the items that bind it. Each system-design item among these, the item itself included, brings its child interfaces and system requirements as written: what those rest on does not follow. So nothing in system design stands in the basis of a contract item.

```pseudo
def inputs(i,g):
    return (set(relatives(i)) & g.keys()) | binders(tier(i.id),g,i)

def basis(ids,g):
    up = closure(set(ids) & g.keys(),lambda k: inputs(g[k],g))
    return up | {j.id for k in up if tier(k) == "system" for j in children(g[k],g)
                 if j.kind in ("interface","system_requirement")}
```

What follows from it:

| Where the basis is read | Before | Now |
|---|---|---|
| The review of a contract item | Ended when a component, a container or a system requirement anywhere below its basis changed | Ends when its own children change, a system requirement among them, or what those rest on (the context, section 4) |
| The review of a component that depends on another | Ended when the contract item behind a requirement of that other one changed | Ends when that requirement itself is written anew |
| The tests a delivery owes | Every EARS item in the basis of what it changes, and so the product requirement behind a requirement of a component it depends on | That requirement, and no longer the product requirement behind it |
| An upstream accept of a pending contract derivation | Ended when a design item below its sources changed | Stands |

Cases: `case_a_system_requirement_stays_below_the_contract_it_serves` (restated: it had pinned the leak as the rule), `case_a_design_item_brings_its_requirements_as_written`, `case_a_design_change_reaches_no_pending_contract_derivation`. Six named edits, each caught. 381 of 381 cases. The last two rows of the table were each run on the D56 text first, where they fail.

## 4. What stays open

**The context of a review.** A review covers the children of its item with the basis of each. Through a design child, the design still reaches the review of its contract parent: 14 or 15 contract reviews end when a component or a system requirement changes. The trial `narrow-context` (`2026-12-25-d57-trials.py`) takes the children, the boundaries and what a dependency exposes as written.

| Text | C1 | C4 | C9 | C11 | C12 | C13 | Contract reviews among C11, C12, C13 | Packs: domain, story map, UX, system |
|---|---|---|---|---|---|---|---|---|
| D57 | 20 | 64 | 83 | 32 | 32 | 34 | 14, 14, 15 | 13.5/21, 16/30, 18/42, 10/47 |
| D57 with the narrow context | 18 | 56 | 70 | 17 | 16 | 17 | 1, 1, 1 | 9/15, 13/30, 17/20, 9/19 |

It holds 376 of 381 cases, and the five that fail state today's rule. Its price, by the checks' own run on the project without system requirements: with a quarter of the fine links left out it catches 11 of 18 wrong items directly where today catches 13, and with half of them 8 where today catches 9. It is a choice, and Ilya's.

**A price of D57 that this note did not show.** The checks thread ran the forgotten links on the project with the five system requirements (`2026-12-25-d57-checks.md`, section 4). With half of the fine links left out D57 catches 9 of 18 wrong items directly, where D56 caught 13. With a quarter left out both catch 13. The four extra catches of D56 were the two wrong items of C1 in two draws, and D56 had them by ending 84 and 86 of 120 reviews for one changed rule, whatever the rule touched. No stated link carried them. D57 stands, and the figure says where the method now leans: on the links being stated.

**The larger lever.** After both trials, what a changed requirement still ends is its descendants, and they end because the basis is transitive. The trial `direct-review` lets a review rest on what its reviewer reads, one step away. It is built, measured and written up in `2026-12-25-d57-direct-review.md`: for the same thirteen changes 205 reviews run where D57 runs 443, and the same eleven wrong items are caught. It is a choice, and Ilya's.

## 5. Runs and limits

| Run | Result |
|---|---|
| Cases on the D57 text | 381 of 381 when written. 382 of 382 with the case the checks added |
| Named edits of D57 | 6 of 6 caught, no older entry lost its line |
| `2026-12-25-d56-trials-measure.py design` and `one` on D56, on forms B and C, and on B and C with the narrow context | The tables above. Form A: the checks' figures, of which `one` was rerun here (20 and 27) |
| `2026-12-25-d55-simulation.py D55` on the D57 text, the project without system requirements | Every count as on the D56 text: C1 to C10, the review packs and the three handoffs |
| Trials of `2026-12-25-d57-trials.py` on the D57 text | direct review 372, narrow context 377, orphan removal 382, authority 336, rewording 314, parking 382 of 382 |
| Checks of D57 by the checks thread (`2026-12-25-d57-checks.md`) | No defect. Every figure above confirmed. 330 of 330 named edits, 159 of 159 harness edits, 702 token edits of which none survives, 828 node edits of which 6 survive: three argued in the D55 note, three in a clause of I7 `realization` that `structural` implies and that is now cut |

The named set, the sweeps and the harness self-check were run by the checks thread, as the last row says. One synthetic project of 121 items, written by the checks thread before any trial ran. Its five system requirements each have a design parent and a contract parent, which is the pattern that leaked. A stand-in reviewer agrees with everything, so "ended" counts reviews that run again and says nothing of what a real reviewer would then find.
