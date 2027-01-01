# Where the domain model sits: a design question for an independent answer

You are asked for an independent, adversarial answer to a design question about a method for building software with coding agents under a contract ("the method"). Do not assume the present design is right. Answer from first principles and from the requirements-engineering and domain-modelling literature. Everything you need is in this prompt. Read no files and run no tools.

## The question, as the method's author asked it

> We can write an intent for the full app, and perhaps even a fairly complete PRD, and then we can progressively build out the user story map (USM), and perhaps a fairly complete domain model. Should the domain model be above, below or on the side of the USM in the tier hierarchy? "On the side" means a peer.
>
> It is a fairly fundamental question, it gets to the very core of the methodology. Do the USM and the domain model both feed into each other, or perhaps the domain model (as a ubiquitous language) should come first?

## What the method says today

A contract is a graph of typed items in tiers. Children derive from parents. A human approves contract items. Agents derive, review and build under it. Excerpts from the method's own text follow, unchanged.

### Layers and tiers

| Layer | Tiers | Authority | Role |
|---|---|---|---|
| Contract | Intent → product → story map → domain and, beside it, UX | Source of truth. Human-approved (M6) | Analyst, product manager, designer |
| System design | One tier, at C4 levels 1–3. The system context (C1) is a product view. Containers (C2) and components (C3) are declared | Agent-declared, independently reviewed, human-editable (M6) | Architect |
| Code | One tier: C4 level 4 signatures, the code behind them, tests, and the migrations, build and deployment configuration that components own | Delegated. Governed down to signatures | Developer |

### Kinds

**Kinds.** Counts apply to parents of the named kinds. “May add” allows optional parents. In both relationship columns, “+” joins required parts and “or” separates alternatives. A current item missing a required realization is uncovered. A stated reason why an EARS item is untestable stands in for its tests.

| Tier | Kind | Meaning | Form | Parents | Realized by |
|---|---|---|---|---|---|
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
| Domain | term | A word of the ubiquitous language | structured | ≥1 story or product requirement | — |
| Domain | bounded context | A part of the domain with one consistent model | structured | ≥1 story or product requirement | aggregate + a hosting component |
| Domain | aggregate | A cluster of domain objects changed as one unit | structured | exactly 1 bounded context, may add stories | entity |
| Domain | entity | A domain object with identity | structured | exactly 1 aggregate, may add stories | — |
| Domain | value object | A domain object defined by its value | structured | exactly 1 aggregate | — |
| Domain | invariant | A rule that holds for an aggregate in every state | EARS with subject the aggregate or one of its entities | exactly 1 aggregate, may add stories and product requirements | tests |
| UX | screen | A place in the user interface | structured with optional mockups | ≥1 story | interaction |
| UX | interaction | A behaviour of a screen in response to a user | EARS with subject the screen or an actor on it | exactly 1 screen + ≥1 story or acceptance criterion | tests |
| UX | UX constraint | A rule every affected screen shall follow | EARS with subject "the user interface", a screen or an actor | ≥1 product constraint, non-functional requirement or story | tests |
| System design | external system | An actor or system outside the product that it interacts with | structured | ≥1 product requirement | — |
| System design | trust boundary | A line that data or control crosses under stated protections | structured, with one or more containers it separates | ≥1 non-functional requirement or product constraint | — |
| System design | container | A separately deployed unit | structured, with a container layer and deployment target in text | ≥1 product, domain or UX item | component, except in the infrastructure container layer |
| System design | component | The unit of ownership for generation, communication and change | structured, with owned code and dependencies and local notes in text | exactly 1 container + ≥1 product, domain or UX item | — |
| System design | interface | A surface a component exposes to others | structured | exactly 1 component | — |
| System design | system requirement | A behaviour or quality of the whole system, a container or a component | EARS with subject "the system", the container or the component | ≥1 product requirement, container or component, may add domain and UX items | tests |

### Relations

**Relations.**

| Relation | From → to | Invariant |
|---|---|---|
| derives from | item → its parents | Parents follow the kinds table. Derivation is acyclic, and every item reaches an intent root through it. |
| binds | intent constraint → every item below intent | Limits and mandates always apply. A default applies except at an explicit departure. |
| binds | product constraint scoped to a container layer → container and component | Applies throughout that container layer. |
| binds | system requirement with subject "the system" → container and component | Applies throughout the system. |
| owns | component → code | Every code and test artifact has exactly one owning component, which makes it governed code. |
| depends on | component → component or external system and infrastructure container → external system | Every target is live. |
| departs from | item → default constraint | Every target is a live default. Each departure names the accepted decision record about the item that gives the reason. |
| separates | trust boundary → container | Every target is a live container. |
| realizes | signature → aggregate, entity, value object, invariant, screen or interface | Every governed public signature in a bound language realizes at least one live item. |
| verifies | test → EARS item | Every test names at least one live EARS item. A negative test also marks the items whose unwanted condition it triggers. |
| exercises | test → code | Every test names the code it exercises. |
| enforces | code contract → EARS item | Every governed code contract names every item it enforces, and each is a live EARS item. |
| cites | plan entry → contract items and decision record → items | A plan entry cites at least one live contract item. A decision record cites known items. |
| informs | provenance → item | Provenance is attached to the items it informs and stays unchecked. |

### Concepts that matter here

| Concept | Definition |
|---|---|
| Basis | Everything an item's meaning depends on: transitively, its parents, the items it depends on, departs from or separates, the items that bind it, and its child interfaces and system requirements. |
| Review | Independent judgment of an exact revision against the review criteria (M4), its basis, existing realizations and relevant code. It records agreement or reasoned dissent, any gap (an obligation the children leave unrefined), design judgments and any change of meaning from the base. |
| Common items | The items every task of the tier reads: intent constraints and domain terms, or the whole intent tier for intent work. System-design work also reads the system design, the non-functional requirements, the product constraints and the bounded contexts. |
| Near items | Each target's parents, its children, its siblings at the task's tier, its dependencies with their interfaces, the defaults it departs from, the containers it separates and the items that bind it. A review adds the revision's basis. A handoff adds its completion criteria and the items that the signatures in its write scope realize. |

| Evidence input | Allowed differences |
|---|---|
| Applicable items, including bindings | Editorial revisions only, with identical membership. |
| Relevant decision records | Only the review’s own design justification may be added. A change to decision records alone leaves a confirmed failure decisive. |
| Accepted code | Identical relevant paths, contents, roles, authorship and links. Reviews use only directly linked tests, signatures and code contracts plus a component’s own paths. Plan edits preserve slices and executable evidence. |

### Review criteria that matter here

| Criterion | Holds when |
|---|---|
| Tier boundary | Each item holds only its tier's detail and refers to items of other tiers through relations. |
| Naming | Names follow the ubiquitous language and stay consistent across tiers. |

### Change

| Revision origin | Meaning |
|---|---|
| Human edit | A human's change to an item, including its deletion. On a contract item it is a codæ mend. |
| Downward derivation | An agent's refinement of current items into their children. |
| Upward proposal | An agent's change to an upstream item that captures downstream behaviour. |
| Agent-initiated proposal | Any other change an agent proposes, such as a repair or an alternative from a model round. |
| Import candidate | An item an agent proposes from existing code (M8). |

**Change classes.** Editorial classification requires unchanged structure and independent confirmation of unchanged meaning before promotion.

| Class | Covers | Effect below |
|---|---|---|
| editorial | Typos, formatting and wording with unchanged meaning | Tests, runs and reviews below stay current without re-derivation. |
| meaning | Any change of behaviour, kind or attributes, and every change whose class is unsettled | Children are re-derived. Evidence below becomes unverified. |
| relation | A changed parent or other relation of an item | The former and new endpoints and their dependents are affected. |
| addition | A new item | The item's parents gain an obligation. The item stays uncovered until its realization exists. |
| removal | A deleted item | Everything that still cites the item fails its checks until it is re-derived or removed. Obsolete descendants are proposed for removal. |

**Typical starts.** New projects start at intent, existing ones with import. In `ux`, mockups lead product and story-map work. In `pm` and `ux`, product and UX evolve together until they agree.

**Propagation.** A change affects the changed items, those whose basis includes them and, one hop from either group, their parents and the containers they separate. `reconciled` (M4) applies to each affected current or pending revision. Only Reconcile promotes. Resolution requires `ok` for every surviving affected revision.

### Human control

**Modes.** Intent is always human-owned.

| Mode | Lead | Human-owned tiers |
|---|---|---|
| `vibe` | solo builder | intent |
| `pm` | product | intent, product, story map, domain, UX |
| `ux` | design | intent, UX, product |
| `dev` | technology | intent, system design |
| `expert` | architect | every contract tier and system design |

`pm` is the default. A query for status reports the counts of components, of humans who have decided and of disputes, which inform a human's choice of a broader mode. A human mode change enters the trace and immediately re-evaluates pending approvals. Current revisions keep their authority.

**Approval paths**

| Origin | Becomes current through |
|---|---|
| Human edit | A direct accept. |
| Downward derivation in the first generation of a tier human-owned at promotion | A direct accept. First generation includes all revisions created before the tier’s first promotion. |
| Any other downward derivation | A direct accept, or its upstream accept. |
| Upward proposal | A direct accept. Model agreement only proposes. |
| Agent-initiated proposal | A direct accept. |
| Import candidate | A direct accept, top-down (M8). |

An upstream accept applies only to a sole pending revision that keeps the accepted source as a parent or removes its item, with an agreeing current independent review and consistent executable evidence. Editorial revisions aside, it holds while the slice of its generation and its own sources are unchanged and each item it relates to that the same generation also revised is current at that revision.

### The engine's own definitions (pseudo-code)

```pseudo
def children(i,g):
    return [j for j in g.values() if i.id in j.derives_from]

def relatives(i):
    return i.derives_from + i.depends_on + list(i.departs_from) + i.separates

def binders(t,g,i=None):
    layer = container_layer(i,g) if i else None
    design = i.kind in ("component","container") if i else t == "system"
    out = set()
    for p in g.values():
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

def context(x):
    g = live_graph() | {x.id:revision_view(x)}
    return capture({x.id} | {i.id for i in g.values() if x.id in i.derives_from + i.separates},
                   g,accepted(),x)

def walk(ids):
    out = set(ids)
    for g in projections():
        for i in g.values():
            if basis({i.id},g) & ids:
                out.update([i.id] + i.derives_from + i.separates)
    return out
```

The pack of every task holds these common items (`t` is the task's tier):

```pseudo
    common = {i.id for i in live.values() if
              (tier(i.id) == "intent" if t == "intent" else i.kind in ("constraint","term"))
              or (t == "system" and (tier(i.id) == "system" or i.kind in
                  ("bounded_context","non_functional_requirement","product_constraint")))}
```

## What the engine does today, as run

Run 1. A term whose only parent is story A changes its meaning. Story B uses the same word in its text and is no parent of the term. Result: the review of story A ends, because a review covers direct children. Story B, and every other item that uses the word, keeps its review. The term is in no item's basis.

Run 2. Story A changes its meaning. Result: story A owes a new review and a new derivation at each tier where it has children, the domain tier included, so the term is asked to be derived again.

## What to answer

1. Your answer in one paragraph: above, below, a peer, or something else.
2. Your reasons, at most eight, each tied to an excerpt above or to a named source.
3. The strongest case against your own answer, argued as its best advocate would.
4. The smallest change to the excerpts that implements your answer: which table rows and which functions change, and how.
5. What your change costs: human decisions, review load, and the ways it can fail.
6. Sources as author, title, year. Use requirements engineering, domain-driven design and general computer science. Cite nothing about AI code generation or spec-driven development unless it was published in July 2026 or later.

Write Markdown, at most 900 words. State what you are unsure of.
