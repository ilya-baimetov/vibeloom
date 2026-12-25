# Trial on D59: a passing test rests on what its item says and what was run (2026-12-25)

Not applied. A choice for Ilya. My recommendation is to take it, and to take it before story-by-story delivery.

## 1. Answer

One added story ends all test evidence of a project today. The simulation thread saw it on Studio under both the canon and the delivery trial (`v04/studio-run/canon-findings.md` on its branch, section "Stories delivered alone"). I rebuilt it on the standard project before changing anything: a new screen becomes a further parent of the application container, and the passing test of a product requirement no longer counts, although the requirement, the code and the test are what they were.

The cause is the rule that D58 kept for a pass: it follows the whole basis of the submission that showed it. The container stands in the basis of every submission, so any change to it ends every pass.

The trial gives a pass what D58 gave a failure. It rests on what its item says and on what was run. 392 of 395 cases hold, and the three others state the wide rule.

## 2. The states

`python3 -B v04/archive/2026-12-25-d59-test-evidence-trial.py states {canon} {trial}`. One project per row: a requirement, an acceptance criterion that depends on an invariant, the invariant, each with a passing test in one accepted submission. Then one change. Does the test evidence of the three still count?

| Change | Canon of D59: requirement, criterion, invariant | Trial |
|---|---|---|
| None | yes, yes, yes | yes, yes, yes |
| A new screen becomes a parent of the container | no, no, no | yes, yes, yes |
| The story above the criterion changes meaning | no, no, no | yes, yes, yes |
| The invariant the criterion depends on changes meaning | no, no, no | yes, no, no |
| The term the requirement uses changes meaning | no, no, no | no, yes, yes |
| The requirement changes meaning | no, no, no | no, yes, yes |

Changes of code do not show in such a table, under either text: a submission that changes code a test runs is refused unless it runs that test again (I7 `submission_findings`), so accepted work never leaves the evidence ended.

## 3. The rule

As the methodology would say it (M2, in place of the paragraph of D58):

> A test's outcome, passing or failing, rests on what its item says and on what was run. An item says what it says together with the items it depends on and the terms these use. A test runs its own file, the code it exercises and the code within the basis of the components that own that code. A passing outcome counts until one of these changes. A failing outcome counts against accepted code where its submission changed none of what was run, and stays decisive until its item changes meaning or accepted work changes what was run.

In the engine I7 `applicable` goes. `says` and `shown` are new, nine lines, and `linked` walks the accepted work in order as `failures` does (the script's one pair, 856 bytes more). `shown` reads what the item said from the check of the submission itself, which lists every live item as it then stood, the way D58 reads it for a failure. So a passing run counts for the items its test names, whoever delivered it and whatever that delivery governed.

What an item says leaves out its parents on purpose. A criterion states its own behaviour. When its story changes, the criterion is reviewed again (D59), and it either stands as written, in which case its test still shows what it showed, or it is revised, and then its evidence ends. A dependency is different: a criterion speaks of the invariant by reference, so a change of the invariant changes what the criterion says without touching its text. A term works the same way.

## 4. Why it loses nothing

The old rule compared the whole basis. Everything the trial compares is part of that basis wherever the canon gives evidence at all: the item, its dependencies and their terms stand in it, and the code a test reaches is owned by components that I7 `impact` puts among the roots of every submission that lists the test. So the trial ends a pass in a subset of the situations in which the canon ends it. What it no longer ends on:

| The canon also ended a pass when | Why the pass still shows what it showed |
|---|---|
| A parent or a further ancestor of the item changed meaning | The item's own statement is unchanged, and its review runs again |
| Another item of the same submission changed | A test is tagged with the items it verifies. The other item's own evidence ends |
| A system-design item in the basis changed | The code is the same. The design item's review runs again, and its own system requirements have their own tests |
| Code changed that the test does not run | D58's argument for a failure, unchanged |

One situation goes the other way. The canon compares then and now, so a change that is later undone brings the old pass back. The trial follows the history, and a pass that accepted work has reached is gone for good.

## 5. What it does to story-by-story delivery

The delivery trial changes three things at once: what a story's handoff governs and answers for, which accepted tests a delivery must run again, and where evidence comes from ("a delivery that answered for the item"). The last two exist because evidence was too wide to survive a delivery next door. With this rule they should not be needed:

- A delivery must already cover every EARS item in its scope by a test it lists or by evidence that still counts on the code as it would stand. Under the trial the evidence that stops counting is exactly that of the tests whose reach the delivery changes. So "run again every accepted test that runs on the code you change" follows from the canon's own completion rule.
- Evidence needs no owner. A passing run counts for the items its test names, whoever delivered it.
- Of the simulated run's three costs, the first is gone (section 2, second row). The second, an old test run again for a new meaning, is build item 54 and stays as Ilya ruled on 19 December. The third, a story blocked by the stale test of a requirement it does not govern, has to be built again on the new text.

What is left of the delivery trial is its first part: a story's handoff governs the story alone and answers for what realizes it and what that depends on. I have not written that text. It is the next step if this rule is taken.

## 6. Runs and limits

| Point | State |
|---|---|
| Cases | 392 of 395 on the trial text. Failing: case 1 ("a meaning change invalidates the other test in the same accepted submission"), 52/R1 (it calls `applicable` by name) and the D54 case on a criterion and an invariant that stand in no basis of each other. All three state the wide rule |
| States | Section 2, six rows on both texts |
| Decision records | A new accepted record about the item no longer ends a pass. A record explains, and what binds future work is restated as an item (M4 Binding decisions), so it changes neither what the item says nor what was run. The M2 table's row on records would then speak of reviews alone. No case states the old behaviour for a pass |
| A failure | Unchanged. It could use `shown` for "its item changes meaning", which would add dependencies and terms. Not done |
| Undeclared dependencies | A test that runs code its exercised components do not declare a dependency on keeps its evidence when that code changes. The same limit as D58 |
| Not run | Named edits, sweeps, the Studio dry run, another model. A trial, not a canon text |
