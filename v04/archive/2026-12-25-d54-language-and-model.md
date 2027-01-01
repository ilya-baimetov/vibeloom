# D54: the language first, the model beside the story map

> **Superseded in part by D55 (2026-12-25).** The domain tier now stands above the story map, and story-map and UX items depend on the domain items they rely on: see [the D55 note](2026-12-25-d55-order-and-dependencies.md). The language part of this note stands. Where it says the model stands beside the story map, or that story-map work reads the invariants or the whole model, it describes forms that D55 replaced. The last of them, the whole model read by story-map work, was never committed by itself.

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

They do feed each other, through four paths that form no cycle:

1. **The terms.** A story and an aggregate that use the same word are bound by the same term. A change to its meaning reopens both.
2. **The product tier.** What a story shows the product tier to lack goes up as a proposal, a human accepts it, and the model derives from it again. The same holds from the model to the story map.
3. **The model, read.** Story-map work reads the model, and a review holds a story-map item to its structure and its invariants (criterion Model). The model stands in no story's basis, so a rule that arrives or changes later reopens no story. The model does not read the story map.
4. **Delegated work.** A handoff that delivers a story takes among its governing items the bounded contexts whose code it changes and the invariants that code shall keep. Their tests then run against one body of code, and a criterion that contradicts an invariant fails there.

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
        (a handoff is governed by stories and by the model items it changes;
         story-map work reads the domain)
```

The same as a figure, beside the arrangement it replaces (`2026-12-25-d54-language-and-model.svg`):

![The tiers before and after D54: a term in the intent tier reaches every item that uses its words, the domain tier stands beside the story map, story-map work reads the domain, and a handoff takes stories and model items as governing items](2026-12-25-d54-language-and-model.svg)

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

| Placement of the model | The model derives from | Complete before the stories exist | What a new story reads of the model | A story is re-sliced or removed | A story shows a missing rule | A story's code reaches the model | Change to the canon |
|---|---|---|---|---|---|---|---|
| Above the story map | Product. Stories may then name model items as parents | Yes | The model items it names as parents, which stand in its basis | Model untouched | Upward proposal into the domain tier, a direct human accept in every mode | Needs a new scope rule: the story's parents are in its basis, their components are not in its slice | Tier order, story parents, import order, write scope |
| Below it, with optional story parents (the canon until today) | Product, and any story it names | Yes, if no model item names a story | Nothing, until a model item names it as a parent | Every model item that names the story is reviewed again or goes to `drift` | A derivation from the story, which then stands above the rule for good | By descent, where a model item names the story and a component names the model item | None |
| Beside it (this decision) | Product only | Yes | The whole model, as common items that stand in no basis | Model untouched | Through the product tier, or as a new invariant under its aggregate | The handoff names the model items among its governing items | Four cells of the kinds table, one line of the layer table, one number of the import order, one clause of the pack |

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

**6.6 A story's criterion against an invariant it contradicts.** This is the strongest case against the peer placement, and Neon's second review pressed it. Neither item stands in the other's basis, so a change to one reopens no review of the other. Two things tie them.

*Before code.* Story-map work reads the model as common items, and the review criterion Model asks that a story-map revision agree with its structure and its invariants. A story or a criterion is therefore written and reviewed with the model in view. The model is read and stands in no basis: a rule that arrives or changes later ends no review in the story map, which the methodology now says in so many words. The same already holds for what system-design work reads (the bounded contexts, the non-functional requirements). Binding instead would end story-map reviews at each change of a rule. On the 70-item project of section 8, with 13 items in the domain tier, the review pack of a story-map item grows from a median of 6 items to 19. The third form read the invariants alone, which gave 9. Neon's third review showed why that is too little: an invariant names its aggregate or one of its entities, which the reader could not see, and the structure of the model is itself a rule (an order has one address).

*At delivery.* The tie is mechanical (I7 `impact` and `scope`, which this decision does not touch). Run on the changed text:

| Step | Result |
|---|---|
| One handoff names a story, its criterion and the model items. Code and tests for both are accepted | The criterion and the invariant are `ok` |
| A human changes the invariant's meaning | The criterion goes to `unverified` and owes its evidence again. Evidence follows the whole basis of the submission that brought it |
| New model code under a handoff of the model items alone. The criterion's accepted test exercises that code | Rejected with `refresh`: the handoff has to name the criterion |
| The same code under a handoff that names both. The criterion's test fails | Rejected with `test failed` |
| The same handoff. The criterion's test passes | Accepted. The criterion is `ok` again |
| A handoff of the model items alone, where the criterion's test exercises no code of the model | Accepted. The criterion still owes its evidence |

Code that keeps the new rule and breaks the story does not land, where one handoff delivered both and the criterion's test exercises the model's code. Neon's second review named what the table leaves open, and it is right on each point: a model delivered before the story, under its own handoff, shares no submission with the criterion; a criterion's test that puts a stand-in in place of the model exercises no code of it; and nothing in the table runs before code. The reading rule above is the answer to the last. What stays with reviewers: an invariant changed after its stories were reviewed, items that have no tests (an aggregate, an entity), and a criterion whose test exercises no code of the model. Rows 1, 2, 4 and 5 are `case_a_criterion_and_an_invariant_delivered_together_stand_together`. Rows 3 and 6 are probes with a developer's tool that lists only what it changed, because the harness's own tool lists every accepted test again and so asks for the refresh in both.

## 7. The change

| File | Section | Change |
|---|---|---|
| `codæ.md` | §3 | New principle **One language**: the contract defines the words it is written in, each definition is an item, and it binds every item that uses its word |
| Methodology | M1 | Row for the new principle |
| | M2 | An item has an optional title. Common items are intent constraints and terms, and story-map work also reads the domain tier. Evidence inputs: identical uses of each term's words |
| | M3 layers | "Intent → product → the story map and, beside it, the domain. UX lies below the story map" |
| | M3 kinds | `term` is a root kind of the intent tier with its words. The domain `term` row is gone. Bounded context: ≥1 product requirement. Aggregate and entity: no story parent. Invariant: may add product requirements |
| | M3 | New paragraphs **Language** and **Model and story map**. New relation row `binds`: term → every other item whose title, text or reason for being untestable says one of its words as a whole word |
| | M4 | `graph` covers terms. The Naming criterion is stated on terms. New criterion **Model**: a story-map revision agrees with the structure and the invariants of the model |
| | M5 | A term's words count as wording for the editorial class, and what rests on an item whose use of a word appears or disappears is established again. New projects start at intent with its terms |
| | M6 | Intent is always human-owned, and with it every term |
| Implementation | I3 | Item field `words[]`. A term requires them, each holding a letter or digit, distinct under `fold`, and only a term carries them. A snapshot gains `uses[]`: item, term and folded word, in that order |
| | I5 | `fold(s)` (decomposed, full case folding, composed), `whole(w,s)` (no letter, combining mark, number or underscore beside the word). `fields` leaves out `words` beside title, aliases and text |
| | I6 | `uses(i,p)` gives the words of term `p` that item `i` says in its title, its text or its reason for being untestable. `binders` adds every term an item uses, and every term before a draft is known. `capture` records the uses and `same` compares them. `pack_for`: story-map work reads the domain tier |
| | I7 | `structural`: two live terms that share a word give a blocking `graph` finding `word` |
| | I9 | `import_ready`: the domain tier ranks with the story map |

Unchanged: `owes`, the modes, the tier names and ID prefixes, and every rule about parents, reviews and derivation that the paper thread measured (a parent's review ends when a child becomes current, and a derive draft is admitted one level at a time).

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

The language is opt-in by the word. With no terms nothing binds, and each term buys agreement on its word at the price of its reach.

| Cost | What happens | How to keep it small |
|---|---|---|
| Late definition | A term for a word already in use ends the reviews that rest on its users | Write the terms with the first intent items. Add several terms in one change: the reviews end once |
| Executable evidence | A requirement with accepted code and a passing test goes to `unverified` and owes its review and its evidence again. The old code and tests, run again, restore `ok` | None. A run is cheap |
| Repairs after a redefinition | A bound item that a reviewer now finds wrong is repaired by an agent's proposal, which takes a direct human accept in every mode. A changed intent constraint already behaves so | Open question 4 |
| Too much binding | `in order to` binds a term `order`. `bank account` binds both `account` and `bank account` | None needed. It costs reviews when that term changes |
| Too little binding | A form the term does not list (`contacts` beside `contact`) binds nothing, and neither does an identifier (`accountId`, `account_id`) | The Naming criterion asks every reviewer for it. Adding a form is editorial and ends only what rests on an item that says the new form |
| A reworded term | Reviews and evidence hold each use of a word. A confirmed rewording that drops or adds a word ends what rests on the items that say that word, and nothing else | None needed. Reordering the words, or adding a word nobody says, ends nothing |
| Story-map packs | Every story-map task reads the whole domain tier. With 13 domain items among 70, the review pack of a story-map item grew from a median of 6 items to 19 | The common items of a tier are the same for every task of that tier, so a host can cache them. If a model grows large, read only the model under the product requirements the target derives from |
| One term per word | Two meanings for one word are refused | Qualify the word |
| Handoffs | A handoff governed by a story alone may not write domain code | Name the bounded context among its governing items |
| Imports | A UX candidate waits for pending domain candidates, a level above it, though it does not derive from them | None. Harmless |
| First glossary | Every term takes a direct human accept, in `vibe` too | Intended: a human owns what the words mean |

## 9. Neon's review, finding by finding

Three runs of `gemini-4-neon-xhigh` through `agy` 1.6.4 on the Mac, each in a fresh session with no access to the repository: a blind answer to the bare question (`2026-12-25-d54-neon-blind.md`), an adversarial review of my conclusion and the first diff (`2026-12-25-d54-neon-review.md`), and a second review of the second form (below). The first table is the first review.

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

**The second review** (`2026-12-25-d54-neon-review2.md`, of the conclusion and the diff of b30b0a1, with the first review's findings and what was done with them). It found one blocker, and the blocker was real. What follows it is the third form of the change.

| Finding | Taken | What was done, or why not |
|---|---|---|
| Blocker: a word moves from one term to another through two confirmed rewordings and no review ends. Term A `[billing account, account]`, term B `[login]`, an item that says all three. A drops `account`, then B takes it. Evidence followed terms and not words | Yes | Reproduced on b30b0a1: both revisions were editorial and the reviews of the item and of its child stood. My own check of this point before the push had missed an item bound to both terms. Every snapshot now holds each use of a term's word as item, term and folded word (I3, I6 `capture`), and two snapshots are the same only when these are equal (I6 `same`). So the basis of a review, of a submission's evidence, of a request, a handoff's slice and a generation's inputs all end when a use appears or disappears. Cases `case_a_word_that_moves_between_terms_ends_what_read_it`, `case_a_term_reworded_where_no_item_reads_it_ends_nothing`, `case_a_use_that_changes_ends_executable_evidence_too`. Putting `words` back among the fields was the smaller repair. It would have made each added plural a change of meaning, and reopened every item the term binds |
| Major: `fold` normalized before folding the case, and a combining mark did not continue a word, so `i` was a whole word in `İ` | Yes | `fold` decomposes, folds the case and composes, which is the canonical caseless key of the Unicode Standard (section 3.13). A whole word has no letter, combining mark, digit or underscore beside it. Up to U+2FFF, 66 pairs of written forms of one letter that the old order told apart now fold together, and none the other way. Case `case_a_word_is_read_whatever_its_case_or_normal_form` |
| The underscore continues a word | Yes | This reverses my answer to the first review. `account_id` binds nothing, like `accountId` |
| Major: the Naming criterion banned a qualified phrase beside another term's bare word | Yes | Reworded: inside a longer phrase of another term the word carries that term's meaning. Both terms still bind the item |
| Major: the sentence on what a handoff names | Yes | "the bounded contexts whose code it changes and the invariants that code shall keep" |
| Major: the methodology does not say that a term has a word | Yes | The kinds row says at least one. That a word holds a letter or digit stays in I3 with the other shapes |
| Major: the review of a reworded term cannot see the items the term binds | No | After the repair it is not needed for soundness: each item whose use changes is reviewed again. As a view for the human it belongs to the build |
| Minor: codæ says "every item" | Yes | "every other item" |
| Minor: "at every tier" claims the code; a term's own words are not scanned for other terms' words | No | Items exist in the contract and the system design, and the tier definition says so. A phrase is its own meaning, and the Naming criterion now says it |
| Not taken before, argued again: a reviewed list on an item of the words that are no terms there, in place of markers | No, open question 2 | It would stop a word such as `order` in "in order to" from binding. It is additive, so it can come later, once a real project shows how often a word binds by accident |
| Not taken before, argued again: `binders` without an item returns every term | No | The author of a draft reads every term, so a draft in flight rests on every term until its items are known. Only generations in flight pay for it |
| Not taken before, argued again: the reach of a term through an intent constraint | No | Neon would let a term reach the items a constraint binds only when the constraint itself is revised. A term that changes its meaning changes what the constraint says with no revision of the constraint, and those items would never be read again |
| Attack on the peer placement: it loses the view between stories and invariants before code, the detection of a model that no story needs, and the descent of write scope | Half | Story-map work now reads the invariants (section 6.6). A model item is justified by its product requirement and outlives a story. A handoff names the bounded context |
| Stop: a late change to the language stops the project. One namespace forces renames as contexts emerge, the reach is 20 to 100 percent, and each repair takes a direct human accept in every mode | No | The reach ends model reviews and asks for test runs again. A human decides only where a reviewer dissents and an item has to change. A rename no longer slips through as wording, and a reworded term ends only what rests on the items that say the changed word. Delegating the accept of such repairs is open question 4 |

**The third review** (`2026-12-25-d54-neon-review3.md`, of the repair, with the second review's findings and what was done with them). No blocker. What follows it is the fourth form. I asked for no fourth review: the fourth form applies this review's own findings, and the one review by Codex comes after Ilya's hand review.

| Finding | Taken | What was done, or why not |
|---|---|---|
| The repair holds for the title and the text. Tried and blocked: a word that moves between terms in one or two steps, a phrase that masks a word, case and Unicode forms, a term's use of its own word | | Stands |
| A way round it through the reason why an item is untestable. `uses` did not read that reason, so a word in it could move between terms while the item's review stood | Yes | `uses` reads the title, the text and that reason. Case `case_a_reason_for_being_untestable_is_read_for_terms_too` |
| Major: `uses` does not remove duplicates | No | I3 requires the words of a term to be distinct under `fold`, so each appears once |
| Major: the Naming criterion says "and" where it means "except", and gives no precedence among nested phrases | Yes | "except inside a longer phrase of another term, where the longest phrase governs" |
| Major: story-map work reads bare invariants, whose subjects it cannot see. "each story" leaves out the criteria | Yes, and further | Story-map work reads the whole domain tier, and the Model criterion covers structure and invariants. "each story-map item" |
| Major: a handoff should name the aggregates and every invariant of those aggregates | Half | "the bounded contexts whose code it changes, the model items that code realizes and the invariants it shall keep". Which invariants a slice of work must keep stays with whoever issues the handoff |
| Major: M3 and M5 understate what ends when a use changes, and M6 still said "Editorial revisions aside" | Yes | M3: each use is an evidence input, so whatever rests on the item ends. M6 refers to the evidence inputs of M2 |
| Minor: the order of the uses in a snapshot | Yes | I3 states it |
| Minor: the Unicode classes behind `fold` and `whole` | Yes | Full case folding, Unicode whitespace, general categories L, M and N |
| Minor: `C++` is a whole word in `C+++` | No | Binding errs on the side of use |
| Reading the invariants in no basis is the wrong strength. Read more and say that the Model criterion is judged when a story is written or edited, or read less. Do not bind | Read more | As above. M3 says that the model stands in no story-map item's basis and that a later rule reopens none |

## 10. Checks

On the third form, unless a row says otherwise.

| Check | Result |
|---|---|
| Cases (`2026-12-25-d54-fixtures.py`) | 335 of 335: the 306 of D53, 14 of them adapted to a base project whose bounded context hangs from a product requirement, and 29 new ones |
| Named edits to the lines this decision wrote | 25 of 25 fail a case: 22 edits of its lines, and 3 older edits of the import order aimed again at its new line |
| Edits to the harness's own code | 155 of 155 fail a case, 14 of them new |
| Sweep of the five functions the third form changed (`uses`, `binders`, `capture`, `same`, `pack_for`) | Token edits 126 of 126. Node edits 184 of 184, 156 by an assertion and 28 by an error. No survivor |
| Full sweep, two seeds, on the second form (b30b0a1) | Named edits 263 of 263 and token edits 581 of 581 on both seeds. I stopped the node edits unfinished when the third form replaced the text |
| Full sweep, two seeds, on the third form | Running at this commit |
| The blocker of the second review (`2026-12-25-d54-flip-probe.py`) | On the second form both rewordings are editorial and both reviews stand through both. On the third form each rewording ends them. The sequence is also a case |
| Probes of this decision (`2026-12-25-d54-probes.py`): reach, and a criterion against an invariant | Sections 8 and 6.6. The same output on the second and third forms |
| Probes of D52 | The same verdicts as on 6b2104c, on both forms. One difference: a product requirement that changes its meaning now also asks for the domain derivation, because the base project's bounded context hangs from it |
| Cases on the Mac (Python 3.15.3) | 330 of 330 on the second form. Asked for again at this commit |

Correction, later the same day: the sweep and named-edit rows above say nothing about survivors. The mutation report gave all cases together 20 seconds, they took longer on these texts, and an edit that every case passed was counted as caught. The limit now holds for each case, and the sweep of the D55 text replaces these rows ([D55 note, section 11](2026-12-25-d55-order-and-dependencies.md)).

Not done: no review by Codex (it comes once, after Ilya's hand review). Neon reviewed the first and second forms. A short review of the repair was asked for at this commit.

## 11. Open for Ilya

1. **The peer placement.** I recommend it. To restore the optional story parent, four cells of the kinds table change back, with the case that refuses a story parent.
2. **What story-map work reads of the model.** New since the second form, and separable: one clause of I6 `pack_for`, one sentence each in M2 and M3, and the review criterion Model. Every story-map task reads the whole domain tier, in no basis. I recommend it. It is what lets a fairly complete model shape the stories that come after it, which is the scenario of the question. Measured on the 70-item project, as the median review pack of a story-map item: 6 items when nothing of the model is read, 9 with the invariants alone, 19 with the whole model. The alternatives: nothing; the invariants alone; only the model under the product requirements the target derives from, which is smaller and takes a helper and a clause in `near`; or the strong form, in which an invariant binds the story-map items that share a term with it. The strong form is the only one that reads a story again when a rule changes after it. It adds a fourth binder, widens the reach of every change to a rule, and puts the model before the story map in the order of an import. I would take it only if a real project shows rules changing under accepted stories. The reverse question is whether domain work should read the story map. I would not: what a story needs and the model lacks is a gap in the product tier, and the proposal that closes it keeps the product tier complete.
3. **Use by words alone.** I recommend it over markers and links. Neon's second review asks for a reviewed list on an item of the words that are no terms there. It is additive, and I would add it when a real project shows a word that binds by accident and costs something.
4. **One language for the project.** I recommend it for v04 and would look at per-context terms for v05.
5. **Repairs after a term changes its meaning.** Today they take a direct accept in every mode, like repairs after a constraint changes. Neon's stop objection rests on this. The alternative is to let the accept of the term's new meaning stand for the repairs a reviewer then agrees to. I would leave it until a real project shows the cost.
6. **Release slices** (open since D53): whether a plan entry may carry a named slice with a target outcome.
7. **Must every aggregate and entity be named by a term?** It would make the glossary cover the model mechanically, and close the defect that The Anatomy of Requirements names: a word in use with no entry. I would not for v04. Terms stay opt-in, and the Naming criterion already asks reviewers for it.
