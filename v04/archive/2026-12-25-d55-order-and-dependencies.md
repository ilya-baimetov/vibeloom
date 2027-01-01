# D55: the domain above the story map and UX, which depend on it

2026-12-25. Human-only record. It explains a change to the canon files and is no part of the canon. It supersedes the placement of D54, in which the model stood beside the story map. The language part of D54 stands unchanged: a term is a root of the intent tier and binds every item that uses its words.

## 1. Decision

| # | Rule | Where |
|---|---|---|
| 1 | The contract tiers run in strict order: intent, product, domain, story map, UX. The model derives from the product tier alone. | M3 layers and kinds; I2; I9 `import_ready` |
| 2 | A story-map or UX item derives from its own parents and depends on each domain item it relies on. The relation and the field are the existing ones. Typically an epic depends on bounded contexts, a story or a screen on aggregates, an acceptance criterion or an interaction on invariants, entities and value objects. | M3 `depends on`; I3 `depends_on`; I7 `structural` |
| 3 | A dependency stands in the basis. A change of meaning in a domain item has its dependents, and everything below them, reviewed again. | Unchanged engine rule (I6 `relatives`, `basis`) |
| 4 | A dependency covers its target's children in the domain tier. The dependent's review ends when one of them arrives, changes meaning or leaves. Nothing below the dependent reopens. | M3; M5 Propagation; I6 `exposed`, `context`; I9 `walk` |
| 5 | A task reads its targets' dependencies with those children. Every bounded context is a common item of story-map and UX work. No other part of the model is read tier-wide. | M2 pack parts; I6 `near`, `pack_for` |
| 6 | Contract work reads the code signatures of its own tier. System-design work and handoffs read those of every near item, as before. | M2 Signatures; I6 `pack_for` |
| 7 | The review criterion Model holds a story-map or UX revision to the domain items it depends on and to their children in the domain tier. | M4 |

codæ needs no change. Its definition of a tier, "Each tier derives from the tiers above it", is now true of every contract tier, which it was not while the model stood beside the story map.

## 2. The question

Ilya, 2026-12-25, in his words:

- 10:50Z: "well domain model is clearly derived from intent and prd. so the question is which one is correct 1. intent -> prd -> dm -> usm 2. intent -> prd -> (dm <-> usm) the current ordering intent -> prd -> usm -> dm does not seem quite correct"
- 10:52Z: "rereading the entire DM on any story change seems excessive - no?" and "vertical slicing to reduce context size is very important"
- 10:54Z: "what's wrong with strict ordering of dm->usm? there will be a semantic reconciliation anyway - both in case dm changes or usm changes"
- 10:56Z: "i need you to evaluate this throroughly and make a really thought-through decision. perhaps runs some virtual/simulated tests (or call them thought experiments). and do not forget about ux artifacts - they need to be properly in the mix, too"

The answer is his option 1 as the tier order, with one refinement: the link from the story map and UX to the model is a dependency and not parenthood.

![The five contract tiers in order, the terms binding across them, the dependencies of story-map and UX items on domain items, and the children a dependency covers](2026-12-25-d55-order-and-dependencies.svg)

## 3. What was run

One test project of 116 items (intent 14, product 8, domain 22, story map 37, UX 18, system design 17) with one hub aggregate, Order. For every story-map and UX item, the domain items it truly relies on were written down before any run: 84 links to 20 domain items, the most cited one 14 times. Each arrangement is a patch of the canon's own executable text. The harness builds the project on it, reviews every item, applies one change and counts the reviews that no longer stand, apart from the changed item itself. Where a change makes other items wrong, the count of those caught follows the comma.

| Arrangement | A rule changes, 10 to 20 lines (C1) | A new rule on the hub aggregate (C2) | Address gains a field (C3) | A hub entity changes meaning (C10) | The hub aggregate changes meaning (C4) | A rule changes in the product tier (C9) | A story changed against a rule (C6) |
|---|---|---|---|---|---|---|---|
| Peers, nothing of the model read | 1, 0 of 2 | 1, 0 of 2 | 1, 0 of 1 | 1, 0 of 1 | 10 | 64, 2 of 2 | 9, 2 of 2 |
| Peers, the whole model read by story-map work (the fourth form of D54, never committed) | 1, 0 of 2 | 1, 0 of 2 | 1, 0 of 1 | 1, 0 of 1 | 10 | 64, 2 of 2 | 9, 2 of 2 |
| Peers, the model read by shared term | 1, 0 of 2 | 1, 0 of 2 | 1, 0 of 1 | 1, 0 of 1 | 10 | 64, 2 of 2 | 9, 2 of 2 |
| Peers, the model read by shared requirement | 1, 0 of 2 | 1, 0 of 2 | 1, 0 of 1 | 1, 0 of 1 | 10 | 64, 2 of 2 | 9, 2 of 2 |
| Model above, model items as added parents | 5, 2 of 2 | 1, 0 of 2 | 16, 1 of 1 | 34, 1 of 1 | 67 | 83, 2 of 2 | 13, 2 of 2 |
| Model above, bound by shared terms, no declared link | 54, 2 of 2 | 52, 2 of 2 | 14, 1 of 1 | 38, 1 of 1 | 73 | 86, 2 of 2 | 9, 2 of 2 |
| Model above, dependencies, an aggregate and its invariants as one unit | 61, 2 of 2 | 62, 2 of 2 | 14, 1 of 1 | 28, 1 of 1 | 61 | 78, 2 of 2 | 9, 2 of 2 |
| Model above, dependencies, exact (the answer first posted) | 5, 2 of 2 | 1, 0 of 2 | 14, 1 of 1 | 28, 1 of 1 | 61 | 78, 2 of 2 | 9, 2 of 2 |
| The same, read with their children, bounded contexts common | 5, 2 of 2 | 1, 0 of 2 | 14, 1 of 1 | 28, 1 of 1 | 61 | 78, 2 of 2 | 9, 2 of 2 |
| **D55, the canon as written:** the same, and a review covers those children | 18, 2 of 2 | 15, 1 of 2 | 25, 1 of 1 | 35, 1 of 1 | 61 | 78, 2 of 2 | 9, 2 of 2 |

| Arrangement | A new story (C7): model reviews run again | Story-map review pack: items, median and largest | The same in bytes, median | UX review pack: items, median and largest | Review pack of the hub aggregate, items | Pack that derives the new story: model items, bytes, needed items seen of 5 | Handoff of one story: items, bytes, needed rules seen of 4 | True dependencies readable at review |
|---|---|---|---|---|---|---|---|---|
| Peers, nothing of the model read | 0 | 9, 15 | 2,056 | 12, 34 | 15 | 0, 4,067, 0 | 13, 4,509, 0 | 0% |
| Peers, the whole model read by story-map work (the fourth form of D54, never committed) | 0 | 9, 15 | 4,582 | 12, 34 | 15 | 22, 6,593, 5 | 13, 4,509, 0 | 67% |
| Peers, the model read by shared term | 0 | 20, 31 | 3,380 | 25, 43 | 15 | 17, 6,076, 5 | 13, 4,509, 0 | 99% |
| Peers, the model read by shared requirement | 0 | 19, 27 | 3,198 | 24, 45 | 15 | 12, 5,457, 3 | 13, 4,509, 0 | 88% |
| Model above, model items as added parents | 3 | 20, 38 | 3,453 | 20, 40 | 42 | 6, 6,157, 3 | 16, 4,898, 1 | 100% |
| Model above, bound by shared terms, no declared link | 0 | 31, 39 | 4,578 | 34, 47 | 15 | 17, 6,076, 5 | 27, 6,214, 3 | 99% |
| Model above, dependencies, an aggregate and its invariants as one unit | 0 | 19, 30 | 3,283 | 25, 43 | 15 | 6, 4,782, 3 | 22, 5,647, 3 | 100% |
| Model above, dependencies, exact (the answer first posted) | 0 | 16, 26 | 2,840 | 19, 38 | 15 | 6, 4,782, 3 | 16, 4,898, 1 | 100% |
| The same, read with their children, bounded contexts common | 0 | 16, 30 | 3,207 | 18, 38 | 15 | 17, 6,016, 5 | 25, 5,941, 4 | 100% |
| **D55, the canon as written:** the same, and a review covers those children | 0 | 16, 30 | 3,207 | 18, 38 | 15 | 17, 6,016, 5 | 25, 5,941, 4 | 100% |

Script: [`2026-12-25-d55-simulation.py`](2026-12-25-d55-simulation.py). Results: [`2026-12-25-d55-simulation-results.json`](2026-12-25-d55-simulation-results.json). The last row was run on the committed text with no patch, and equals the patched arrangement it came from.

### Three further runs

Added the same day by the checks of section 11. Script for the second and third: [`2026-12-25-d55-simulation-extra.py`](2026-12-25-d55-simulation-extra.py), results: [`2026-12-25-d55-simulation-extra-results.json`](2026-12-25-d55-simulation-extra-results.json).

**The canon before D54** (commit 6b2104c, on its own harness, arrangement B0 of the first script). A model item takes as parents the stories that rely on it, where the kinds table of that canon allows it, so a new story becomes one more parent of the three model items it relies on. The 10 terms of the project are left out, since terms stood in the domain tier there and bound nothing. That leaves 106 items.

| | C1 | C2 | C3 | C10 | C4 | C9 | C6 | A new story (C7) | Review pack of the hub, items | True dependencies readable at review |
|---|---|---|---|---|---|---|---|---|---|---|
| Before D54 | 2, 0 of 2 | 1, 0 of 2 | 1, 0 of 1 | 6, 0 of 1 | 20 | 75, 2 of 2 | 28, 2 of 2 | 29, 14 of them in the model | 39 | 25% |
| D55 | 18, 2 of 2 | 15, 1 of 2 | 25, 1 of 1 | 35, 1 of 1 | 61 | 78, 2 of 2 | 9, 2 of 2 | 1, none in the model | 15 | 100% |

That canon spent its reviews on the model when a story changed (28 and 29 against 9 and 1) and caught none of the six items that a changed model made wrong.

**Links that authors forget.** Of the 31 links from criteria and interactions to invariants, entities and value objects, a quarter (8) and then half (16) are left out, three seeded draws each. Links to aggregates and all links of epics, stories and screens stay. C1, C2, C3 and C10 make six items wrong. The counts add up the three draws, so each is out of 18. The full project has one draw, given times three.

| Links left out | Exact dependencies: the item's own review ends | D55: the item's own review ends | Exact: some review that runs again reads the item beside the changed rule | D55: the same | Reviews run again per change, exact | D55 |
|---|---|---|---|---|---|---|
| None | 12 | 15 | 12 | 18 | 12.0 | 23.3 |
| A quarter | 10 | 13 | 10 | 16 | 11.5 | 22.9 |
| Half | 6 | 9 | 6 | 14 | 10.8 | 22.4 |

Both arrangements lose the same number of direct catches, 2 and 6. A covered child ends the review of the item that names the aggregate and not of the criterion below it, so a criterion that omits its own link stays deaf under D55 as well. What D55 keeps is the review of the story above, which reads the criterion beside the changed rule.

**Signatures.** Ten aggregates, entities and value objects declare 28 Rust signatures, 1,333 bytes.

| Pack | Item text, bytes | Signatures with the limit of row 6 | Signatures without it |
|---|---|---|---|
| Derive the stories of the epic on ordering | 6,016 | 0 | 23, 1,118 bytes |
| Derive the criteria of one story | 4,335 | 0 | 18, 901 bytes |
| Handoff of one story | 6,388 | 28, 1,333 bytes | 28, 1,333 bytes |

The limit saves 16% to 17% of the item and signature text of a story-map generation and changes no handoff.

## 4. Reading

| Arrangement | What goes wrong |
|---|---|
| Peers, whatever they read | A rule changes from 10 to 20 lines and the criterion and the interaction that say 10 keep their reviews. Reading the model, whole or in part, does not help: reading is not reach. The UX tier is outside the arrangement altogether. This breaks codæ's "False positives beat false negatives". |
| Model items as parents | Detection is complete, and the story becomes a child of the aggregate. Every new story runs three model reviews again, and the review of the hub aggregate reads every story on it (42 items against 15). |
| Bound by shared terms | No link to declare, and no precision: 52 to 54 reviews for one rule, because half the project says "order". |
| An aggregate and its rules as one unit | A new rule is caught at once, at 61 to 62 reviews of 116, because everything below every dependent reopens. |
| Exact dependencies | The lowest reach, 5 reviews for a rule change. A new rule on an aggregate reopens nothing that exists, and a story that names only the aggregate is deaf to every rule in it. |
| **D55** | A dependency covers the children of its target, one hop and no further. A rule change runs 18 reviews again (13 story map, 4 UX, 1 domain), a new rule on the hub 15 (12 story map, 2 UX, 1 domain). The gain over exact dependencies is that a story is held to the rules of the aggregate it names, including rules written later. The price is bounded by how many items depend on that aggregate directly, 14 on the hub. Added with D57: these counts are of a project without system requirements. With five of them the same rule change ended 86 of 120 reviews on this text and on D56, because a system requirement brought the design into the basis of the contract. Since D57 it ends 20. |

The granularity is the author's to choose. An item that depends on an aggregate answers to everything in it. An item that depends on one invariant answers to that invariant alone.

In the new-rule run the story that must change is reopened and its criterion is not, since the criterion depends on another rule. The criterion is a child of the story, so the story's review reads it.

## 5. A dependency beside a parent

| Property | Parent (`derives from`) | Dependency on a domain item |
|---|---|---|
| Counted by the kinds table | Yes | No |
| In the basis of the lower item and of everything below it | Yes | Yes |
| The upper item changes meaning | Children are re-derived and reviewed | Dependents are reviewed again |
| The upper item gains, changes or loses a child | The upper item's review ends | The dependent's review ends too, for children in the domain tier |
| The upper item's review reads the lower item | Yes, to judge completeness | No |
| A new lower item ends the upper item's review | Yes | No |
| The upper item is removed | The lower item fails `graph` | The same |
| A rewrite of the lower item after a change above | Downward derivation, which may take effect under the upstream accept | An agent's proposal, which takes a direct accept (question 1 below) |

## 6. Changes to the canon

| File | Place | Change |
|---|---|---|
| Methodology | M2 Common items | Story-map, UX and system-design work read the bounded contexts. The whole-tier read of the fourth form is gone |
| | M2 Near items | A target's dependencies come with their interfaces and their children in the domain tier |
| | M2 Signatures | A generation reads the signatures of near items of its own tier. System-design work and handoffs read all |
| | M3 layers, kinds | Order of the contract tiers. The domain rows stand before the story-map rows. No parent rule changes |
| | M3 paragraph | "Model, story map and UX" replaces "Model and story map" |
| | M3 `depends on` | Also runs from a story-map or UX item to a domain item, and covers that item's children in the domain tier |
| | M4 Model | Reworded for both tiers and for the items depended on |
| | M5 | Typical starts name the order of work. Propagation adds the items that depend on a domain item's parents |
| | M6 | Order of tiers in the `pm` row |
| Implementation | I2 | Order of the prefix table, `TIERS` and `MODES` |
| | I3 Kind fields | Story-map and UX items may have `depends_on` |
| | I6 | New `exposed(i,g)`. `context` and `near` use it. `pack_for`: common items and signatures |
| | I7 `structural` | A dependency of a story-map or UX item names a domain item. Every other dependency is as before |
| | I9 | `import_ready` ranks the domain before the story map. `walk` reaches what a changed domain item is exposed to |
| codæ | | None |

Kept from the fourth form of D54, which was never committed by itself: a term also binds through an item's stated reason for being untestable, and the wording of I5 `fold` and `whole` follows Unicode categories.

## 7. Consequences worth knowing

| Consequence | Why |
|---|---|
| A handoff must leave tested every invariant its governing items depend on | M7 makes every EARS item of the slice a completion criterion, and a dependency is in the slice (I7 `criteria`, `scope`). Invariants that are only covered, as children of an aggregate depended on, are read and are not completion criteria. Now a case |
| A dependency on a domain item gives a handoff no domain code to write. The dependencies among components can | A dependency is no derivation, so no component of the domain layer descends from the story. But the write scope holds every component in the slice (I7 `scope_paths`), and a component's dependencies are in the slice. In the test project the product page depends on the API and the API on the three domain services, so the handoff of one story may write all five, in every arrangement and before D54 too. Corrected by the checks: this row said that such a handoff writes no domain code |
| Model work is not reopened by the story map | No story stands in the basis of a domain item, and a new or changed story ended no review in the domain tier (C6, C7). What a story shows the model to lack goes up as a proposal |
| A system requirement that adds a domain item as a parent now stands in the basis of the stories that depend on that item | Existing rule for every parent (M2 Basis: "its child interfaces and system requirements"). Now a case. A system requirement that also derives from a component brings that component, the design it rests on and the screens above it into the same bases, so a change of the component ended nearly every review of the contract, the product requirement's included. Not changed here |
| A coarse dependency gives a coarse guarantee | An epic that depends on a bounded context is reviewed again when an aggregate arrives there, and not when a rule inside one of them changes |

## 8. Evidence and its limits

- The project is synthetic and mine. The magnitudes are indicative. The ordering of the arrangements is the finding.
- The true dependencies were fixed before the runs and are complete by construction. Real authors omit links. Measured in section 3 with a quarter and a half of the fine links left out: D55 stays ahead of exact dependencies by the same margin and loses as many direct catches as they do.
- Pack sizes count items and bytes of item text. Method text, decision records and signatures are not counted.
- A separate evaluation by the session on the Mac used its own project of 60 items and reached the same ranking: [evaluation](2026-12-25-d55-ordering-evaluation.md), [script](2026-12-25-d55-ordering-experiment.py). Gemini Neon reviewed that evaluation and argued for the dependency over parents: [review](2026-12-25-d55-neon-review.md). Neither covers the rule of row 4, which was added after them. No model reviewed this text.
- The answer changed three times in one night: the model at or below the story map (08:21Z), beside it (D54), above it with exact dependencies (13:02Z), and above it with covered children (this note). Each change followed a measurement or a review, and the last two agree on the order.

## 9. Sources

General requirements engineering and domain-driven design, so no date limit applies. The quotations were fetched on 2026-12-25 and are listed with links in [the D54 note, section 5](2026-12-25-d54-language-and-model.md).

| Source | Quoted there | Bears on the order |
|---|---|---|
| Meyer, [Logical beats sequential](https://bertrandmeyer.com/?p=5997) (2022) | "Use cases, user stories and other forms of scenario only describe specific instances of behavior." | The general statement stands above its instances |
| Naumcheva and others, Object-Oriented Requirements, JOT 22(1), 2023, [arXiv 2209.02189](https://arxiv.org/abs/2209.02189v3) | "Use cases and user stories describe functional flows, not object types." | Flows are written over object types |
| Vernon, [Effective Aggregate Design, Part I](https://dddcommunity.org/wp-content/uploads/files/pdf_articles/Vernon_2011_1.pdf) (2011) | "Just because you are given a use case that calls for maintaining consistency in a single transaction doesn't mean you should do that." | A use case informs an aggregate and does not decide it. In D55 a story proposes upward |
| Evans, [Domain-Driven Design Reference](https://domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf) (2015) | "Use the model as the backbone of a language." | Stories are written in the model's language |
| Zave and Jackson, Four dark corners of requirements engineering, ACM TOSEM 6(1), 1997, [author's page](https://pamelazave.com/fre.html) | "when it comes to requirements, the environment is not the most important thing--it is the *only* thing." | Knowledge of the domain is stated apart from any behaviour asked of the machine. Fits the model above or beside the scenarios, and not below them |

From memory, not fetched, no quotation: Rosenberg and Stephens (ICONIX), where a first domain model precedes the use cases, which are written in its vocabulary. Larman (2004), where the two grow in parallel. The object-oriented UX practice, where objects are fixed before screens. In D54 the same sources were read as allowing the peer placement. They do allow it. The runs are what rule it out here.

## 10. Open questions

| # | Question | Recommendation | State |
|---|---|---|---|
| 1 | After a model change, a review may call for a rewrite of a story, a criterion or a screen. Should the rewrite take effect under the accept of the model change, as a re-derived child does, or wait for a direct accept, as every agent proposal does today? | Under the accept of the model change, listed in the digest. The same rule would settle repairs after a term changes (D54 question 5) | Not applied. It changes the approval paths (M6; I9 `cascade` and `owes`; I8 `admissible`; I6 `pack_for`) |
| 2 | Covered children (row 4), exact dependencies or the aggregate as one unit? | As applied. Exact saves 13 or 14 reviews per rule on the hub and leaves a story deaf to the rules of the aggregate it names | Applied, three small edits to revert |
| 3 | Should a UX constraint with subject "the user interface" bind every screen and interaction, as a system requirement on "the system" binds components? | Yes. Today no UX task reads such a constraint unless it shares a parent | Not applied. The Mac run measured 23 of 59 reviews per change of such a constraint |
| 4 | Should domain work also read every bounded context as a common item? | Yes, so that a new context is drawn against the existing ones | Not applied |
| 5 | Still open from D54: words alone as the test of use, one language for the whole project, release slices, a term for every aggregate | Unchanged | |

## 11. Checks

| Check | Result |
|---|---|
| Cases, when the text was written | 337 of 337 behave as stated. 334 of the 336 before are unchanged. Two that stated the peer placement are restated, and two are new: the rule of rows 2 to 5 on the standard project, and who may depend on what |
| Simulation | 12 arrangements, each rerun from the committed script against the committed text, all identical to the first runs |
| Cases, after the checks | 358 of 358: 21 are new and none of the 337 is changed in what it states. 13 state the engine lines of this decision, 4 state neighbouring lines that no case pinned, 1 states a line of D54, and 3 state older rules of the graph check. One earlier case of these checks was widened to pin `walk` |
| Named edits, seeds 1 and 2 | 303 of 303 fail a case, 42 of them for this decision. 12 older entries aimed at rewritten lines: the 11 listed here before and the signature edit V34.1. Of these, 10 named edits and the harness entry now aim at the new lines, and V29.2 is dropped, since it repeats V29.1 (only the order of the ranks matters). One more is dropped, "all items instead of the terms", since only a term has words and the edit changes nothing. The harness defect below had made it look caught |
| Token sweep, seeds 1 and 2 | 608 of 610 fail a case, 2 are excused, none survives. Run on several cores by [`2026-12-25-d55-sweep.py`](2026-12-25-d55-sweep.py), output in [`2026-12-25-d55-mutation.txt`](2026-12-25-d55-mutation.txt) |
| Node sweep, seeds 1 and 2 | 712 of 720 fail a case, 5 are excused, 3 survive and are argued below |
| Harness self-check | 159 of 159 fail a case |
| What is swept | The 43 functions of before with `exposed` and `walk`. `structural` is not among them: named edits hold its changed line. The whole function was swept once: 51 of 372 edits survive, listed at the end of the same output. 27 of them change only the name or the severity of a finding. Among the rest are older rules that no case holds: the number of bounded contexts a domain component has, the upper limit on parents of a kind, and four conditions on decision records. A follow-up, and no defect of the text |
| Probes of D52 and the word that moves between terms | The same output as on the D54 text |
| Probe of D54, a criterion against an invariant | It assumed the peers and now runs twice. With no dependency declared, its output is that of D54. With the dependencies declared, a changed invariant ends the criterion's review as well as its evidence, and a delivery that keeps the criterion's test passing leaves the criterion `unverified` until a review reads it against the new rule. On D54 it was `ok` |
| Random edits | 75 changes drawn at random (three seeds, 25 each) on a project of two aggregates and what rests on them: no review ended that the pass did not reach and ask for again ([`2026-12-25-d55-reach-probe.py`](2026-12-25-d55-reach-probe.py)). With the second branch of `walk` taken out, the same draws miss 6 of 25 on seed 1 |
| Extra simulation runs | Section 3. The arrangement D55 was rerun from the changed script and equals the first run on every measure |
| The harness's own defect | Its mutation report gave all cases together 20 seconds. On the D54 texts they took longer, so an edit that every case passes ended in the time limit and was counted as caught, the excused edits included. The limit now holds for each case (30 seconds), the report first checks that the unedited text passes, and the cases run about twice as fast. The sweep of this text replaces the sweeps recorded for D54 |
| Review by another model | None. No route to the Mac |

The three node edits that survive:

| Edit | Why no case catches it |
|---|---|
| I6 `equivalent` without `b.id == a.id` | Refs of different items never compare equal, so the walk ends in the same answer. Argued since D50 |
| I8 `generate` reads only the first of `q.subjects` | The subjects of one request share one governing scope. Argued since D50 |
| I9 `walk` leaves out the graph at entry | New, since `walk` is swept for the first time. The graph at entry differs from the graph now only by what the pass itself promoted. A promoted revision was in scope before its promotion, while the present graph still held its former state. The sweep and the 75 random changes found no state where the graph at entry alone reaches an item. That is no proof, and the line costs nothing |

What the checks found and did not change:

| # | Finding | Bears on |
|---|---|---|
| 1 | A derivation from the story rewrites its criterion as a re-derived child: once a review agrees, it takes effect under the accept the story already has, in every mode. Only an agent's proposal for the criterion itself waits for a direct accept. No pass asks for such a derivation after a model change | Question 1: half of the recommended rule exists for children, and what is missing is the request |
| 2 | The write scope of a handoff follows the dependencies among components, so one story may write the whole back end of the test project | Section 7. Older than D55, and it works against vertical slicing |
| 3 | A system requirement that derives from a component and a domain item carries the component's design into the basis of every story on that item | Section 7. The rule is older, its reach through dependencies is new |
| 4 | An imported story whose domain candidate is turned down counts as ready, and only its dangling dependency holds it. When a human writes another item under the same ID, the story becomes ready, whatever that item means | I9 `import_ready` holds a candidate to the exact revision of its parents and not of its dependencies |
| 5 | A decision record on a covered child ends the review of the child, its aggregate and the dependents | As the text says (M5). A cost to know |
| 6 | The interface half of `exposed` changes only the pack. In `context` and `walk` the interfaces of a component's dependency already stand in the basis | I6. No defect |
