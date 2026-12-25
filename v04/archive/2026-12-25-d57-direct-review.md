# D57 trial: a review rests on what its reviewer reads (2026-12-25)

Applied as D59 on Ilya's card answer of 2026-12-25 21:53Z ("Apply all, delivery after its checks"). What was added on taking it is in the register under D59. The text below is the trial as he read it.

![The cone today, the single step of the trial, and what was measured](2026-12-25-d57-direct-review.svg)

## 1. Answer

Today a review rests on everything above its item, at any distance. One change therefore ends every review below it at once, and each of those reviews reads its whole basis again.

In the trial a review rests on what its reviewer has to read to judge the item: the item, what it relates to and what binds it, its children and boundaries, what its dependencies cover, and the terms all of these use. A review that runs again and agrees leaves its item as written, so nothing below that item runs. A revised item passes the change one step further.

Measured on the D55 test project with five system requirements, 121 items, thirteen changes each followed until every review stands again:

| Text | Reviews run | Item text those reviews read | Wrong items whose own review ran again | Most rounds for one change | Reviews one changed item ends, average of all 121 | The same outside the intent tier |
|---|---|---|---|---|---|---|
| Canon (D57) | 443 | 1.88 MB | 11 of 11 | 3 | 23.5 | 16.2 |
| Trial | 205 | 0.59 MB | 11 of 11 | 3 | 10.7 | 5.0 |

The price shows only where authors leave links out. With half of the fine links missing, the own review of 24 of 33 wrong items runs again, and of 27 today. Both texts put the same 29 in front of some reviewer and both never show the same 4. With a quarter missing the two are equal at 31 of 33.

These counts are contract changes followed on their own. Over whole simulated runs with deliveries the saving is far smaller: the simulation thread ran both texts through 28 runs and counts 2,344 reviews against 2,670 after the first delivery (12% fewer) and 5,681 model calls against 6,203 (8% fewer), because a delivery ends the reviews of the items right above the code on either text (section 4, the last block). That count came from a driver that kept all tests of a component in one file. With a test file per completion criterion the same thread counts, for four contract changes followed end to end, 114 model calls on the trial against 175 on the canon, a third fewer. It did not repeat the 28 runs in that layout. The trial makes a contract change cheap. It does not make a delivery cheap: that is the trial of `2026-12-25-d57-story-delivery.md`.

## 2. The rule

| Text | A review rests on | A change reaches | The transitive basis serves |
|---|---|---|---|
| Canon (D57) | The item's basis: everything above it at any distance. Its children, its boundaries and what its dependencies cover, each with its own basis | Every item whose basis holds a changed item, their parents, the containers they separate, the items whose dependencies cover them | Reviews, generations, slices, deliveries |
| Trial | The item. Its parents, the items it depends on, departs from or separates, the items that bind it. Its children and boundaries. What its dependencies cover. A system-design item among the first group brings its child interfaces and system requirements. Each of these items is read with the terms it uses, to the end of a chain of terms. What those items rest on does not follow | Every item whose review rests on a changed item, and the other parents of the changed item's children: their realization rests on whether those children stand | Generations, slices, deliveries |

Three places in the engine change (I6, I9). The text grows by 222 bytes.

```pseudo
def rests(i,g):
    near = {i.id} | inputs(i,g)
    read = near | exposed(i,g) | {j.id for j in g.values() if i.id in j.derives_from + j.separates} | {
        j.id for k in near if tier(k) == "system" for j in children(g[k],g)
        if j.kind in ("interface","system_requirement")}
    return closure(read,lambda k: [p.id for p in g.values() if p.kind == "term" and uses(g[k],p)])

def capture(ids,g,a,target=None):
    members = set(ids) if target else basis(ids,g)

def context(x):
    g = live_graph() | {x.id:revision_view(x)}
    return capture(rests(g[x.id],g),g,accepted(),x)

def walk(ids):
    out = set(ids)
    for g in projections():
        out.update(i.id for i in g.values() if rests(i,g) & ids)
        out.update(k for i in g.values() if ids.intersection(i.derives_from) for k in i.derives_from)
    return out
```

Methodology wording, as a draft:

- **M2 Review.** Independent judgment of an exact revision against the review criteria (M4), what it rests on, existing realizations and relevant code. A review rests on its item, on the item's parents, the items it depends on, departs from or separates and the items that bind it, on its children and boundaries, and on what its dependencies cover. A system-design item among the parents, dependencies and binders brings its child interfaces and system requirements. Each of these items is read with the terms it uses. What they rest on does not follow.
- **M2 Near items.** "A review adds the revision's basis" becomes "A review adds what it rests on".
- **M5 Propagation.** A change affects the changed items, every item whose review rests on one of them, and the other parents of their children, whose realization is judged again.

Unchanged: a constraint and a term bind at any distance, so they stand one step from every item they bind. A dependency covers its target's children in the domain tier (D55). Nothing in system design stands above a contract item (D57). An editorial revision ends no review. Generations, slices and deliveries keep the transitive basis.

## 3. Why one step is enough

1. **The criteria are local already.** Each M4 criterion reads one step: Faithful refinement the parents, Completeness the children, Model the dependencies and what they cover, Platform the binders, Naming the terms, Design alignment the items served. None asks the reviewer about a grandparent. Today a review reads its whole basis and is asked nothing about most of it.
2. **Refinement composes.** If B keeps within A and C keeps within B, then C keeps within A. Stepwise development rests on this ([Wirth 1971](https://doi.org/10.1145/362575.362577)). When A changes and B is confirmed as written, C was judged against exactly that text of B and its judgment still holds.
3. **It is the early cutoff of build systems.** A review is a trace: it records what it read and stands while that is the same (I6 `same`). [Build Systems à la Carte](https://www.microsoft.com/en-us/research/uploads/prod/2018/03/build-systems-a-la-carte.pdf) separates traces that record a task's direct dependencies (section 4.2.2) from deep traces that record the terminal inputs (4.2.4), and shows that deep traces give up early cutoff (2.3): a rebuilt result that comes out unchanged can no longer stop the work below it. Today's basis is a deep trace. The trial records the direct inputs. The Rust compiler does the same with its queries: a result that is recomputed and found equal is marked green and nothing that read it runs again ([rustc guide](https://rustc-dev-guide.rust-lang.org/queries/incremental-compilation-in-detail.html)).
4. **Today's rule reviews too early.** It ends the review of C in the same round as that of B, so C is judged before B has settled. If B is then revised, C is reviewed a second time. In build-system terms this breaks minimality (section 2.1 of the same paper): a task runs more than once. C9 shows it: 103 reviews run for a change that ends 83.
5. **The reviewer between sees three levels.** The review of B reads A, B and the children of B. A change of A that B's text survives but B's children do not is in front of that reviewer.
6. **Authors read one step too.** A generation is given the near items (M2), so an agent cannot lean on what it was never shown. A reliance two steps up is the canon's analogue of an undeclared build dependency, and M4 Dependencies already asks that every reliance be a stated relation.
7. **What must hold everywhere binds directly.** A constraint binds every item below intent and a term every item that uses its word. Both stay one step from all they bind, at any depth.

## 4. Measured

**Each change, at once and to the end.** Canon and trial in each cell.

| Change | Reviews ended at once | Reviews run until all stand | Rounds |
|---|---|---|---|
| C1 an invariant changes its number | 20, 18 | 25, 23 | 2, 2 |
| C2 a new invariant arrives on the hub aggregate | 15, 15 | 31, 22 | 3, 3 |
| C3 a value object gains a field | 26, 22 | 38, 31 | 2, 2 |
| C4 the hub aggregate changes its meaning | 64, 24 | 65, 25 | 1, 1 |
| C5 a bounded context is reworded, meaning unchanged | 0, 0 | 0, 0 | 0, 0 |
| C6 a human changes a story against a rule of the model | 9, 4 | 14, 11 | 2, 3 |
| C7 a new story arrives for the existing model | 1, 1 | 2, 2 | 1, 1 |
| C8 a designer adds a field the model lacks | 4, 2 | 5, 3 | 1, 1 |
| C9 a rule changes in the product tier | 83, 4 | 103, 26 | 2, 3 |
| C10 a hub entity changes its meaning | 35, 20 | 38, 23 | 2, 2 |
| C11 a component is described anew | 32, 6 | 33, 7 | 1, 1 |
| C12 a system requirement changes its meaning | 32, 5 | 54, 25 | 2, 2 |
| C13 one more system requirement arrives | 34, 6 | 35, 7 | 1, 1 |
| All thirteen | 355, 127 | 443, 205 | |

Inside the model the trial saves little (C1: 25 and 23), because what a dependency covers is one step away since D55. It saves where a change sits high (C9) or in the design (C11 to C13). A component described anew ends one contract review, where D57 ends 14.

**How far one change reaches.** Every item in turn changes its meaning; counted are the reviews of other items that end at once. Canon and trial in each cell.

| Tier | Items | Average | Median | Most |
|---|---|---|---|---|
| Intent | 14 | 79.2, 54.3 | 76.5, 36.5 | 119, 119 |
| Product | 8 | 59, 4 | 66, 4 | 88, 7 |
| Domain | 22 | 25.1, 12 | 19, 10 | 82, 24 |
| Story map | 37 | 6.1, 2.6 | 3, 2 | 34, 9 |
| UX | 18 | 3.9, 2.8 | 2, 2 | 10, 7 |
| System design | 22 | 18.8, 4.4 | 21, 4 | 37, 10 |
| All | 121 | 23.5, 10.7 | 11, 4 | 119, 119 |
| All but intent | 107 | 16.2, 5.0 | 9, 3 | 88, 24 |

The intent tier keeps its reach by design: its constraints and terms bind directly.

**What one review reads.** Canon and trial in each cell. Every model item an item relies on through a stated link is in its review pack under both texts.

| Tier of the reviewed item | Item text in the pack, median bytes | The same, largest pack | Items beyond the common ones, median | The same, largest pack |
|---|---|---|---|---|
| Domain | 2,566, 1,822 | 3,368, 2,246 | 13.5, 6.5 | 21, 10 |
| Story map | 3,207, 2,133 | 4,827, 4,064 | 16, 6 | 30, 23 |
| UX | 3,403, 2,092 | 5,985, 2,973 | 18, 5.5 | 42, 14 |
| System design | 4,741, 3,776 | 8,789, 3,900 | 10, 1 | 47, 2 |

A pack shrinks by a fifth to two fifths in bytes, less than the item counts suggest, because the constraints and terms common to every pack stay.

**Links left out.** A share of the true links from criteria and interactions to invariants, entities and value objects is not stated, three draws per share, 33 wrong items per share. Canon and trial in each cell.

| Share of fine links left out | Reviews run | Item text read | Wrong items whose own review ended at once | Whose own review ran in some round | That some review that ran had in its pack | That no review saw |
|---|---|---|---|---|---|---|
| None (one run, 11 wrong items) | 443, 205 | 1.88 MB, 0.59 MB | 10, 8 | 11, 11 | 11, 11 | 0, 0 |
| A quarter | 1,313, 606 | 5.60 MB, 1.76 MB | 28, 20 | 31, 31 | 31, 31 | 2, 2 |
| Half | 1,292, 573 | 5.50 MB, 1.68 MB | 24, 17 | 27, 24 | 29, 29 | 4, 4 |

The count "at once" is biased against any rule that works in rounds, which is why each change was followed to its end. The three the trial loses at half are one item, three times: USM-010, an acceptance criterion that relies on the invariant DOM-007. In each of the three draws its link to that invariant is among those left out. Today's rule still reaches it, because the changed requirement stands above its story.

**A term changes its meaning** (standard project of the harness; reviews of other items that end).

| The word stands in | Canon (D57) | Trial |
|---|---|---|
| No item | 0 | 0 |
| A requirement with an epic below it | 10 | 6: the requirement, its parent and the four items that rest on it |
| The intent constraint | 13 | 11: the constraint and all it binds |
| The definition of a second term, whose word the requirement uses | 11 | 7 |

**A pass asks for what ended.** On the standard project with its model, each of the 17 items in turn is rewritten by a human and accepted through the real pass of I9. Under both texts the pass asks for exactly the reviews that ended, for 17 of 17 items: 129 reviews in all today, 68 in the trial. So no review ends that nothing asks for again.

**Cases.** 372 of 382 hold on the trial text. The ten that fail each state today's rule: a basis item two steps up in a review pack, a boundary's parent in a review context, three on how far a term reaches, a requirement reaching model and story map alike, a criterion's pack holding what its story rests on, a screen inheriting its story's dependency, the reviews a pass asks for after a new rule, and an interface noticing a requirement of the component its component depends on.

**The other thread, on this trial.** The simulation thread ran the committed trial text against 79c3870 on its own driver and projects (`v04/studio-run/canon-findings.md`, branch `claude/project-thread-48sxm4`, commit db1428f, last section). Read here, not rerun. Canon and trial in each cell.

| Measure | Canon (79c3870) | Trial |
|---|---|---|
| Reviews one changed requirement ends, shop of 120 items, median and most | 66.5, 89 | 5, 8 |
| The same for a domain item, a story-map item, a UX item, a design item (medians) | 20, 4, 3, 21 | 11, 3, 3, 5 |
| Items one review rests on, mean and most | 24.3, 82 | 11.8, 27 |
| Half of the lower links left out, five draws: the wrong item's own review ends, of 84 pairs | 76.8 | 67.8 |
| The same: some review ends whose reviewer reads both items | 82.6 | 82.2 |
| One changed requirement end to end (its event C1): reviews, model calls | 34, 44 | 17, 27 |
| A story added (C3): reviews, model calls | 42, 57 | 43, 56 |
| Runs that settle, of 28 (16 of them with a gap in 16% of the reviews) | 24 | 26 |
| All 28 runs, reviews after the first delivery | 2,670 | 2,344 |
| All 28 runs, model calls | 6,203 | 5,681 |
| The 16 runs at 16% gaps: reviews ended by answers on requirements | 679 | 261 |
| The same runs: reviews ended by deliveries | 400 | 556 |

Three things follow. Its reach and its count of lost catches agree with the ones above. It shows no difference in settling. And over a whole run the trial saves 12% of the reviews and 8% of the model calls, far less than the per-change counts suggest: on the canon an answer on a requirement had often ended the reviews right above the code already, and on the trial the next delivery ends them, so part of the bill moves from the change to the delivery. The thread's own caution: its dry-run project is small, one epic and one bounded context hang from all its requirements, and 16% gaps for ever is a hard case and no forecast.

Later the thread found that part of this bill was its driver's and not the canon's (same file, commit 7fb6248, section "What a delivery costs"; read here, not rerun). A test file counts as one artifact, the driver kept all tests of a component in one file, and so a new story ended the review of every old item in that file: 23 old items on the canon and 95 on the trial in the 16 runs at 16% gaps. With a test file per completion criterion, on its project of 37 items, reviews and model calls for one change followed to the end:

| Change | Canon, shared file | Canon, own files | Trial, shared file | Trial, own files |
|---|---|---|---|---|
| A requirement reworded with a new meaning | 34, 44 | 33, 42 | 17, 27 | 11, 20 |
| A right hot-fix and its amendment | 32, 44 | 33, 43 | 10, 20 | 11, 22 |
| A requirement removed | 35, 49 | 34, 45 | 31, 44 | 19, 30 |
| A story added | 42, 57 | 29, 45 | 43, 56 | 27, 42 |
| All four, model calls | 194 | 175 | 147 | 114 |

With own files the trial saves a third of the calls of these four changes, where it saved a quarter with shared files. The 12% and 8% above came from the shared layout, and the 28 runs were not repeated with own files. On its project of 35 items at 16% gaps, 7 of 8 runs settle on the trial and 8 of 8 on the canon. In its message to this thread, and not in the file, it gives 1,819 calls against 1,927 for those eight seeds and says that chance decides more there than the text does: the trial's runs met 37 gaps and the others 54. Its handoffs govern every item whose tests run on the files a delivery changes, 20 to 36 items, so its runs cannot show what a narrower rule for deliveries would save. That is measured in `2026-12-25-d57-story-delivery.md`.

Its first form of the idea (its trial 3, commit 2a55b9d) lacked the terms of the items read and is superseded by this measurement.

## 5. Whether a project settles

A review that runs again may raise a dissent or a gap. The answer is a revision, and the revision ends reviews in turn. Read as a branching process, this dies out for certain only while (share of rerun reviews that lead to a revision) × (reviews one revision ends) stays at or below 1 ([Harris, The Theory of Branching Processes](https://www.rand.org/pubs/reports/R381.html), chapter I, theorem 6.1).

| Text | Reviews one revision ends, outside the intent tier | Share of rerun reviews that may lead to a revision before the process can run away |
|---|---|---|
| Canon (D57) | 16.2 on average, 88 at most | 1 in 16 |
| Trial | 5.0 on average, 24 at most | 1 in 5 |

This is a threshold, not a forecast: revisions do not fall evenly and the reviews they end overlap. The simulation thread's runs show no difference in settling between the two texts (24 and 26 of 28, section 4), so the threshold is an argument about direction and nothing measured confirms it yet. What it shows is the direction. Under today's rule the second factor is the size of the cone below an item, and it grows with the project. Under the trial it is the fan-out of one item, and it does not. A method that asks an independent model for a judgment on every change needs the second kind.

## 6. What it costs

| Cost | When it bites | What holds it | Measured |
|---|---|---|---|
| A reliance two steps up that nobody stated | An item leans on its grandparent, and the item between stands as written after the change | M4 Dependencies; the review of the item between, which sees all three levels; tests, for code | Half the fine links left out: 24 of 33 against 27. A quarter: equal |
| One reviewer per step | The reviewer between misses it | Nothing. Today's second look comes unasked, from a reviewer whose criteria do not mention the grandparent | Not measurable with stand-ins |
| `ok` is local while a change moves down | An item two steps below shows `ok` during the first round | The project asks for reconciliation until every status is `ok` | At most 3 rounds under both texts; C6 and C9 take 3 where today takes 2 |
| A smaller pack may raise more gaps | Unknown | Unknown | Not measurable with stand-ins |
| Two closures in the engine | `basis` stays for generations, slices and deliveries | Section 8 | 222 bytes |
| Ten cases to restate, sweeps to run | On taking it | The checks thread | Done (section 10): 388 of 388 cases with the ten restated and six new, 343 of 343 named edits, one sweep edit of 129 survives and is argued |

Proposed with it, to hold the first cost: **M4 Completeness** becomes "Children cover every obligation needing refinement and stay within what the item rests on." The reviewer between is then asked in so many words about the two-step chain it alone can see. A mechanical aid, a finding where an item names a model item it does not depend on, is an idea of the checks thread and is not built.

## 7. Four forms, each hole found by building the state

| Form | What an item read by a review brings | Hole |
|---|---|---|
| First (also the simulation thread's) | Nothing | A term used only by a constraint changes its meaning: 1 review ends, where the third form ends 11. Nothing the constraint binds is reviewed |
| Second | Parents, dependencies and binders bring the terms they use | A child that uses the term: the review of its parent stands. A term behind a term: 2 reviews end, where the third form ends 7 |
| Third | Every item read brings the terms it uses, to the end of the chain | None in what a review reads. One in what a pass visits, found by the checks thread: a removed bounded context leaves its component with a `hosting` finding, the container above that component is then uncovered, and the pass did not reach the container, so no realization was asked for it |
| Third, and a change also reaches the other parents of its children: the trial | The same | None found. The checks thread's probe (`2026-12-25-d57-reach-of-a-change-probe.py`) makes 1,765 random changes on 30 random graphs: the third form misses an item in 19 of them, each the removal of a context or a container, and this form in none. It ends no review that the third form leaves standing: 10,067 on both |

The reading rule that came out: an item's text means what its words mean, so the terms come with every item a reviewer reads. Parents do not come with it, because a confirmed text is what the item says.

The visiting rule that came out: a review rests on what its reviewer reads, and a status also rests on whether the item's children stand. Whether a child stands can depend on another of its parents (I7 `hosting`). So a change also reaches the other parents of the changed item's children. This ends no further review. The case was rebuilt here: on the third form the pass asked no realization for the container, on the canon and on the trial it does. A wider repair, the parents of every reached item, was tried first and left: it made a pass visit items that nothing calls for, and two more cases failed on it. The thirteen changes of section 1, the term probe and the real pass were rerun on the repaired text: every count is the same. The reach of each item in turn and the draws with links left out were not rerun.

## 8. Where the same principle goes next

| Rule | Today | With the same principle | State |
|---|---|---|---|
| When an upstream accept covers an agent's revision | Sources of the revision, transitively | What stands directly upstream | Trial `authority` (D56 note, section 8) |
| What a delivery proves and may touch | The basis of the items it governs | The items it governs, their descendants and those items' direct dependencies | Choice 2 of the open card; to design next |
| What a pending derivation rests on | Its transitive inputs | Open | Not designed |

If deliveries and authority follow, the transitive basis has no reader left among reviews, deliveries and accepts, and the canon may lose a concept where this trial alone adds a function.

## 9. My view

Take it. The transitive rule buys a second look at each item below a change, and it buys it in the most expensive way there is: by re-running the whole cone before the level between has settled, with packs that hold items no criterion asks about. On this project that is 2.2 times the reviews and 3.2 times the reading for the same eleven catches. The one thing it buys back, three catches of 33 where half the fine links are missing, is better bought by the sharper Completeness criterion and by keeping links stated.

The checks thread advised a check for missing links before the basis is narrowed any further (`2026-12-25-d57-checks.md`, section 5), and withdrew that advice after checking this trial (`2026-12-25-d57-direct-review-checks.md`, section 6): followed to the end, the trial loses nothing where a quarter of the fine links is missing. Its advice stands where half are missing, and there it holds for the canon too. M4 Dependencies already asks for every reliance as a relation, and a mechanical finding for a named model item is build work that helps under either rule.

Against my own recommendation, first: over whole runs with deliveries the simulation thread measures a saving of 12% of the reviews and 8% of the model calls, not a half. Part of that gap was its driver's shared test files: with own files it counts a third fewer calls for four contract changes, and has no whole-run figure. So the honest range for a whole run is 8% to a third, and nearer the lower end while deliveries dominate. What stays in any case is the reading per review (11.8 items against 24.3 in its count) and the cost of a contract change. The larger bill is the delivery, which this trial does not touch: the rule for it is the next trial, `2026-12-25-d57-story-delivery.md`.

Second: every figure here comes from stand-ins on one synthetic project. Whether a model judges better on a pack of 2.1 KB than on 3.2 KB is unknown, and so is how often a reviewer between misses a two-step conflict. The change is three places in the engine and ten cases, so it is cheap to take back if the first real project says otherwise. The simulation thread names the test that would settle the open risk: a few real calls that show whether a reviewer asked about one item speaks up about its neighbour.

## 10. Runs and limits

| Run | Command | Result |
|---|---|---|
| Trial text | `python3 v04/archive/2026-12-25-d57-trials.py v04/vibeloom-implementation.md {out}` writes `direct-review.md` | 84,629 bytes against 84,407 |
| Cases | `python3 v04/archive/2026-12-25-d54-fixtures.py {out}/direct-review.md` | 372 of 382 |
| Reviews ended at once, packs | `TEXT=… OUT=… python3 -B v04/archive/2026-12-25-d56-trials-measure.py design` | Section 4 |
| Changes followed to the end | `TEXT=… OUT=… python3 -B v04/archive/2026-12-25-d57-direct-review-waves.py`, then with `0.25 1` to `0.5 3` | Section 4 |
| Reach of one change | the same script with `each` | Section 4 |
| Term probe | the same script with `term` | Section 4 |
| What a pass asks for | the same script with `pass` | 17 of 17 on both texts |
| Totals | the same script with `sum`; both tables are in `2026-12-25-d57-direct-review-results.json` | Sections 1 and 4 |

**Checked by the checks thread** (`2026-12-25-d57-direct-review-checks.md`, its commit 5099678). Its figures, taken in. Of them I reran the 388 cases, on the merged trials script: 388 of 388. No defect beyond the one repaired in section 7.

| Check | Result |
|---|---|
| Cases, on `direct-review-fixtures.py`, which the trials script writes from `2026-12-25-d57-direct-review-cases.py`: the ten restated, six new | 388 of 388 |
| Named edits, two seeds | 343 of 343 fail a case |
| Sweep of `rests`, `capture`, `context`, `walk`, two seeds | 37 token edits, none survives. 92 node edits, 2 excused, 1 survives: the first projection in `walk`, argued in the D55 note |
| Links left out, first round only, caught directly of 18: D57, narrow context, this trial | A quarter: 13, 11, 11. Half: 9, 8, 8. The same wrong items come before some reviewer on all three |
| The thirteen changes of section 4 on the repaired text | Its counts equal mine |

One thing it found goes with the trial if it is taken: in I6 `pack_for` the clause `if task == "review": around |= ids_of(b.items)` decides nothing under this rule, because everything a review rests on is already a target, a common item or a near item (its section 4: none of 2,544 items on 60 random graphs rests on anything outside its pack, and the 388 cases hold without the clause). The two lines go, and in M2 Near items the sentence on what a review adds. They are still in the trial text, so that the text checked is the text measured.

Not run: any real model; any project of another size; the second hash seed on the functions the trial leaves as they are. The reviewer of the runs agrees with everything, and an item counts as wrong because the scenario says so. The counts show which reviews run and what they are given, never how well a model judges it. The first two forms of section 7 were scratch texts and are not rebuilt by the committed script.
