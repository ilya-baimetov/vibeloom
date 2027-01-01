# D57 trial: a story is delivered alone (2026-12-25)

Not applied. A choice for Ilya. My recommendation is to take it once the checks thread has swept it, with the costs of section 6 and the case against it in section 9 in view.

![Thirteen stories delivered one after another: what each delivery answers for, reads and leaves proven](2026-12-25-d57-story-delivery.svg)

## 1. Answer

Today, what a story's delivery must govern and answer for depends on how the code is laid out. Measured on the test project of D55 with five system requirements: 121 items, 52 of them testable statements, 13 stories delivered one after another.

| Rule and code layout | A story's handoff governs | It answers for | It reads, of 121 items | Statements proven after 13 stories, of 52 | What keeps the earlier stories proven |
|---|---|---|---|---|---|
| Today, stories change the same files (one code file per component) | 6 rising to 27 | 19 rising to 49 | 64 rising to 109 | 49 | The handoff of each story also governs the criteria of the stories before it |
| Today, a file per story | 6 falling to 2 | 15 to 19 | 52 to 64 | 17 | Nothing. Each delivery ends the evidence of the stories before it |
| Today, a file per story, and every test run again after each delivery | The same | The same | The same | 49 | One direct submission after each delivery. It is refused after the first two and accepted after the other eleven |
| Trial, either layout | 1 | 1 to 7 | 45 to 57 | 37. The other 15 are the product and system requirements, one UX constraint and one rule that no story depends on | The delivery itself: it runs again every accepted test on the code it changes |

In every row of today the first story writes 19 tests. Five are its own. The other 14 are seven product requirements, four system requirements and three rules of the model, written before there is a product to test.

In the trial a delivery has two duties, and they are kept apart:

- **It proves.** Every testable statement among what its handoff governs, what realizes that and what those depend on is covered: by a test in the delivery, new or run again, or by evidence that stands. Nothing above the governing items is asked for.
- **It keeps.** Every accepted test that runs on the code it changes runs again and passes, with its test file unchanged. No governing is needed for that.

Evidence for a statement comes only from a delivery that answered for it, and stands until the meaning of something that delivery rested on changes. A later change of the code does not end it, because that change had to run the test again to be accepted.

What the trial gives:

1. **A story is the unit of delivery, whatever the code looks like.** Its handoff governs the story and nothing else. Today that holds only where no two stories change one file.
2. **A requirement is proven when it is delivered.** A delivery that governs it proves it together with everything that realizes it. Until then it shows `unverified`.
3. **Evidence that says whose it is.** A changed story ends the evidence of that story: 4 statements on average. Today, with the reruns, a changed story ends 31 or more of 49 in the sample of section 4, because all evidence hangs on the last rerun and the last delivery.

What it does not give is a much smaller handoff. Against the layout that keeps today's handoff small, a story's pack falls by a tenth (52 to 64 items become 45 to 57). Against the layout in which today's rule keeps its evidence, it falls by two fifths (84 items on average become 50). Two thirds of what is left is the system design and the language, which a handoff reads whole (section 5).

## 2. What today's rule does, built on the canon

Two stories on the standard project of the harness, sharing one component and one code file (`two` mode of the measuring script):

| Step | Today | Trial |
|---|---|---|
| Handoff of story one, governed by the story alone | Criteria: the requirement above. Its own criterion is none | Criteria: its own criterion |
| Story one delivered with a test of its own criterion | Refused: the handoff is stale and the requirement has no test. Accepted once the criterion governs too and the requirement is tested | Accepted |
| Story two changes the same file and lists no test of story one | Refused | Refused: story one's test was not run |
| Story two runs story one's test again | Refused: the handoff must also govern story one's criterion | Accepted |
| Story two's criterion then changes its meaning | The evidence of both stories ends | The evidence of story two ends |
| Story two breaks story one's test | Refused | Refused |
| Story two rewrites story one's test file | Refused | Refused: it must answer for an item to change its tests |
| A plan that cites both stories, with no code | Refused: the requirement has no test | Accepted |
| A direct fix by the developer, code and no test, where no accepted test runs on the code | Refused: the requirement has no test | Accepted. The statements stay `unverified` |
| The requirement above both stories | Proven with story one | Proven by a delivery that governs it, once everything that realizes it is proven |
| A handoff drawn before another delivery lands on the same component | Stale | Stale |

The cause is in I7 `scope`: `need` is every EARS item in the basis of what the submission touches, so it climbs to the top of the graph from any component. And I7 `applicable` compares the fingerprints of all code a delivery rested on, so any later change in a shared component ends its evidence unless the later delivery lists the old tests again, which `scope` allows only for items its handoff holds.

## 3. The rule

| | Today | Trial |
|---|---|---|
| Completion criteria of a handoff | Every EARS item in its slice, which holds the basis of the governing items | The EARS items among the governing items, the items that realize them at any depth and the items those directly depend on |
| What a submission must cover | The criteria, and every EARS item in the basis of the code and tests it touches | Under a handoff: the criteria. As a direct fix: the EARS items its tests name |
| Tests of other items | Listed again only if the handoff holds their items | Every accepted test that runs on a changed component, or on a component that depends on one, runs again unchanged. It needs no governing |
| Changing an item's tests or its links from code | Inside the slice | Only for a completion criterion |
| Evidence of an item | Any accepted delivery that lists a passing test of it, while the items and the code that delivery rested on are unchanged | An accepted delivery that answered for it, while the meaning of the items that delivery rested on is unchanged |
| What a delivery rests on | Its slice and the basis of everything it touched | Its slice |
| Write scope, the currency of a handoff, what `run` checks of a test | As written | The same |

A story's criteria follow what the methodology calls its realization, plus EARS children. That is the story's acceptance criteria and the interactions that name it or one of them. A screen is shared between stories and is not a story's realization, so an interaction of another story on the same screen stays with that story. A rule of the model that a criterion depends on is a criterion of the delivery: the first story that relies on a rule supplies its test. A rule that is only covered, as a child of an aggregate the story depends on, is read.

A handoff governed by a requirement, an epic, a bounded context, a screen or a container proves everything below it. That is the delivery of a whole branch, and it is how the statements that no story owns get their evidence. On the test project the largest epic has 22 criteria, a bounded context its rules and the system requirement below one of them, a screen its interactions and its system requirement, a container the system requirements of its components. These criteria were computed for each kind. Only handoffs of stories and of requirements were delivered in a run.

### In the engine

Eighteen replacements, 1,160 bytes (84,407 to 85,567): the record of a submission, three new functions (`proves`, `wrote`, `kept`) and eleven changed ones (`generation_basis`, `pack_for`, `criteria`, `slice_current`, `generate`, `scope`, `run`, `submission_findings`, `applicable`, `linked`, `matches`). One field is new.

```pseudo
# I3: a submission records what it answered for
           basis?: snapshot, criteria[]?, valid_runs[]?, verdict?, follows?)

# I6
def proves(ids,g):
    def realizing(k):
        kinds = {x for part in parts(g[k]) for x in part}
        return [j.id for j in children(g[k],g) if j.kind in kinds or is_ears(j)]
    below = closure(set(ids) & g.keys(),realizing)
    return below | {d for k in below for d in g[k].depends_on if d in g}

# generation_basis: a handoff's slice holds what it proves
    if task == "handoff":
        ids |= proves(ids_of(roots),g)
# pack_for: and shows it
        around |= proves(ids_of(roots),g) | {k for d in touched for k in d.realizes if k in g}

# I7
def criteria(ids,g):
    return {k for k in proves(ids,g) if is_ears(g[k])}

def wrote(a,b):
    paths = changed(a,b)
    before,after = ({(z.source,z.path,z.target) for z in links(code)} for code in (a,b))
    return {z[2] for z in before ^ after} | {
        k for code in (a,b) for t in code.tests if t.artifact in paths for k in tags(t,"ears")}

def kept(a,b,g):
    paths = changed(a,b)
    hit = {c.id for p in paths for c in owners(p,g)}
    return [t for t in b.tests if t.artifact not in paths and (paths.intersection(t.exercises)
            or hit & basis({c.id for p in t.exercises for c in owners(p,g)},g))]

# scope
    mine = wrote(a,b) & g.keys()
    told = mine | {k for t in s.tests for k in tags(t,"ears") if k in g}
    need = set(h.criteria) if h else {k for k in told if is_ears(g[k])}
    ...
    if h:
        expected = h.slice.items
        shown = h.pack.near + h.pack.common + h.pack.targets
        allowed = need | {t.id for t in expected + shown if in_force([t]) and not is_ears(g[t.id])}
        if not slice_current(h,g,a) or not cited <= ids_of(expected) or not mine <= allowed:
            emit("graph","block","refresh",s)
    else:
        expected = slice(ids | cited,g,a).items
    ...
    return ids,need,capture(ids_of(expected),g,b)

# run
    for t in kept(a,b,g):
        if t not in s.tests:
            emit("run","block","not run",t)

# submission_findings
    ids,s.criteria,s.basis = scope(s,h,a,b,g,replan)
    need = s.criteria

# applicable: the code a delivery rested on is not compared
    if failure:
        b.records = s.basis.records
    else:
        b.code = s.basis.code

# linked
    return [t for s in work().values() if s.verdict == "accept" and i.id in s.criteria and applicable(s,g,a)
            ...
# I8 matches: a request for evidence is answered by a delivery that answered for the item
        return (t in v.basis.items and (not is_ears(i) or (t.id in v.criteria and covered(i,v.tests)))
```

`slice_current` and `generate` take the new `criteria`. The exact pairs are `DELIVERY` in `2026-12-25-d57-trials.py`.

### Methodology wording, as a draft

- **M7 Handoff obligations, Completion criteria.** "Every EARS item in the slice. Verification also covers requirements affected by the actual changes, including removed links" becomes "The EARS items among the governing items, the items that realize them and the items those depend on. The work also runs again every accepted test that runs on the code it changes, and changes the tests and links of its completion criteria alone."
- **M2 Slice.** Add: "A handoff's slice adds the items that realize its governing items and the items those depend on."
- **M4 `verified`.** Add: "Evidence for an item comes from a delivery that answered for it and stands while the meaning of that delivery's slice stands."
- **M7.** "A hot-fix answers for the EARS items its tests name."

### Why the three parts hang together

Proving and keeping are different acts with different costs. Proving needs a model: someone reads the statement and writes a test. Keeping needs a machine: the test exists and is run. Today's rule asks for both through one list, the completion criteria, so the list grows with everything already delivered, and the model reads all of it.

Keeping is regression test selection with the component as the unit: a test runs again when a component it exercises, or one that component depends on, changed. That is a safe selection in the sense of [Rothermel and Harrold](https://www.cs.purdue.edu/homes/xyzhang/fall07/Papers/p173-rothermel.pdf) as far as the declared dependencies between components are complete, and coarse on purpose, in line with the finding that coarse dependencies select tests well enough in practice ([Gligoric, Eloussi and Marinov](https://bibtex.github.io/ISSTA-2015-GligoricEM.html)). It is wider than today's rule, which follows the files a test names. A submission's verdict is mechanical, so a test that was run again and failed always refuses the submission.

Once a test can run again without its item being governed, evidence has to say whose it is. Otherwise a neighbour's delivery that merely ran an old test again would count as evidence for it, and a later change of that item's meaning would no longer end it, because the neighbour never rested on the item. And once evidence belongs to the delivery that answered for an item, it has to survive later changes of the code, or every delivery on a shared component would end it and nothing would take its place. So the three changes are one change: the criteria stop climbing, the tests of others run again ungoverned, and evidence is tied to the delivery that answered.

## 4. Measured

`stories` mode of the measuring script. One test file per item in every run. The harness plays the developer's tools, and each new test passes.

| Delivery | Today, one code file per component: governs, answers for, reads, proven after | Today, a file per story: governs, answers for, reads, proven after, proven after a rerun of every test | Trial: governs, answers for, reads, proven after |
|---|---|---|---|
| 1 | 6, 19, 64, 19 | 6, 19, 64, 19, refused | 1, 7, 57, 7 |
| 2 | 9, 25, 67, 25 | 5, 19, 59, 19, refused | 1, 6, 52, 13 |
| 3 | 11, 30, 71, 30 | 4, 18, 58, 18, 30 | 1, 4, 51, 17 |
| 4 | 12, 32, 75, 32 | 3, 16, 58, 16, 32 | 1, 2, 51, 19 |
| 5 | 13, 34, 77, 34 | 3, 16, 57, 16, 34 | 1, 3, 50, 21 |
| 6 | 14, 35, 79, 35 | 2, 16, 56, 16, 35 | 1, 2, 49, 22 |
| 7 | 16, 36, 83, 36 | 2, 15, 57, 15, 36 | 1, 2, 50, 23 |
| 8 | 17, 37, 85, 37 | 2, 15, 57, 15, 37 | 1, 1, 50, 24 |
| 9 | 20, 40, 92, 40 | 3, 17, 53, 17, 40 | 1, 3, 46, 27 |
| 10 | 20, 41, 93, 41 | 2, 15, 53, 15, 41 | 1, 1, 46, 28 |
| 11 | 21, 42, 95, 42 | 2, 15, 52, 15, 42 | 1, 2, 45, 29 |
| 12 | 25, 45, 105, 45 | 4, 16, 63, 16, 45 | 1, 4, 56, 33 |
| 13 | 27, 49, 109, 49 | 4, 17, 55, 17, 49 | 1, 4, 48, 37 |
| Sum of what is read | 1,095 | 742 | 651 |

**The trial is indifferent to the code layout.** Both layouts give the same figure in every column and the same reach below. Today's rule follows the files a test names, so its cost depends on how the code is split.

**The rerun under today's rule.** With a file per story, one direct submission that changes no file and runs every accepted test again was tried after each delivery. After the first two it is refused: a rule of the model and a system requirement, then the system requirement alone, have no test yet, and a direct submission must cover everything above what its tests touch. After each of the other eleven it is accepted, ends no review and brings all evidence back. So today's rule can keep its evidence without growing handoffs, where every story has files of its own.

**After the stories.** Today, with one code file per component or with the rerun: 3 statements are without evidence (a rule no story depends on, the non-functional requirement, the UX constraint). Today with a file per story and no rerun: 35. Trial: 15, namely the eight product requirements, the five system requirements, the UX constraint and the same rule.

**Closing them in the trial**, two ways, both run:

| Way | Deliveries | Tests written | Each answers for | Each reads | Result |
|---|---|---|---|---|---|
| A handoff per functional product requirement, then one direct submission for the rest | 7 and 1 | 9 and 6 | 5 to 23. The direct one names every test, 52 | 50 to 84 items. None for the direct one | 52 of 52 |
| One direct submission by the developer | 1 | 15 | It names every test, 52 | No pack | 52 of 52 |

Today the closing is one handoff for the non-functional requirement and one direct submission with two new tests.

**The whole build.**

| | Item readings in story handoffs | In closing handoffs | All | Handoffs | Reviews the deliveries end |
|---|---|---|---|---|---|
| Today, one code file per component | 1,095 | 45 | 1,140 | 14 | 98 |
| Today, a file per story | 742 | 45 | 787 | 14 | 98 |
| Trial, requirements closed by handoffs | 651 | 451 | 1,102 | 20 | 106 |
| Trial, requirements closed by one direct submission | 651 | 0 | 651 | 13 | 99 |

So the trial does not make the whole build read less when each requirement is closed by a handoff of its own. It moves the wide reading from every story to the seven deliveries whose job it is, and it writes the requirement tests when there is a product to test. Tests written are 52 in every run. Over the thirteen stories the deliveries end 92 reviews today and 79 in the trial, and the difference is the first delivery: 24 against 11.

**How far a change ends evidence.** Each of the 121 items changed in turn, and the other statements counted whose evidence ends.

| State | Proven | Mean | A changed story-map item | UX item | Domain item | System-design item | Product item | Intent item |
|---|---|---|---|---|---|---|---|---|
| Trial, after the stories | 37 | 16.4 | 4.2 | 4.1 | 17.5 | 27.1 | 32.4 | 37.0 |
| Trial, at the end, requirements closed by handoffs | 52 | 27.4 | 12.9 | 12.8 | 28.6 | 40.0 | 45.2 | 52.0 |
| Trial, at the end, closed by one direct submission | 52 | 31.3 | 19.2 | 19.1 | 32.5 | 41.9 | 46.4 | 52.0 |

The same count under today's rule with a file per story and the reruns was made on a sample, every tenth item in order, because a full count takes over half an hour there. The trial's figures for the same thirteen items are from its full count.

| Tier of the changed item | Sampled items | Today with the reruns: evidence ended, of 49 proven | Trial after the stories: evidence ended, of 37 proven |
|---|---|---|---|
| Intent | 1 | 49 | 37 |
| Product | 1 | 48 | 37 |
| Domain | 3 | 49, 32, 48 | 37, 7, 36 |
| System design | 2 | 49, 49 | 37, 8 |
| Story map | 4 | 31, 31, 32, 49 | 5, 1, 5, 8 |
| UX | 2 | 31, 0 | 2, 0 |
| Mean of the thirteen | | 38.3 | 16.9 |

Under today's rule the evidence hangs on two submissions: the last rerun, which rests on everything a test touches, and the last delivery. By the text, a change of any item that something rests on ends what the rerun gave, and that leaves the 17 statements the last delivery listed. A change inside the last delivery's slice ends all 49. The sample shows these two values, less one where the changed item is itself a statement, and nothing between. The item that ends nothing is the UX constraint, which nothing rests on in either text.

In the trial after the stories, a change in a story ends the evidence of that story (median 4, and most 20, for the largest epic). A change in the system design, the product tier or the language still ends nearly all of it, because every story's delivery rests on its whole slice, and every slice holds the back end and the language. What a wide submission proves is as fragile as today: the 15 statements closed by one direct submission fall with almost any change, since that submission rests on everything its tests touch. Renewing evidence takes a direct submission that runs the tests again, and no model, on either text.

## 5. What a story's handoff still reads

| Part of the first story's pack | Today | Trial |
|---|---|---|
| Targets: the governing items and the system-design items below them | 7 | 2 |
| Near items | 21 | 19 |
| Common items: constraints, terms, bounded contexts, the non-functional requirement and every system-design item | 37 | 37 |
| All, without doubles | 64 | 57 |

Two thirds of the pack are the common items, the same for every story. A variant of the trial that shows a handoff only the system-design items of its slice was run: 55 items instead of 57, because a story's slice already holds almost the whole system design. The slice follows every dependency between components to its end: the story's screen, its interface component, the API, the three back-end components, and the parents of each.

A count on the graph alone, with no engine change (`tight` mode): if a story's handoff stopped one step out, it would read 26 to 41 items, median 34. With the components it has to write among its targets, 36 to 50, median 44. The trial's packs are 45 to 57, median 50.

So on this project a rule that narrows the slice would save a tenth to a third of a story's pack, and it would have to narrow the write scope with it, since what may be written has to be shown. That narrowing was tried once without runnable cases and failed its review (D45, reverted in `43167ed`). I do not propose it now. The floor of a story's pack is the system design and the language, and on a real project those grow far slower than the contract.

## 6. What it costs

| Cost | Where it bites | Held by |
|---|---|---|
| The product requirements above the stories stay `unverified` until a delivery governs them | A project that never closes them shows them `unverified` for good | The status, and the evidence request that stays open for each |
| No story answers for a system requirement | Stories alone leave the five of this project `unverified`, where today the first story on a component has to test them | Each is a criterion of a delivery that governs its component, its container or its other parent, which here is a rule or an aggregate of the model, a screen or a product requirement. Letting a story answer for the system requirements of the components it reaches was not built: it would give a story criteria it does not own |
| A direct fix with code and no test, where no accepted test runs on the code, is accepted | Code can land that proves nothing | The statements it should serve stay `unverified`. One more line could refuse it. That line is not built |
| A handoff governed by a system-design item alone has only the system requirements below it as criteria | "Deliver this component" no longer asks for the product requirement above it | Govern the contract item. Design items carry the write scope, contract items the criteria |
| A delivery no longer rests on items that its changed signatures realize outside its slice | A later change of such an item does not end that delivery's evidence. This changes a ruled case (R2, `case_unseen_parent_of_a_realized_item`) | The item's own review, which reads the signatures |
| The functional product requirements leave a story's pack | The developer of a story is shown the epic and not the requirements above it | The reviews of the story and the epic, which were judged against them |
| Evidence stands or falls per delivery, not per item | One changed design item ends the evidence of every story delivered through it | One direct submission renews it |
| Deliveries on one component stay serial | A handoff is stale once another delivery lands in its write scope, as today | Not addressed. It is the next obstacle to stories built in parallel |
| Eleven cases to restate, new cases, sweeps | On taking it | The checks thread, not started |
| Three functions and a field, 1,160 bytes | The size of the canon | |

## 7. The eleven cases that fail

371 of 382 cases behave as stated on the trial text. Each of the eleven states today's rule:

| Cases | What they state | In the trial |
|---|---|---|
| `case_handoff_of_a_container`, `case_handoff_of_an_interface`, `case_handoff_keeps_every_criterion`, `case_handoff_criteria_at_every_tier` | A handoff's criteria hold the requirements above its governing items | They hold what is below |
| `case_a_handoff_holds_the_work_to_the_rules_its_governing_items_depend_on`, `case_a_handoff_reaches_the_model_through_its_governing_items` | A story's handoff has the requirement above as its criterion and not its own acceptance criterion | The reverse. The point of the first case stands: a rule that a criterion depends on is a criterion, a rule that is only covered is read |
| `case_handoff_carries_a_domain_invariant` | A rule that is a parent of a component in the slice is a criterion and is shown | It is neither, unless a governing item depends on it |
| `case_a_criterion_and_an_invariant_delivered_together_stand_together` | A delivery of a criterion and a rule together also tests the requirement above | It may not: a delivery changes the tests of its own criteria alone |
| `case_external_signature`, `case_unseen_parent_of_a_realized_item` | A submission rests on the items its signatures realize beyond the slice | It rests on its slice |
| `case_fixture_check` | A submission with no test is refused | A direct fix that names no test answers for nothing |

## 8. With the one-step reviews

The two trials change different functions and apply together in either order. `direct-review-and-story-delivery.md` holds both: 361 of 382 cases, the ten of the one and the eleven of the other.

They are the same idea at two places. A review rests on what its reviewer reads. A delivery answers for what its developer was asked to build. In both, what lies above is settled by its own review or its own delivery and is not judged again from below.

The idea has one more place, which is not built: a delivery could rest on what its developer was shown, the pack, and not on its whole slice. A changed product requirement would then end the evidence of a story only if the story itself was revised. I would look at it after these two are in.

## 9. My view, and the case against it

Take it, after its checks. Today's rule gives one list two jobs: the completion criteria say what a delivery must prove, and they also make sure that nothing already proven breaks. The first is the handoff's business and needs a model. The second is the test runner's and needs none. Joined, they make what a story governs depend on who else touched the file. Split, a story is a unit of delivery under any layout.

Vertical slicing has three parts in the method: what a review reads, what a delivery answers for, and what a delivery reads. The one-step reviews settle the first and this trial the second. The third has a floor in the system design and the language, about 37 of a story's 45 to 57 items here, and it falls only if a handoff reads the design one step out as well. I would try that again only with runnable cases, and only after these two.

Against it, the strongest first. Today's rule can be lived with unchanged: give every story files of its own, govern the story together with its criteria and interactions, write the requirement tests once at the first story, and let the developer's tool submit a rerun of every test after each delivery. That was run (section 4): the handoffs stay at 52 to 64 items, the evidence stays, and the whole build reads 787 items against the trial's 651 to 1,102. It costs fourteen tests written before there is a product, a rerun after every delivery that is refused until two further statements have tests, and a board on which a change of any item that something rests on turns 31 or more of the 49 proven statements `unverified` until the next rerun (the sample of section 4). And it holds only while no two stories change one file. Where they do, the handoff grows as in the first row of section 1, and the simulation thread's driver met exactly that: its handoffs govern 20 to 36 items. I do not think a method can ask for a file per story, so I do not take this way out. But it is a real one, and it needs no change to the canon.

Second: the measured gain in what a story reads is small against the better of today's layouts, a tenth. If context size were the only aim, the trial would not earn its 1,160 bytes there. It earns them by making the small handoff independent of the layout.

Third: today's rule has a gate that the trial gives up. Nothing is accepted while a requirement above it is untested, and no code lands without a test. I think the first is hollow, because the tests it forces are written before the product exists. The second is not hollow, and the trial replaces it by a status.

Fourth: every figure here is from one synthetic project whose stories all pass through one API component, with stand-ins for developer and tester. And the trial has not been swept: no named edits, no token or node edits, no restated cases.

## 10. Runs and limits

| What | Command | Result |
|---|---|---|
| Trial text | `python3 v04/archive/2026-12-25-d57-trials.py v04/vibeloom-implementation.md {out}` writes `story-delivery.md` and `direct-review-and-story-delivery.md` | 85,567 and 85,789 bytes against 84,407 |
| Cases | `python3 v04/archive/2026-12-25-d54-fixtures.py {out}/story-delivery.md` | 371 of 382, and 361 for both trials |
| Two stories | `TEXT={text} python3 -B v04/archive/2026-12-25-d57-story-delivery-measure.py two` | Section 2 |
| Thirteen stories | The same script with `stories {shared or own} {out.json} close`, and `rerun`, `reach`, `reach-end`, `sample` as wanted | Section 4. One to five minutes a run. A reach count takes one to eight minutes on the trial text and a quarter of an hour and more on the canon. With `sample` it takes every tenth item: 203 seconds on the canon with the reruns |
| One step out | The same script with `tight {out.json}` on the trial text | Section 5 |
| Results file and figure | The same script with `collect` and `figure` | `2026-12-25-d57-story-delivery-results.json`, `2026-12-25-d57-story-delivery.svg` |

Every run in the results file was made with the committed script.

Not run: named edits and sweeps of the new functions. A real model as developer or tester. Deliveries in parallel. Changed signatures, since the stories here declare none. A project of another size or shape. The full count of the reach under today's rule: with a file per story and the reruns it is the sample of thirteen items in section 4. With one code file per component the count was stopped after 25 minutes without a result. There all evidence hangs on the last delivery, whose slice holds 117 of the 121 items, so by the text a change of almost any item ends all of it.
