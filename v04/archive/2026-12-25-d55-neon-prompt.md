# Review of a decision: where the domain model sits, and how UX joins it

You are asked for an adversarial review of a decision about a method for building software with coding agents under a contract ("the method"). Do not be agreeable. Everything you need is in this prompt. Read no files and run no tools.

## The question: the method's author, verbatim, four messages in order

> well domain model is clearly derived from intent and prd. so the question is which one is correct
> 1. intent -> prd -> dm -> usm
> 2. intent -> prd -> (dm <-> usm)
> the current ordering intent -> prd -> usm -> dm does not seem quite correct

> rereading the entire DM on any story change seems excessive - no?

> vertical slicing to reduce context size is very important

> what's wrong with strict ordering of dm->usm? there will be a semantic reconciliation anyway - both in case dm changes or usm changes

> i need you to evaluate this throroughly and make a really thought-through decision. perhaps runs some virtual/simulated tests (or call them thought experiments). and do not forget about ux artifacts - they need to be properly in the mix, too

Note: the canon had already moved before these messages. As it stands (below), the model sits beside the story map, not below it.

## The method as it stands: layers, tiers, kinds and relations (unchanged excerpt)


## M3. Layers, tiers and kinds

| Layer | Tiers | Authority | Role |
|---|---|---|---|
| Contract | Intent → product → the story map and, beside it, the domain. UX lies below the story map | Source of truth. Human-approved (M6) | Analyst, product manager, designer |
| System design | One tier, at C4 levels 1–3. The system context (C1) is a product view. Containers (C2) and components (C3) are declared | Agent-declared, independently reviewed, human-editable (M6) | Architect |
| Code | One tier: C4 level 4 signatures, the code behind them, tests, and the migrations, build and deployment configuration that components own | Delegated. Governed down to signatures | Developer |

**Intent by patterns.** A human supplies prose, exemplars, contrasts, deltas and mockups. Agents distil these into terms, capabilities, traits, constraints and scenarios for approval. Exemplars inform traits. Mockups inform screens and can guide product and story-map work.

**Kinds.** Counts apply to parents of the named kinds. “May add” allows optional parents. In both relationship columns, “+” joins required parts and “or” separates alternatives. A current item missing a required realization is uncovered. A stated reason why an EARS item is untestable stands in for its tests.

| Tier | Kind | Meaning | Form | Parents | Realized by |
|---|---|---|---|---|---|
| Intent | term | One meaning in the ubiquitous language, the vocabulary of every tier | structured, with every word or phrase that carries the meaning, at least one | root | — |
| Intent | capability | Something the product lets its users do | structured | root | functional requirement |
| Intent | trait | A differentiating quality the product must have | structured | root | any product kind |
| Intent | constraint | A hard limit, a default or a stack mandate | structured, typed as one of the three | root | product constraint or non-functional requirement |
| Intent | scenario | A user-level situation the product must handle | structured | ≥1 capability or trait | functional requirement |
| Product | objective | An outcome the product pursues | structured | ≥1 capability or trait | key result |
| Product | key result | A measurable target for an objective | structured, measurable | exactly 1 objective | metric |
| Product | metric | A measured quantity | structured, measurable | ≥1 key result, functional requirement or non-functional requirement | — |
| Product | functional requirement | A behaviour the product shall show | EARS | ≥1 capability, trait or scenario, may add objective | epic + tests |
| Product | non-functional requirement | A quality the product shall have | EARS | ≥1 constraint, trait or objective | tests |
| Product | product constraint | A limit on realization, optionally scoped to a container layer for a stack mandate | EARS | ≥1 constraint | tests |
| Story map | epic | A large body of user-facing work | structured | ≥1 functional requirement, may add objective | flow or story |
| Story map | flow | A user journey through an epic | structured | exactly 1 epic | story |
| Story map | story | One unit of user value | structured | ≥1 epic or flow, may add product kinds | acceptance criterion + plan citation (M4) |
| Story map | acceptance criterion | A condition a story's delivery shall meet | EARS | exactly 1 story | tests |
| Domain | bounded context | A part of the domain with one consistent model | structured | ≥1 product requirement | aggregate + a hosting component |
| Domain | aggregate | A cluster of domain objects changed as one unit | structured | exactly 1 bounded context | entity |
| Domain | entity | A domain object with identity | structured | exactly 1 aggregate | — |
| Domain | value object | A domain object defined by its value | structured | exactly 1 aggregate | — |
| Domain | invariant | A rule that holds for an aggregate in every state | EARS with subject the aggregate or one of its entities | exactly 1 aggregate, may add product requirements | tests |
| UX | screen | A place in the user interface | structured with optional mockups | ≥1 story | interaction |
| UX | interaction | A behaviour of a screen in response to a user | EARS with subject the screen or an actor on it | exactly 1 screen + ≥1 story or acceptance criterion | tests |
| UX | UX constraint | A rule every affected screen shall follow | EARS with subject "the user interface", a screen or an actor | ≥1 product constraint, non-functional requirement or story | tests |
| System design | external system | An actor or system outside the product that it interacts with | structured | ≥1 product requirement | — |
| System design | trust boundary | A line that data or control crosses under stated protections | structured, with one or more containers it separates | ≥1 non-functional requirement or product constraint | — |
| System design | container | A separately deployed unit | structured, with a container layer and deployment target in text | ≥1 product, domain or UX item | component, except in the infrastructure container layer |
| System design | component | The unit of ownership for generation, communication and change | structured, with owned code and dependencies and local notes in text | exactly 1 container + ≥1 product, domain or UX item | — |
| System design | interface | A surface a component exposes to others | structured | exactly 1 component | — |
| System design | system requirement | A behaviour or quality of the whole system, a container or a component | EARS with subject "the system", the container or the component | ≥1 product requirement, container or component, may add domain and UX items | tests |

Every EARS subject belongs to its tier. Product and story-map subjects are "the system" or an actor. Other tiers use the subjects in the kinds table.

**Language.** A term gives one meaning to its words, and each word belongs to one term. A term binds every other item that uses one of its words, at every tier, intent included, and so belongs to the basis of each. Its words are naming data: a revision that changes only them is editorial once its meaning is confirmed unchanged (M5), and the term then binds the items that use its words as they stand. Reviews and evidence hold each use of a word by the items they rest on (M2), and they end where such a use appears or disappears.

**Model and story map.** The domain tier holds the model: what the business is, whatever the order of delivery. The story map holds what users do, slice by slice. Both derive from the product tier and share the terms, and neither derives from the other. Story-map work reads the invariants of the model, so each story is written and reviewed within the rules of the business. What one of them shows the product tier to lack reaches the other through it, as an upward proposal and then a derivation. They meet in delegated work: a handoff that delivers a story takes among its governing items the bounded contexts whose code it changes and the invariants that code shall keep.

**Container layers.** Every container has one container layer, and its components share it. Among components, exactly those in the domain container layer derive from a bounded context, each from one, and so host it. Each context permits at most one such component. Only a structurally valid component supplies this realization. An architecture decision record keeps the stack choice for each container layer left open by stack mandates.

| Container layer | Holds | Bounded contexts |
|---|---|---|
| presentation | UI components such as pages, layouts and widgets | none |
| application | API surfaces, orchestration and backend-for-frontend handlers | none |
| domain | Service-shaped components, which may share a container or have one each | each component hosts exactly one |
| infrastructure | Platform services consumed through external dependencies, with zero components | none |

**Relations.**

| Relation | From → to | Invariant |
|---|---|---|
| derives from | item → its parents | Parents follow the kinds table. Derivation is acyclic, and every item reaches an intent root through it. |
| binds | term → every other item that uses it | An item uses a term when its title or text contains one of the term's words as a whole word, with no letter, combining mark, digit or underscore beside it. Case and Unicode normal form are ignored, and each run of whitespace reads as one space. Each word belongs to one live term. |
| binds | intent constraint → every item below intent | Limits and mandates always apply. A default applies except at an explicit departure. |
| binds | product constraint scoped to a container layer → container and component | Applies throughout that container layer. |
| binds | system requirement with subject "the system" → container and component | Applies throughout the system. |
| owns | component → code | Every code and test artifact has exactly one owning component, which makes it governed code. |
| depends on | component → component or external system and infrastructure container → external system | Every target is live. |
| departs from | item → default constraint | Every target is a live default. Each departure names the accepted decision record about the item that gives the reason. |
| separates | trust boundary → container | Every target is a live container. |
| realizes | signature → aggregate, entity, value object, invariant, screen or interface | Every governed public signature in a bound language realizes at least one live item. |

## Other rules that matter here (unchanged excerpts)

| Basis | Everything an item's meaning depends on: transitively, its parents, the items it depends on, departs from or separates, the items that bind it, and its child interfaces and system requirements. |
| Review | Independent judgment of an exact revision against the review criteria (M4), its basis, existing realizations and relevant code. It records agreement or reasoned dissent, any gap (an obligation the children leave unrefined), design judgments and any change of meaning from the base. |
| Generation | A task that writes pending revisions or a handoff. Downward derivation uses current sources. Each revision relates only to items in the task's pack, and a task that needs one more takes it among its governing items. An import candidate may also relate to the candidates written with it, taking parents from the earlier ones. Each revision records its sources: the basis of the items it relates to, apart from those the same generation also writes, with the decision records and code that a slice would hold for them. Failure leaves a trace and zero revisions. |
| Common items | The items every task of the tier reads: intent constraints and terms, or the whole intent tier for intent work. Story-map work also reads the invariants. System-design work also reads the system design, the non-functional requirements, the product constraints and the bounded contexts. |
| Near items | Each target's parents, its children, its siblings at the task's tier, its dependencies with their interfaces, the defaults it departs from, the containers it separates and the items that bind it. A review adds the revision's basis. A handoff adds its completion criteria and the items that the signatures in its write scope realize. |

| Faithful refinement | Each refinement preserves its parents’ meaning and stays within their obligations. |
| Tier boundary | Each item holds only its tier's detail and refers to items of other tiers through relations. |
| Model | A story-map revision holds within the invariants of the model. |

**Propagation.** A change affects the changed items, those whose basis includes them and, one hop from either group, their parents and the containers they separate. `reconciled` (M4) applies to each affected current or pending revision. Only Reconcile promotes. Resolution requires `ok` for every surviving affected revision.

**Typical starts.** New projects start at intent with its terms, existing ones with import. In `ux`, mockups lead product and story-map work. In `pm` and `ux`, product and UX evolve together until they agree.

**Modes.** Intent is always human-owned, and with it every term.

| Mode | Lead | Human-owned tiers |
|---|---|---|
| `vibe` | solo builder | intent |
| `pm` | product | intent, product, story map, domain, UX |
| `ux` | design | intent, UX, product |
| `dev` | technology | intent, system design |
| `expert` | architect | every contract tier and system design |

`pm` is the default. A query for status reports the counts of components, of humans who have decided and of disputes, which inform a human's choice of a broader mode. A human mode change enters the trace and immediately re-evaluates pending approvals. Current revisions keep their authority.

"Upstream accept" lets a downward derivation become current under the human's accept of its source, with an agreeing independent review. Derivation uses current sources only.

## The engine's own definitions (unchanged pseudo-code)

```pseudo
def binders(t,g,i=None):
    layer = container_layer(i,g) if i else None
    design = i.kind in ("component","container") if i else t == "system"
    out = set()
    for p in g.values():
        if p.kind == "term" and (not i or uses(i,p)):
            out.add(p.id)
        if p.kind == "constraint" and t != "intent" and (not i or p.id not in i.departs_from):
            out.add(p.id)
        if design and p.kind == "product_constraint" and p.container_layer and (
                not i or p.container_layer == layer):
            out.add(p.id)
        if design and p.kind == "system_requirement" and ears(p) and ears(p)[0].casefold() == "the system":
            out.add(p.id)
    return out


def inputs(i,g):
    return (set(relatives(i)) & g.keys()) | binders(tier(i.id),g,i) | {
        j.id for j in children(i,g) if j.kind in ("interface","system_requirement")}


def basis(ids,g):
    return closure(set(ids) & g.keys(),lambda k: inputs(g[k],g))


def near(ids,t,g):
    out = set()
    for k in ids & g.keys():
        i = g[k]
        out.update(inputs(i,g))
        for j in g.values():
            ps = set(j.derives_from)
            if (k in ps or (tier(j.id) == t and ps.intersection(i.derives_from) & g.keys())
                    or (j.kind == "interface" and ps.intersection(i.depends_on) & g.keys())):
                out.add(j.id)
    return out


def pack_for(task,t,roots,b,live,a):
    g = live | {k.id:revision_view(k) for k in roots}
    targets = ids_of(roots)
    if task == "derive":
        targets |= {j.id for j in g.values() if tier(j.id) == t and targets.intersection(j.derives_from)}
    if task == "handoff":
        targets = design(targets,g,True)
    common = {i.id for i in live.values() if
              (tier(i.id) == "intent" if t == "intent" else i.kind in ("constraint","term"))
              or (t == "usm" and i.kind == "invariant")
              or (t == "system" and (tier(i.id) == "system" or i.kind in
                  ("bounded_context","non_functional_requirement","product_constraint")))}
    around = near(targets,t,g)
    touched = []
    if task == "handoff":
        touched = [d for d in a.declared if inside(d.artifact,scope_paths(b))]
        around |= criteria(b) | {k for d in touched for k in d.realizes if k in g}
    if task == "review":
        around |= ids_of(b.items)
    linked = targets if task == "review" else targets | around
    bases = [item_rev(x.id,x.base) for x in map(state,roots) if x.base is not None
             and (task == "review" or x.lifecycle == "pending")]
    return pack(task,t,roots,
                sorted(ref(live[k]) for k in common),
                sorted(ref(g[k]) for k in around - targets - common),
                record_ids(common | targets | around),
                [d for d in a.declared if d in touched or linked.intersection(d.realizes)],
                sorted(bases),sorted(ref(g[k]) for k in targets),
                key(latest_review(state(roots[0]))) if task == "round" else None)


def admissible(u,z,g,p):
    if not z.ok or not known(z): return False
    if u.task == "handoff":
        return not z.items and nonblank(z.goal) and all(
            xs and all(nonblank(v) for v in xs) for xs in (z.reasons,z.invariants))
    own = ids_of(z.items)
    if len(own) != len(z.items) or (own and u.task != "derive" and not nonblank(z.reason)):
        return False
    read = ids_of(p.targets + p.common + p.near)
    scan = u.task == "import"
    if scan and (not z.summary or z.summary.candidates != len(own) or own & known_ids()):
        return False
    eligible = read | own if scan else read
    for i in z.items:
        if tier(i.id) != u.tier or not set(i.derives_from) <= read or not set(relatives(i)) <= eligible:
            return False
        if scan:
            if not z.evidence.get(i.id): return False
            read.add(i.id)
        elif i.id in known_ids() and i.id not in read:
            return False
        if u.task == "derive" and u.roots[0].id not in (
                i.derives_from + (g[i.id].derives_from if i.id in g else [])):
            return False
    return True


def walk(ids):
    out = set(ids)
    for g in projections():
        for i in g.values():
            if basis({i.id},g) & ids:
                out.update([i.id] + i.derives_from + i.separates)
    return out


```

## The decision under review, with its runs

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
3. **A story change re-asks its model items.** S3, S4 and S13: B′ also ends the reviews of the model items a story derives from. This is the author's "↔": the model is asked whether it still serves the changed story, and an upward proposal follows if not. The other stories on the same aggregate keep their reviews (S13).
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

## What to answer

1. Is the decision right? Agree or disagree with strict domain → story map → UX with the scoped read (B′), against A (as the method stands) and D (peers with a cross relation in the basis). Give the reason that decides it.
2. Attack the runs: where do the counts mislead (the shop, the one web component, what "reviews ended" means), and what scenario would reverse the result? Give one concrete counterexample if you have one, traced through `basis`, `near`, `pack_for` and `walk`.
3. The scoped read: is "model items that share a product requirement with the targets" the right scope? What does it miss or over-include? Is the second-root rule for cross-context stories workable?
4. UX: is UX properly placed? Consider screens and interactions under stories, UX constraints (read by UX work, binding only named screens), mockup-led work in `ux` mode, and the review load on human-owned screens.
5. Defects in §6, the changes to make, with a severity (blocker, major, minor) and replacement text.
6. The one objection that should stop the change, if there is one.

Write Markdown, at most 1,200 words. State what you are unsure of.
