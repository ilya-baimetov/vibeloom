# D56: what the first end-to-end run found, and what changed

2026-12-25. Author: Claude (Fable 5.2), ideation thread. No other model reviewed this text.

## 1. What came in

Two threads executed the canon of D55 (commit 48cc4c4) on the same day.

| Source | What it did | What it reported |
|---|---|---|
| Studio simulation | Ran the canon end to end on a stand-in project with stand-in models: generations, reviews, deliveries, changes | Sixteen points about the text (`v04/studio-run/canon-findings.md` on its branch). The models were stand-ins, so the points are about the rules, and say nothing of how well models follow them |
| Checks of D55 | 21 cases, named edits, sweeps, three further simulation runs | No defect in the lines D55 wrote. Six findings in neighbouring rules ([D55 note](2026-12-25-d55-order-and-dependencies.md), section 11). The sweep counts recorded for D54 are void: a time limit in the harness counted surviving edits as caught |

Every defect below was rebuilt here as a runnable probe before it was changed. Five were confirmed as reported and three more of the same kind turned up.

## 2. Choices for Ilya

None of these is applied. Each changes who approves what, or what one delivery must prove, so each is his. The run is the evidence in every row.

| # | Question | Today | Recommended | Why | Cost |
|---|---|---|---|---|---|
| 1 | Who accepts a new item in a tier a human owns? | Only the first items of a tier wait for a direct accept. Whatever is derived below them later takes force under the parent's accept and one agreeing review. In the run, 21 of 34 items in human-owned tiers took force with no decision on them (row 9) | Every new item in a human-owned tier waits for one direct accept. A rewrite of an item already accepted keeps riding on the upstream accept | His ruling (register P-row 20) says the first generation of each contract tier needs a direct accept. The engine reads that per tier, and a tier is built level by level, so only its top level is ever first. The rule also drops a concept: `first_generation` becomes "the revision has no base" | One batch accept per level of each tier, in place of none |
| 2 | What must one story's delivery prove, and what may it touch? | Its completion criteria are every EARS item of its slice, so the requirements above its epic. A file it changes makes it answer for every item a test on that file names, and it is refused unless its handoff holds them all (rows 2, 3). A plan with no code is refused on coverage (row 10). One story may write the whole back end through the dependencies among components (checks, point 2) | A handoff proves the EARS items it governs, what descends from them and the items those depend on. Items above are read, not proven. A delivery must govern an item to add, change or remove its tests or links, and must keep every other accepted test its changes reach passing unchanged. A plan change is judged on the plan alone. The write scope stays as it is and is said in the text | "vertical slicing to reduce context size is very important" (Ilya, 10:52Z). Today a handoff for one story asks for the tests of every requirement of its epic, and packs grow with the code base | The largest change of the five: I7 `criteria`, `scope` and the handoff rows of M7. An earlier attempt at narrowing failed review and was reverted (D45). It needs its own cases and a rerun of the simulation before it lands |
| 3 | When does a human's rewording take force? | At once. Its review comes after, so the engine cannot know the meaning is unchanged and treats it as a change of meaning: 27 of 32 items were reopened. With the review first, none was (row 5) | A directly accepted revision that keeps the structure waits for its review, one round, and then takes force as editorial or as a change of meaning | M5 promises that a rewording is cheap once its meaning is confirmed. Nothing lets a human get that confirmation first | A human's edit of wording takes effect one review later |
| 4 | How is an item parked that this release does not serve? | It asks for its realization without end. Removing a child by hand brings the request back (rows 6, 8). The run kept a list of its own outside the canon | A stated reason why an item is not realized yet stands in for its realization, as a stated reason stands in for the tests of an untestable item. The review judges the reason | He plans a full intent, a fairly complete product tier and a story map built out step by step (08:03Z). That plan leaves most product items without an epic for a long time. Open since D53 as "release slices" | One optional field and one clause in I7 `realization` |
| 5 | Under which accept does the rewrite of a dependent take force after a model change? (open since D55) | An agent's rewrite of a story, criterion or screen is a proposal and waits for a direct accept in every mode | It rides on the accept of the model change, once an independent review agrees, as a re-derived child does | Same rule for everything whose basis a human-approved change has moved. The checks found that half of it exists: a derivation from the story already rewrites its criterion under the story's accept, and no pass asks for one | I9 `cascade` and `owes`, I8 `admissible` |

Questions 1 and 5 turned out to be one rule, and behind them stands a gap older than both. Section 8 has it. Order if all five are taken: 1 with 5, then 3, 4, and 2 last.

## 3. What was fixed

Five defects. In each the engine did something the methodology did not intend, and the fix is narrow.

| # | Row | What the run showed | Rule now | Where | Cases |
|---|---|---|---|---|---|
| 1 | 15, build item 21 | One generation revised a container and its component after their requirement changed meaning. The container took force, and the component then lost the upstream accept, because the generation's own slice now held the container's new revision. One more direct accept for each such pair | What a generation itself wrote does not end its upstream accept. The slice and the sources are compared as they stood before its own revisions took force. A change by anyone else still ends it, and so does a later change of meaning of the sibling | M2 Slice, M6; I9 `unwritten`, `cascade` | `case_own_revisions_keep_the_upstream_accept`, `case_a_revised_pair_takes_force_under_one_accept` |
| 2 | 14 | A dispute on a pending downward design revision offered `accept` and took it. The revision turned held, and a second entry asked for a rejection or an edit | That dispute offers rejection and deferral. M6 already said that no accept lifts this hold. Every other dispute keeps its accept | M6 Held conditions; I9 `raise_entry` | `case_a_dissented_design_derivation_offers_no_accept` |
| 3 | 1, and three found here | With a limit of one round, six gaps in a row were answered and none reached a human: each answer changed the review's inputs and the count began again. Separately, a request that had just been answered was issued again at once, while its answer awaited a decision. Seen for a gap, for a story without a criterion and for a blocked epic | The count goes on through answers. It starts again on gap-free agreement, on a human decision and on dissent over changed inputs. With a limit of three, three gaps are answered and the fourth goes to a human. A pending revision of an item stands in for a repair the item owes, and a pending derivation of the right kind for a realization. When that answer is rejected, the same pass asks again | M2 Request, M4 `reconciled`, M5 Model rounds; I8 `generate`, `match_answers`; I9 `sync_rounds`, `pending_below`, `owes`, `continue_work`, `reconcile_pass` | `case_three_answered_gaps_then_a_human`, `case_an_answer_in_draft_stands_in_for_its_request`, `case_a_removal_in_draft_answers_no_gap`, `case_a_draft_alone_keeps_the_pass_whole` |
| 4 | 16 | An epic of four requirements lost one. The epic was blocked on the missing parent, a blocked child counted for nothing, and the three requirements that stayed asked for a second epic | A relation to a removed item leaves the child its place under the parents that stay and calls for the child's own repair. Any other violation still voids the place | M3 Kinds; I7 `realization` | `case_a_removed_parent_leaves_the_others_covered`, `case_only_a_lost_relation_leaves_a_child_its_place` |
| 5 | Checks of D55, finding 4 | An imported story whose domain candidate was turned down counted as ready. Another item written under the same ID released it, whatever it meant | An import candidate is held to the exact revisions of its parents and of the earlier-tier items it depends on. Candidates of its own tier may still depend on each other | M6 Held conditions, M8 Import; I9 `import_ready` | `case_an_imported_story_waits_for_the_model_it_depends_on` (restated), `case_imported_components_may_depend_on_each_other` |

Text only, for row 13: an accepted decision record about an item settles the point it decides (M4 review criteria), and a ruling binds the one review it cites while such a record carries its point to later reviews (M5 Conflict with code). The mechanism was there: a human's record about an item stands in the basis of its reviews. No sentence told the reviewer or the human.

Three corrections to my own first form of fix 3, found on a second look and before any commit: it made the closing rule of the pass empty for every pending revision, it let any draft below an item stand in for any realization, and it counted a pending removal as an answer. One further rule was written and taken out again: the pass already comes back to the parent of a rejected answer, because it reads the graph of each revision that was pending at its start.

Not fixed, of the same kind: a child that carries a second violation besides the lost relation still leaves its parent asking. Only the removal of a container does this to a current item.

## 4. Points that stand

| Row | Point | Why it stands |
|---|---|---|
| 4 | One derivation for each changed parent: a screen of three changed stories is written three times | Each derivation carries the accept of its first root, and every item it writes must keep that root as a parent (row 12 is the same rule). Letting one derivation answer for all its roots needs an accept per item written. A candidate for v05 |
| 6 | Removing the only child of an intent item brings a request for a new one | Upstream wins. It becomes question 4 |
| 7 | An emptied test passes at submission | Known since D52. The mutation runner family is the answer, at the build |
| 11 | No check names a story without a screen | UX is optional for a story by the kinds table |
| Smaller | Traces differ between processes | The harness iterates over sets. The text says canonical order |
| Smaller | A finding becomes a reason through its printed form | Build item: fix the printed form |
| Smaller | One revision can have an open approval and an open dispute | M6 already says the accept through the dispute also upholds the revision |
| Smaller | A gap names no tier | The agent that answers chooses it. Unchanged |

## 5. Whether a project settles

Corrected on 25 December, after the simulation was rerun on this text. The first form of this section said that one accepted delivery ended 11 to 40 reviews and that the baseline never settled, and called that the main risk to the method in practice. Both figures were the simulation thread's own errors, which it has withdrawn (its findings file, row 13). The conclusion went with them. I had built it on one number that nobody had checked.

The frame stands. Each review that runs again has some chance p of raising a new dissent or gap. Each answer to one changes inputs and so ends k other reviews. The work dies out only while p times k stays below one.

What the rerun measured, on a project of 35 items with stand-in reviewers that decide afresh whenever anything they read has changed (8% dissents, 1 to 16% gaps, four seeds for each pair of rates, the same seeds in every row):

| Measure | Result |
|---|---|
| Baselines that settle | 23 of 24 on this text, after at most four more human decisions. 8 of 9 finished runs on D55, so the repairs of section 3 are not the cause |
| Reviews ended by the first delivery | 13 of 35 |
| Reviews ended by a later delivery | 2 to 15 where gaps were answered by revising a child, 19 to 26 where they were answered by adding one |
| Reviews ended by one answer to a gap on a requirement | The whole project: 40 reviews ended or needed anew. Answers lower in the graph cost 1 to 28 |
| The four repairs the run can exercise (rows 1, 14, 15, 16) | All work. The change of the plan that cost two extra decisions costs one |

So at this size the project settles, and k is set first by how far a change of the contract reaches below one requirement, and only second by the files a delivery touches.

| Factor | What sets it today | Lever |
|---|---|---|
| k, reviews ended by one change of the contract | A review's context takes each child of the item with that child's whole basis, so a change below an item ends the reviews above it | Take the child as itself. Tried on top of the row below: 6 of 367 cases state today's rule, one of them an earlier explicit decision. Not applied |
| | A system requirement under a contract item pulls in whatever else it hangs from, so a design change ends contract reviews (checks of D55, finding 3) | Take the child requirement as itself. Tried: 366 of 367 cases hold, and the one that fails states the leak. Not applied |
| | D55's covered children: a changed rule ends 15 to 18 reviews where exact dependencies end 1 to 5 | The price of catching the items a model change makes wrong. Known when chosen |
| k, reviews ended by one delivery | A review holds the fingerprints of every file its item owns or links to, so one delivery ends the review of every item with a test in a file it touched | Fingerprint the linked elements and not the files. At the build |
| p, the chance a rerun review raises something | A review starts from nothing each time and does not see the last one | When only evidence inputs changed, renew the review on the Evidence criterion alone and let the earlier judgment stand on the others. A proposal, not run |
| | A human's ruling binds one review, and the next reviewer does not know of it | Decision records, said in the text now |

Limits that matter more than the result: the project is small and hangs on one epic, the rates are invented, and a contract with more below one requirement has more to review again after each answer. That such a contract still settles is not shown.

My reading now: no rule needs to change on this evidence. The two trial narrowings are worth measuring with the simulation's settling script, which takes about two minutes for a text, and the question deserves one run on a contract several times this size before the build relies on it.

## 6. The checks' findings on D55

Numbered as in section 11 of the [D55 note](2026-12-25-d55-order-and-dependencies.md).

| Finding | Judgment |
|---|---|
| 1. A derivation from the story rewrites its criterion under the story's accept. No pass asks for one after a model change | Accepted. It narrows question 5: the approval path exists for children, and what is missing is the request and the same path for a dependent |
| 2. The write scope follows the dependencies among components | Accepted as a fact. It is what lets one story be delivered through every layer. It belongs to question 2: keep the reach, say it, and narrow what must be proven and read |
| 3. A system requirement on a component and a domain item brings the component's design into the bases of the stories | A leak from design into the contract. Section 5 |
| 4. An imported story whose domain candidate was turned down counts as ready | Fixed here, fix 5 |
| 5. A decision record on a covered child ends the review of the child, its aggregate and the dependents | As the text says. A cost to know |
| 6. The interface half of `exposed` changes only the pack | No defect, as the checks say |
| Beside the table: with half of the fine links left out, D55 and exact dependencies lose the same number of direct catches | Accepted. "Least hurt" was too strong, and the D55 note now says so |

## 7. Runs and limits

| Check | Result |
|---|---|
| Cases | 367 of 367 behave as stated: the 358 of the checks, less the one that stated build item 21 as a known defect, plus 10 new. One earlier case is restated for fix 5. No listed defect remains |
| Named edits for the changed lines | 21, each fails a case. Four older ones that aimed at rewritten lines are aimed again or still find their line |
| Probes | Seven, each run before and after on the same text: the defect shows before and is gone after |
| Sweeps, harness self-check, the other 303 named edits | Not run on this text. Asked of the checks thread. `unwritten` and `pending_below` are added to the swept functions |
| The two trials of section 5 | `2026-12-25-d56-trials.py` writes both trial texts from the implementation. Cases only: what each does to the number of reviews ended per change is not measured yet |
| Rerun of the simulation on this text (by its own thread) | Its twelve events end as the method describes, and the four repairs it can exercise work. The settling figures of section 5 are its measurements, not rerun here |
| Review by another model | None |

- The run used stand-in models. The frequencies in section 5 are the stand-ins' and measure no real reviewer.
- The first form of section 5 rested on two figures that the simulation thread withdrew. The lesson is mine as well: a figure from another thread is a claim until its script has been read or rerun.
- Rows 2, 3, 10 and 13 were read from the engine text and from the cases that pin them, not rebuilt as probes.
- Fix 2 removes an option that could not work. Whether a human's accept should be able to uphold a downward design revision against dissent, with the human's reason as its justification, is a separate question and is not asked here.

## 8. When an upstream accept covers an agent's revision

Written after the card went out, while the first option was being prepared. It changes what questions 1 and 5 are about.

**The ruling.** D28 (Ilya, in the register): downward re-derived contract items are auto-accepted when "(a) the upstream change was human-approved", (b) an independent reviewer model agrees and (c) no current executable evidence contradicts them. "Ilya's approval of the upstream edit covers its derived changes." Row 20 of the proposals he ruled on added that the first generation of each contract tier needs a direct accept.

**What the engine checks.** That the item a derivation started from is accepted, which every current item is. It does not check that an upstream change exists which the revision follows. And it decides by the name of the task: a derivation may take the accept of its first root, while a repair or a reviewed alternative never may.

**What that does.** [`2026-12-25-d56-authority-probe.py`](2026-12-25-d56-authority-probe.py) builds eleven situations on the standard project, lets a review agree with what the agent wrote and runs the real pass. Mode `pm` unless said.

| Situation | Canon today | Trial rule |
|---|---|---|
| A new story under an accepted epic | Takes force. No human decides (row 9 of the run) | Waits for a direct accept |
| The same in mode `vibe` | Takes force | Takes force |
| A requirement changes its meaning. Its epic is rewritten and a second epic is new | Both take force | The rewrite takes force under the accept of the change. The new epic waits |
| Nothing changed upstream. An agent derives a story again from its epic, with another meaning | **Takes force under the epic's old accept.** A human-owned story changes its meaning on one model's word and another's agreement | Waits for a direct accept |
| An invariant changes its meaning. A repair rewrites the criterion that depends on it | Waits for a direct accept | Takes force under the accept of the invariant's change |
| The same rewrite, sent as a derivation from the story | Takes force, under the accept the story got before the rule changed | Takes force under the accept of the invariant's change |
| The same repair, after a fresh review agreed with the criterion against the new rule | Waits | Waits: the change was met and nothing calls for a rewrite |
| The invariant is only reworded. An agent rewrites the criterion | Waits | Waits |
| An epic of two requirements loses one. A repair drops the lost parent | Waits | Takes force under the accept of the removal |
| A requirement is removed. A derivation removes the bounded context that hung from it alone | Waits, against M6. A defect: section below | Takes force under the accept of the removal |
| The invariant change as the pass runs it: the review dissents, the round offers an alternative, a review agrees with it | The human gets a dispute entry and a proposal entry | The alternative takes force and the dispute closes. The dispute entry was open in between |

Row 4 is the gap. It is not what D28 says, and in it the contract is no longer human-approved. The simulated run reports nothing of the kind: an agent that only answers requests never rewrites an item unasked. Nothing in the canon keeps an agent to that.

**The trial rule**, as the methodology would say it (M6 Approval paths, three rows in place of the two on downward derivation and the one on agent proposals):

| An agent's revision | Becomes current through |
|---|---|
| A new item in a tier human-owned at promotion | A direct accept |
| A new item derived in any other tier | A direct accept, or the accept of the parent it was derived from |
| A rewrite or a removal | A direct accept, or the accept of a change directly upstream of the item that no agreeing review of the replaced revision has met |

Directly upstream means what the item relates to, what binds it and what its dependencies cover. An upward proposal and an import candidate take a direct accept, as now, and so does every rewrite that nothing upstream called for. The conditions on review, evidence and unchanged inputs stay. In the engine this is `sources`, fourteen lines in place of the four of `first_generation`, a head of `cascade` of four lines for seven, and two lines of `generate` (the `authority.md` trial of [`2026-12-25-d56-trials.py`](2026-12-25-d56-trials.py)).

Put shortly: a human decides each birth in the tiers they own, the consequences of what a human accepted take force when a second model agrees, and everything else an agent writes is a proposal.

**What it costs and what is open.**

| Point | State |
|---|---|
| Cases | 322 of 367 hold on the trial. The 45 that fail state today's rule, most of them by letting a new intent item take an upstream accept. Restating them is mechanical and not done |
| A new item that follows an approved change | The trial asks for a direct accept in an owned tier. D28's letter would cover it. Stricter than the ruling in this one place, and simpler: no first generation to define. Ilya's to choose |
| The dispute entry | It stays open while the alternative is written and reviewed. Holding it back until the limit is a further change, not in the trial |
| Sweeps, named edits, another model | None. A trial, not a canon text |

**A defect found on the way, not yet fixed.** A derivation from a removed item that removes its orphaned child should take the accept of the removal (M6: "or removes its item"). It never does: `generate` records the revision's sources on the graph with its roots, and `cascade` compares them on the graph without, so a removed root is missing on one side. Comparing on the same graph is one line (the `orphan-removal.md` trial): the probe's row then takes force, and 367 of 367 cases hold. I have left the canon as it is until the ruling, since the same function changes if the trial rule is taken, and the sweeps of the checks thread are running on the present text.

