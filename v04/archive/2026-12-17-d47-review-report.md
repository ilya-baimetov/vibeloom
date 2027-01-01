# D47 review report: adversarial review and revise of the three-file canon

Date: 2026-12-17. Reviewer: Claude alone, at Ilya's instruction ("by yourself"). Base: c3b7656. Scope: `codæ.md`, `vibeloom-methodology.md`, `vibeloom-implementation.md`. A Codex review through the same lenses follows this report and is reported separately.

## Result by criterion

| Criterion | State at c3b7656 | State now |
|---|---|---|
| Structured definitions | About 25 terms used without a definition. Three terms with two meanings ("rules", "roots", "targets"). Pack and Targets defined inside one sentence. codæ defined the contract in prose. | Every term found is defined once, in a table row, or removed. Each of the three names has one meaning. Pack, revision origin, verdict and entry route are tables. |
| Minimal concepts | codæ 32 named entries. M2 63 concept rows. | codæ 30. M2 57 concept rows. 7 hidden terms removed outright. The floor is set by decisions, see "Needs Ilya" below. |
| No downstream references | Clean. | Clean. Re-checked by grep in every round. |
| No leaky abstractions | Engine mechanics in the methodology ("work ID", "tags", "hot-fix ID"). A pack showed items the engine refused as references. Method text shipped without the definitions it used. | Removed or aligned. One line of engine logic changed to do it (below). |

## Rounds and lenses

| Round | Lenses | Revisions | Main findings |
|---|---|---|---|
| 1 | Definition, concept count, layering, abstraction level | 67 | codæ §2 as one term table. Pack as a table of parts. Undefined terms. `rules` collision. |
| 2 | Definition (term audit), conformance | 23 | `verified` omitted review and realization. "Guard" undefined. Verdicts and entry routes as tables. Request kinds never enumerated. |
| 3 | Layering, mechanical, fresh read | 3 | Wording only. |
| 4 | Conformance on every changed statement | 4 | Slice currency applies to derivations and handoffs, reviews stay current by their basis. |
| 5 | Cold read as author, reviewer and developer | 8 | Pack against `admissible`. Method text lacked definitions, result shapes and most of M7. |
| 6 | Traceability, duplication, concept count | 2 | "Mend" unused downstream. Ladder sentence restated codæ. |
| 7 | Full sweep, definition lens on the engine | 3 | `change.roots` against task roots. `targets()` against `targets` fields. |
| 8 | Full sweep, all ten lenses | 0 | Clean. |

A revision is one changed definition, row or statement. The ten lenses: definition, concept count, layering, abstraction level, conformance (method against pseudo-code), cold read (each role from its pack alone), traceability (codæ to methodology), duplication, mechanical (lint, table integrity, greps), style (positive statements, exact formats).

## Numbers

| Measure | c3b7656 | Now |
|---|---|---|
| `codæ.md` | 4,961 B, 32 named entries | 4,829 B, 30 |
| Methodology | 34,053 B, 63 M2 concept rows | 36,343 B, 57 |
| Implementation | 74,020 B | 74,505 B |
| Engine: record shapes, functions, primitives | 37, 102, 72 | 37, 102, 72 |
| Lint: undefined calls, unknown fields, arity mismatches | 0, 0, 0 | 0, 0, 0 |

The methodology grew by 2.3 KB. The growth is definitions that were implicit before: the revision-origin table, the pack parts, Task, and the moved "Reported evidence" paragraph.

## The one change to engine logic

I8 `admissible(u,z,g,p)` now accepts an output whose parents or other relations are in the task's pack as well as its slice. Since D46 a system-design pack carries the whole system design in `common`, yet a new component that depended on a component outside the slice was refused. Lineage, sources and the upstream-accept check are untouched; a review of the new revision already tracks everything it relates to through `context`. This is the item most in need of an independent check.

Two pure renames: `change.roots` and `source_roots` are `change.continues` and `continued`; I7 `targets()` is `path_ids()`.

## Needs Ilya

| # | Item | Why it is his call | Recommendation |
|---|---|---|---|
| 1 | Concept floor | "Minimal concepts" collides with D42 "all v03 concepts must make it". 30 kinds, 14 review criteria, 5 modes and 12 principles are pinned by decisions. | Rule on the five cut candidates below. |
| 2 | Layer reading | M2 now says system design is governed work that is held as items. codæ keeps "design" as an example of governed work (§9 row 4). | Confirm, or say that system design is part of the contract. |
| 3 | codæ property table | Tiered, authoritative, durable and whole-system are folded into two term rows and two principles (§9 row 13). No claim removed. | Confirm. |
| 4 | `verified` wording | It now names the review and the realization that its own checks evaluate. | Confirm. |
| 5 | Engine entity count | Unchanged. Three earlier attempts to simplify engine logic in prose did not converge. | Cut entities in build week, against executable fixtures. |
| 6 | Two gaps from D46 | A changed `depends on` edge does not make its endpoints affected. Record repair through generation is unspecified. | Build week. |
| 7 | Remaining shared words | "Subject" (EARS subject, finding subject) and "layer" (layer, container layer) are qualified at every use. A `change` line is an M2 pass, and the `CHG` prefix is a decided name. | Leave, unless he wants renames. |

Cut candidates, in the order I would take them:

| Candidate | Evidence | Effect of the cut |
|---|---|---|
| Kind `milestone` | No realization, and no check, relation, pack part or engine line reads it. It carries no obligation, which codæ requires of an item. | 30 kinds become 29. Delivery grouping lives in the plan. |
| Principles 12 to 10 | "Executable evidence decides" and "Climb the ladder" both rank evidence. "Code presumed wrong" and "Two-way reconciliation" both govern the direction of a conflict. Principles ship in every pack. | Shorter method text in every pack. |
| Relation `hosts` | It is `derives from` between a domain-layer component and a bounded context. The engine derives it. | 13 relation names become 12. The invariant moves to the bounded-context row. |
| Review cut | A cut is an attention entry as shown to a human. | One concept fewer. |
| "Product requirement" | An alias for three kinds, used five times. | One concept fewer, longer table cells. |

## Checks run

- Layering greps on all three files, every round: no document, section, ID prefix, host or template named from above.
- Term audit: every M2 concept counted outside its own row; every term on a watch list of about 50 either defined or absent.
- Pseudo-code lint: calls resolve to a definition, a primitive or a constructor; every field access exists in a record shape; constructor arity matches. Same result as at c3b7656.
- Table integrity and fence balance in all three files.
- The four findings left by the last Codex check of D46 (two major, two minor) are closed by aligning M2 and I3 with `pack_for`; no pack code changed.

Not verified here: nothing was executed, because there is no engine yet. A second model has not read this revision.
