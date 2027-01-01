# A conclusion and a change to review: where the domain model sits

You are asked for an adversarial review of a conclusion and of the change that implements it, in a method for building software with coding agents under a contract ("the method"). Do not be agreeable. Everything you need is in this prompt. Read no files and run no tools.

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

## The conclusion under review

The question has two answers, because the domain tier holds two things.

1. **The language comes first.** A term becomes a root of the intent tier, which a human owns in every mode. It binds, by use, every item at every tier, intent included: an item uses a term when its text contains one of the term's words. The binding is computed from the text. Nothing is declared, so nothing can be left out and a human who edits a sentence by hand keeps the binding right. A change of a term's meaning, a change of its words, a new term for a word already in use and a removed term each end the reviews of every item that has the term in its basis. A reworded term whose meaning an independent review confirms ends none.
2. **The model stays where it is.** Bounded contexts, aggregates, entities, value objects and invariants stay in the domain tier, beside UX. They hang from product requirements and may add stories as parents, as today. No story derives from a model item. A fairly complete model can be derived from the product requirements before any story exists.
3. **The two feed each other without a cycle.** Terms bind stories and model items alike. A story may be a parent of a model item. The model answers back through upward proposals, such as a new term or a finding on a story, and each of those takes a human's direct accept.
4. **Each word belongs to one live term.** Two terms that share a word, whatever its case, are a blocking finding of the graph check.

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
index ac1c182..848aea5 100644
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
+| Kind fields | A term requires nonempty `words`, nonblank and distinct under I5 `fold`, and only a term carries them. Intent constraints require `constraint_type` of `limit`, `default` or `mandate`. `container_layer` is an M3 container layer, required on containers and optional on product constraints. A component requires `owns` and `depends_on`, possibly empty. Infrastructure containers may have `depends_on`. Trust boundaries require nonempty `separates` |
 | Decision records | Accepted until superseded by a later record. `about` names items, possibly empty. `decision_id` links a human rationale, `justifies` links a design justification to the promoted revision. `automatic` is true on the justification the engine appends for a promotion (I9 `promote`) and absent on every other record |
@@ -274,2 +274,4 @@ One ordered prefix includes staged writes. Log values freeze on commit. Graphs m
 | Form | `ears(i)` | (subject, whether an unwanted clause is present) on a whole I4 parse, else None |
+|  | `fold(s)` | `s` case-folded, with each run of whitespace as one space and none at its ends |
+|  | `whole(w,s)` | `fold(w)` occurs in `fold(s)` with no letter or digit adjoining it |
 |  | `valid_shape(i)` | The local I2 to I4 schema holds: section uniqueness, tier, closed kind and typed fields |
@@ -328,2 +330,5 @@ def relatives(i):
 
+def uses(i,p):
+    return p.id != i.id and any(whole(w,i.text) for w in p.words)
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
diff --git a/v04/vibeloom-methodology.md b/v04/vibeloom-methodology.md
index b715acf..8c74aba 100644
--- a/v04/vibeloom-methodology.md
+++ b/v04/vibeloom-methodology.md
@@ -10,2 +10,3 @@ VibeLoom is a method that implements [codæ](codæ.md), contract-driven agentic
 | Live contract | Entry at any tier and reconciliation (M5) |
+| One language | Terms and the items they bind (M3, M4) |
 | Contract as eval | EARS items as completion and review criteria (M3, M4, M7) |
@@ -130,3 +131,3 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 | Method | What the method requires of the task at its tier. |
-| Common items | The items every task of the tier reads: intent constraints and domain terms, or the whole intent tier for intent work. System-design work also reads the system design, the non-functional requirements, the product constraints and the bounded contexts. |
+| Common items | The items every task of the tier reads: intent constraints and terms, or the whole intent tier for intent work. System-design work also reads the system design, the non-functional requirements, the product constraints and the bounded contexts. |
 | Targets | The task's governing items in their order, with the base of each pending one and of a revision under review. A derivation adds their existing children at its tier. A handoff adds the system-design items that descend from them. A round adds the review it answers. |
@@ -160,3 +161,3 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 
-**Intent by patterns.** A human supplies prose, exemplars, contrasts, deltas and mockups. Agents distil these into capabilities, traits, constraints and scenarios for approval. Exemplars inform traits. Mockups inform screens and can guide product and story-map work.
+**Intent by patterns.** A human supplies prose, exemplars, contrasts, deltas and mockups. Agents distil these into terms, capabilities, traits, constraints and scenarios for approval. Exemplars inform traits. Mockups inform screens and can guide product and story-map work.
 
@@ -166,2 +167,3 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 |---|---|---|---|---|---|
+| Intent | term | One meaning in the ubiquitous language, the vocabulary of every tier | structured, with every word or phrase that carries the meaning | root | — |
 | Intent | capability | Something the product lets its users do | structured | root | functional requirement |
@@ -180,3 +182,2 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 | Story map | acceptance criterion | A condition a story's delivery shall meet | EARS | exactly 1 story | tests |
-| Domain | term | A word of the ubiquitous language | structured | ≥1 story or product requirement | — |
 | Domain | bounded context | A part of the domain with one consistent model | structured | ≥1 story or product requirement | aggregate + a hosting component |
@@ -198,2 +199,4 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 
+**Language.** A term gives one meaning to its words, and each word belongs to one term. A term binds every item that uses it, at every tier, so a change to its meaning ends the reviews of those items and of the items below them, and a new term does the same for words already in use. The domain tier holds the model, whose items take their names from the terms.
+
 **Container layers.** Every container has one container layer, and its components share it. Among components, exactly those in the domain container layer derive from a bounded context, each from one, and so host it. Each context permits at most one such component. Only a structurally valid component supplies this realization. An architecture decision record keeps the stack choice for each container layer left open by stack mandates.
@@ -212,2 +215,3 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 | derives from | item → its parents | Parents follow the kinds table. Derivation is acyclic, and every item reaches an intent root through it. |
+| binds | term → every item that uses it | An item uses a term when its text contains one of the term's words with no letter or digit beside it, whatever the case or spacing. Each word belongs to one live term. |
 | binds | intent constraint → every item below intent | Limits and mandates always apply. A default applies except at an explicit departure. |
@@ -237,3 +241,3 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 |---|---|---|
-| `graph` | decidable | M3 holds for identity, form, references, derivation, ownership and hosting. Delegated work answers one handoff on its governing revisions. Code, tests and declarations respect ownership and scope. A plan change leaves one valid plan. |
+| `graph` | decidable | M3 holds for identity, form, terms, references, derivation, ownership and hosting. Delegated work answers one handoff on its governing revisions. Code, tests and declarations respect ownership and scope. A plan change leaves one valid plan. |
 | `ears-form` | decidable | Every item of an EARS kind is exactly one EARS statement. |
@@ -252,3 +256,3 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 | Dependencies | All dependencies appear as parents or relations. A decision record explains each departure from a default. |
-| Naming | Names follow the ubiquitous language and stay consistent across tiers. |
+| Naming | Every word of a term carries that term's meaning, every use of the meaning is written in one of the term's words, and names stay consistent across tiers. |
 | EARS subject | The subject of an EARS item names something that exists at its tier. |
@@ -296,3 +300,3 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 
-**Typical starts.** New projects start at intent, existing ones with import. In `ux`, mockups lead product and story-map work. In `pm` and `ux`, product and UX evolve together until they agree.
+**Typical starts.** New projects start at intent, terms first, existing ones with import. In `ux`, mockups lead product and story-map work. In `pm` and `ux`, product and UX evolve together until they agree.
 
@@ -328,3 +332,3 @@ Attention entries track pending decisions separately from status.
 
-**Modes.** Intent is always human-owned.
+**Modes.** Intent is always human-owned, and with it every term.
```

## Runs on the changed text

The engine specification is executable. 321 cases pass on the changed text: the 306 earlier ones and 15 new ones. Nine hand-written wrong edits of the new lines each fail a case, and so do all 43 single-token edits of `uses` and `binders`.

On a 16-item project, a new term with the words "contact" and "contacts" binds 3 items directly, stands in the basis of 13 and ends 15 reviews: those 13 and the two intent parents whose reviews covered a bound child. A rewording that a review confirms ends none. A change of meaning ends the same 15. The changed term owes a review and no derivation. A changed story that uses the word ends two reviews and does not reach the term.

## An independent answer, given before this conclusion existed

## 1. Answer

**Something else: split `Domain` in two.** Move `term` (ubiquitous language) **above** the story map into `Product`, and place the structural domain model (`bounded context`, `aggregate`, `entity`, `value object`, `invariant`) as a **peer** of `Story map` under `Product`, keeping `UX` under `Story map`. Items using a `term`—and optionally a `story` or `acceptance criterion` constrained by an `invariant`—cite it via `depends on`, not `derives_from` or `binders`. USM and domain co-evolve from shared `Product` parents, `term`s, and peer visibility, reconciling via reviews and proposals.

## 2. Reasons

1. **Vocabulary ≠ tactical design.** `Common items` feeds `term` to every non-intent tier and `Naming` checks every tier against it, yet `Kinds` leaves `term` a bottom leaf in no item's `basis` (Run 1). Designations precede requirements; aggregates do not (Jackson, 1995; Zave & Jackson, 1997).
2. **Orthogonal peer views.** Story maps slice temporal journeys for release (Patton, 2014); domain models partition persistent state and consistency. Multi-view RE treats behavioral and object models as peers over a shared glossary (van Lamsweerde, 2009).
3. **Wrong churn under derivation.** `meaning` edits re-derive children: Domain-below-USM lets story edits churn domain concepts (Run 2); Domain-above-USM lets aggregate or entity refactorings invalidate stories, ACs, and UX, breaking information hiding (Parnas, 1972).
4. **Aggregates follow workflows.** Consistency boundaries reflect write scenarios and invariants, not upfront noun schemas (Evans, 2003; Vernon, 2013). Peer status lets both grow progressively from the PRD.
5. **`term` in `Product` avoids deadlocks and fits modes.** Below `Product`, `Product` requirements either repeat Run 1 or depend downward on `Domain`, cycling with `derives_from` and deadlocking same-generation upstream accept (`Approval paths`). In `Product` rather than `Intent`, `term` stays human-owned in `pm`, `ux`, and `expert` without blocking `vibe` and `dev` (`Modes`).
6. **`depends on` beats `binders`.** Binding `term` globally changes binding membership on every new term, invalidating all reviews (`Evidence input`); `depends on` limits invalidation to citers.
7. **`ux` mode breaks under Domain-above-USM.** `UX` derives from `story`; agent-owned `domain` between human-owned `product` and `UX` breaks `ux` ownership (`Modes`, `Typical starts`).

## 3. Strongest Case Against This Answer

The best counter-case places **Domain wholly above Story map** (`Intent → Product → Domain → Story map`). In DDD, Ubiquitous Language *is* the model, and each term's meaning holds only within one `bounded context` (Evans, 2003). Lifting `term` into a flat `Product` glossary invites cross-context homonym collisions ("Account" in Auth vs. Billing) and model drift. Further, this engine (`derives_from`, `context`, `walk`, upstream accept) is built for vertical derivation: Domain-above-USM puts terms, contexts, and invariants natively into every story's `basis`—no `depends on` bookkeeping, no missed links, automatic invariant propagation—while still progressing one bounded context at a time.

## 4. Smallest Change to the Excerpts

**Tables:**
- **Layers and tiers (Contract):** `Intent → product → story map (→ UX) and, beside it, domain`.
- **Kinds:** Move `term` to `Product` (`≥1 intent item`). Remove `story` from `Domain` parents (`bounded context`, `aggregate`, `entity`, `invariant`).
- **Relations (`depends on`):** Add `non-intent item → term` (acyclic among terms) and optional `story or acceptance criterion → invariant`.
- **Review criteria (`Naming`):** Add "and cites every used `term` in `depends on`."
- **Concepts (`Common items`):** Story-map and UX read `bounded context`; domain reads `epic`.
- **Change classes (`relation`):** Editing `depends on` to a `term` or `invariant` affects only the citing item and its dependents, not the target or other citers.

**Functions:**
- `children`, `relatives`, `binders`, `inputs`, `basis`, `context`, `walk`: **unchanged**. `depends_on` is already in `relatives`, so `basis` and `walk` propagate `term` edits to citers (Run 1), while `walk` expands only `derives_from` and `separates` upward, sparing `term` and `Domain` on story edits (Run 2).
- `common`: add `or (t in ("story_map","ux") and i.kind == "bounded_context") or (t == "domain" and i.kind == "epic")`.

## 5. Costs, Failure Modes, and Uncertainties

- **Human decisions:** Humans approve `term`s in `pm`, `ux`, and `expert`; late terms require upward proposals. Peer conflicts resolve via proposals, not re-derivation.
- **Review load:** Meaning edits to cited `term`s or `invariant`s re-review all citers (intended); reviews must audit `depends on` links.
- **Failure modes:** (1) Omitted `depends on` links recreate Run 1 unless review or linting catches them; (2) polysemy across bounded contexts strains a flat `Product` glossary; (3) stories predating invariants miss links, risking drift under separate `Product` requirements; (4) seeding `walk` with `depends_on` targets on `relation` edits causes invalidation storms.
- **Uncertainties:** Whether multi-context apps need context-scoped `term` overrides in `Domain`, whether optional `story → invariant` links stay maintained without automated peer checks, and whether `vibe` and `dev` should keep `term` human-owned (`Intent`).

## 6. Sources

- Eric Evans, *Domain-Driven Design: Tackling Complexity in the Heart of Software*, 2003.
- Michael Jackson, *Software Requirements & Specifications: A Lexicon of Practice, Principles and Prejudices*, 1995.
- David L. Parnas, "On the Criteria To Be Used in Decomposing Systems into Modules", 1972.
- Jeff Patton, *User Story Mapping: Discover the Whole Story, Build the Right Product*, 2014.
- Axel van Lamsweerde, *Requirements Engineering: From System Goals to UML Models to Software Specifications*, 2009.
- Vaughn Vernon, *Implementing Domain-Driven Design*, 2013.
- Pamela Zave and Michael Jackson, "Four Dark Corners of Requirements Engineering", 1997.

## Where that answer differs, and the author's reasons

| Point | The independent answer | The conclusion under review | The author's reasons |
|---|---|---|---|
| Tier of the term | Product, with one or more intent parents. Intent items cite no term | Intent, as a root | The intent is written in the same words, so it should be bound too. A definition refines no capability, so any intent parent is invented. An upward proposal takes a direct accept in every mode anyway, so only the first glossary differs between the two placements |
| The model and the story map | Peers under the product tier. No story is a parent of a model item | As today: product requirements, and stories where wanted | A refinement that first appears in a story or its acceptance criterion can be the reason for an invariant. As a peer it would need an upward proposal into the product tier first, which costs a human decision. The churn of the second run above arises only for a model item that names a story as its parent |
| How use is known | An explicit `depends on` from each item to each term | Computed from the text | An omitted link recreates the first run above. A computed match cannot be omitted. It misses a form that the term does not list, and the Naming criterion asks the reviewer for exactly that |

## What to answer

1. For each of the four decisions (tier of the term, placement of the model, how use is known, one term per word): agree or disagree, with the reason that decides it. Hold your earlier position only where the author's reasons fail, and say why they fail.
2. Defects in the diff: anything wrong, unclear, incomplete or inconsistent with the excerpts. Give each a severity (blocker, major, minor) and a concrete replacement text.
3. Counterexamples: small concrete projects on which the changed text gives a wrong or needlessly costly result. Trace each through `uses`, `binders`, `basis`, `context` and `walk`.
4. What else in the excerpts must change for the change to be complete.
5. The one objection that should make the author stop, if there is one.

Write Markdown, at most 1,200 words. State what you are unsure of.
