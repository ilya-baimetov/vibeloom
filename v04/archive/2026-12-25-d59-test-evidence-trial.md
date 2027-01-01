# Trial on D59: a passing test rests on what its item says and what was run (2026-12-25)

Applied as D61 on 26 December, together with story-by-story delivery (section 5), as Ilya chose that day at 00:18 UTC: "Both, as one change". What the checks thread's sweeps changed after this note was written is in `2026-12-26-evidence-and-delivery-checks.md` and in the register under D61: a direct fix answers for the tests it writes or changes, ten conditions that decide nothing are cut, and a kept test still comes from another model family than the code.

## 1. Answer

One added story ends all test evidence of a project today. The simulation thread saw it on Studio under both the canon and the delivery trial (`v04/studio-run/canon-findings.md` on its branch, section "Stories delivered alone"). I rebuilt it on the standard project before changing anything: a new screen becomes a further parent of the application container, and the passing test of a product requirement no longer counts, although the requirement, the code and the test are what they were.

The cause is the rule that D58 kept for a pass: it follows the whole basis of the submission that showed it. The container stands in the basis of every submission, so any change to it ends every pass.

The trial gives a pass what D58 gave a failure. It rests on what its item says and on what was run. 392 of 395 cases hold, and the three others state the wide rule. The first form had a hole, found by the checks thread and repaired here (section 3).

## 2. The states

`python3 -B v04/archive/2026-12-25-d59-test-evidence-trial.py states {canon} {trial}`. One project per row, with seven statements that each have a passing test in one accepted submission: a product requirement, a criterion that depends on an invariant, that invariant, a criterion that depends on the aggregate, an interaction of a screen, a system requirement of a component and one of the container. Then one change. Whose test evidence ends?

| Change | Canon of D59 | Trial |
|---|---|---|
| None | none | none |
| A new screen becomes a parent of the container | all seven | the container's system requirement |
| The story above the criteria changes meaning | all seven | none |
| The invariant changes meaning | all seven | the invariant, the criterion that depends on it |
| The aggregate changes meaning | all seven | the invariant, both criteria |
| The screen changes meaning | all seven | the interaction |
| The component changes meaning | all seven | the component's system requirement |
| The term the requirement uses changes meaning | all seven | the requirement |
| The requirement changes meaning | all seven | the requirement |

Changes of code do not show in such a table, under either text: a submission that changes code a test runs is refused unless it runs that test again (I7 `submission_findings`), so accepted work never leaves the evidence ended.

## 3. The rule

As the methodology would say it (M2, in place of the paragraph of D58; the script's `METHODOLOGY` pairs hold this and four smaller edits):

> A test's outcome, passing or failing, rests on what its item says and on what was run. What an item says is its statement with what the statement refers to: the aggregate, screen, container or component it derives from, the items it depends on and the terms all these use. A dependency that is a statement brings what it says in turn. A test runs its own file, the code it exercises and the code within the basis of the components that own that code. A runner runs the code under it that the basis of the failed submission owns. A passing outcome counts for each item its test names until what that item says changes meaning or accepted work changes what was run. A failing outcome counts against accepted code where its submission changed none of what was run. It stays decisive until the item changes meaning or accepted work changes what was run.

In the engine I7 `applicable` goes. `says` and `shown` are new, eleven lines, and `linked` walks the accepted work in order as `failures` does (1,124 bytes more with the sentence above the functions, and 472 in the methodology). `shown` reads what the item said from the check of the submission itself, which lists every live item as it then stood, the way D58 reads it for a failure. So a passing run counts for the items its test names, whoever delivered it and whatever that delivery governed. On the canon every delivery answers for those items. Section 5 has what changes when stories are delivered alone.

**What a statement refers to.** My first form left out every parent, on the argument that a statement states its own behaviour. The checks thread showed that this is false where the subject of the statement is its parent (M3: an invariant speaks of its aggregate, an interaction of its screen, a system requirement of its container or component). I rebuilt its three states: the aggregate, the screen or the component becomes something else, the sentence now speaks of something else, and the first form kept the pass. The trial now counts that parent. A criterion stays free of its story, and a requirement of the intent above it: their subject is the system or an actor, and when the parent changes they are reviewed again (D59) and either stand as written or are revised.

**How far it reaches.** Only a statement brings what it refers to. An aggregate, a screen or a component brings the terms it uses and nothing else, so the reach stops at the thing a statement speaks of. The checks thread's form of the repair followed parents from every member. Built side by side: under that form a new screen on the container also ends the evidence of a component's system requirement, since the walk goes on from the component to the container. That is the cost this trial exists to remove, kept for every system requirement in the project. Under the form taken here it ends the evidence of the container's own system requirements alone. I think that last effect is right and not only cheap: a requirement on the container as a whole (start-up time, memory) is what a further screen can break.

## 4. Why it loses nothing

The old rule compared the whole basis. Everything the trial compares is part of that basis wherever the canon gives evidence at all: the item, its parents, its dependencies and their terms stand in it, and the code a test reaches is owned by components that I7 `impact` puts among the roots of every submission that lists the test. So the trial ends a pass in a subset of the situations in which the canon ends it. What it no longer ends on:

| The canon also ended a pass when | Why the pass still shows what it showed |
|---|---|
| A parent the statement does not speak of, or a further ancestor, changed meaning | The statement and what it refers to are unchanged, and its review runs again |
| Another item of the same submission changed | A test is tagged with the items it verifies. The other item's own evidence ends |
| A system-design item in the basis changed that the statement does not speak of | The code is the same. The design item's review runs again, and its own system requirements have their own tests |
| A constraint that binds the item changed ("for a year" becomes "for a day") | The constraint is a statement with a test of its own, and that evidence ends. The bound item is reviewed again. Raised by the checks thread, kept on purpose |
| Code changed that the test does not run | D58's argument for a failure, unchanged |

One situation goes the other way. The canon compares then and now, so a change that is later undone brings the old pass back. The trial follows the history, and a pass that accepted work has reached is gone for good.

Two limits are older than the trial and stay. A criterion that depends on an aggregate keeps its pass when an invariant of that aggregate changes: the invariant has its own test, and the dependent's review runs again (the checks thread reports the same on the canon when the two were delivered apart; I did not rebuild that). A statement whose subject is not its parent, such as an invariant about an entity of its aggregate or a UX constraint about one screen, rests on that item only where it declares the dependency.

## 5. With story-by-story delivery

The simulation thread ran this trial on Studio at 88b24a6, alone and joined with the story-delivery trial as the checks thread carried it to D59. Its figures, read here and not rerun (`v04/studio-run/canon-findings.md` on its branch, the section on this trial): one delivery per story, three stories and then five more, 35 rising to 65 items, no reruns without a model.

| Text | Unproven after a story is added | Deliveries | An added story reads, of 41 to 65 items | Items read in all handoffs | Model calls |
|---|---|---|---|---|---|
| Canon of D59 | All 19 to 35 statements | 14 | All | 663 | 333 |
| With this trial | The 4 new ones | 14 | All | 663 | 335 |
| With the story-delivery trial | All | 39 | 22 to 26 | 1,111 | 459 |
| With both | The 4 new ones | 14 | 22 to 26 | 371 | 331 to 333 |

Neither is worth much alone. This trial keeps the old stories proven and narrows no handoff, because on the canon a delivery governs every item whose tests run on the code it changes. Story delivery narrows the handoff and pays with 25 more deliveries. Together they keep the canon's 14 deliveries and read 44% fewer items over the run (371 of 663), with model calls level.

**One thing I expected was wrong.** I wrote that evidence needs no owner. That holds on the canon, where every delivery answers for every item its tests name. It fails in the join. The simulation thread's state: a requirement and a criterion of story 8 get a new meaning. Story 8 is delivered first. Its code reaches the requirement's old test, so it has to run that test again. The test passes, and the requirement counts as proven in its new meaning, by a test written for the old one, without anyone having been asked to deliver it. Build item 54 has the same gap for a delivery that answers for the item. Here every story next door would do it.

**The repair** is the simulation thread's, two lines in `linked`. A passing run creates evidence for an item only in a delivery that answers for it. A later delivery that changes what the test ran keeps the evidence by running the test again, and creates none:

```pseudo
        stood,held = held,[t for t in held if not reaches(changed(code,b),t,g)]
        ...
            held += [t for t in mine if i.id in s.criteria or t in stood]
```

With them the requirement stayed open after story 8, was delivered next and got a new test, and the figures of the table did not move.

The joined text is `v04/archive/2026-12-26-evidence-and-delivery-trial.py`, with the methodology as it would read. Its implementation is, line for line of the pseudo-code, the text the simulation thread ran. I rebuilt the state on the standard project (`neighbour` mode): joined as written, a changed criterion is proven by the old test that the story next door runs again, and with the two lines it stays open, while an unchanged criterion keeps its evidence through the neighbour's delivery. Of the 414 cases of the delivery harness 408 hold. The six others state the rules that this change replaces: the three of section 6, one that calls `applicable` by name, and two that end evidence on a change anywhere in the delivery's slice.

What follows for the order of work: the two belong in one change, 2,636 bytes more in the implementation and 880 in the methodology. Its text is the checks thread's delivery pairs without the four that D59 and this rule replace, this trial's pairs, and the two lines above. Of the delivery trial's three costs on Studio, the first is gone in the join (first column of the table), and the second is build item 54 and stays as Ilya ruled on 19 December. The third, a story blocked by the stale test of a requirement it does not govern, is repaired. The simulation thread built it again on the joined text, in two forms: a requirement changes from "If" to "When" while its old test still carries the negative tag, and a requirement is removed while its test stands. In the first the story next door is accepted at once, because a test that is only kept has to pass whatever its tags say (the checks thread's `guard`), and the requirement stays open and is delivered on its own. In the second the story's delivery deletes the test of the removed requirement and is accepted: a test of an item that no longer exists blocks work that reaches it until it is deleted (`target`). That took 2 deliveries where story delivery alone took 3, and 1 where it took 9 (its figures, read and not rerun).

One cost is by design and not yet built: a kept test that fails because the story rightly changes shared behaviour. The story cannot change that test, so the requirement has to be delivered with the story or before it.

**A direct fix had the same defect.** Found by the checks thread: a criterion changes its meaning, someone fixes a file without a handoff and runs the whole suite, and the old test proves the new meaning, because a direct fix answered for every item its tests name. The repair is agreed and the checks thread writes it into its delivery pairs: a direct fix answers for the items whose tests it writes or changes. A bare rerun then keeps evidence and creates none. The price is that renewing evidence after a term changes its meaning takes a handoff. I take that price as the rule itself: evidence ended because what the item says changed, and somebody has to answer for the item again.

Two attacks by the checks thread found nothing. A handoff stays current on its slice alone: on random graphs 13,845 handoffs were compared across a change, 274 had other criteria afterwards, and none of those under an equal slice. And where the neighbour's handoff governs the changed item too, the old test proves the new meaning because the developer was asked for it, which is build item 54 as ruled.

## 6. Runs and limits

| Point | State |
|---|---|
| Cases | 392 of 395 on the trial text. Failing: case 1 ("a meaning change invalidates the other test in the same accepted submission"), 52/R1 (it calls `applicable` by name) and the D54 case on a criterion and an invariant that stand in no basis of each other. All three state the wide rule |
| States | Section 2, nine rows on the canon, on the trial, on my first form and on the checks thread's form of the repair |
| Decision records | A new accepted record about the item no longer ends a pass. A record explains, and what binds future work is restated as an item (M4 Binding decisions), so it changes neither what the item says nor what was run. The M2 table's row on records would then speak of reviews alone. No case states the old behaviour for a pass |
| A failure | Unchanged. It could use `shown` for "its item changes meaning", which would add dependencies and terms. Not done |
| Undeclared dependencies | A test that runs code its exercised components do not declare a dependency on keeps its evidence when that code changes. The same limit as D58 |
| Whose work | The rule and its engine text are mine. The hole in the first form (a statement that speaks of its parent) and the three states that show it are the checks thread's |
| Studio | Run by the simulation thread, alone and joined with story delivery (section 5). No system requirement sits directly on a container there, so the effect of section 3 on such a requirement was not seen |
| Not run | Named edits and sweeps on either text, the six cases restated, another model. Trials, not canon texts |
