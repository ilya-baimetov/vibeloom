# What the driver found about the canon

Found on commits 7153c98 (D54) and 48cc4c4 (D55) and looked at again on 7e4524c (D56), all executed through `v04/archive/2026-12-25-d54-fixtures.py`, on
25 December 2026. The models were stand-ins, so nothing here says how well models follow the canon. Each row was seen in a run or read in
the pseudo-code, as the column before the last says. The last column says what became of it. D56 repaired rows 1, 14, 15 and 16, and the
driver no longer works around those.

| # | Finding | Where | Consequence | Seen | On 7e4524c (D56) |
|---|---|---|---|---|---|
| 1 | A review that agrees and names a gap never reaches a human. Every answer to it adds a child, a new child changes the basis, and `sync_rounds` starts the count again | I9 `sync_rounds`, `count_round` | No end is guaranteed: with `max_rounds` 1, six gaps in a row were answered and none raised an entry | Run | Fixed: the count goes on through answers |
| 2 | `criteria(b)` of a handoff is every EARS item in the slice, and the slice holds all requirements above its epic | I7 `criteria` | A handoff for one story asks for the tests of every requirement of the epic. This works against vertical slices | Run | Stands, a question for Ilya |
| 3 | A submission that changes a file answers for every item that a test on that file names (`impact`), and is refused with `refresh` unless the handoff's slice holds them | I7 `scope` | A story added later cannot be delivered alone when it shares a file with older stories. The driver names their criteria as governing items, and the pack grows with the code base | Run | Stands, a question for Ilya |
| 4 | A `derive` request is answered only by a generation whose first root is the changed item | I8 `matches` | A screen of three changed stories is written three times, one after the other, each time with a review | Run | Stands |
| 5 | A rewording that is accepted before its review counts as a change of meaning. M5 says that the confirmation comes first, and no operation holds the accept back until it is there | M5, I9 `promote` | 27 of 32 items reopened. With the review first, none did. A human who edits and accepts in one go always pays the full price | Run, both orders | Stands, a question for Ilya |
| 6 | Removing the only child of an intent item brings a request for a new one | I7 `coverage` | The removed requirement is written again unless the human also changes the intent item | Run | Stands, a question for Ilya |
| 7 | An emptied test passes at submission, and it ends every review whose basis holds the test file | I6 `same` | 7 of 32 items were reviewed again. The reviewer sees the empty test and may catch it, though no check does | Run | Stands |
| 8 | An intent item that this release does not serve draws a realization request and a finding without end | I7 `coverage` | A narrow first slice needs a way to park items. The driver keeps a list of its own | Run | Stands, a question for Ilya |
| 9 | In the first generation of a tier, only its top level waits for a direct accept. What is derived below it takes force under the parent's accept and one agreeing review | I9 `direct`, `first_generation` | M5 says so, and the size of the effect is easy to miss: 21 of 34 items took force without a decision of the human on them | Run | Stands, a question for Ilya |
| 10 | A plan that arrives without code is refused on `coverage` | I7 | The plan travels with the first delivery | Run | Stands, a question for Ilya |
| 11 | No check names a story without a screen | I7 `coverage` | A story added later reaches no UX item unless somebody asks for one | Run | Stands |
| 12 | With several roots, `admissible` asks every new item to name the first root among its parents | I8 `admissible` | An epic that joins several requirements is forced to list the first one | Read, met in a run | Stands |
| 13 | An overruled dissent can return with the next review. A ruling cites one review, and a review ends when its inputs change | I9 `rulings`, M5 | The human may rule on the same point again. **Corrected on 25 December, 15:35 UTC:** this row used to say that each accepted delivery ends 11 to 40 reviews and that a baseline with changeable reviewers never settles. Both were wrong, see below | Run | The text now says that a decision record settles its point |
| 14 | A dissent on a pending system-design item cannot be lifted by an accept. The entry offers `accept` all the same, takes it, and the item turns `held` | I9 `options`, `eligibility` | The human decides, nothing happens, and a second entry asks for a rejection or an edit | Run | Fixed: such an entry offers `reject` and `defer` |
| 15 | When one generation revises an item and its child, the child never takes force under the upstream accept. `generation_basis` holds the system design below the roots, so it holds the old revision of the first item. That item takes force first, as `in_force` demands, and from then on `same(u.inputs, ...)` fails for the second | I9 `cascade`, I6 `generation_basis`, `design` | A container and its component both name their bounded context as a parent, so each change of meaning above them asks for one more direct accept per pair: 2 in C1 and 2 in C5. Taking the outputs of the generation out of both sides, as `revision_basis` does, would settle it | Run, on both commits | Fixed: C5 costs one human decision again |
| 16 | A removal makes its neighbours look uncovered. An epic of four requirements is blocked on `missing` once one of them is removed, a blocked child does not count for `coverage`, and the other three requirements ask for an epic | I7 `coverage` | An agent that answers the requests in their order writes a second epic with stories of its own, before the first one is repaired. The driver lets the repair go first | Run, on both commits | Fixed: the other parents keep the child |

Smaller points:

- Traces differ between processes, because the harness iterates over sets. I5 speaks of canonical order, so the harness departs from the text. The driver fixes the hash seed.
- A finding becomes a reason through `str`, whose form the canon does not say.
- One revision can have an open `approval` and an open `dispute`. A batch that answers both is refused. The text could say that the dispute decides both.
- A review names a gap and no tier for it. The driver asks the reviewer for the tier, because the engine cannot tell which tier the realization belongs to.

## Does a project settle when its reviewers change their minds?

It does in 23 of 24 runs on 7e4524c (`dryrun/settle.py`). The stand-in reviewer threw the dice again whenever anything in its message had changed.
The project has 35 items, and four seeds ran at each pair of rates. The seeds are the same in every row, so the rows are not independent.

| Dissents, gaps (% of reviews) | A gap is answered by | Settled | Events until then | Reviews that a later delivery ended | Human decisions after the first delivery |
|---|---|---|---|---|---|
| 8, 4 | Revising a child | 4 of 4 | 47 to 65 | 1, 2, 5 | 1 |
| 8, 8 | Revising a child | 4 of 4 | 47 to 65 | 1, 2, 5 | 1 to 4 |
| 8, 16 | Revising a child | 3 of 4, the fourth was stopped at 141 events | 52 to 78 | 1 to 13, median 2 | 0 to 9 |
| 8, 1 | Adding a child | 4 of 4 | 47 to 69 | 19, 20 | 0 to 3 |
| 8, 2 | Adding a child | 4 of 4 | 47 to 70 | 19, 19, 20 | 1 to 3 |
| 8, 4 | Adding a child | 4 of 4 | 47 to 86 | 19, 20, 26 | 1 to 3 |

- **Corrected on 25 December, 16:15 UTC.** The table of 15:35 came from a stand-in reviewer that called every item derived again a change of meaning, also where the item had come back word for word. So each answer sent everything below it through derivation again. The reviewer now sees that nothing changed. How often a baseline settles stayed the same. The four contract changes of the dry run cost 177 calls in all, where they had cost 330.
- The first delivery ended 13 of 35 reviews in every run. The first full round after it held 34 reviews, because contract items wait for a review after their children arrive, whether or not code exists.
- What ends most reviews is the change of the contract before a delivery. An answer to a gap on a requirement ended or replaced 28 of 35 reviews at once when it revised a child, and 1 when it added one. This project makes that number large: one epic and one bounded context hang from all four functional requirements, so a change of either touches nearly everything.
- On 48cc4c4 the driver settled in 8 of 9 runs that finished, still with the old stand-in. The ninth lost a model tool on the way. Three more broke off because the stand-in human no longer knows that canon. The earlier "never" came from a single, unfinished run of an older driver on 7153c98, and I read the reviews of a whole round as if the delivery had ended them.
- The project is small. A larger contract below one requirement has more to review again after each answer. That it still settles there is not shown.
- The rates are made up. Only real calls can say how often a reviewer objects.

## Three narrower texts on trial

The ideation thread wrote two trial texts (`v04/archive/2026-12-25-d56-trials.py`). I added a third as a lower bound: the review of an item rests on its direct
inputs, its children and what a dependency covers, and no longer on the inputs of its inputs. In the second trial text, the first line of `capture` becomes
`members = basis(ids,g) if not target else ({target.id} | inputs(g[target.id],g) | set(beside)) & g.keys()`. None of the three is canon.

**Reach**, on the shop of the D55 simulation with four system requirements added, 120 items (`dryrun/reach.py`). The shop as written has no system requirement,
and there the first trial changes nothing. Each cell is a median and a maximum.

| Text | Reviews that one changed requirement ends | Of these, items that neither derive from it nor rely on it | One gap on a requirement, one child revised | One changed design item | Items a review rests on, mean and maximum |
|---|---|---|---|---|---|
| Today | 80.5, 105 | 24, 33 | 34, 92 | 41, 74 | 30.0, 83 |
| Trial 1, narrow basis | 66.5, 89 | 14, 15 | 34, 83 | 27, 48 | 24.7, 82 |
| Trial 2, narrow basis and context | 53, 76 | 1, 1 | 30, 72 | 12, 29 | 19.7, 49 |
| Trial 3, direct inputs | 5, 8 | 1, 1 | 5, 10 | 3, 11 | 8.1, 23 |

**Wrong items caught**, same project: of the 84 pairs of a model item and an item that truly relies on it, those where a change of the first ends the review of the second.

| Text | Every link stated | Half of the links below the aggregates left out, five draws | Mean |
|---|---|---|---|
| Today | 84 | 83, 78, 78, 73, 75 | 77.4 |
| Trial 1 | 84 | 82, 77, 77, 73, 75 | 76.8 |
| Trial 2 | 84 | 76, 74, 73, 71, 73 | 73.4 |
| Trial 3 | 84 | 72, 69, 66, 65, 67 | 67.8 |

**End to end**, on the dry-run project of 35 items, 24 runs per text with the seeds and rates of the table above.

| Text | Settled | Reviews after the first delivery | One gap on a requirement, one child revised: reviews ended or replaced at once | The same, one child added |
|---|---|---|---|---|
| Today | 23 of 24 | 1,540 | 28 (11 answers), 43 (4) | 1 |
| Trial 1 | Not repeated, see below | | | |
| Trial 2 | 24 of 24 | 1,379 | 28 (5), 41 (3) | 1 |
| Trial 3 | 24 of 24 | 1,193 | 9 (5), 10 (2) | 1 |

- Trial 1 gave the same events as today's text in 12 of 12 runs, because the stand-ins never write a system requirement. Its effect shows only in the reach table.
- 23 and 24 of 24 say nothing about a difference. Once two texts show the reviewer different messages, equal seeds throw different dice.
- The twelve events of the protocol end the same way on today's text and on trial 2, each fault caught by the same check. They were compared before the stand-in was corrected. The twelve events do not run on the shop.
- Trials 1 and 2 remove nearly all reviews of items beside or above a changed requirement. What remains are its descendants, and they stay because a basis is transitive. So the transitive basis is the lever for the first cost, and neither of the two trials moves it.
- Trial 3 moves it, and pays with about ten more of the 84 pairs where authors leave out half of the links. It also trusts the chain: a grandchild is looked at again only if the child between them changed its meaning. 356 of 367 cases hold on it. I did not read the eleven that fail.

## D57 (4105734) and its narrower trial, 25 December, 18:20 UTC

D57 keeps system design out of the basis of every contract item. The trial `narrow-context` (`v04/archive/2026-12-25-d57-trials.py`) also takes the children of
the reviewed item, and what its dependencies expose, as written. Ilya has ruled on neither.

**Reach**, on the shop with four system requirements, 120 items. Median and maximum.

| Text | One changed requirement | One changed domain item | One changed design item | Items a review rests on, mean and maximum | Wrong items caught of 84, half of the lower links left out, mean of five draws |
|---|---|---|---|---|---|
| D56 | 80.5, 105 | 25.5, 92 | 41, 74 | 30.0, 83 | 77.4 |
| D57 | 66.5, 89 | 20, 83 | 21, 37 | 24.3, 82 | 76.8 |
| D57, narrow context | 53, 76 | 18, 72 | 11, 20 | 19.4, 49 | 73.4 |

**Dry-run project.** It had no system requirement, so D57 changed nothing in it: the same events as D56 in 4 of 4 runs, with only the engine text swapped. With
`SETTLE_DESIGN=1` each component now gets a requirement that also hangs from a domain item. The project then has 37 items.

| Text | Reviews that a changed component ends at once, contract items among them | The same change end to end, without dice: reviews, model calls | One gap on a requirement, one child revised: ended or replaced at once | Settled, 12 runs at 8% dissents and 4 to 16% gaps |
|---|---|---|---|---|
| D56 | 19 or 26, of them 15 or 18 | 23, 32 | 30 | 12 |
| D57 | 6, of them 2 | 10, 16 | 30 | 12 |
| D57, narrow context | 5, of them 1 | 10, 16 | 30 | 12 |

- D57 does what it says. A change in design stays in design, and the wrong items caught are the same but for one pair, `USM-042` on `DOM-033`, in three of five draws. That pair was caught through a system requirement, by accident.
- D57 does not touch the cost of a changed requirement in the dry-run project. Everything below the requirement still rests on it.
- The baseline on D57 is accepted, and all twelve events of the protocol end as described, with the system requirements in place. C5 costs one human decision.
- On the commit itself, whose methodology text differs in every prompt, the dice fall differently. 10 of 12 runs settle there on the project without system requirements. The other two, both at 16% gaps, had grown to 55 items when they were stopped at 140 events. On D56 it was 11 of 12, so the settling rate at 16% gaps is a matter of the dice and not of the text.
- The narrow context saves little beyond D57 in this project and about a fifth of a review's reading in the shop. Its price is about three of 84 pairs.
