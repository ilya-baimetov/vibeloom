# D54: the language first, the model beside the story map

2026-12-25. Human-only record. It explains a change to the three canon files and is no part of the canon.

## 1. The question

Ilya, 2026-12-25, 08:03 to 08:05 UTC:

> we can write an intent for the full app, and perhaps even a fairly complete PRD, and then we can progressively build out USM, and perhaps a fairly complete domain model. should domain model be above, below or on the side of USM in the tier/layer hierarchy ?

> it's a fairly fundamental questions - gets to the very core of the methodology. do usm and domai model both kind of feed into each other, or perhaps domain model (as a ubiquitous language) should come first ?

At 08:13 UTC he asked for the canon to be rewritten on the conclusion, with a review by Gemini Neon for confidence.

## 2. The answer

The question holds two things under one name. Split them and each has a clear place.

| Part of the "domain model" | Place | Why |
|---|---|---|
| The language: what each word means | First. A `term` is a root of the intent tier and binds every other item that uses one of its words, at every tier | Every tier is written in these words, the intent included. A definition refines nothing, so it has no parent. A human always owns it |
| The model proper: bounded contexts, aggregates, entities, value objects, invariants | Beside the story map. Both derive from the product tier, neither from the other | The model says what the business is. The story map says in which slices users get it. A durable structure does not derive from a delivery slice, and a slice does not wait for the structure |
| UX | Below the story map, as before | A screen exists to serve a story |

They do feed each other, through three paths that form no cycle:

1. **The terms.** A story and an aggregate that use the same word are bound by the same term. A change to its meaning reopens both.
2. **The product tier.** What a story shows the product tier to lack goes up as a proposal, a human accepts it, and the model derives from it again. The same holds from the model to the story map.
3. **Delegated work.** A handoff that delivers a story takes the model items whose code it changes among its governing items. Their tests then run against one body of code, and a criterion that contradicts an invariant fails there.

```
                 intent   terms . capabilities . traits . constraints . scenarios
                    |        \
                 product      \   a term binds every item that uses its words,
                 /      \      \  at every tier (computed from title and text)
        story map        domain
            |              |
            UX             |
              \            |
               system design  ->  code and tests
        (a handoff is governed by stories and by the model items it changes)
```

The same as a figure, beside the arrangement it replaces (`2026-12-25-d54-language-and-model.svg`):

![The tiers before and after D54: a term in the intent tier reaches every item that uses its words, the domain tier stands beside the story map, and a handoff takes stories and model items as governing items](2026-12-25-d54-language-and-model.svg)

## 3. What the canon did until today

Runs on the canon at 6b2104c with its own harness. Nothing here is from reading alone.

| Run | Result |
|---|---|
| A domain `term` with one story as its parent changes its meaning. A second story uses the same word | Only the parent story's review ended. The second story kept its review. The term stood in no item's basis |
| A story that an aggregate and an invariant name as a parent changes its meaning | The reviews of the bounded context, the aggregate and the invariant ended, and the engine asked to derive the domain tier from the story again |
| That story is removed, as when it is merged into another | The aggregate and the invariant went to `drift`, each with a blocking `graph` finding for the missing parent. A rule of the business was in drift because a delivery slice was gone |
| A new story is added | It owes nothing to the domain tier. The engine asks to derive a tier again only where children already exist, so no arrangement of tiers makes a new story call for model work |
| A handoff is governed by a story | It may write the code of the components below the story's screens. It may write domain code only where a component descends from the story through a model item |

The first row is the gap: the canon named a ubiquitous language and gave it no force. The second and third rows are what a story parent does to a model item. The fourth shows that the story parent bought no trigger for new work.

## 4. Three placements compared

| Placement of the model | The model derives from | Complete before the stories exist | A story is re-sliced or removed | A story shows a missing rule | A story's code reaches the model | Change to the canon |
|---|---|---|---|---|---|---|
| Above the story map | Product. Stories may then name model items as parents | Yes | Model untouched | Upward proposal into the domain tier, a direct human accept in every mode | Needs a new scope rule: the story's parents are in its basis, their components are not in its slice | Tier order, story parents, import order, write scope |
| Below it, with optional story parents (the canon until today) | Product, and any story it names | Yes, if no model item names a story | Every model item that names the story is reviewed again or goes to `drift` | A derivation from the story, which then stands above the rule for good | By descent, where a model item names the story and a component names the model item | None |
| Beside it (this decision) | Product only | Yes | Model untouched | Through the product tier, or as a new invariant under its aggregate | The handoff names the model items among its governing items | Four cells of the kinds table, one line of the layer table, one number of the import order |

## 5. Sources

General requirements engineering and domain-driven design, so no date limit applies. Quotations were fetched on 2026-12-25 unless a row says otherwise.

| Source | What it says | Bears on |
|---|---|---|
| Evans, [Domain-Driven Design Reference](https://domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf) (2015) | "Use the model as the backbone of a language." "Recognize that a change in the language is a change to the model." "Explicitly define the context within which a model applies." | A change of meaning must reach whatever is written in the word. Meaning is scoped by context in DDD, which v04 does not do (section 8) |
| Vernon, [Effective Aggregate Design, Part I](https://dddcommunity.org/wp-content/uploads/files/pdf_articles/Vernon_2011_1.pdf) (2011) | "An invariant is a business rule that must always be consistent." "Thus, aggregate is synonymous with transactional consistency boundary." "Just because you are given a use case that calls for maintaining consistency in a single transaction doesn't mean you should do that." | Aggregates follow invariants. A use case informs them and does not decide them |
| Zave and Jackson, Four dark corners of requirements engineering, ACM TOSEM 6(1), 1997, DOI 10.1145/237432.237434, quoted from [the author's page](https://pamelazave.com/fre.html) | "when it comes to requirements, the environment is not the most important thing--it is the *only* thing." | Knowledge of the domain stands beside the requirements. Neither derives from the other |
| Meyer, [A standard plan for modern requirements](https://bertrandmeyer.com/2021/09/13/standard-plan-modern-requirements/) (2021) | The Environment book holds constraints, assumptions, effects and invariants. The Goals book holds high-level usage scenarios, the System book detailed ones | Domain properties and scenarios live in separate books of one plan |
| Meyer, Bruel, Ebersold, Galinier and Naumchev, [The Anatomy of Requirements](https://arxiv.org/abs/1906.06614) (2019) | "All important components should appear in the glossary." Among the defects of a requirements document it lists "a term that appears repeatedly in an SRS but not as an entry in the glossary" | The vocabulary is its own element. A word in use without a definition is a defect, which the Naming criterion now asks reviewers for |
| Meyer, [Logical beats sequential](https://bertrandmeyer.com/?p=5997) (2022) | "Use cases, user stories and other forms of scenario only describe specific instances of behavior." | The strongest case for the model above the stories (section 6.1) |
| Naumcheva, Ebersold, Naumchev, Bruel, Galinier and Meyer, Object-Oriented Requirements, JOT 22(1), 2023, [announcement](https://bertrandmeyer.com/?p=6159), [arXiv 2209.02189](https://arxiv.org/abs/2209.02189v3) | "Use cases and user stories describe functional flows, not object types." | The same |
| Nuseibeh, [Weaving together requirements and architecture](https://oro.open.ac.uk/2213), Computer 34(3), 2001, DOI 10.1109/2.910904 | "the cornerstone of this process is that developers craft a system's requirements and its architecture concurrently" | Two views that grow side by side, neither one the root of the other |
| Patton, [User Story Mapping](https://jpattonassociates.com/user-story-mapping-presentation/) | "A user story map arranges user stories into a useful model to help understand the functionality of the system". It serves to "plan holistic releases" | The story map is a view for understanding and planning delivery |
| Rational Unified Process, task [Capture a Common Vocabulary](https://swi.cs.vsb.cz/RUPLarge/core.base_rup/tasks/capture_common_vocabulary_9BA76DA7.html) | "define a common vocabulary that can be used in all textual descriptions of the system" | The glossary serves every description, not one tier |

Not fetched today and cited from memory, without quotation: Larman, Applying UML and Patterns (2004), where the domain model and the use cases are built in parallel across iterations. van Lamsweerde, Requirements Engineering (2009), where the object model is derived from the goals. Mavin and others, EARS (2009).

None of these sources ranks stories above the model. They split between the model first (Meyer), the two side by side (Zave and Jackson, the standard plan, Larman, Nuseibeh by analogy) and the model derived from goals, which v04 calls intent and product (van Lamsweerde). All of them give the vocabulary to every description.

## 6. The strongest cases against

**6.1 The model above the story map.** Meyer's argument: a scenario is one instance of behaviour, and the abstract specification is the object model with its contracts. Ilya's own scenario points the same way: a fairly complete model early, stories later. What v04 keeps from this view: the rules live in EARS requirements and invariants, and an acceptance criterion is an instance that must agree with them (M5, Agreement). What it does not take: stories as children of model items. A story refines a functional requirement. Making it also refine an aggregate would have every story wait for the model, and would turn each concept a story discovers into an upward proposal that takes a direct human accept in every mode. The shared vocabulary, which is what model-first buys the story writer, now comes from the terms.

**6.2 The model below the story map, with optional story parents.** This was the canon until today, the view the paper thread sent at 08:19 UTC, and my own first answer at 08:21 UTC ("at or below"). I changed it after running what a story parent does (section 3) and after Neon held the peer placement in both of its answers. The story parent did three things. It reopened the model when the story changed. It put the model in `drift` when the story was removed. It let a story handoff reach domain code by descent. The first two are wrong for a structure that outlives the slicing of work, and the third is available by naming the model item in the handoff. It bought no trigger: a new story asked for no model work under any arrangement. What is lost: an invariant can no longer record the story whose criterion first stated it. It records the product requirement instead, or none beyond its aggregate.

**6.3 Explicit links, or markers in the text, in place of computed use.** Neon's blind answer proposed a `depends on` from each item to its terms, and its review proposed inline markers with a word scan as a hint. A link or a marker that is left out recreates the first row of section 3 in silence. A match on the words cannot be left out. It binds too much (section 8), which costs reviews and loses none. An author pays nothing for it.

**6.4 The term in the product tier.** Neon's blind answer, so that `vibe` and `dev` projects are not asked to accept a glossary. Neon withdrew it in its review: a term refines no capability, an intent parent would be invented, and an intent edit would then reopen everything the term binds.

**6.5 One language for each bounded context.** In DDD a word has its meaning inside a context. v04 has one language for the project and one term for each word. Two contexts that use one word for two things qualify it (`billing account`, `login account`). Scoping terms to contexts would need the contexts before the words, which reverses this decision. Left for v05.

**6.6 Nothing ties a story's criterion to an invariant it contradicts.** This is the strongest case against the peer placement. Neither item stands in the other's basis, so a change to one reopens no review of the other. What ties them is delivery, and the tie is mechanical (I7 `impact` and `scope`, which this decision does not touch). Run on the changed text:

| Step | Result |
|---|---|
| One handoff names a story, its criterion and the model items. Code and tests for both are accepted | The criterion and the invariant are `ok` |
| A human changes the invariant's meaning | The criterion goes to `unverified` and owes its evidence again. Evidence follows the whole basis of the submission that brought it |
| New model code under a handoff of the model items alone. The criterion's accepted test exercises that code | Rejected with `refresh`: the handoff has to name the criterion |
| The same code under a handoff that names both. The criterion's test fails | Rejected with `test failed` |
| The same handoff. The criterion's test passes | Accepted. The criterion is `ok` again |
| A handoff of the model items alone, where the criterion's test exercises no code of the model | Accepted. The criterion still owes its evidence |

Code that keeps the new rule and breaks the story does not land. Two things stay with reviewers: items that have no tests (an aggregate, an entity), and a criterion whose test exercises no code of the model. Rows 1, 2, 4 and 5 are `case_a_criterion_and_an_invariant_delivered_together_stand_together`. Rows 3 and 6 are probes with a developer's tool that lists only what it changed, because the harness's own tool lists every accepted test again and so asks for the refresh in both.

## 7. The change

| File | Section | Change |
|---|---|---|
| `codæ.md` | §3 | New principle **One language**: the contract defines the words it is written in, each definition is an item, and it binds every item that uses its word |
| Methodology | M1 | Row for the new principle |
| | M2 | An item has an optional title. Common items are intent constraints and terms |
| | M3 layers | "Intent → product → the story map and, beside it, the domain. UX lies below the story map" |
| | M3 kinds | `term` is a root kind of the intent tier with its words. The domain `term` row is gone. Bounded context: ≥1 product requirement. Aggregate and entity: no story parent. Invariant: may add product requirements |
| | M3 | New paragraphs **Language** and **Model and story map**. New relation row `binds`: term → every other item that uses it |
| | M4 | `graph` covers terms. The Naming criterion is stated on terms |
| | M5 | A term's words count as wording for the editorial class. New projects start at intent with its terms |
| | M6 | Intent is always human-owned, and with it every term |
| Implementation | I3 | Item field `words[]`. A term requires them, each holding a letter or digit, distinct under `fold`, and only a term carries them |
| | I5 | `fold(s)`, `whole(w,s)`. `fields` leaves out `words` beside title, aliases and text |
| | I6 | `uses(i,p)`. `binders` adds every term an item uses, and every term before a draft is known |
| | I7 | `structural`: two live terms that share a word give a blocking `graph` finding `word` |
| | I9 | `import_ready`: the domain tier ranks with the story map |

Unchanged: `pack_for`, `owes`, the modes, the tier names and ID prefixes, and every rule about parents, reviews and derivation that the paper thread measured (a parent's review ends when a child becomes current, and a derive draft is admitted one level at a time).

## 8. What it costs

Measured on the changed text.

**Reach of a new term, or of a change to its meaning.** A project of 70 items in three branches, every item reviewed, then one term added.

| The term's word is | Items that use it | Items with the term in their basis | Reviews ended |
|---|---|---|---|
| A word no item uses | 0 | 0 | 0 of 70 |
| A phrase one story uses | 1 | 1 | 2 of 70 (the story and its epic) |
| The noun of one branch of three | 12 | 19 | 20 of 70 |
| A phrase in one intent constraint | 1 | 65 | 70 of 70 |
| A word every requirement uses (`system`) | 11 | 64 | 69 of 70 |

The reach follows the word. An intent constraint binds every item below intent, so a term it uses reaches them all. That was already the price of changing such a constraint. Terms add two ways to pay it: defining a word late, and redefining it.

| Cost | What happens | How to keep it small |
|---|---|---|
| Late definition | A term for a word already in use ends the reviews that rest on its users | Write the terms with the first intent items. Add several terms in one change: the reviews end once |
| Executable evidence | A requirement with accepted code and a passing test goes to `unverified` and owes its review and its evidence again. The old code and tests, run again, restore `ok` | None. A run is cheap |
| Repairs after a redefinition | A bound item that a reviewer now finds wrong is repaired by an agent's proposal, which takes a direct human accept in every mode. A changed intent constraint already behaves so | Open question 4 |
| Too much binding | `in order to` binds a term `order`. `bank account` binds both `account` and `bank account`. `account_id` binds `account` | None needed. It costs reviews when that term changes |
| Too little binding | A form the term does not list (`contacts` beside `contact`, `accountId`) binds nothing | The Naming criterion asks every reviewer for it. Adding a form is editorial and reopens only the items that gain the binding |
| One term per word | Two meanings for one word are refused | Qualify the word |
| Handoffs | A handoff governed by a story alone may not write domain code | Name the bounded context among its governing items |
| Imports | A UX candidate waits for pending domain candidates, a level above it, though it does not derive from them | None. Harmless |
| First glossary | Every term takes a direct human accept, in `vibe` too | Intended: a human owns what the words mean |

## 9. Neon's review, finding by finding

Two runs of `gemini-4-neon-xhigh` through `agy` 1.6.4 on the Mac, each in a fresh session with no access to the repository: a blind answer to the bare question (`2026-12-25-d54-neon-blind.md`), then an adversarial review of my conclusion and the first diff (`2026-12-25-d54-neon-review.md`).

| Finding | Taken | What was done, or why not |
|---|---|---|
| Decision 1: term as an intent root | Agreed | Kept |
| Decision 2: keep the model below the story map | Disagreed, wants peers | **Taken.** Section 6.2 |
| Decision 3: find use by scanning text | Disagreed, wants inline markers | Not taken. Section 6.3 |
| Decision 4: one term per word | Agreed, asks to state the trade-off | Stated in sections 6.5 and 8 |
| Defect 1: `uses` ignores the title | Yes | `uses` reads title and text. Case `case_a_title_names_what_an_item_uses` |
| Defect 2: the Naming criterion bans `in order to` | Yes | Reworded: a use of a term's word "for a concept of the domain" carries its meaning |
| Defect 3a: `binders` without an item returns every term | No | By design: before a draft is known, any term may bind it. The recorded inputs keep the terms its items use. A handoff never takes this path |
| Defect 3b and counterexample 1: a term in an intent constraint reaches everything | Confirmed, not changed | The constraint's meaning rests on the word and the constraint binds every item below intent. Stated as a cost and pinned by a case |
| Defect 4: a phrase and a word inside it; words of punctuation alone | Half | A word now holds a letter or digit. A phrase that holds another term's word is allowed and both bind |
| Defect 5: underscore as a boundary; Unicode forms | Half | `fold` normalizes to form C. An underscore stays a boundary, so `account_id` binds |
| Defect 6: the `binds` row omits "other" and misstates spacing | Yes | Reworded |
| Defect 7: the Language paragraph misstates what ends | Yes | The paragraph no longer restates propagation. M2 Basis and M5 Propagation say it once |
| Defect 8: comma splice, cross-reference | Yes | Fixed |
| Section 4: adding a form should be no change of meaning | Yes | `words` is naming data. Case `case_the_words_of_a_term_are_naming_data` |
| Section 4: do test runs go stale | Answered by a run | Yes. Case `case_a_term_ends_executable_evidence_too` |
| Section 4: repairs after a term change take a direct accept | Confirmed, not changed | Open question 4 |
| Section 4: terms that define each other | Answered by a run | Allowed. Both become current in one pass and hold a review at once. Case `case_terms_may_define_each_other` |
| Section 5: stop, the reach is global | Measured, section 8 | The reach follows the word. A change of words alone is now editorial, which removes the frequent case |

## 10. Checks

| Check | Result |
|---|---|
| Cases on the changed text (`2026-12-25-d54-fixtures.py`) | 330 of 330: the 306 of D53, 14 of them adapted to a base project whose bounded context hangs from a product requirement, and 24 new ones |
| Named edits to the lines this decision wrote | 17 of 17 fail a case: 14 edits of the lines this decision wrote, and 3 older edits of the import order aimed again at its new line |
| Edits to the harness's own new code | 152 of 152 fail a case, 11 of them new |
| Sweep of `uses` and `binders` | Token edits 43 of 43. Node edits 43 of 43, 32 by an assertion and 11 by an error. No survivor |
| Full sweep, two seeds | Running at this commit |
| Probes of this decision (`2026-12-25-d54-probes.py`): reach, and a criterion against an invariant | Sections 8 and 6.6 |
| Probes of D52 on the changed text | Same verdicts as on 6b2104c. One difference: a product requirement that changes its meaning now also asks for the domain derivation, because the base project's bounded context hangs from it |
| Cases on the Mac | Asked for at this commit |

Not done: no review by Codex (it comes once, after Ilya's hand review). Neon reviewed the first diff. Its review of the final diff was asked for at this commit.

## 11. Open for Ilya

1. **The peer placement.** I recommend it. To restore the optional story parent, four cells of the kinds table change back and one case flips.
2. **Use by words alone.** I recommend it over markers and links.
3. **One language for the project.** I recommend it for v04 and would look at per-context terms for v05.
4. **Repairs after a term changes its meaning.** Today they take a direct accept in every mode, like repairs after a constraint changes. The alternative is to have the parents derive the bound items again under their own accept. I would leave it until a real project shows the cost.
5. **Release slices** (open since D53): whether a plan entry may carry a named slice with a target outcome.
