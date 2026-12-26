# Evidence and delivery as one change: checks

2026-12-26. The text is what `2026-12-26-evidence-and-delivery-trial.py` writes from the canon of D60. The rule and its reasons are in the [evidence note](2026-12-25-d59-test-evidence-trial.md), section 5, and the [story delivery note](2026-12-25-d57-story-delivery.md). This note holds what the checks found and ran.

## 1. Result

RESULT

## 2. Defects found

Each was built as a state, reported to the ideation thread and repaired in the scripts. The first seven were found on the story delivery alone, the last three on the join.

| No. | State | What the text did | Repair |
|---|---|---|---|
| 1 | A criterion is removed after its handoff was drawn | The submission check crashed | A handoff's criteria count while they are live |
| 2 | A story's code breaks a neighbour's test | The failure was recorded against no item | A failure counts against the item its test names |
| 3 | A story is refused because of a neighbour's test | The request for a new handoff named the neighbours too, so no handoff of the story could answer it | It names what the story governs, wrote and changed |
| 4 | A later delivery rewrites a test file | The old pass still counted | The file the test ran on has to be the accepted one. In the join `reaches` says it |
| 5 | A neighbour's test was written by a family that the story's author shares, or its tags no longer fit its item | The story was refused for a test it may not change | A test that is only kept has to pass and no more (`guard`) |
| 6 | An item changes its meaning, then a direct fix has to run its old test | The old test proved the new meaning | A test that a direct fix has to run is no evidence |
| 7 | Work answers the request for a repair and does not run the failing test | The failure was gone | It lasts until accepted work reaches the test (now D58) |
| 8 | An item changes its meaning and a story next door runs its old test | The old test proved the new meaning | A run by another keeps evidence and creates none. Found and repaired by the simulation thread, two lines in `linked` |
| 9 | An item changes its meaning, and a direct fix elsewhere runs the whole suite | The old test proved the new meaning, because repair 6 excused only the tests a fix has to run | A direct fix answers for the items whose tests or links it changes |
| 10 | A criterion loses the rule it depends on. The story next door has code that the criterion's test runs on | The story next door was refused until the criterion was repaired, though it governs neither item. The check took the items of every test that the work ran as its own | A finding that stood before the work counts against it where it names an item of the work's slice. The criterion's own story and a direct fix on the shared code stay refused |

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
| `scope` | The pack's targets and common items among those a story may link to | The targets are in the slice. Of the common items a signature can realize only an interface, and one outside the slice belongs to a component that the story has nothing to do with. This cut is the one that changes an outcome: such a link is now refused, and a case says so |
| `submission_findings` | `artifact` among the types of finding that count whoever caused them | No item change may leave an accepted file without its one owner (`guards`), so such a finding is always new |
| `matches` | The test that the items of a refused work are live, and that its handoff exists | What is captured now holds no item that is gone. Delegated work without a handoff is asked for nothing |

The last two rows are lines of the canon that the change itself does not need. They came up because the change rewrites `submission_findings` and leans on the requests of I8, so both were swept here for the first time, with `run` and `check_submission`. Most new cases are for these four functions.

## 3. What was attacked and holds

| Question | Answer |
|---|---|
| Does a handoff stay current on its slice alone, now that its criteria follow `proves`? | Yes. Every item `proves` reaches is in the slice, an equal slice admits only rewordings, and `proves` reads kinds and relations. Random graphs: 13,845 handoffs compared across a change, 274 with other criteria, none of them under an equal slice |
| Does the neighbour prove a changed criterion when its handoff governs that criterion too? | Yes, with the old test. This is build item 54 as ruled on 19 December: the developer was asked for the criterion in its new wording, and the review is the gate. A case states it |
| What does a term that only gains a word cost? | The evidence of the items that say the word ends, and no other. One handoff of each, or of an item above them all, renews it with the old code and the old test. A bare rerun does not |
| Can evidence come back? | Yes, in one state: a term arrives and is removed again. The statement says again what it said when the test passed, and no code has changed. Right in my view |
| Is there a state with wrong code that this text shows as proven and the canon does not? | I found none. An unchanged test on unchanged code gives the outcome it gave. The canon asks for the run again and gets the same pass, so what it adds is a second look, and the review gives that look where the meaning moved one step away |

## 4. Runs

RUNS

## 5. The edits that survive

SURVIVORS

## 6. What is left open

- The test of a removed item blocks every delivery until it is gone, on the canon and here. The next story may delete it where the file holds no other item's test. Where it does, the story that owns the other test goes first, or a direct fix. The pass asks for the repair. One test file for each item avoids the wait. A case states it.
- A story does not answer for a system requirement of the component that serves it. Only a handoff of the component, its container or the requirement itself does. Code can therefore land under a component's handoff without any test where the component has no requirement of its own.
- Build item 54 stays open, as ruled.
- Not run: another model, and Studio on the text with repair 9 and the cut.
