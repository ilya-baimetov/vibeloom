# Second review: the language first, the model beside the story map

You are asked for an adversarial review of the final form of a change to a method for building software with coding agents under a contract ("the method"). An earlier session of yours reviewed the first form. You have no memory of it, so its findings and what the author did with each are given below. Do not be agreeable. Everything you need is in this prompt. Read no files and run no tools.

## The question, as the method's author asked it

> We can write an intent for the full app, and perhaps even a fairly complete PRD, and then we can progressively build out the user story map (USM), and perhaps a fairly complete domain model. Should the domain model be above, below or on the side of the USM in the tier hierarchy? "On the side" means a peer.
>
> It is a fairly fundamental question, it gets to the very core of the methodology. Do the USM and the domain model both feed into each other, or perhaps the domain model (as a ubiquitous language) should come first?

## What the method said before the change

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

## The conclusion as it now stands

1. **The language comes first.** A term is a root of the intent tier, which a human owns in every mode, and carries the words that hold its meaning. It binds every other item, at every tier, intent included, whose title or text contains one of its words with no letter or digit beside it, whatever the case. The binding is computed. Nothing is declared.
2. **The model stands beside the story map.** A bounded context derives from product requirements, an aggregate from its context, an entity or value object from its aggregate, an invariant from its aggregate and optionally product requirements. No domain item takes a story as a parent. UX stays below the story map.
3. **The two feed each other along three paths that form no cycle.** The terms bind both. What one of them shows the product tier to lack goes up as a proposal, a human accepts it, and the other derives from it again. A handoff that delivers a story names the model items whose code it changes among its governing items, so their tests run on one body of code.
4. **Each word belongs to one live term.** Two live terms that share a word are a blocking finding of the graph check.
5. **A term's words are naming data.** A revision that changes only the words is editorial once an independent review confirms the meaning is unchanged. Items that keep the binding keep their reviews. Items that gain or lose it are reviewed again.

## The first review, and what was done with it

| Finding of the first review | Done |
|---|---|
| Keep the term as an intent root | Kept |
| The model should be a peer of the story map, with no story parents | **Taken** (point 2 above). The first form kept optional story parents |
| Find use through inline markers in the text, with a word scan as a hint only | Not taken. A marker that is left out binds nothing and nobody is told. A match on the words cannot be left out. It binds too much, which costs reviews and loses none |
| One term per word: state the trade-off | Stated: two meanings of one word are told apart by a qualifier (`billing account`, `login account`). Terms scoped to a bounded context are left for a later version |
| `uses` ignored the title | Fixed: `uses` reads title and text |
| The Naming criterion banned idioms such as "in order to" | Reworded: a use of a term's word "for a concept of the domain" carries the term's meaning |
| `binders` without an item returns every term | Kept, by design: a draft that is not written yet may use any term, and the generation's recorded inputs keep only the terms its items use. A handoff never takes that path |
| A term used by an intent constraint reaches every item the constraint binds | Kept and stated as a cost: the constraint's meaning rests on the word, and a change to the constraint itself already reached all of them |
| A phrase that contains another term's word; words made of punctuation | A word must hold a letter or digit. A phrase and a word inside it are both allowed and both bind |
| An underscore should count as a letter; Unicode forms | `fold` normalizes to form C. An underscore stays a boundary, so `account_id` binds the term `account` |
| The `binds` row and the Language paragraph were imprecise | Reworded |
| Adding a plural or a synonym should not count as a change of meaning | Taken (point 5 above) |
| Do test runs go stale when a term arrives | Run: yes. A requirement with accepted code and a passing test goes to `unverified` and owes a review and its evidence. The old code and test, run again, restore `ok` |
| A repair of a bound item after a term changes meaning takes a direct human accept in every mode | Confirmed, kept, listed as an open question |
| Terms that define each other | Run: allowed. Both become current in one pass, each stands in the other's basis, both hold a review at once |
| Stop objection: the reach is global | Measured, below |

## The change, as a diff against the excerpts above

The three files are the method's whole normative text: its principles, its methodology and its engine specification.

```diff
diff --git "a/v04/cod\303\246.md" "b/v04/cod\303\246.md"
index 14e3d05..48bb434 100644
--- "a/v04/cod\303\246.md"
+++ "b/v04/cod\303\246.md"
@@ -35,2 +35,3 @@ codæ is the discipline of building and maintaining software through coding agen
 | Live contract | One contract governs the whole system for its whole life. It stays current, and it outlives every conversation, session and agent as the memory the next agent inherits. |
+| One language | The contract defines the words it is written in. Each definition is an item, and it binds every item that uses its word, at every tier. |
 | Contract as eval | The same items govern generation and verification. |
diff --git a/v04/vibeloom-implementation.md b/v04/vibeloom-implementation.md
index ac1c182..7d152af 100644
--- a/v04/vibeloom-implementation.md
+++ b/v04/vibeloom-implementation.md
@@ -74,3 +74,3 @@ store(schema, revisions[]: revision(item, state: item_state))
 item(id, aliases[], kind, title?, text, derives_from[], provenance[]?, container_layer?, owns[]?,
-     depends_on[]?, constraint_type?, departs_from{}?, separates[]?, untestable_reason?, removed?)
+     depends_on[]?, constraint_type?, words[]?, departs_from{}?, separates[]?, untestable_reason?, removed?)
 item_rev(id, revision)
@@ -91,3 +91,3 @@ decision_record(id, about[], supersedes[], decision_id?, justifies?: item_rev, a
 | Item data | External IDs in `aliases`, display `title`, provenance paths or URLs. M3 fixes tier, form, parent kinds and counts. Relation lists are distinct IDs except `owns` (path prefixes). `departs_from` maps the ID of each default to the ID of the decision record that explains the departure. A supplied `untestable_reason` is nonblank and specific to EARS |
-| Kind fields | Intent constraints require `constraint_type` of `limit`, `default` or `mandate`. `container_layer` is an M3 container layer, required on containers and optional on product constraints. A component requires `owns` and `depends_on`, possibly empty. Infrastructure containers may have `depends_on`. Trust boundaries require nonempty `separates` |
+| Kind fields | A term requires nonempty `words`, each holding a letter or digit and distinct under I5 `fold`, and only a term carries them. Intent constraints require `constraint_type` of `limit`, `default` or `mandate`. `container_layer` is an M3 container layer, required on containers and optional on product constraints. A component requires `owns` and `depends_on`, possibly empty. Infrastructure containers may have `depends_on`. Trust boundaries require nonempty `separates` |
 | Decision records | Accepted until superseded by a later record. `about` names items, possibly empty. `decision_id` links a human rationale, `justifies` links a design justification to the promoted revision. `automatic` is true on the justification the engine appends for a promotion (I9 `promote`) and absent on every other record |
@@ -260,3 +260,3 @@ One ordered prefix includes staged writes. Log values freeze on commit. Graphs m
 | Files | `sections()` | Map of item IDs to I4 items, None for an absent section |
-|  | `fields(i,whole=False)` | The item as a dictionary, without title, aliases and text unless `whole` |
+|  | `fields(i,whole=False)` | The item as a dictionary, without title, aliases, words and text unless `whole` |
 | Mutation | `create(i,origin,author,sources,imported)` | Store and return a pending I3 state on the current base |
@@ -274,2 +274,4 @@ One ordered prefix includes staged writes. Log values freeze on commit. Graphs m
 | Form | `ears(i)` | (subject, whether an unwanted clause is present) on a whole I4 parse, else None |
+|  | `fold(s)` | `s` in Unicode normalization form C and case-folded, with each run of whitespace as one space and none at its ends |
+|  | `whole(w,s)` | `fold(w)` occurs in `fold(s)` with no letter or digit adjoining it |
 |  | `valid_shape(i)` | The local I2 to I4 schema holds: section uniqueness, tier, closed kind and typed fields |
@@ -328,2 +330,5 @@ def relatives(i):
 
+def uses(i,p):
+    return p.id != i.id and any(whole(w,s) for w in p.words for s in (i.title,i.text) if s)
+
 def binders(t,g,i=None):
@@ -333,2 +338,4 @@ def binders(t,g,i=None):
     for p in g.values():
+        if p.kind == "term" and (not i or uses(i,p)):
+            out.add(p.id)
         if p.kind == "constraint" and t != "intent" and (not i or p.id not in i.departs_from):
@@ -534,2 +541,7 @@ def structural(g,a):
                 emit("graph","block","overlap",c,d)
+    terms = [i for i in g.values() if i.kind == "term"]
+    for p in terms:
+        for q in terms:
+            if p.id < q.id and {fold(w) for w in p.words} & {fold(w) for w in q.words}:
+                emit("graph","block","word",p,q)
     for v in a.artifacts:
@@ -1109,3 +1121,3 @@ def in_force(keys):
 def import_ready(x):
-    rank = dict(intent=0,prd=1,usm=2,domain=3,ux=3,system=4)
+    rank = dict(intent=0,prd=1,usm=2,domain=2,ux=3,system=4)
     intended = {k.id:k for k in x.sources.items + generation_of(x).outputs}
diff --git a/v04/vibeloom-methodology.md b/v04/vibeloom-methodology.md
index b715acf..c2c2dfd 100644
--- a/v04/vibeloom-methodology.md
+++ b/v04/vibeloom-methodology.md
@@ -10,2 +10,3 @@ VibeLoom is a method that implements [codæ](codæ.md), contract-driven agentic
 | Live contract | Entry at any tier and reconciliation (M5) |
+| One language | Terms and the items they bind (M3, M4, M5, M6) |
 | Contract as eval | EARS items as completion and review criteria (M3, M4, M7) |
@@ -34,3 +35,3 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 | Tier | A level within a layer (M3). The contract has five tiers. System design and code are one tier each. |
-| Item | A governed unit of the contract or the system design, with an ID, kind, text, parents, provenance and permitted attributes. |
+| Item | A governed unit of the contract or the system design, with an ID, kind, optional title, text, parents, provenance and permitted attributes. |
 | Kind | The closed type fixing tier, form, permitted parents and required realization (M3). |
@@ -130,3 +131,3 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 | Method | What the method requires of the task at its tier. |
-| Common items | The items every task of the tier reads: intent constraints and domain terms, or the whole intent tier for intent work. System-design work also reads the system design, the non-functional requirements, the product constraints and the bounded contexts. |
+| Common items | The items every task of the tier reads: intent constraints and terms, or the whole intent tier for intent work. System-design work also reads the system design, the non-functional requirements, the product constraints and the bounded contexts. |
 | Targets | The task's governing items in their order, with the base of each pending one and of a revision under review. A derivation adds their existing children at its tier. A handoff adds the system-design items that descend from them. A round adds the review it answers. |
@@ -156,3 +157,3 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 |---|---|---|---|
-| Contract | Intent → product → story map → domain and, beside it, UX | Source of truth. Human-approved (M6) | Analyst, product manager, designer |
+| Contract | Intent → product → the story map and, beside it, the domain. UX lies below the story map | Source of truth. Human-approved (M6) | Analyst, product manager, designer |
 | System design | One tier, at C4 levels 1–3. The system context (C1) is a product view. Containers (C2) and components (C3) are declared | Agent-declared, independently reviewed, human-editable (M6) | Architect |
@@ -160,3 +161,3 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 
-**Intent by patterns.** A human supplies prose, exemplars, contrasts, deltas and mockups. Agents distil these into capabilities, traits, constraints and scenarios for approval. Exemplars inform traits. Mockups inform screens and can guide product and story-map work.
+**Intent by patterns.** A human supplies prose, exemplars, contrasts, deltas and mockups. Agents distil these into terms, capabilities, traits, constraints and scenarios for approval. Exemplars inform traits. Mockups inform screens and can guide product and story-map work.
 
@@ -166,2 +167,3 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 |---|---|---|---|---|---|
+| Intent | term | One meaning in the ubiquitous language, the vocabulary of every tier | structured, with every word or phrase that carries the meaning | root | — |
 | Intent | capability | Something the product lets its users do | structured | root | functional requirement |
@@ -180,8 +182,7 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 | Story map | acceptance criterion | A condition a story's delivery shall meet | EARS | exactly 1 story | tests |
-| Domain | term | A word of the ubiquitous language | structured | ≥1 story or product requirement | — |
-| Domain | bounded context | A part of the domain with one consistent model | structured | ≥1 story or product requirement | aggregate + a hosting component |
-| Domain | aggregate | A cluster of domain objects changed as one unit | structured | exactly 1 bounded context, may add stories | entity |
-| Domain | entity | A domain object with identity | structured | exactly 1 aggregate, may add stories | — |
+| Domain | bounded context | A part of the domain with one consistent model | structured | ≥1 product requirement | aggregate + a hosting component |
+| Domain | aggregate | A cluster of domain objects changed as one unit | structured | exactly 1 bounded context | entity |
+| Domain | entity | A domain object with identity | structured | exactly 1 aggregate | — |
 | Domain | value object | A domain object defined by its value | structured | exactly 1 aggregate | — |
-| Domain | invariant | A rule that holds for an aggregate in every state | EARS with subject the aggregate or one of its entities | exactly 1 aggregate, may add stories and product requirements | tests |
+| Domain | invariant | A rule that holds for an aggregate in every state | EARS with subject the aggregate or one of its entities | exactly 1 aggregate, may add product requirements | tests |
 | UX | screen | A place in the user interface | structured with optional mockups | ≥1 story | interaction |
@@ -198,2 +199,6 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 
+**Language.** A term gives one meaning to its words, and each word belongs to one term. A term binds every other item that uses one of its words, at every tier, intent included, and so belongs to the basis of each. Its words are naming data: a revision that changes only them is editorial once its meaning is confirmed unchanged (M5), and the term then binds the items that use its words as they stand.
+
+**Model and story map.** The domain tier holds the model: what the business is, whatever the order of delivery. The story map holds what users do, slice by slice. Both derive from the product tier and share the terms, and neither derives from the other. What one of them shows the product tier to lack reaches the other through it, as an upward proposal and then a derivation. They meet in delegated work: a handoff that delivers a story takes the domain items whose code it changes among its governing items.
+
 **Container layers.** Every container has one container layer, and its components share it. Among components, exactly those in the domain container layer derive from a bounded context, each from one, and so host it. Each context permits at most one such component. Only a structurally valid component supplies this realization. An architecture decision record keeps the stack choice for each container layer left open by stack mandates.
@@ -212,2 +217,3 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 | derives from | item → its parents | Parents follow the kinds table. Derivation is acyclic, and every item reaches an intent root through it. |
+| binds | term → every other item that uses it | An item uses a term when its title or text contains one of the term's words with no letter or digit beside it. Case is ignored, and each run of whitespace reads as one space. Each word belongs to one live term. |
 | binds | intent constraint → every item below intent | Limits and mandates always apply. A default applies except at an explicit departure. |
@@ -237,3 +243,3 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 |---|---|---|
-| `graph` | decidable | M3 holds for identity, form, references, derivation, ownership and hosting. Delegated work answers one handoff on its governing revisions. Code, tests and declarations respect ownership and scope. A plan change leaves one valid plan. |
+| `graph` | decidable | M3 holds for identity, form, terms, references, derivation, ownership and hosting. Delegated work answers one handoff on its governing revisions. Code, tests and declarations respect ownership and scope. A plan change leaves one valid plan. |
 | `ears-form` | decidable | Every item of an EARS kind is exactly one EARS statement. |
@@ -252,3 +258,3 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 | Dependencies | All dependencies appear as parents or relations. A decision record explains each departure from a default. |
-| Naming | Names follow the ubiquitous language and stay consistent across tiers. |
+| Naming | Each use of a meaning that a term defines is written in one of the term's words, each use of such a word for a concept of the domain carries that meaning, and names stay consistent across tiers. |
 | EARS subject | The subject of an EARS item names something that exists at its tier. |
@@ -290,3 +296,3 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 |---|---|---|
-| editorial | Typos, formatting and wording with unchanged meaning | Tests, runs and reviews below stay current without re-derivation. |
+| editorial | Typos, formatting and wording with unchanged meaning. A term's words count as wording | Tests, runs and reviews below stay current without re-derivation. |
 | meaning | Any change of behaviour, kind or attributes, and every change whose class is unsettled | Children are re-derived. Evidence below becomes unverified. |
@@ -296,3 +302,3 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 
-**Typical starts.** New projects start at intent, existing ones with import. In `ux`, mockups lead product and story-map work. In `pm` and `ux`, product and UX evolve together until they agree.
+**Typical starts.** New projects start at intent with its terms, existing ones with import. In `ux`, mockups lead product and story-map work. In `pm` and `ux`, product and UX evolve together until they agree.
 
@@ -328,3 +334,3 @@ Attention entries track pending decisions separately from status.
 
-**Modes.** Intent is always human-owned.
+**Modes.** Intent is always human-owned, and with it every term.
```

## Runs on the changed text

The engine specification is executable. 330 cases pass on it: 306 earlier ones (14 of them adapted, because the base project's bounded context hung from a story) and 24 new ones. Each of 17 hand-written wrong edits of the changed lines fails a case, and so does every single-token edit of `uses` and `binders`.

**Reach.** A project of 70 items in three branches, every item reviewed, then one term added:

| The term's word is | Items that use it | Items with the term in their basis | Reviews ended |
|---|---|---|---|
| A word no item uses | 0 | 0 | 0 of 70 |
| A phrase one story uses | 1 | 1 | 2 of 70 |
| The noun of one branch of three | 12 | 19 | 20 of 70 |
| A phrase in one intent constraint | 1 | 65 | 70 of 70 |
| A word every requirement uses (`system`) | 11 | 64 | 69 of 70 |

**Before the change**, on the old text: a term's change of meaning ended one review, its parent story's. A story that an aggregate and an invariant named as a parent reopened the bounded context, the aggregate and the invariant when it changed, and put both in `drift` when it was removed. A new story asked for no domain work, because a derivation is asked again only for tiers where the item already has children.

**A story's criterion and an invariant that come to disagree.** Neither stands in the other's basis. Two rules of the engine that this change does not touch tie them at delivery: a submission's evidence stands only while the whole basis of that submission is unchanged, and a submission that changes a code path brings in every item verified by an accepted test that exercises that path.

| Step | Result |
|---|---|
| One handoff names a story, its criterion and the model items. Code and tests for both are accepted | The criterion and the invariant are `ok` |
| A human changes the invariant's meaning | The criterion goes to `unverified` and owes its evidence again |
| New model code under a handoff of the model items alone. The criterion's accepted test exercises that code | Rejected: the handoff has to be issued again and name the criterion |
| The same code under a handoff that names both. The criterion's test fails | Rejected: test failed |
| The same handoff. The criterion's test passes | Accepted. The criterion is `ok` again |
| A handoff of the model items alone, where the criterion's test exercises no code of the model | Accepted. The criterion still owes its evidence |

A handoff governed by a story alone may write the code below the story's screens and no domain code. Governed by the story, its criterion and the bounded context, it may also write the code of the component that hosts the context.

## What to answer

1. The four findings that were not taken (markers, `binders` without an item, the reach through an intent constraint, the underscore): for each, does the author's reason hold? Where it fails, give the smallest change that fixes it.
2. Defects in the final diff: anything wrong, unclear, incomplete or inconsistent, in the prose or the pseudo-code. Give each a severity (blocker, major, minor) and a concrete replacement text.
3. The peer placement was your own position. Now attack it: name something the optional story parent caught, or made cheaper, that the peer placement loses. Trace it through `inputs`, `basis`, `context` and the two delivery rules above. Say whether the table above answers it.
4. Point 5 (words as naming data): find a sequence of edits by which it lets a change of meaning through with no review ending.
5. The one objection that should make the author stop, if there is one.

Write Markdown, at most 1,200 words. State what you are unsure of.
