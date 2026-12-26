# What the driver found about the canon

Found on commits 7153c98 (D54) and 48cc4c4 (D55) and looked at again on 7e4524c (D56), 4105734 and 79c3870 (D57), all executed through `v04/archive/2026-12-25-d54-fixtures.py`, on
25 December 2026. The models were stand-ins, so nothing here says how well models follow the canon. Each row was seen in a run or read in
the pseudo-code, as the column before the last says. The last column says what became of it. D56 repaired rows 1, 14, 15 and 16, and the
driver no longer works around those. D57 changed none of the rows. D60 settled rows 5, 8 and 9. The driver now runs on b43c2e9 (D60), see the last section.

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

**Superseded, 25 December, 19:40 UTC.** Trial 3 became the trial `direct-review` of the last section, and its figures there replace the ones here. Trial 1 became D57.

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
- On the commit itself, whose methodology text differs in every prompt, the dice fall differently. 10 of 12 runs settle there on the project without system requirements. The other two, both at 16% gaps, had grown to 55 items when they were stopped at 140 events. On D56 it was 11 of 12. Four seeds per rate cannot tell the two texts apart.
- The narrow context saves little beyond D57 in this project and about a fifth of a review's reading in the shop. Its price is about three of 84 pairs.

## The settled text (79c3870) and the trial `direct-review`, 25 December, 19:40 UTC

The runs of this section (db1428f) still had one test file per component. The next section replaces that.

79c3870 is D57 with one implied clause cut. The driver now runs on it, with the roles that Ilya chose for the run: Claude Opus 5.6 writes the contract, the design
and the code, Gemini 4 Neon reviews and writes the tests. `direct-review` (`v04/archive/2026-12-25-d57-trials.py`) is a trial and no canon: the review of an item rests on what its
reviewer reads, one step away, plus the terms those items use. Both texts ran on the same commit, so that every prompt holds the same methodology.

**On 79c3870 itself.** The baseline is accepted with 35 items, 46 events, 69 reviews, 14 human decisions and 102 calls. All twelve events end as the protocol
describes. They cost 183 calls, and C5 costs one human decision. Both harnesses give one trace. The fixtures did not change, and the port rules agree on all 480 decisions and 529 pairs.

**Reach**, on the shop with four system requirements, 120 items. Median and maximum of the reviews that one change ends, the item itself included.

| One change of | 79c3870 | `direct-review` |
|---|---|---|
| A requirement | 66.5, 89 | 5, 8 |
| A domain item | 20, 83 | 11, 25 |
| A story-map item | 4, 34 | 3, 10 |
| A UX item | 3, 10 | 3, 7 |
| A design item | 21, 37 | 5, 11 |
| One gap on a requirement, one child revised | 34, 83 | 5, 10 |
| The same, and everything below derived again with a new meaning | 34, 83 | 23, 58 |
| Items that a review rests on, mean and maximum | 24.3, 82 | 11.8, 27 |

**Wrong items caught**, same project, of 84 pairs. With every link stated both texts catch 84. With half of the links below the aggregates left out, five draws:

| Counted as caught when | 79c3870 | `direct-review` |
|---|---|---|
| The review of the wrong item itself ends | 82, 77, 77, 73, 75 (mean 76.8) | 72, 69, 66, 65, 67 (mean 67.8) |
| Some review ends whose reviewer reads both items | 84, 81, 83, 82, 83 (mean 82.6) | 84, 81, 82, 81, 83 (mean 82.2) |

**One change end to end**, on the dry-run project with system requirements, 37 items, no dice in the baseline and 8% dissents in the events.

| Change | 79c3870: reviews, model calls | `direct-review`: reviews, model calls |
|---|---|---|
| C1, a requirement reworded with a new meaning | 34, 44 | 17, 27 |
| C5, a right hot-fix and its amendment | 32, 44 | 10, 20 |
| C6, a requirement removed | 35, 49 | 31, 44 |
| C3, a story added | 42, 57 | 43, 56 |
| D1, a design item described anew | 10, 15 | 10, 16 |

The other eight events cost up to three calls each, and every fault is caught by the same check on both texts. F6 is missed on both, as planned. Human decisions differ by chance: a dissent on the same item went to the
human in C1 on the trial only, and two dissents did so in C3 on 79c3870 only.

**Settling**, 8% dissents, the reviewer throws the dice again whenever its message changes. A run counts as unsettled when it is stopped at 140 events.

| Project, gaps, seeds | 79c3870: settled | `direct-review`: settled | One gap on a requirement, one child revised, 79c3870 | The same, `direct-review` |
|---|---|---|---|---|
| 35 items, 16%, 1 to 8 | 6 of 8 | 7 of 8 | 28 (8 answers), 43 (6) | 9 (15), 10 (3) |
| 37 items with system requirements, 16%, 1 to 8 | 6 of 8 | 7 of 8 | 30 (11), 47 and 49 | 9 (12), 10 (5) |
| 35 items, 4 and 8%, 1 to 4 | 8 of 8 | 8 of 8 | 28 (2) | 9 (4) |
| 35 items, 4%, each gap answered with a new child, 1 to 4 | 4 of 4 | 4 of 4 | none | none |
| All | 24 of 28 | 26 of 28 | | |

The last two columns count the reviews that the answer ended or replaced at once. Five answers on 79c3870 and three on the trial are left out: they show 1 or 2,
because the pass after the answer replaced only a review still waiting, or the requirement was a new one with little below it.

| All 28 runs | 79c3870 | `direct-review` |
|---|---|---|
| Gaps found after the first delivery | 144 | 143 |
| Reviews after the first delivery | 2,670 | 2,344 |
| Model calls | 6,203 | 5,681 |

- One answer to a gap on a requirement costs a third of what it did. A whole troubled run costs only a tenth less: 8% of the calls and 12% of the reviews. In the 16 runs per text at 16% gaps, answers on requirements ended 679 reviews on 79c3870 and 261 on the trial, and deliveries ended 400 and 556, the first delivery of each project included. A delivery ends the reviews of the items right above the code on either text. On 79c3870 an answer had often ended those already, so the trial moves part of the bill to the next delivery. The rest is gaps at other places and different dice.
- The trial saves most in C1 and C5, where a requirement changes and most of what stands below it stays as it was. It saves little in C6 and nothing in C3 and D1. For C6 and C3 that was the driver's doing, see the next section.
- 24 and 26 of 28 say nothing about a difference in settling. The four and two unsettled runs all had 16% gaps and had grown to between 55 and 60 items when they were stopped. A gap on an item without children adds one, and the rate does not fall as the contract fills up. A real reviewer should find fewer gaps over time, so 16% for ever is a hard case and not a forecast.
- Leaving out links hurts an item's own review on the trial, by nine of 84 pairs. Nearly all of these pairs still come before a reviewer who reads both items. That reviewer is asked about another item, though. Whether a model then speaks up about the neighbour is not shown here, and stand-ins cannot show it.
- The dry-run project is small. One epic and one bounded context hang from all its functional requirements.

## What a delivery costs, 25 December, 20:40 UTC

Which reviews the later deliveries ended, in the 16 runs per text at 16% gaps of the section above (one commit under both texts, dice on). The first delivery of each project is left out. It ends 12 or 13
reviews on either text, because the items get their first tests.

| | 79c3870 | `direct-review` |
|---|---|---|
| Later deliveries, reviews they ended | 42, 200 | 40, 356 |
| Old items whose test file was rewritten for a new story | 23 | 95 |
| New items that got their first test | 80 | 80 |
| Items on the code side: components, items that a changed signature realizes, the item with a code contract in the changed file | 97 | 181 |

The first row of causes was no fault of the canon. A review rests on the artifacts that realize its item, and a test file counts as one artifact. The driver kept all
tests of a component in one file, so a new story ended the review of every old item in that file. Now each completion criterion has its own test
file, `mod.rs` only declares them, and an answer can delete a file. The canon did not change.

| One change end to end, 37 items: reviews, model calls | 79c3870, shared file | 79c3870, own files | `direct-review`, shared file | `direct-review`, own files |
|---|---|---|---|---|
| C1, a requirement reworded with a new meaning | 34, 44 | 33, 42 | 17, 27 | 11, 20 |
| C5, a right hot-fix and its amendment | 32, 44 | 33, 43 | 10, 20 | 11, 22 |
| C6, a requirement removed | 35, 49 | 34, 45 | 31, 44 | 19, 30 |
| C3, a story added | 42, 57 | 29, 45 | 43, 56 | 27, 42 |
| All four, model calls | 194 | 175 | 147 | 114 |

- With own files the trial saves a third of the calls of these four changes, where it saved a quarter with shared files. The two add up, because a shared file ended reviews that the trial had spared.
- On the project of 35 items the baseline still takes 102 calls. The twelve events take 163 where they took 183, and C3 takes 38 where it took 56. F6, the emptied test, reopens 2 items where it reopened 9. Every event ends as before.
- All 16 baselines of 35 items settle on 79c3870 at 4, 8 and 16% gaps. On the trial 7 of 8 do at 16%, the only rate tried there. The runs at 16% on the project with system requirements were not repeated.
- The stand-in tester used to write a test from the item's ID alone, so a revised item left the test file as it was in 32 of 40 later deliveries on the trial. It now marks each test with the text of its item. With shared files a real tester would have cost more than the table above shows.
- The code side remains on both texts: four or five reviews per delivery here, since each delivery rewrites the one code file of a component.
- Every handoff of the driver governs every item whose tests run on the files it changes, 20 to 36 items here (row 3). These runs therefore cannot show what a narrower rule for deliveries would save.
- A helper file without tests names no item. A change in it ends no review, though it can change what the tests assert. The tests run again all the same.

## Stories delivered alone: the trial `story-delivery`, 25 December, 22:40 UTC

The trial (`v04/archive/2026-12-25-d57-story-delivery.md` at 957103b, no canon) lets a story's handoff govern the story alone. The delivery runs the accepted tests of other
items again without governing them, and evidence counts only from a delivery that answered for the item. It was tried on the dry-run project with a real Rust crate,
declared signatures and `cargo test` (`dryrun/stories.py`, no dice). The project starts with three stories. Then the human adds five more, one after another. Each brings
two criteria and two interactions.

**One delivery for everything that is owed after each change**, as the run does it:

| Delivery | 79c3870: governs, answers for, reads | `story-delivery`: governs, answers for, reads |
|---|---|---|
| The first three stories and all above them | 20, 15, 35 of 35 items | 18, 15, 35 of 35 |
| Added story 1 | 25, 19, 41 of 41 | 5, 5, 25 of 41 |
| Added story 3 | 35, 27, 53 of 53 | 5, 5, 27 of 53 |
| Added story 5 | 45, 35, 65 of 65 | 5, 5, 29 of 65 |
| All six handoffs, items read | 300 | 170 |

**One delivery per story, then one for the rest:**

| | 79c3870 | `story-delivery` |
|---|---|---|
| Stories 1, 2, 3: governs | 9, 14, 16 | 1, 1, 1 |
| Stories 1, 2, 3: answers for | 9, 11, 13 | 5, 3, 3 |
| Stories 1, 2, 3: reads, of 35 | 32, 32, 35 | 22, 20, 20 |
| The rest, mostly product requirements: governs, answers for, reads | 17, 15, 34 | 6, 15, 34 |
| Added stories 1 to 5: governs | 22 rising to 38 | 1 |
| Added stories 1 to 5: reads | 41 rising to 65 | 22 rising to 26 |
| All 14 handoffs, items read | 663 | 371 |
| Model calls of the whole project | 335 | 337 |
| Reviews that the deliveries ended | 53 | 53 |

- The trial does what it says on a second project of another shape. For an added story the developer reads two fifths to more than half fewer items, and the gap grows with the project. It saves reading and no calls, and it ends as many reviews.
- An added story ends all evidence of the project on both texts, because its screen gives the application container a further parent, and every story rests on that container. On 79c3870 the next delivery governs everything and so brings the evidence back by itself. On the trial nothing does. A driver that answers each request for evidence with a delivery then builds every old story again: 39 deliveries where 14 are needed.
- One direct submission that changes nothing and runs the accepted tests again closes that hole on both texts, without a model. The driver can now do so (`"renew": true`, off in the run's settings). The figures above include it.
- **That rerun can prove too much, on both texts.** PRD-001 was given another meaning and accepted, and the code and tests stayed as they were. A direct submission that changed nothing was accepted, and PRD-001 counted as proven again by the test of its old wording, which still passed. No check compares the revision a test was written for with the current one. The driver therefore delivers a statement with a new revision first and runs the other tests again afterwards. The canon could say the same in one rule: a test that stood for an earlier meaning counts again only from a submission that rewrites it or whose tester confirms it.
- **A story alone can be blocked by a requirement it does not govern.** On the trial, a delivery must run every accepted test on the code it changes. When PRD-001 went from an "If … then" statement to a "When" statement, its old test still carried `negative:PRD-001`. A story delivered alone was then refused three times in a row (`coverage`, tags). By the rule the same holds for every story that changes this component, and none of them may touch that test. The requirement has to be delivered first. The driver now keeps that order, and one delivery and one rerun repair the project of 65 items: the delivery that PRD-001 governs alone answers for 30 of 35 statements and reads 58 of 65 items. On 79c3870 one delivery repairs it, answers for all 35 and reads 64. The calls differ by one at most. So the trial makes added stories cheap to read, and a changed requirement near the top stays as wide as before.
- A story alone reaches domain code only through a declared dependency between components. Where the application component does not name the domain component under `depends_on`, the write scope of the story leaves out `src/core/`. No check says that the dependency is missing. In these runs it was declared.
- The added interactions hang from the first story here, so its deliveries answer for 7 rising to 15 statements in the runs per story. That is the stand-in's doing.
- Per story costs more than all at once on both texts: 14 handoffs instead of 6. For the three stories of the run, one handoff stays the cheaper choice.

## The next text, D58 at b95e4e7, 25 December, 23:20 UTC

D58 lets a confirmed failure rest on its item and on what was run. The driver runs on it without a change, with the stand-ins' usual faults on: the baseline has the same 46 events, both harnesses agree
(trace 4f886252), the twelve events end with the same sheets, the open fixture is the same byte for byte, and the port note's rules for decisions hold in all 480 single
decisions and 529 pairs.

The repaired case was built on the dry-run project. The test of PRD-001 was made to fail in a rerun of unchanged code, and then PRD-003 got a new meaning.

| | 79c3870 | b95e4e7 |
|---|---|---|
| After the failing rerun | PRD-001 has one confirmed failure, code is due | The same |
| After PRD-003 changed | The failure is gone, PRD-001 only needs evidence | The failure stands, code is still due |

None of the twelve events reaches this case. A failure counts only where the submission changed nothing of what was run, and every rejected submission of the run changes the
code or the test. An unstable test could reach it.

## One-step reviews in the canon, D59 at fe691af, 25 December, 23:35 UTC

D59 takes the trial `direct-review` into the canon. The driver runs on it without a change: the baseline is accepted, both harnesses agree (49 events, trace 917bc780),
and the port note's rules for decisions hold in all 480 single decisions and 529 pairs. All twelve events end as the protocol describes.

| Event | 79c3870: reviews, model calls | fe691af: reviews, model calls |
|---|---|---|
| C1, a requirement gets a new meaning | 30, 40 | 10, 17 |
| C5, a fault found in the code changes the requirement | 30, 39 | 10, 19 |
| C6, a requirement is removed | 31, 41 | 20, 31 |
| C3, a story is added | 25, 38 | 25, 39 |
| The other eight together | 2, 5 | 3, 5 |
| All twelve | 118, 163 | 68, 111 |

- A third of the calls goes, all of it in the three events that change or remove a requirement. An added story costs the same.
- Another commit changes every prompt and so the stand-ins' dice. The baseline here had ten dissents where the pinned text had none, which is why it takes 119 calls and 18 human decisions in place of 102 and 14. C6 and C3 had dissents on fe691af only. The table is therefore one throw per text, and the comparison on equal dice in the section on `direct-review` is the better measure.
- D59 keeps a failure until the test, the code it runs or the item changes. The driver was given such a failure in a rerun of unchanged code. It delivered the repair once, and nothing was owed afterwards.
- The open fixture must be written again for this text. Three entries (`ATT-008`, `ATT-009`, `ATT-016`) list fewer items under `impact`, and that moves two of them down the list.

## Evidence that rests on what an item says, a trial on D59, 26 December, 00:10 UTC

The trial (`v04/archive/2026-12-25-d59-test-evidence-trial.py` at 88b24a6, no canon) lets a passing test count while its item says the same and no accepted work has changed what the
test ran. It answers the finding above that one added story ends all evidence. Measured with `dryrun/stories.py`, one delivery per story, no reruns without a model
(`renew` off): three stories, then five more, 35 rising to 65 items. The story-delivery trial was carried over to D59 (`2026-12-25-d58-story-delivery-trial.py`), and the last row joins both.

| Text | Unproven after a story is added | Deliveries | An added story governs | It reads, of 41 to 65 items | Items read in all handoffs | Model calls |
|---|---|---|---|---|---|---|
| D59 (fe691af) | All 19 to 35 statements | 14 | 22 rising to 38 | All | 663 | 333 |
| With the evidence trial | The 4 new ones | 14 | 22 rising to 38 | All | 663 | 335 |
| With the story-delivery trial | All | 39 | 1 | 22 to 26 | 1,111 | 459 |
| With both | The 4 new ones | 14 | 1 | 22 to 26 | 371 | 331 to 333 |

- The evidence trial does what it says: the old stories stay proven. Alone it narrows no handoff, because `scope` still asks a delivery to govern every item whose tests run on the code it changes. Each of the two trials is worth little without the other: delivery alone needs 39 deliveries, evidence alone reads the whole project.
- With system requirements (`SETTLE_DESIGN=1`, 37 items, two requirements, one on each component) an added screen ended the evidence of neither. The container of the application gets the screen as a further parent. Its component is written again and keeps its meaning, so the requirement below it stands. A requirement directly on the container does not occur in this project, so the case in which its evidence should end was not seen.
- A changed file whose neighbour's test is left out is refused on every text, on D59 and the evidence trial by `coverage`, with story delivery by `run` ("not run").
- **Both trials together, joined as written, let a neighbour prove a reworded requirement.** PRD-001 and one criterion of story 8 got a new meaning. Story 8 was delivered first. It has to run the old test of PRD-001 again, and it does not answer for PRD-001. The test passed, and PRD-001 counted as proven in its new meaning. No delivery of PRD-001 was ever asked for, and its test file is still the one written for the old wording. This is the known gap of build item 54 made wider: there somebody has to run the old test for the item, here it happens with every story next door. The story-delivery trial alone does not have it, because evidence comes only from a delivery that answers for the item.
- Two lines close it. A rerun by a delivery that does not answer for the item keeps evidence that stood just before and creates none:

```pseudo
        stood,held = held,[t for t in held if not reaches(changed(code,b),t,g)]
        ...
            held += [t for t in mine if i.id in s.criteria or t in stood]
```

  With them PRD-001 stayed open after story 8, was delivered next and got a new test. The figures of the table are the same with and without the two lines. The canon's cases were not run on the joined text.
- D59 and the evidence trial alone do not show the gap here: the handoff of story 8 governs PRD-001, and the tester rewrote its test.
- **A story alone is no longer blocked by a requirement it does not govern.** The case of the section on story delivery was built again. The repair is in the story-delivery trial itself since 6186803: a test that is only kept has to pass, whatever its tags say. In each row story 8 got a new criterion in the same step and was delivered first.

| What happens to the neighbour | Story delivery alone on D59 | Joined text with the two lines |
|---|---|---|
| PRD-001 goes from "If" to "When", its test keeps `negative:PRD-001` | Accepted. PRD-001 stays open and gets a new test in its own delivery. 3 deliveries | The same. 2 deliveries |
| PRD-002 is removed, its test still stands | Accepted, and the delivery removes the test. 9 deliveries in all, because all evidence had ended | Accepted, the test is removed. 1 delivery, and everything is proven |

- The first try was refused in both columns, by my driver and not by the text: it held the tester to tags of tests that the handoff does not answer for. It now checks the handoff's own criteria and the files inside the write scope, and leaves the rest to the engine.
- A baseline built after 25 December 22:03 UTC has another trace (4f886252 in place of 38ef9239 on 79c3870) with the same 46 events. One dependency of `contracts` published a new version in that hour, and `Cargo.lock` is part of the recorded scan. In the run the lock file is written by the first delivery and stands from then on.

## On b43c2e9 (D59 and D60), the text the run is pinned to, 26 December, 00:45 UTC

The pin moved once, from 79c3870 to b43c2e9, and the whole chain ran again with the stand-ins' usual faults on: the port note's rules (480 single decisions and 529 pairs, 0 differences), the
baseline (75 events, accepted, 34 items all `ok`), the replay on the published harness (the same trace, 1166ca9c), the twelve events, and four seeds of a reviewer who
changes their mind (4 of 4 settled after 53 to 64 events). Every event ends as the protocol describes it.

| | 79c3870 (D57) | fe691af (D59) | b43c2e9 (D60) |
|---|---|---|---|
| Baseline without a dissent or a gap: human decisions, in how many batches | 14, 5 | 14, 5 | 29, 11 |
| Added story (C3), disputes left out | 1 | 1 | 6, in 4 |
| Removed requirement (C6), disputes left out | 3 | 3 | 1 |
| All twelve events: model calls, with the stand-ins' usual faults | 163 | 111 | 108 |

Corrected at 01:35 UTC. An earlier version gave 18 decisions for the baseline on D59 and 32 on D60, and 3 and 8 for the added story. Those runs had the stand-ins' dissents and gaps switched on. Another commit
changes every prompt and so the dice, and all of the difference between D57 and D59 was disputes. D59 costs the human nothing. With the usual faults the baseline on b43c2e9 takes 32 decisions in 14 batches.

- **The human now decides on every new item of the tiers they own (row 9), and pays for it in stops.** A child can only be written from a parent in force, so each level of the contract waits for its own batch: intent, requirements, bounded context, aggregate, entities, invariants, epic, stories, criteria, screens, interactions. That is 11 stops before the first code, where 79c3870 had 5. Entities and invariants could share one. An answer to a gap adds one more each time, 3 in the run with the usual faults. The number of stops follows from the depth of the contract. A larger contract should have about as many, with more decisions in each (read, not measured). An added story has three after the human's own edit.
- Rewrites need fewer: what follows from an accepted change takes force once its review agrees. C6 costs one decision in place of three.
- **A rewording that is accepted before its review now waits for it (row 5).** The same edit, accepted first: 30 of 35 items lost their status on 79c3870, none of 34 on b43c2e9. The order of review and accept no longer matters for the result.
- **Parking is in the text (row 8).** A human writes into the item why it is not realized yet (`unrealized_reason`). Tried with a requirement outside the slice: with the reason it was `ok`, asked for nothing and drew no findings, and without it the engine asked for its realization again. `run.py park` now writes that reason as an edit, has it reviewed and records the accept. The driver's own list is gone, except on older texts. The first try showed a fault of the driver: its build order still derived a bounded context from the parked item. A second one came with it: the page from which the human accepts did not show the reasons an item states, for being untestable or for not being realized yet.
- The dice fall differently on each commit, so the calls in the last row say no more than that D60 costs about what D59 costs.

The pin moves again only if the next change (test evidence and delivery by story, together) is in the canon with a clean sweep by the end of 27 December, UTC.

## Rehearsal on the settings of the real run, 26 December, 01:05 UTC

The dry run uses a made-up project whose stand-ins know its layout. The first rehearsal on the settings of the run showed three gaps that this had hidden.

| Gap | Whose | What closes it |
|---|---|---|
| Nobody told the author of the system design that the files at the root of a Rust crate need one owner. Code could then never be delivered | Driver | A sentence in the brief of the system tier (`briefs` in `inputs/config.json`) |
| A note given with the seed is read by the author of the intent alone. An agent reads provenance from the items of its pack (I1), and nothing asks an author to name the note on an item, so whoever writes the code never sees it | Driver, and a question to the canon | The briefs ask each author to name the file on the items that rest on it. Before a delivery the driver checks that the handoff's pack shows every such file, and reports to the human if not |
| The human's page showed a revision's text and not what else it changes: with only the provenance changed, the text before and after was the same | Driver | The page and `attention.json` list every other changed field (`changes`) |

- With the briefs the note went from one constraint of the intent down to every system item, and three rehearsals from the approved intent to an accepted submission ended with nothing owed. Without them the driver stopped before the delivery. One edit of the human, who added the note to that constraint, took it through.
- For the canon: M3 says that provenance is attached to the items it informs, and no completion criterion asks for it. An author can leave a seed document behind in silence. A check that each file of the seed is named by at least one item would find it at the intent, where it costs one review.
- The baseline (1166ca9c) and the eight events compared (the six changes, F1 and F5) have the same traces as before these changes.

## Two rules for tables that compare commits, 26 December, 01:50 UTC

1. A table says whether the stand-ins' faults were on. Between two commits only a run without them shows what a rule does, because another commit changes every prompt and so the dice.
2. Human decisions are counted by the entry they answer (`sheet.py` does it). Accepts of new items are the price of the rule on authority. Disputes are the price of the reviewers.

## A trial of the next text (test evidence and delivery by story, joined at b2be87d), 26 December, 01:45 UTC

This is not canon, and the text has changed since. Usual faults on. The driver needed one repair: its list of governing items could name a component twice, and the engine refused the handoff.

| | b43c2e9 | Joined text, one delivery for all that is owed | Joined text, one delivery per story |
|---|---|---|---|
| Baseline: events, logged calls, submissions | 75, 156, 3 | 73, 147, 2 | 80, 170, 5 |
| Changed meaning (C1): items reopened | 21 of 34 | 9 of 34 | 9 of 34 |
| Added story (C3): logged calls | 42 | 45 | 50 |

- The twelve events end as the protocol describes, with one correction to the protocol and none to the text. F3 deleted "the test" of a criterion. On the joined text the criterion had a second test in another component, so the deletion broke nothing and was accepted, rightly. F3 now deletes every test that names the criterion, and both texts reject it.
