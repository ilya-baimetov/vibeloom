# What the driver found about the canon

Commit 7153c98 (D54, third form), executed through `v04/archive/2026-12-25-d54-fixtures.py`, on 25 December 2026. The models were stand-ins, so
nothing here says how well models follow the canon. Each row was seen in a run or read in the pseudo-code, as the last column says. The
first group changes what a run costs or whether it ends. The run works around each of them, and a fix belongs to the canon.

| # | Finding | Where | Consequence | Seen |
|---|---|---|---|---|
| 1 | A review that agrees and names a gap never reaches a human. Every answer to it adds a child, a new child changes the basis, and `sync_rounds` starts the count again | I9 `sync_rounds`, `count_round` | No end is guaranteed: with `max_rounds` 1, six gaps in a row were answered and none raised an entry | Run |
| 2 | `criteria(b)` of a handoff is every EARS item in the slice, and the slice holds all requirements above its epic | I7 `criteria` | A handoff for one story asks for the tests of every requirement of the epic. This works against vertical slices | Run |
| 3 | A submission that changes a file answers for every item that a test on that file names (`impact`), and is refused with `refresh` unless the handoff's slice holds them | I7 `scope` | A story added later cannot be delivered alone when it shares a file with older stories. The driver names their criteria as governing items, and the pack grows with the code base | Run |
| 4 | A `derive` request is answered only by a generation whose first root is the changed item | I8 `matches` | A screen of three changed stories is written three times, one after the other, each time with a review | Run |
| 5 | A rewording that is accepted before its review counts as a change of meaning. M5 says that the confirmation comes first, and no operation holds the accept back until it is there | M5, I9 `promote` | 27 of 32 items reopened. With the review first, none did. A human who edits and accepts in one go always pays the full price | Run, both orders |
| 6 | Removing the only child of an intent item brings a request for a new one | I7 `coverage` | The removed requirement is written again unless the human also changes the intent item | Run |
| 7 | An emptied test passes at submission, and it ends every review whose basis holds the test file | I6 `same` | 7 of 32 items were reviewed again. The reviewer sees the empty test and may catch it, though no check does | Run |
| 8 | An intent item that this release does not serve draws a realization request and a finding without end | I7 `coverage` | A narrow first slice needs a way to park items. The driver keeps a list of its own | Run |
| 9 | Only the top level of a tier waits for a direct accept. What is derived below it takes force under the parent's accept and one agreeing review | I9 `direct`, `first_generation` | M5 says so, and the size of the effect is easy to miss: 21 of 34 items took force without a decision of the human on them | Run |
| 10 | A plan that arrives without code is refused on `coverage` | I7 | The plan travels with the first delivery | Run |
| 11 | No check names a story without a screen | I7 `coverage` | A story added later reaches no UX item unless somebody asks for one | Run |
| 12 | With several roots, `admissible` asks every new item to name the first root among its parents | I8 `admissible` | An epic that joins several requirements is forced to list the first one | Read, met in a run |

Smaller points:

- Traces differ between processes, because the harness iterates over sets. I5 speaks of canonical order, so the harness departs from the text. The driver fixes the hash seed.
- A finding becomes a reason through `str`, whose form the canon does not say.
- One revision can have an open `approval` and an open `dispute`. A batch that answers both is refused. The text could say that the dispute decides both.
- A review names a gap and no tier for it. The driver asks the reviewer for the tier, because the engine cannot tell which tier the realization belongs to.
