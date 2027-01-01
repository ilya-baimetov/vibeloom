# Evidence and delivery as one change: checks

2026-12-26. The text is what `2026-12-26-evidence-and-delivery-trial.py` writes from the canon of D60. The rule and its reasons are in the [evidence note](2026-12-25-d59-test-evidence-trial.md), section 5, and the [story delivery note](2026-12-25-d57-story-delivery.md). This note holds what the checks found and ran.

## 1. Result

- **The joined text holds.** 501 of 501 cases, and no edit that survives the sweeps points to a defect.
- **Ten defects were found and repaired on the way.** The last three came up only on the join.
- **The sweeps showed conditions that decide nothing, and they are cut.** The change now adds 34 lines to the 1,578 of the implementation.
- **Five functions of the canon were swept for the first time**, `scope`, `run`, `submission_findings`, `check_submission` and `matches`. Most of the new cases are there. They found no defect beyond the ten.
- **My advice:** apply it as one change. What it costs is in section 3 and what it leaves open in section 6.

## 2. Defects found

Each was built as a state, reported to the ideation thread and repaired in the scripts. The first seven were found on the story delivery alone, the last three on the join.

| No. | State | What the text did | Repair |
|---|---|---|---|
| 1 | A criterion is removed after its handoff was drawn | The submission check crashed | A handoff's criteria count while they are live |
| 2 | A story's code breaks a neighbour's test | The failure was recorded against no item | A failure counts against the item its test names |
| 3 | A story is refused because of a neighbour's test | The request for a new handoff named the neighbours too, so no handoff of the story could answer it | It names what the story governs, wrote and changed |
| 4 | A later delivery rewrites a test file | The old pass still counted | The file the test ran on has to be the accepted one. In the join `reaches` says it |
| 5 | The tags of a neighbour's test no longer fit its item | The story was refused for a test it may not change | A test that is only kept has to pass, whatever its tags say (`guard`) |
| 6 | An item changes its meaning, then a direct fix has to run its old test | The old test proved the new meaning | A test that a direct fix has to run is no evidence |
| 7 | Work answers the request for a repair and does not run the failing test | The failure was gone | It lasts until accepted work reaches the test (now D58) |
| 8 | An item changes its meaning and a story next door runs its old test | The old test proved the new meaning | A run by another keeps evidence and creates none. Found and repaired by the simulation thread, two lines in `linked` |
| 9 | An item changes its meaning, and a direct fix elsewhere runs the whole suite | The old test proved the new meaning, because repair 6 excused only the tests a fix has to run | A direct fix answers for the items whose tests or links it changes |
| 10 | A criterion loses the rule it depends on. The story next door has code that the criterion's test runs on | The story next door was refused until the criterion was repaired, though it governs neither item. The check took the items of every test that the work ran as its own | A finding that stood before the work counts against it where it names an item of the work's slice. The criterion's own story and a direct fix on the shared code stay refused |

The repair of the fifth went too far at first. It also let a kept test come from the model family that writes the code, which relaxes a rule of the methodology: "Tests always come from a different model family than the code they test." The ideation thread saw it on reading the text, and that half is taken back. A story is refused where its author's family wrote a neighbour's test that runs on its code. Section 3 says why no project that keeps its families apart can meet this.

These parts are cut. The sweeps found them: an edit that takes one away passed every case. With one exception, marked below, no state can tell the text with them from the text without them.

| Function | Cut | Why it decided nothing |
|---|---|---|
| `linked` | The last filter, which asked again whether accepted work had reached the test | Work that reaches a test and leaves it out is refused, and a changed test file takes its tests from the submission. A case holds that such work is refused, under a handoff and as a direct fix |
| `linked` | The search for a passing run of each test | Accepted work has exactly one run of each of its tests, and it passed (`run`) |
| `shown` | The line that compared the item's own revision first | What an item says begins with the item, so the comparison below covers it |
| `says` | Two conditions that name the kind `term` | Only a term has words that an item can use |
| `shown` | The comparison of the two lengths | Each row of `says` now has one entry for every item it holds, so rows of a statement that says more or less differ |
| `kept` | The whole function. `run` asks `reaches` itself | Its one condition beyond `reaches` left out the tests of a changed file, and those are the submission's own (`overlay`) |
| `proves` | The restriction to live items | Every caller asks for live items |
| `scope` | The pack's targets and common items among those a story may link to | The targets are in the slice. Of the common items a signature can realize only an interface, and one outside the slice belongs to a component that the story has nothing to do with. This cut is the one that changes an outcome: such a link is now refused, and a case says so. It went one state too far, see section 7 |
| `submission_findings` | `artifact` among the types of finding that count whoever caused them | No item change may leave an accepted file without its one owner (`guards`), so such a finding is always new |
| `matches` | The test that the items of a refused work are live, and that its handoff exists | What is captured now holds no item that is gone. Delegated work without a handoff is asked for nothing |

The last two rows are lines of the canon that the change itself does not need. They came up because the change rewrites `submission_findings` and leans on the requests of I8, so both were swept here for the first time, with `scope`, `run` and `check_submission`. Most new cases are for these five functions.

## 3. What was attacked and holds

| Question | Answer |
|---|---|
| Does a handoff stay current on its slice alone, now that its criteria follow `proves`? | Yes. Every item `proves` reaches is in the slice, an equal slice admits only rewordings, and `proves` reads kinds and relations. Random graphs: 13,845 handoffs compared across a change, 274 with other criteria, none of them under an equal slice |
| Does the neighbour prove a changed criterion when its handoff governs that criterion too? | Yes, with the old test. This is build item 54 as ruled on 19 December: the developer was asked for the criterion in its new wording, and the review is the gate. A case states it |
| What does a term that only gains a word cost? | The evidence of the items that say the word ends, and no other. One handoff of each, or of an item above them all, renews it with the old code and the old test. A bare rerun does not |
| Can evidence come back? | Yes, in one state: a term arrives and is removed again. The statement says again what it said when the test passed, and no code has changed. Right in my view |
| Can a project get stuck because a neighbour's test must come from another family than the code? | Not while one set of families writes code and another writes tests. A delivery lists files that it wrote and files that stand as accepted, no file changes its role (`scope`), and a changed author counts as a change that runs the tests again (`fingerprints`). So the line can refuse only where a family changes sides. The moves below lead out of that |
| Is there a state with wrong code that this text shows as proven and the canon does not? | I found none. An unchanged test on unchanged code gives the outcome it gave. The canon asks for the run again and gets the same pass, so what it adds is a second look, and the review gives that look where the meaning moved one step away |

Where a family changes sides on shared code, these are the moves on two delivered stories with one common file. Code comes from `gpt` and tests from `claude`, and `claude` is to write the code. Two cases hold them:

| Move | Outcome |
|---|---|
| A story alone, with its own test written again | Refused, "invalid evidence" |
| A direct fix of the code that leaves a test by `claude` as it is | Refused |
| A handoff of both stories, or a direct fix, with both tests written again by `gpt` | Accepted, both criteria `ok` |
| Tests first, story by story, by a third family. Then the code by `claude`, then the tests by `gpt` | Accepted at each step |

So the price is this: on shared code two families cannot change sides one story at a time. They need one delivery of all the stories that share the file, or a third family in between.

## 4. Runs

| Check | D60, the canon | Joined text |
|---|---|---|
| Cases | 417 of 417 | 501 of 501. 401 are the canon's own, 12 restate one under its old name, 88 are new or restate one under a new name |
| Named edits | 385 of 385 fail a case | 439 of 439 fail a case |
| Token edits of the swept functions | 797, 7 survive, 2 excused | 1,233, 11 survive, 2 excused |
| Node edits of the swept functions | 991, 15 survive, 5 excused | 1,472, 12 survive, 5 excused |
| Edits of the harness itself | 161 of 161 fail a case | 161 of 161 fail a case |

The first full sweep ran with seed 1 (25 minutes on four cores). Of the 30 edits that survived it, 7 have a case now: five were gaps, one was a case that I had weakened by the order of its steps, and one was the error in the D60 note named below. The second ran with seed 2 on the same text and the cases as repaired (7 minutes, with the results of the first as hints). It showed that one of the five gaps was still there, in the case of the build files. That case is repaired, and `run`, the function it is for, was swept again with both seeds. The table counts the edits of the final text: the change to `run` on the model families came after both, so `run` and `guard` were swept once more with seed 2 and the whole text with seed 1. One case was added after that.

Two mistakes of mine are worth knowing for the next change. An edit that survives does not show that its line decides nothing. I had cut the line of `matches` that asks whether the plan changed, and took it back: where the plan cites a removed story it counts for no story, and any work on code would then have answered the request for a new plan. A case holds that now. And I called the common items of a pack terms and constraints, which is not so for a handoff. It shows the whole design, so that cut does change an outcome.

## 5. The edits that survive

| Function | Edits that survive | Why no case tells them apart |
|---|---|---|
| `run` | Seven, the first or the last of a list | Each list has exactly one element there. The line before asks for it |
| `submission_findings` | Three | A finding about a relation or a plan entry has one subject. Where the plan did not change, the stories it holds are the same before and after |
| `matches`, `generate` | Two | A request has one subject |
| `shown`, `touches`, `failures` | Four | Test IDs are unique in a submission, accepted work has no failed run, and the first line of a log is its init line |
| `reaches`, `check_submission` | Four | A path has one owner. An exercised path without an owner blocks the graph |
| `equivalent` | One | Argued in the [D55 note](2026-12-25-d55-order-and-dependencies.md) |
| `walk` | Two, the first projection in each of its lines | [D60 note](2026-12-25-d60-checks.md), section 6 |

The D60 note argued one more survivor of `failures` with "a submission has one check". That is wrong: the pass that follows may bring a rewording into force, and the line then holds the check of its review too. The canon reads the first check, which is right, and a case holds it for failures and for evidence.

## 6. What is left open

- The test of a removed item blocks every delivery until it is gone, on the canon and here. The next story may delete it where the file holds no other item's test. Where it does, the story that owns the other test goes first, or a direct fix. The pass asks for the repair. One test file for each item avoids the wait. A case states it.
- A story does not answer for a system requirement of the component that serves it. Only a handoff of the component, its container or the requirement itself does. Code can therefore land under a component's handoff without any test where the component has no requirement of its own.
- Build item 54 stays open, as ruled.
- The two idioms for a term now differ: `says` asks whether the item uses it, `rests` and `capture` name the kind as well. The kind could go there too, with the next change of either.
- Not run: another model, and Studio on this text.

## 7. After D61: an interface of another component

D61 took the text above into the canon. Reading its methodology against the pseudo-code showed one defect, and it comes from my cut in `scope`.

- **State.** The code of a component realizes an interface of another component. The interface moved there after the code was written, or earlier work covered both components, by a handoff or a direct fix.
- **What D61 does.** The handoff of that component, or of its story, may not give the signature to another interface or delete the file. The work is refused with "refresh", though the handoff is current, and a new handoff of the same items is refused again. The way out is a handoff that governs the interface too, or a direct fix. The canon of D60 took the work.
- **Why.** M2 counts the items that the signatures in the write scope realize among a handoff's near items, and M7 lets the work link them. For a handoff every interface is a common item, and `pack.near` leaves out what is common. I had argued that an interface outside the slice has nothing to do with the work. The signatures that the handoff holds say otherwise here.
- **Repair.** `scope` counts the common items that the handoff's own signatures realize. One line more, written by `2026-12-26-d61-moved-interface.py`. A story still cannot claim an interface of an unrelated component.
- **Runs.** 504 of 504 cases, three of them new, and D61 fails all three. Three named edits of the line fail a case. `scope` swept with seeds 1 and 2: 66 token edits, none survives, and 82 node edits, one survives. It leaves out the first common item. A pack lists them by ID, so the first is a bounded context, a requirement, an intent item or the container, and an interface only in a project that has none of the first three and an interface older than its container. All 441 named edits and the 161 edits of the harness fail a case.

One sentence of the methodology says less than the pseudo-code, and the ideation thread corrects it. M2 Slice: a handoff's slice adds "the items that realize its governing items and the items those depend on". The slice also holds the basis of these. Built: a criterion of the story depends on an invariant, and the invariant's aggregate changes. The handoff is no longer current, as it should be, and the sentence does not say so.
