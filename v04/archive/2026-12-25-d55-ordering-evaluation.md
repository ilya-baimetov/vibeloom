# D55 (working name) · Where the domain model sits, with UX in the mix: runs and a decision

Ilya, 2026-12-25. 10:50Z: "well domain model is clearly derived from intent and prd. so the question is which one is correct 1. intent -> prd -> dm -> usm 2. intent -> prd -> (dm <-> usm) the current ordering intent -> prd -> usm -> dm does not seem quite correct". 10:52Z: "rereading the entire DM on any story change seems excessive - no?" and "vertical slicing to reduce context size is very important". 10:54Z: "what's wrong with strict ordering of dm->usm? there will be a semantic reconciliation anyway - both in case dm changes or usm changes". 10:56Z: "i need you to evaluate this throroughly and make a really thought-through decision. perhaps runs some virtual/simulated tests (or call them thought experiments). and do not forget about ux artifacts - they need to be properly in the mix, too".

Written by Claude on the Mac, measured on the canon at `9173920` (D54 third form) with its own engine. The runs are `2026-12-25-d55-ordering-experiment.py`; nothing here changes a canon file. "D55" is a working name: the register's numbering belongs to whoever writes the canon change.

## 1. Decision

**Strict order, with a scoped read: intent → product → domain → story map → UX.**

1. A story may add model items (bounded context, aggregate, entity, value object, invariant) as parents beside its epic or flow. A story that touches no domain stands on its epic alone.
2. Story-map work reads the model items that share a product requirement with its targets, not every invariant. That read is what lets an agent name a model parent at all (§3, run 3), and it keeps the pack the same size however large the model grows (run 6).
3. A story that spans contexts is derived by a task that takes the other context's model item as a second root.
4. UX stays below the story map and inherits the model through the stories. UX work reads the UX constraints, and a UX constraint binds only the screens it names; a constraint on "the user interface" as a whole is held by its tests, not by binding (run 8).
5. Terms stay intent roots (D54).

## 2. Candidates

| | Form | A story's basis holds of the model | A story-map pack holds |
|---|---|---|---|
| A | D54 as committed: model beside the story map, both from the product tier; review criterion Model | Nothing | Every invariant |
| B | Domain above the story map; model items optional story parents; no model read | Its model parents | No model item |
| B′ | As B, with the scoped read | Its model parents | Model items sharing a product requirement with the targets |
| C | As B′, with a model parent required on every story | Its model parents | As B′ |
| D | Peers, linked by a new relation "story touches model item" in the basis, not in derivation | The linked items | As B′ |

C fails on the sign-up story, which touches no domain. D matches B′ for a model change and differs where derivation matters; §5 says how.

## 3. Runs

The shop: the harness's base project (13 items) plus 47: one capability, one trait and one constraint; four functional requirements and one accessibility requirement; three bounded contexts (Ordering, Billing, Fulfilment), each with an aggregate, an entity and an invariant; four epics, each with one story and one acceptance criterion (the pay story spans Ordering and Billing; the sign-up story touches no domain); a screen and an interaction per story and one UX constraint; one domain container with three components and one web container whose single component derives from all four screens. Every item is reviewed before each change. "Reviews ended" counts items whose latest review no longer stands after the change: each will be reviewed again; none is unapproved.

**Run 2: one change each** (of 59 reviews).

| Scenario | A: in basis | A: ended | B′: in basis | B′: ended |
|---|---|---|---|---|
| S1 the Billing invariant changes meaning | 0 | 1 | 5 | 12 |
| S2 the Cart aggregate changes meaning | 2 | 3 | 12 | 20 |
| S3 a one-context story changes | 4 | 9 | 4 | 11 |
| S4 the two-context story changes | 4 | 9 | 4 | 12 |
| S5 the domain-free story changes | 4 | 9 | 4 | 9 |
| S6 a screen changes | 2 | 7 | 2 | 7 |
| S7 the UX constraint changes | 0 | 1 | 0 | 1 |
| S8 an epic changes | 5 | 10 | 5 | 13 |
| S9 a requirement changes | 11 | 17 | 11 | 18 |
| S10 a new term `cart` | 11 | 19 | 14 | 21 |
| S11 a new term `parcel` | 8 | 14 | 8 | 14 |
| S12 a new term `contrast` | 1 | 2 | 1 | 2 |

The single web component derives from every screen, so any change that reaches it re-opens all four screens (M5: one hop to parents) in both forms. That inflates the UX counts equally.

**Run 3: can an agent derive a story that names a model parent?** B: no; the draft is refused, because a draft may relate only to items its pack shows and B's pack shows no model item. B′: yes, for the Billing invariant from the Paying epic. B′, the Cart aggregate (another context) from the Paying epic: refused; with the Cart aggregate as a second root of the task: admitted.

**Run 4: a missing link.** In B′ with the pay story naming no model parent, S1 ends one review, as in A. A missing link costs what A costs everywhere, no more, and the scoped read still shows the invariant to the next writer of the story.

**Run 5: a hub aggregate** (ten more stories on Cart, of 79 reviews). S2 in A ends 3, in B′ 40 (26 on the story map). One hub story changing ends 2 in A and 3 in B′: its epic, its criterion and the Cart aggregate. The other hub stories keep their reviews.

**Run 6: pack size of a story derivation from the Paying epic.**

| Contexts in the model | A: pack | A: model items | B′: pack | B′: model items |
|---|---|---|---|---|
| 3 | 11 | 3 | 17 | 8 |
| 12 | 20 | 12 | 17 | 8 |
| 30 | 38 | 30 | 17 | 8 |

**Run 7: removal.** With the Charge aggregate removed in B′, the graph check blocks the pay story ("missing DOM-021") until it is re-derived or relinked. In A nothing on the story map notices.

**Run 8: the UX binding** (a UX constraint on "the user interface" binding every screen and interaction, a variant of `binders`). S7 then ends 23 reviews instead of 1: all screens and interactions, but also every story above a screen (one hop) and the components and containers that derive from screens. A new term `contrast` used only by that constraint ends 24 instead of 2. This is the shape of D54's 70-of-70 intent-constraint result.

**Run 9: mode `ux`.** In S1 under B′, five reviews end on the UX tier, which `ux` mode gives to a human. The screens stay current; their reviews are owed again, and a dissent reaches the human as an attention entry.

## 4. What the runs show

1. **A misses real drift at contract time.** S1 changes the Billing invariant to "a charge shall never exceed the cart total plus fees". The pay story's criterion says "the system shall charge the cart total", now likely wrong. In A one review ends, the aggregate's; the story, its criterion, the checkout screen and its interaction keep theirs. A catches the disagreement later, when one handoff delivers both and the criterion's test runs against the domain code (D54 probes, part 4), and not at all if they are delivered apart and the test mocks the domain. B′ ends exactly those reviews (USM-021, USM-022, UX-020, UX-021), plus the epic and the Cart aggregate one hop up and the web component's screens. codæ's "False positives beat false negatives" decides for B′.
2. **B′'s extra reviews land on items that rest on the change.** S2 reaches the two stories that use the cart and their criteria and screens, not the parcel story.
3. **A story change re-asks its model items.** S3, S4 and S13: B′ also ends the reviews of the model items a story derives from. This is Ilya's "↔": the model is asked whether it still serves the changed story, and an upward proposal follows if not. The other stories on the same aggregate keep their reviews (S13).
4. **The cost is fan-out from model changes.** Ten stories on one aggregate make a meaning change of that aggregate cost 40 reviews (run 5). On a large project this is the main cost. Editorial model changes stay free.
5. **Vertical slicing holds only with the scoped read.** A's pack grows with the whole model (11, 20, 38). B′'s stays at 17 (run 6). B without the read cannot derive a model-linked story at all (run 3).
6. **UX gets the business rules in its basis.** The checkout interaction's basis holds the Billing and Ordering contexts, the Cart and Charge aggregates and the charge invariant in B′ and no model item in A. A screen that shows a cart limit or a charge total is checked against the rule only in B′.
7. **A global UX constraint must not bind.** Today a UX constraint binds nothing (S7: one review ends). Binding "the user interface" to every screen re-opens stories and components for a contrast ratio (run 8). Its tests are the right check; UX work should read the constraints, and a constraint should bind the screens it names.

## 5. Thought experiments

| | Situation | A | B′ |
|---|---|---|---|
| T1 | Greenfield, `pm` mode, first slice | Stories and model derive in parallel from the PRD; the human approves both | The slice's contexts and invariants derive first, then its stories: only what the first epic's requirements reach. One approval step more per slice; upstream accept carries later derivations |
| T2 | `ux` mode, mockups first; story map and domain agent-owned | Mockups inform screens, which need stories | Same; the agent derives the model slice before the stories, with no extra human decision. The screens get the rules in their basis (run 9) |
| T3 | A story finds a concept the model lacks (gift wrapping) | Upward proposal to the PRD | The story stands on its epic; an upward proposal adds the aggregate; a relation change links the story. Same human decision |
| T4 | An aggregate is split | Stories keep their reviews | A relation change: the stories on the old aggregate are affected and relinked or re-derived (run 7 for the removal half) |
| T5 | Brownfield import | Model and stories share rank 2 in `import_ready` | Domain 2, story map 3, UX 4. Code shows the model most directly, so importing it first matches what code can tell |
| T6 | A story with no domain | Fine | Fine: model parents are optional. C refuses it |
| T7 | A story spans two contexts | — | The second context's item must be a root of the task (run 3). One more decision for the agent, none for the human |

**Against D.** D needs a new relation kind, its own invariant and its own propagation. What derivation brings in B′ and D lacks: a story is a child of its model items, so the model item's review covers it (M2 Review, direct children); a story change re-asks its model items (point 3); a model accept can carry a re-derived story under upstream accept (M6), as an epic's accept does today. Each of these is intended. Not run: upstream accept of a story under a model accept.

## 6. Changes to make (for the author of the canon)

1. M3 Contract row: "Intent → product → domain → story map → UX." I9 `import_ready` ranks: domain 2, story map 3, UX 4.
2. M3 kinds, story: "≥1 epic or flow, may add product kinds and bounded contexts, aggregates, entities, value objects and invariants". Harness `PARENTS["story"]`.
3. M2 Common items: replace "Story-map work also reads the invariants" with "Story-map work also reads the model items that share a product requirement with its targets"; I6 `pack_for` as in the experiment's `READ_SCOPED`. Add: "UX work also reads the UX constraints."
4. Remove the review criterion Model; Faithful refinement holds a story to its parents, model parents included.
5. Rewrite the M3 paragraph "Model and story map": the model states what the business is; a story derives from the model items it touches, so a change of the model re-opens the stories under it and a change of a story re-asks its model items; a story may stand on its epic alone where no domain is involved; a story that spans contexts takes the other context's items as roots of its task.
6. M3 relations: "binds | UX constraint whose subject names a screen → that screen and its interactions". A constraint on "the user interface" is held by its tests.
7. Cases: the D54 cases that hang model items beside the story map change; runs 2 to 8 become cases.

## 7. Costs, risks, what is not shown

- **Fan-out.** A meaning change of a busy aggregate re-opens every story on it (run 5). The reviews are owed, not lost approvals, but on a large project they are the main cost.
- **Model before stories, per slice,** in `pm` mode. Vertical slices and stories that stand on their epic keep it small.
- **Links can be missing.** Run 4: then B′ is no better than A for that story. The scoped read still shows the writer the rules; Faithful refinement and the handoff's write scope are the checks.
- **Cross-context stories need the extra root** (run 3). An agent that forgets it is refused, which is loud, not silent.
- **Not shown:** a large project, upstream accept under a model accept, the named-screen UX binding (only the global variant was run), and form D (argued, not run). One shop, one web component.

## 8. Against this decision, at its best

A keeps discovery fast: stories move freely and a model refactor never touches them. If a team's model churns weekly, B′ turns every churn into story reviews, 40 for one busy aggregate. The reply: those reviews are the drift checks codæ exists for, each sits on an item that rests on the change, and A pays for its speed with drift it finds only at handoff or never. A team that wants A's speed for a story can leave it on its epic alone.

## 9. Revised after Neon's review: the decision is D

Neon's review (`2026-12-25-d55-neon-review.md`) argued for D: B′ overloads `derives_from`, whose one-hop `walk`, child loading in `near`, target expansion in `pack_for` and upstream accept all follow it. I then ran D in the experiment (a story's `depends_on` stands in for the link; two in-memory patches). Results:

| Run | B′ | D |
|---|---|---|
| S1 Billing invariant: in basis / reviews ended | 5 / 12 | 5 / 11 (Cart no longer re-opened) |
| S2 Cart aggregate | 12 / 20 | 12 / 18 |
| S4 two-context story | 4 / 12 | 4 / 9 (no model review ended) |
| S8 Paying epic | 5 / 13 | 5 / 10 (no epic-to-model bounce) |
| Hub: Cart change, of 79 | 40 | 38 |
| Hub: derivation pack with Cart as a second root | 41 items | 32 items |
| Pack from the Paying epic, 3 / 12 / 30 contexts | 17 / 17 / 17 | 16 / 16 / 16 |
| Removal of the Charge aggregate | story blocked | story blocked |

D keeps all the drift detection of B′ (identical "in basis" counts, UX inherits the rules, removal blocks) and drops B′'s false positives. What D gives up is the automatic re-review of a model item when a story changes; the story's own review sees its model items in its basis and raises an upward proposal instead.

**Decision.** Intent → product → domain and story map as peers → UX below the story map. A story links the model items it touches through a new relation, `touches | story → bounded context, aggregate, entity, value object or invariant | every target is live`, in `relatives` and so in the basis; no change to story parents. Story-map work reads the scoped model (model items sharing a product requirement with its targets) plus an index of all bounded contexts and aggregates, so a cross-context link can be found without a second root. Keep the review criterion Model, reworded: "A story-map revision links every model item it touches and holds within their invariants." Domain-first stays the default order of work per slice and in `import_ready`. UX constraints: UX work reads them and their tests verify the screens; a global binding (run 8) is not taken. Open: screens shared by many stories bounce changes to sibling stories (all forms), and upstream accept was not run.
