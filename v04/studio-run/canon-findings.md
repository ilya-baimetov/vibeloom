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
| 8, 4 | Revising a child | 4 of 4 | 47 to 66 | 2, 2, 5 | 0 to 3 |
| 8, 8 | Revising a child | 4 of 4 | 47 to 72 | 2, 2, 5, 5 | 0 to 2 |
| 8, 16 | Revising a child | 3 of 4, the fourth was stopped at 140 events | 52 to 82 | 2, 2, 2, 2, 5, 15 | 1 to 4 |
| 8, 1 | Adding a child | 4 of 4 | 47 to 71 | 19, 20 | 0 to 3 |
| 8, 2 | Adding a child | 4 of 4 | 47 to 72 | 19, 19, 20 | 1 to 3 |
| 8, 4 | Adding a child | 4 of 4 | 47 to 90 | 19, 20, 26 | 1 to 3 |

- The first delivery ended 13 of 35 reviews in every run. The first full round after it held 34 reviews, because contract items wait for a review after their children arrive, whether or not code exists.
- What ends most reviews is the change of the contract before a delivery. One answer to a gap on a requirement sent the whole project through derivation and review again, 40 reviews ended or needed anew. Answers lower in the graph cost 1 to 28 per round.
- On 48cc4c4 the same driver settled in 8 of 9 runs that finished. The ninth lost a model tool on the way. Three more broke off because the stand-in human no longer knows that canon. So D56 did not cause the change. The earlier figure came from a single, unfinished run of an older driver on 7153c98, and I read the reviews of a whole round as if the delivery had ended them.
- The project is small and hangs on one epic. A larger contract below one requirement has more to review again after each answer. That it still settles there is not shown.
- The rates are made up. Only real calls can say how often a reviewer objects.
