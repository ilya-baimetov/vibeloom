# Third review: the repair of the word-level flip, and what story-map work reads

You are asked for an adversarial review of a repair to a method for building software with coding agents under a contract ("the method"). Two earlier sessions of yours reviewed the first and second forms of the change. You have no memory of them, so their findings and what was done are given below. Judge only from this text.

## The question, as the method's author asked it

> We can write an intent for the full app, and perhaps even a fairly complete PRD, and then we can progressively build out the user story map (USM), and perhaps a fairly complete domain model. Should the domain model be above, below or on the side of the USM in the tier/layer hierarchy?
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

1. **The language comes first.** A term is a root of the intent tier, which a human owns in every mode, and carries the words that hold its meaning. It binds every other item, at every tier, whose title or text contains one of its words as a whole word. Use is computed, never declared, and a bound item has the term in its basis.
2. **The model stands beside the story map.** Both derive from the product tier and neither from the other. No domain item takes a story as a parent.
3. **Story-map work reads the invariants of the model** as common items (new in this form). They stand in no basis of a story, so a changed invariant ends no review in the story map. A new review criterion, Model, asks that a story-map revision hold within them.
4. **Each word belongs to one live term.**
5. **A term's words are naming data, and every snapshot holds each use of a word** (repaired in this form). A revision that changes only the words is editorial once an independent review confirms the meaning. Every snapshot (the basis of a review, of a submission's evidence, of a request, a handoff's slice, a generation's inputs) records each triple of item, term and folded word in which an item of the snapshot uses a word of a term of the snapshot. Two snapshots are the same only if these triples are equal.

## The second review, and what was done with it

| Finding of the second review | Done |
|---|---|
| Blocker: two confirmed rewordings move a word from one term to another and no review ends, because evidence tracked terms and not words. Term A `[billing account, account]`, term B `[login]`, an item that says all three. A drops `account`, then B takes it | Reproduced by a run on the second form: both revisions were editorial and both reviews stood. Repaired as point 5 says. The same run on this form ends the reviews of the item and of its child at each step, and a requirement that says only another word of A keeps its review |
| Major: `fold` normalized before case folding, and a combining mark did not continue a word | `fold` now decomposes, folds the case and composes. A whole word has no letter, combining mark, digit or underscore beside it |
| An underscore should continue a word | Taken, reversing the earlier answer: `account_id` no longer binds the term `account`, like `accountId` |
| Major: the Naming criterion banned a qualified phrase beside a bare word of another term | Reworded: inside a longer phrase of another term the word carries that term's meaning. Both terms still bind |
| Major: the sentence on what a handoff names was imprecise | Reworded: the bounded contexts whose code it changes and the invariants that code shall keep |
| Major: the review of a term's reworded revision cannot see the items the term binds | Not taken as a change to that review's pack. The repair makes it unnecessary for soundness: each item whose use changes is reviewed again |
| Markers or a reviewed per-item opt-out list, instead of use by words alone | Not taken, listed as an open question for the author |
| `binders` without an item returns every term; the reach through an intent constraint | Kept, stated as costs |
| Peer placement loses contract-time visibility between stories and invariants, dead-model detection when a story goes, and the descent of write scope | Point 3 is the answer to the first. The second is accepted: a model item is justified by its product requirement and outlives a story. The third is stated: a handoff names the bounded context |
| Stop objection: a late change to the language is a stop-the-world migration | Not taken as a stop. The reach costs model reviews and test runs. A human decides only where a reviewer dissents. The measured reach is in the table below |

## The whole change, as a diff against the excerpts above

```diff
diff --git "a/v04/cod\303\246.md" "b/v04/cod\303\246.md"
index 14e3d05..716b569 100644
--- "a/v04/cod\303\246.md"
+++ "b/v04/cod\303\246.md"
@@ -35,2 +35,3 @@ codæ is the discipline of building and maintaining software through coding agen
 | Live contract | One contract governs the whole system for its whole life. It stays current, and it outlives every conversation, session and agent as the memory the next agent inherits. |
+| One language | The contract defines the words it is written in. Each definition is an item, and it binds every other item that uses its word, at every tier. |
 | Contract as eval | The same items govern generation and verification. |
diff --git a/v04/vibeloom-implementation.md b/v04/vibeloom-implementation.md
index ac1c182..a048776 100644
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
@@ -103,3 +103,3 @@ change(id, schema, at, continues[], entry_tier?, settings?: config, mode?, seed?
        answers[]: answer(id,result), rounds?, cost?: cost(tokens_in,tokens_out,wall_ms))
-snapshot(items[]: item_rev, records[], code[])
+snapshot(items[]: item_rev, records[], code[], uses[]: use(item,term,word))
 pack(task, tier, roots[]: item_rev, common[]: item_rev, near[]: item_rev, records[],
@@ -128,3 +128,3 @@ code_snapshot(artifacts[],tests[],declared[],links[]: link(source,path,position,
 | `problem_report` | A nonblank reason and the IDs of the items it concerns, possibly none |
-| `snapshot` | Item refs in ID order, the IDs of the accepted decision records about them and the I5 `fingerprints` of their code |
+| `snapshot` | Item refs in ID order, the IDs of the accepted decision records about them, the I5 `fingerprints` of their code and each use of a term's word by one of the items, as item ID, term ID and folded word (I6 `uses`) |
 
@@ -260,3 +260,3 @@ One ordered prefix includes staged writes. Log values freeze on commit. Graphs m
 | Files | `sections()` | Map of item IDs to I4 items, None for an absent section |
-|  | `fields(i,whole=False)` | The item as a dictionary, without title, aliases and text unless `whole` |
+|  | `fields(i,whole=False)` | The item as a dictionary, without title, aliases, words and text unless `whole` |
 | Mutation | `create(i,origin,author,sources,imported)` | Store and return a pending I3 state on the current base |
@@ -274,2 +274,4 @@ One ordered prefix includes staged writes. Log values freeze on commit. Graphs m
 | Form | `ears(i)` | (subject, whether an unwanted clause is present) on a whole I4 parse, else None |
+|  | `fold(s)` | `s` decomposed (Unicode normalization form D), case-folded and composed (form C), with each run of whitespace as one space and none at its ends |
+|  | `whole(w,s)` | `fold(w)` occurs in `fold(s)` with no letter, combining mark, digit or underscore adjoining it |
 |  | `valid_shape(i)` | The local I2 to I4 schema holds: section uniqueness, tier, closed kind and typed fields |
@@ -328,2 +330,5 @@ def relatives(i):
 
+def uses(i,p):
+    return sorted(fold(w) for w in p.words if p.id != i.id and any(whole(w,s) for s in (i.title,i.text) if s))
+
 def binders(t,g,i=None):
@@ -333,2 +338,4 @@ def binders(t,g,i=None):
     for p in g.values():
+        if p.kind == "term" and (not i or uses(i,p)):
+            out.add(p.id)
         if p.kind == "constraint" and t != "intent" and (not i or p.id not in i.departs_from):
@@ -368,3 +375,5 @@ def capture(ids,g,a,target=None):
         paths.update(p for t in tests for p in [t.artifact] + t.exercises)
-    return snapshot(sorted(ref(g[k]) for k in members),why,fingerprints(a,paths))
+    said = [use(k,p,w) for k in sorted(members) for p in sorted(members) if g[p].kind == "term"
+            for w in uses(g[k],g[p])]
+    return snapshot(sorted(ref(g[k]) for k in members),why,fingerprints(a,paths),said)
 
@@ -390,3 +399,3 @@ def generation_basis(task,t,roots,g,a,writes=None):
 
-Promotion records editorial confirmation as a review evaluation. The justification it appends is provenance of that promotion, and no snapshot holds it (M8).
+Promotion records editorial confirmation as a review evaluation. The justification it appends is provenance of that promotion, and no snapshot holds it (M8). A snapshot holds each use of a term's word by its items, so two snapshots are the same only while every such use stands.
 
@@ -402,3 +411,3 @@ def equivalent(a,b):
 def same(old,new):
-    return (old.code == new.code and len(old.items) == len(new.items)
+    return (old.code == new.code and old.uses == new.uses and len(old.items) == len(new.items)
             and all(equivalent(a,b) for a,b in zip(old.items,new.items)) and old.records == new.records)
@@ -453,2 +462,3 @@ def pack_for(task,t,roots,b,live,a):
               (tier(i.id) == "intent" if t == "intent" else i.kind in ("constraint","term"))
+              or (t == "usm" and i.kind == "invariant")
               or (t == "system" and (tier(i.id) == "system" or i.kind in
@@ -534,2 +544,7 @@ def structural(g,a):
                 emit("graph","block","overlap",c,d)
+    terms = [i for i in g.values() if i.kind == "term"]
+    for p in terms:
+        for q in terms:
+            if p.id < q.id and {fold(w) for w in p.words} & {fold(w) for w in q.words}:
+                emit("graph","block","word",p,q)
     for v in a.artifacts:
@@ -1109,3 +1124,3 @@ def in_force(keys):
 def import_ready(x):
-    rank = dict(intent=0,prd=1,usm=2,domain=3,ux=3,system=4)
+    rank = dict(intent=0,prd=1,usm=2,domain=2,ux=3,system=4)
     intended = {k.id:k for k in x.sources.items + generation_of(x).outputs}
@@ -1480,3 +1495,3 @@ def reconcile_pass(c,ids,allow_promotion):
         if f.disposition == "block" and not any(u.type in ("item","record") for u in f.subjects):
-            ask(c,"repair",f.subjects,snapshot([],[],[]),f)
+            ask(c,"repair",f.subjects,snapshot([],[],[],[]),f)
     touched = [x for x in active() if x.id in scope]
diff --git a/v04/vibeloom-methodology.md b/v04/vibeloom-methodology.md
index b715acf..813be57 100644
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
@@ -91,3 +92,3 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 |---|---|
-| Applicable items, including bindings | Editorial revisions only, with identical membership. |
+| Applicable items, including bindings | Editorial revisions only, with identical membership and identical uses of each term's words. |
 | Relevant decision records | Only the review’s own design justification may be added. A change to decision records alone leaves a confirmed failure decisive. |
@@ -130,3 +131,3 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 | Method | What the method requires of the task at its tier. |
-| Common items | The items every task of the tier reads: intent constraints and domain terms, or the whole intent tier for intent work. System-design work also reads the system design, the non-functional requirements, the product constraints and the bounded contexts. |
+| Common items | The items every task of the tier reads: intent constraints and terms, or the whole intent tier for intent work. Story-map work also reads the invariants. System-design work also reads the system design, the non-functional requirements, the product constraints and the bounded contexts. |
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
+| Intent | term | One meaning in the ubiquitous language, the vocabulary of every tier | structured, with every word or phrase that carries the meaning, at least one | root | — |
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
 
+**Language.** A term gives one meaning to its words, and each word belongs to one term. A term binds every other item that uses one of its words, at every tier, intent included, and so belongs to the basis of each. Its words are naming data: a revision that changes only them is editorial once its meaning is confirmed unchanged (M5), and the term then binds the items that use its words as they stand. Reviews and evidence hold each use of a word by the items they rest on (M2), and they end where such a use appears or disappears.
+
+**Model and story map.** The domain tier holds the model: what the business is, whatever the order of delivery. The story map holds what users do, slice by slice. Both derive from the product tier and share the terms, and neither derives from the other. Story-map work reads the invariants of the model, so each story is written and reviewed within the rules of the business. What one of them shows the product tier to lack reaches the other through it, as an upward proposal and then a derivation. They meet in delegated work: a handoff that delivers a story takes among its governing items the bounded contexts whose code it changes and the invariants that code shall keep.
+
 **Container layers.** Every container has one container layer, and its components share it. Among components, exactly those in the domain container layer derive from a bounded context, each from one, and so host it. Each context permits at most one such component. Only a structurally valid component supplies this realization. An architecture decision record keeps the stack choice for each container layer left open by stack mandates.
@@ -212,2 +217,3 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 | derives from | item → its parents | Parents follow the kinds table. Derivation is acyclic, and every item reaches an intent root through it. |
+| binds | term → every other item that uses it | An item uses a term when its title or text contains one of the term's words as a whole word, with no letter, combining mark, digit or underscore beside it. Case and Unicode normal form are ignored, and each run of whitespace reads as one space. Each word belongs to one live term. |
 | binds | intent constraint → every item below intent | Limits and mandates always apply. A default applies except at an explicit departure. |
@@ -237,3 +243,3 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 |---|---|---|
-| `graph` | decidable | M3 holds for identity, form, references, derivation, ownership and hosting. Delegated work answers one handoff on its governing revisions. Code, tests and declarations respect ownership and scope. A plan change leaves one valid plan. |
+| `graph` | decidable | M3 holds for identity, form, terms, references, derivation, ownership and hosting. Delegated work answers one handoff on its governing revisions. Code, tests and declarations respect ownership and scope. A plan change leaves one valid plan. |
 | `ears-form` | decidable | Every item of an EARS kind is exactly one EARS statement. |
@@ -252,4 +258,5 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 | Dependencies | All dependencies appear as parents or relations. A decision record explains each departure from a default. |
-| Naming | Names follow the ubiquitous language and stay consistent across tiers. |
+| Naming | Each use of a meaning that a term defines is written in one of the term's words. Each use of such a word for a concept of the domain carries that meaning, and where the word stands inside a longer phrase of another term it carries that term's meaning. Names stay consistent across tiers. |
 | EARS subject | The subject of an EARS item names something that exists at its tier. |
+| Model | A story-map revision holds within the invariants of the model. |
 | Product and UX | Product items, UX items and the mockups they draw on agree, and the mockups' obligations appear as items. |
@@ -290,3 +297,3 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 |---|---|---|
-| editorial | Typos, formatting and wording with unchanged meaning | Tests, runs and reviews below stay current without re-derivation. |
+| editorial | Typos, formatting and wording with unchanged meaning. A term's words count as wording | Tests, runs and reviews below stay current without re-derivation. Those that rest on an item whose use of a term's word appears or disappears are established again. |
 | meaning | Any change of behaviour, kind or attributes, and every change whose class is unsettled | Children are re-derived. Evidence below becomes unverified. |
@@ -296,3 +303,3 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 
-**Typical starts.** New projects start at intent, existing ones with import. In `ux`, mockups lead product and story-map work. In `pm` and `ux`, product and UX evolve together until they agree.
+**Typical starts.** New projects start at intent with its terms, existing ones with import. In `ux`, mockups lead product and story-map work. In `pm` and `ux`, product and UX evolve together until they agree.
 
@@ -328,3 +335,3 @@ Attention entries track pending decisions separately from status.
 
-**Modes.** Intent is always human-owned.
+**Modes.** Intent is always human-owned, and with it every term.
```

## What changed since the second review

```diff
diff --git "a/v04/cod\303\246.md" "b/v04/cod\303\246.md"
index 48bb434..716b569 100644
--- "a/v04/cod\303\246.md"
+++ "b/v04/cod\303\246.md"
@@ -34,5 +34,5 @@ codæ is the discipline of building and maintaining software through coding agen
 | Explicit obligations | Each tier states explicit, checked obligations to the work it governs. |
 | Live contract | One contract governs the whole system for its whole life. It stays current, and it outlives every conversation, session and agent as the memory the next agent inherits. |
-| One language | The contract defines the words it is written in. Each definition is an item, and it binds every item that uses its word, at every tier. |
+| One language | The contract defines the words it is written in. Each definition is an item, and it binds every other item that uses its word, at every tier. |
 | Contract as eval | The same items govern generation and verification. |
 | Bounded human surface | A human governs any change through a bounded set of items. Everything else stays accessible. |
diff --git a/v04/vibeloom-implementation.md b/v04/vibeloom-implementation.md
index 7d152af..a048776 100644
--- a/v04/vibeloom-implementation.md
+++ b/v04/vibeloom-implementation.md
@@ -102,5 +102,5 @@ change(id, schema, at, continues[], entry_tier?, settings?: config, mode?, seed?
        requests[]: request(id,kind,subjects[]: subject,basis: snapshot,detail),
        answers[]: answer(id,result), rounds?, cost?: cost(tokens_in,tokens_out,wall_ms))
-snapshot(items[]: item_rev, records[], code[])
+snapshot(items[]: item_rev, records[], code[], uses[]: use(item,term,word))
 pack(task, tier, roots[]: item_rev, common[]: item_rev, near[]: item_rev, records[],
      signatures[]: sig, bases[]: item_rev, targets[]: item_rev, review?)
@@ -127,5 +127,5 @@ code_snapshot(artifacts[],tests[],declared[],links[]: link(source,path,position,
 | `draft_result` | The result of a generation: whole I3 items with distinct IDs, each the exact ID of an item of the pack or the I2 label of a new item, at the task's tier, related as M2 Generation allows. A derived item names the first root among its parents or revises one of that root's children. Every task but `derive` gives a nonblank `reason` with its items. An import gives `evidence`, a map from each candidate ID to its `import_evidence`, and the scan `summary`. A handoff gives a nonblank `goal`, nonempty `reasons` and `invariants` of nonblank strings, and no items |
 | `problem_report` | A nonblank reason and the IDs of the items it concerns, possibly none |
-| `snapshot` | Item refs in ID order, the IDs of the accepted decision records about them and the I5 `fingerprints` of their code |
+| `snapshot` | Item refs in ID order, the IDs of the accepted decision records about them, the I5 `fingerprints` of their code and each use of a term's word by one of the items, as item ID, term ID and folded word (I6 `uses`) |
 
 | `pack` field | Holds |
@@ -273,6 +273,6 @@ One ordered prefix includes staged writes. Log values freeze on commit. Graphs m
 |  | `container_layer(i,g)` | The layer of a container, or of a component's sole parent container, else None |
 | Form | `ears(i)` | (subject, whether an unwanted clause is present) on a whole I4 parse, else None |
-|  | `fold(s)` | `s` in Unicode normalization form C and case-folded, with each run of whitespace as one space and none at its ends |
-|  | `whole(w,s)` | `fold(w)` occurs in `fold(s)` with no letter or digit adjoining it |
+|  | `fold(s)` | `s` decomposed (Unicode normalization form D), case-folded and composed (form C), with each run of whitespace as one space and none at its ends |
+|  | `whole(w,s)` | `fold(w)` occurs in `fold(s)` with no letter, combining mark, digit or underscore adjoining it |
 |  | `valid_shape(i)` | The local I2 to I4 schema holds: section uniqueness, tier, closed kind and typed fields |
 |  | `parts(i,parents=False)` | The M3 realization kind sets, tests and plan excluded. With `parents`: (groups of minimum, optional maximum and kinds, optional kinds) |
@@ -330,5 +330,5 @@ def relatives(i):
 
 def uses(i,p):
-    return p.id != i.id and any(whole(w,s) for w in p.words for s in (i.title,i.text) if s)
+    return sorted(fold(w) for w in p.words if p.id != i.id and any(whole(w,s) for s in (i.title,i.text) if s))
 
 def binders(t,g,i=None):
@@ -374,5 +374,7 @@ def capture(ids,g,a,target=None):
         tests = [t for t in a.tests if paths.intersection(t.exercises)]
         paths.update(p for t in tests for p in [t.artifact] + t.exercises)
-    return snapshot(sorted(ref(g[k]) for k in members),why,fingerprints(a,paths))
+    said = [use(k,p,w) for k in sorted(members) for p in sorted(members) if g[p].kind == "term"
+            for w in uses(g[k],g[p])]
+    return snapshot(sorted(ref(g[k]) for k in members),why,fingerprints(a,paths),said)
 
 def context(x):
@@ -396,5 +398,5 @@ def generation_basis(task,t,roots,g,a,writes=None):
 ```
 
-Promotion records editorial confirmation as a review evaluation. The justification it appends is provenance of that promotion, and no snapshot holds it (M8).
+Promotion records editorial confirmation as a review evaluation. The justification it appends is provenance of that promotion, and no snapshot holds it (M8). A snapshot holds each use of a term's word by its items, so two snapshots are the same only while every such use stands.
 
 ```pseudo
@@ -408,5 +410,5 @@ def equivalent(a,b):
 
 def same(old,new):
-    return (old.code == new.code and len(old.items) == len(new.items)
+    return (old.code == new.code and old.uses == new.uses and len(old.items) == len(new.items)
             and all(equivalent(a,b) for a,b in zip(old.items,new.items)) and old.records == new.records)
 
@@ -459,4 +461,5 @@ def pack_for(task,t,roots,b,live,a):
     common = {i.id for i in live.values() if
               (tier(i.id) == "intent" if t == "intent" else i.kind in ("constraint","term"))
+              or (t == "usm" and i.kind == "invariant")
               or (t == "system" and (tier(i.id) == "system" or i.kind in
                   ("bounded_context","non_functional_requirement","product_constraint")))}
@@ -1491,5 +1494,5 @@ def reconcile_pass(c,ids,allow_promotion):
     for f in final.findings:
         if f.disposition == "block" and not any(u.type in ("item","record") for u in f.subjects):
-            ask(c,"repair",f.subjects,snapshot([],[],[]),f)
+            ask(c,"repair",f.subjects,snapshot([],[],[],[]),f)
     touched = [x for x in active() if x.id in scope]
     for x in touched:
diff --git a/v04/vibeloom-methodology.md b/v04/vibeloom-methodology.md
index c2c2dfd..813be57 100644
--- a/v04/vibeloom-methodology.md
+++ b/v04/vibeloom-methodology.md
@@ -91,5 +91,5 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 | Evidence input | Allowed differences |
 |---|---|
-| Applicable items, including bindings | Editorial revisions only, with identical membership. |
+| Applicable items, including bindings | Editorial revisions only, with identical membership and identical uses of each term's words. |
 | Relevant decision records | Only the review’s own design justification may be added. A change to decision records alone leaves a confirmed failure decisive. |
 | Accepted code | Identical relevant paths, contents, roles, authorship and links. Reviews use only directly linked tests, signatures and code contracts plus a component’s own paths. Plan edits preserve slices and executable evidence. |
@@ -130,5 +130,5 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 |---|---|
 | Method | What the method requires of the task at its tier. |
-| Common items | The items every task of the tier reads: intent constraints and terms, or the whole intent tier for intent work. System-design work also reads the system design, the non-functional requirements, the product constraints and the bounded contexts. |
+| Common items | The items every task of the tier reads: intent constraints and terms, or the whole intent tier for intent work. Story-map work also reads the invariants. System-design work also reads the system design, the non-functional requirements, the product constraints and the bounded contexts. |
 | Targets | The task's governing items in their order, with the base of each pending one and of a revision under review. A derivation adds their existing children at its tier. A handoff adds the system-design items that descend from them. A round adds the review it answers. |
 | Near items | Each target's parents, its children, its siblings at the task's tier, its dependencies with their interfaces, the defaults it departs from, the containers it separates and the items that bind it. A review adds the revision's basis. A handoff adds its completion criteria and the items that the signatures in its write scope realize. |
@@ -166,5 +166,5 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 | Tier | Kind | Meaning | Form | Parents | Realized by |
 |---|---|---|---|---|---|
-| Intent | term | One meaning in the ubiquitous language, the vocabulary of every tier | structured, with every word or phrase that carries the meaning | root | — |
+| Intent | term | One meaning in the ubiquitous language, the vocabulary of every tier | structured, with every word or phrase that carries the meaning, at least one | root | — |
 | Intent | capability | Something the product lets its users do | structured | root | functional requirement |
 | Intent | trait | A differentiating quality the product must have | structured | root | any product kind |
@@ -198,7 +198,7 @@ Terms defined in codæ keep their meaning. A row that repeats a codæ term refin
 Every EARS subject belongs to its tier. Product and story-map subjects are "the system" or an actor. Other tiers use the subjects in the kinds table.
 
-**Language.** A term gives one meaning to its words, and each word belongs to one term. A term binds every other item that uses one of its words, at every tier, intent included, and so belongs to the basis of each. Its words are naming data: a revision that changes only them is editorial once its meaning is confirmed unchanged (M5), and the term then binds the items that use its words as they stand.
+**Language.** A term gives one meaning to its words, and each word belongs to one term. A term binds every other item that uses one of its words, at every tier, intent included, and so belongs to the basis of each. Its words are naming data: a revision that changes only them is editorial once its meaning is confirmed unchanged (M5), and the term then binds the items that use its words as they stand. Reviews and evidence hold each use of a word by the items they rest on (M2), and they end where such a use appears or disappears.
 
-**Model and story map.** The domain tier holds the model: what the business is, whatever the order of delivery. The story map holds what users do, slice by slice. Both derive from the product tier and share the terms, and neither derives from the other. What one of them shows the product tier to lack reaches the other through it, as an upward proposal and then a derivation. They meet in delegated work: a handoff that delivers a story takes the domain items whose code it changes among its governing items.
+**Model and story map.** The domain tier holds the model: what the business is, whatever the order of delivery. The story map holds what users do, slice by slice. Both derive from the product tier and share the terms, and neither derives from the other. Story-map work reads the invariants of the model, so each story is written and reviewed within the rules of the business. What one of them shows the product tier to lack reaches the other through it, as an upward proposal and then a derivation. They meet in delegated work: a handoff that delivers a story takes among its governing items the bounded contexts whose code it changes and the invariants that code shall keep.
 
 **Container layers.** Every container has one container layer, and its components share it. Among components, exactly those in the domain container layer derive from a bounded context, each from one, and so host it. Each context permits at most one such component. Only a structurally valid component supplies this realization. An architecture decision record keeps the stack choice for each container layer left open by stack mandates.
@@ -216,5 +216,5 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 |---|---|---|
 | derives from | item → its parents | Parents follow the kinds table. Derivation is acyclic, and every item reaches an intent root through it. |
-| binds | term → every other item that uses it | An item uses a term when its title or text contains one of the term's words with no letter or digit beside it. Case is ignored, and each run of whitespace reads as one space. Each word belongs to one live term. |
+| binds | term → every other item that uses it | An item uses a term when its title or text contains one of the term's words as a whole word, with no letter, combining mark, digit or underscore beside it. Case and Unicode normal form are ignored, and each run of whitespace reads as one space. Each word belongs to one live term. |
 | binds | intent constraint → every item below intent | Limits and mandates always apply. A default applies except at an explicit departure. |
 | binds | product constraint scoped to a container layer → container and component | Applies throughout that container layer. |
@@ -257,6 +257,7 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 | Completeness | Children cover every obligation needing refinement. Any shortfall is a gap, which keeps the revision `unverified` until resolved. |
 | Dependencies | All dependencies appear as parents or relations. A decision record explains each departure from a default. |
-| Naming | Each use of a meaning that a term defines is written in one of the term's words, each use of such a word for a concept of the domain carries that meaning, and names stay consistent across tiers. |
+| Naming | Each use of a meaning that a term defines is written in one of the term's words. Each use of such a word for a concept of the domain carries that meaning, and where the word stands inside a longer phrase of another term it carries that term's meaning. Names stay consistent across tiers. |
 | EARS subject | The subject of an EARS item names something that exists at its tier. |
+| Model | A story-map revision holds within the invariants of the model. |
 | Product and UX | Product items, UX items and the mockups they draw on agree, and the mockups' obligations appear as items. |
 | Platform | The revision fits the constraints and stack mandates that bind it. |
@@ -295,5 +296,5 @@ Every EARS subject belongs to its tier. Product and story-map subjects are "the
 | Class | Covers | Effect below |
 |---|---|---|
-| editorial | Typos, formatting and wording with unchanged meaning. A term's words count as wording | Tests, runs and reviews below stay current without re-derivation. |
+| editorial | Typos, formatting and wording with unchanged meaning. A term's words count as wording | Tests, runs and reviews below stay current without re-derivation. Those that rest on an item whose use of a term's word appears or disappears are established again. |
 | meaning | Any change of behaviour, kind or attributes, and every change whose class is unsettled | Children are re-derived. Evidence below becomes unverified. |
 | relation | A changed parent or other relation of an item | The former and new endpoints and their dependents are affected. |
```

## Runs on this form

The engine specification is executable. 335 cases pass on it, 5 of them new since the second review: the word that moves between terms; a rewording that reorders a term's words or adds a word no item says, which ends nothing, and one that drops a word an item says, which ends that item's review; test evidence that ends when a use changes; folding across case and normal form; and the packs of story-map work.

Reach of a new term on a project of 70 reviewed items (unchanged by the repair): a word no item uses ends 0 reviews; a phrase one story uses, 2; the noun of one branch of three, 20; a phrase in one intent constraint, 70; a word every requirement uses, 69.

## What to answer

1. Point 5 as repaired: find a sequence of revisions, each editorial or otherwise leaving reviews standing, after which some item reads a word under another meaning, or under none, while a review or the test evidence that rests on that item still stands. Trace it through `uses`, `capture` and `same`. If you find none, say what you tried.
2. Defects in the lines changed since the second review: anything wrong, unclear, incomplete or inconsistent, in the prose or the pseudo-code. Give each a severity (blocker, major, minor) and a concrete replacement text.
3. Point 3: is reading the invariants, in no basis, the right strength? Name what it still misses and what it costs, and say whether you would bind instead, read more, or read less.
4. Anything in this form that should stop the author from handing it over for a hand review.

Write Markdown, at most 900 words. State what you are unsure of.
