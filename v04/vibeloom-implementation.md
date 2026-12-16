# VibeLoom implementation (v04)

The engine realizes [the methodology](vibeloom-methodology.md). Logic uses Python-like `pseudo`, record shapes use `name(field, …)`, placeholders use `{snake_case}`. I3 supplies value constructors. I5 defines primitives. Other functions have one pseudo definition.

## I1. Interface

Local CLI and library calls exchange JSON. The `in` port carries submissions, request responses, problem reports and aliases. The `out` port carries handoffs, requests, findings, verdicts and minted IDs.

**Trust boundary.** The engine trusts the reported entry route, complete artifact changes, roles, hashes, authorship, tests, attempted tags, exercised paths, runner and build observations. It checks consistency after delivery.

| Operation | Input | Result |
|---|---|---|
| `init` | Unconfigured project, optional I3 settings and `seed` | Empty tiers and stores, config, first change with settings and seed |
| `import` | Code and evidence paths | Scan summary and attributed pending candidates via I8 |
| `generate` | Task, target tier, exact source refs, optional request ID | Generation line including failures, revisions or a handoff |
| `check` | Item IDs or submission | Read-only findings and status per revision, or recorded evaluation and verdict (I8) |
| `reconcile` | Changed IDs, entry tier, optional mode, reviews, reports and decisions | One pass including item-file edits, with any refusals (I9) |
| `query` | `attention` with optional `{since_change_id}`, `status` by IDs, tier or component, or `import` by change ID | Read-only projections below |

| Projection | Content |
|---|---|
| `attention` | Open entries with deferrals and review cuts for targets and refs (basis, findings, reviews, runs, import evidence and impact). Rank by decreasing count of IDs reached by `walk`, then tier and ID. Include pending and held revisions and `digest` |
| `status` | Mode, counts of components, distinct deciders and disputes, status and findings per revision, record findings, unsubmitted paths and `recommend_next`. Component scope uses its slice |
| `import` | Scan summary, outcome, outputs with evidence and counts by confidence |

## I2. Identifiers, tiers and kinds

An ID is a prefix, a hyphen and a sequence of at least three ASCII digits, allocated once as the next unused number for its prefix. It permanently identifies one entity.

| Prefix | Identifies | Tier identifier |
|---|---|---|
| `INT` | Intent items | `intent` |
| `PRD` | Product items | `prd` |
| `USM` | Story-map items | `usm` |
| `DOM` | Domain items | `domain` |
| `UX` | UX items | `ux` |
| `SYS` | System-design items | `system` |
| `PDR`, `ADR` | Product and architecture decision records | — |
| `CHG`, `DEC`, `ATT`, `REQ` | Change lines, decisions, attention entries and requests | — |

Code has the tier identifier `code`. `item.kind` is the methodology's kind name in lower snake case, such as `functional_requirement` or `ux_constraint`, and its tier matches the ID's prefix.

```pseudo
TIERS = {"INT": "intent", "PRD": "prd", "USM": "usm", "DOM": "domain", "UX": "ux", "SYS": "system"}
EARS_KINDS = {"functional_requirement", "non_functional_requirement", "product_constraint",
              "acceptance_criterion", "invariant", "interaction", "ux_constraint",
              "system_requirement"}
REALIZABLE = {"aggregate", "entity", "value_object", "invariant", "screen", "interface"}
MODES = {"vibe":   ["intent"],
         "pm":     ["intent", "prd", "usm", "domain", "ux"],
         "ux":     ["intent", "ux", "prd"],
         "dev":    ["intent", "system"],
         "expert": ["intent", "prd", "usm", "domain", "ux", "system"]}

def tier(id):
    return TIERS.get(prefix(id))

def human_owned(t):                               # the mode in force when called
    return t in MODES[config.mode]

def is_ears(i):
    return i.kind in EARS_KINDS
```

## I3. Records

Shape validation precedes dispatch. `?` marks optional fields (default None), `[]` arrays. Omitted optional arrays read as empty except where absence is tested against `None`. Refs compare by (ID, revision). Ref sets are unique and sorted. Task roots preserve order, trigger first. All digests use SHA-256 over RFC 8785 canonical JSON except artifact hashes over raw bytes.

```text
config(schema, mode="pm", max_rounds=3, families[]=[], runners[]: runner(id,family,scope)=[])
store(schema, revisions[]: revision(item, state: item_state))
item(id, aliases[], kind, title?, text, derives_from[], provenance[]?, layer?, owns[]?,
     depends_on[]?, constraint_type?, departs_from[]?, separates[]?, untestable_reason?, removed?)
item_rev(id, revision)
item_state(id, revision, digest, lifecycle, base?, origin, sources[]: item_rev,
           first_generation, status, author?: model_ref(model,family), approved_by?,
           imported?: import_evidence(confidence,evidence_refs[],uncertainty[]))
decision_record(id, about[], supersedes[], decision_id?, justifies?: item_rev, text)
```

| Fields | Invariant |
|---|---|
| `schema` | Semantic version on config, store and each JSONL line. Minor additions are optional. Readers ignore unknown fields, support every earlier major and refuse unsupported versions with the file and version |
| Settings | `mode` in `MODES`, positive integer `max_rounds`, distinct model families and unique runner IDs. Runner family is `tests`, `typecheck`, `lint`, `static_analysis`, `security` or `smoke`, scope `workspace` or a component ID. Init settings stay fixed except logged mode changes |
| Identity | `item_rev` (ref) pairs item ID and positive next unused revision number. Any item content change, aliases included, creates an immutable version. `digest` covers the entire item. `base` is the current revision number at creation or null |
| Lifecycle | `pending`, `current`, `superseded`, `retired` (M2). Held is derived. Initial status `unverified`. `removed` marks a removal |
| Attribution | `origin` is `human`, `downward`, `upward`, `agent` or `import`. Only human edits lack `author` and have no generation. `sources` holds exact external inputs plus earlier import parents, empty for humans. `approved_by` is a DEC ID. Only imports carry `imported` with confidence in [0,1], evidence refs and uncertainties |
| Item data | External IDs in `aliases`, display `title`, provenance paths or URLs. M3 fixes tier, form, parent kinds and counts. Relation lists are distinct IDs except `owns` (path prefixes). A supplied `untestable_reason` is nonblank and specific to EARS |
| Kind fields | Intent constraints require `constraint_type` of `limit`, `default` or `mandate`. `layer` is an M3 layer required on containers, optional on product constraints. A component requires `owns` and `depends_on`, possibly empty. Infrastructure containers may have `depends_on`. Trust boundaries require nonempty `separates`. `departs_from` names defaults |
| Decision records | Accepted until superseded by a later record. `about` names items, possibly empty. `decision_id` links a human rationale, `justifies` links a design justification to the promoted revision |

```text
change(id, schema, at, roots[], entry_tier?, settings?: config, mode?, seed?: seed(text,paths[]),
       work_id?, items[]: item_state, promoted[]: item_rev, records[], generations[]: generation,
       checks[]: evaluation(scope, inputs[]: item_rev, checks[], findings[]: finding),
       reviews[]: review(target: item_rev, basis: snapshot, model,family,agrees,same_meaning?,note?),
       decisions[]: decision(id,by,action,targets[]: item_rev,entry_id?,redirect[]?,reason,cites?),
       attention[]: attention_entry(id,type,targets[]: item_rev,refs[],reasons[],options[]),
       requests[]: request(id,kind,subjects[]: subject,basis: snapshot,detail),
       answers[]: answer(id,result), rounds?, cost?: cost(tokens_in,tokens_out,wall_ms))
snapshot(items[]: item_rev, records[], code[])
generation(task,tier,roots[]: item_rev,inputs: snapshot,outputs[]: item_rev,model,family,
           outcome,reason?,work_id?,summary?: scan(files[],languages[],tests[],candidates))
finding(check,subjects[]: subject(type,ref,revision?),disposition,detail)
problem_report(reason,refs[])
draft_result(ok,model,family,items[],evidence,reason?,summary?,goal?,reasons?,invariants?)
code_snapshot(artifacts[],tests[],declared[],links[]: link(source,path,position,target,allowed))
```

| Fields | Invariant |
|---|---|
| `roots` on change | Originating CHG IDs from `source_roots` |
| `entry_tier`, `work_id` | I2 tier of entry when present. Only submissions enter at `code`. Handoff and multi-tier import generation omit entry tier. Work IDs identify tasks |
| `items`, `promoted`, `records` | Final state per touched ref, ordered promotions and newly observed record IDs including appended ADRs. First appearance starts pending. Comparison to prior state plus promotions gives every transition, including same-pass retirement |
| `checks` | Scope is current graph, projected ref or submission. Exact graph inputs, names of checks run (including clean checks) and findings. The line fixes accepted code and record horizon. `block` and `incomplete` follow M4 |
| `reviews` | One independent M4 judgment per row. Nonblank note for dissent or design. Boolean `same_meaning` exactly when a base exists. Review key is line ID and array index |
| `decisions` | Human identity, `accept`, `reject` or `defer`, expanded refs, optional ATT ID, redirect item IDs and mandatory reason. `cites` is a review key |
| `attention` | `proposal`, `approval`, `held`, `dispute`, `deferral` or `report`. Only reports lack targets and cite item IDs in `refs`. Latest listing per ATT ID carries accumulated reasons and permitted decisions |
| `requests`, `answers` | REQ ID with exact subjects, input snapshot and required result. Answers pair a validated ID with its result locator (line, array and position or submission). `rounds` is the largest dispute round count in this pass. `cost` totals its model work |
| `generations` | One per attempt. `task` is `derive`, `agent`, `upward`, `repair`, `round`, `import` or `handoff`. `roots` are ordered sources. Draft evidence maps imported IDs to I3 import evidence. `outcome` is `ok` or `failed`. Scan summary includes all inspected files, languages, indexed tests and candidate count even at zero |

| Subject conversion | Type and key |
|---|---|
| Revision view, state or ref | `item`, ID and revision |
| Artifact, signature, test, runner | `artifact` with path and hash, `signature` with qualified path, `test` or `runner` with ID |
| Submission, test outcome, runner outcome | `submission` with work ID and evaluating CHG ID, adding `test` or `runner` for an outcome. Submission subjects resolve within the evaluating CHG line, array position in detail distinguishes duplicates |
| Decision record, plan entry | `record` with ID, `plan_entry` with path and position |
| Code reference | `relation` with source path, position, relation kind and target, for incoming and retained links alike |

```text
handoff(schema, work_id, governing[]: item_rev, slice: snapshot, signatures[]: sig,
        goal,reasons,criteria[],write_scope[],invariants)
submission(schema,work_id,hotfix,change_id?,answers[],input_revisions[]: item_rev,
           artifacts[]: artifact(ref,rev,role,model,family),
           declared[]?: sig(path,artifact,sig,realizes[]),
           extracted[]: extracted_sig(path,artifact,sig),
           tests[]: test(id,artifact,exercises[],tags[]),
           runs[]?: run_outcome(test_id,outcome,runner,inputs),
           runner_outcomes[]?: runner_outcome(runner,outcome,inputs),ci_evidence,
           basis?: snapshot, valid_runs[]?, verdict?)
```

| Fields | Invariant |
|---|---|
| Handoff | Immutable snapshot under a fresh task ID. Criteria are item IDs, signatures the touched declaration, scope the permitted prefixes, invariants the M4 obligations |
| Submission | `answers` lists claimed REQ IDs. Engine sets `change_id`, `basis`, `valid_runs` and `verdict` (null awaits evidence). Raw declarations and outcomes remain intact |
| Artifacts | One row per changed or relied-on path. Role `code`, `test` or `plan`. `rev` is content hash or null for deletion. A move includes both paths. Paths are canonical project-relative paths resolved through symlinks within the root. Prefix comparisons use whole path segments |
| Plan | Exactly one live Markdown ordered list with at least one work entry. Whole-word item IDs are its citations |
| Tests | Unique ID per submission. `artifact` names the containing test path, `exercises` the code paths, `tags` all attempted I4 tokens. Identity across runs is path and test ID |
| Runs | `runs` is the complete test result array, possibly empty. `runner_outcomes` covers scoped runners including test runners. Outcomes are `pass`, `fail` or `skipped`. `inputs` is the runner's input digest (I7) |
| Signatures | `declared` replaces whole changed component surfaces, including an explicit empty list. `artifact` names the defining path. Extraction covers the entire resulting bound surface |

## I4. Files and formats

| Path | Content |
|---|---|
| `spec/intent.md`, `prd.md`, `usm.md`, `domain.md`, `ux.md`, `system.md` | Current items of one tier each, plus open human edits |
| `spec/decisions.md` | Decision records |
| `.vibeloom/config.json` | `config` |
| `.vibeloom/items.json` | I3 `store` with every revision |
| `.vibeloom/change-log.jsonl`, `submissions.jsonl`, `handoffs.jsonl` | Append-only UTF-8 JSONL |

**Durability.** Queries derive from all listed files, accepted code and working paths. All writes commit atomically, pairing each submission with its evaluation by `change_id`. Missing or unreadable history stops the operation with the file named. Every operation on an initialized project runs `verify_store` on load.

```pseudo
def verify_store(store):
    for v in store.revisions:
        x = v.state
        rows = [y for y in history("items") if ref(y) == ref(x)]
        require(v.item.id == x.id and rows and rows[-1] == x)
        require(all(y.digest == x.digest == hash_json(v.item) for y in rows))
    for k in history("promoted"):
        require(lookup(k) and any(ref(y) == k and y.lifecycle == "current"
                                  for c in lines() if k in c.promoted for y in c.items))
```

**Item files.** Each item opens with `## {id}` and an optional ` — {title}`, followed by a fenced `yaml` block that holds `kind`, `derives_from` (ID list, default `[]`), `aliases` (default `[]`) and the optional fields of `item`. The next paragraph supplies `item.text`. Item state lives only in `items.json`.

**Decision records.** Humans append records directly and agents through `generate`. Each record opens with `## {id}`, a `PDR` ID for contract tiers or an `ADR` ID for system design. Its fenced `yaml` block holds `about` (an ID list), optional `supersedes` (earlier record IDs, default `[]`), and optional `decision_id` and `justifies` (`{id}@{revision}`). Context, decision and consequences follow as free-form prose. When a system-design revision is promoted with a justification, the engine appends an ADR that holds it. A human decision reason may seed a PDR. Corrections append superseding records.

**EARS grammar** (Mavin et al. 2009). `ears-form` matches the entire paragraph. Keywords match case-insensitively at word boundaries. `SP` represents one or more ASCII spaces. Each lexical field contains at least one character after trimming.

```ebnf
statement     = [ "Where" SP phrase "," SP ]
                [ "While" SP phrase "," SP ]
                [ "When" SP phrase "," SP ]
                ( unwanted_tail | core ) "." ;
unwanted_tail = "If" SP phrase "," SP "then" SP core ;
core          = subject SP "shall" SP response ;
subject       = [ "the" SP ] entity ;

(* Lexical exclusions, applied to trimmed fields:
   all fields: standalone word "shall"
   phrase: comma, terminal period, period followed by SP
   entity: comma, period, semicolon, or initial standalone word
           Where, While, When, If, then or the
   response: terminal period, period followed by SP
   The optional article takes precedence whenever present. *)
```

**Test tags.** A tag token is `ears:{id}` or `negative:{id}`, matched as an entire token with a case-sensitive ID. `ears:{id}` names an EARS item the test verifies. `negative:{id}` marks a test that triggers that item's unwanted condition and checks the required response. `test.tags[]` carries every such token found in the test's attributes, its runner tags and the comments immediately preceding it.

## I5. Primitives

A ref, state or revision view carries the pair `(id, revision)`. Functions accepting any of these use `x` below. A graph maps IDs to revision views. A code snapshot holds arrays of live artifacts, tests, declarations and references. All inputs are finite. Records compare by value. Views and staged states share lifecycle updates. Set-valued record fields serialize in canonical key order. Standard collection, string and arithmetic operations have their usual meanings.

| Function | Definition |
|---|---|
| `open_change(…)` | Open the sole staged line, allocating CHG ID, current schema and RFC 3339 UTC time. Preserve supplied arguments, default other arrays to empty. I9 closes it |
| `require(p)` | False aborts the entire operation with a diagnostic |
| `unique(xs)`, `nonblank(v)`, `known(a)` | Distinct elements, present non-whitespace string, or present attribution with known nonblank model and family, respectively |
| `hash_json(v)`, `prefix(id)`, `new_id(p)` | I3 digest, part before hyphen, next I2 identity for prefix |
| `ref(x)`, `state(x)`, `revision_view(x)` | Pair as `item_rev`, mutable working `item_state` by pair, or item joined with that state. Log entries are copies |
| `active()`, `current(id)`, `pending(id)` | All current and pending states, current state or None (removals included), pending states of one ID |
| `live_graph(x=None)` | Current views replacing the head of `x.id` by `x` when supplied, omitting removals |
| `lookup(t)`, `known_ids()` | State for exact ref or None, all item IDs ever allocated |
| `create(i,origin,author,sources,imported)` | Allocate I3 version of item `i` with current base and given metadata. Set `first_generation` iff its tier has had zero promotions. Store pending and return state |
| `set_lifecycle(x,L)` | Set working lifecycle. On promotion write the current section or remove it for deletion. Retiring a human edit restores current content if the file still reflects that edit |
| `edits()` | Per changed ID, pair of prior open human state or None and new item or None. Compare files against open edits, otherwise current content. A missing live section denotes removal. Reversion to current content (including absence) yields None as new item |
| `changed_states()` | States created or mutated since opening the operation, including terminal states |
| `append_adr(x,text)` | Append fresh I4 ADR about `x.id` justifying `ref(x)`, with text and approving DEC ID |
| `records()`, `record_ids(ids)` | All decision records in file order, or IDs of accepted records about any given ID |
| `commit(c)` | Append line and atomically publish I4 writes |
| `lines()`, `history(field)` | Ordered lines through the horizon including staged prefix, or concatenated named arrays |
| `key(r)` | Locator of the actual row instance, including staged work at its reserved position |
| `generation_of(x)` | Sole logged generation with `ref(x)` in outputs, or None |
| `source_roots(c)` | Union of roots of the lines issuing answered requests and returned handoffs or creating decided entries, decision and review targets and derivation triggers. Add this CHG ID for independent inputs (including edits and reports) or an empty union. Incidental traversal adds nothing |
| `decision_for(x)` | Decision with ID `x.approved_by` or None |
| `entries()`, `entry(id)` | Copies of latest rows by ATT ID, or one copy or None |
| `put(c,q)` | Upsert attention entry `q` by ID on `c` |
| `resolve(d)` | Pure expansion of open entry targets or supplied targets. Bare item IDs resolve to their sole human edit. Unknown, closed, ambiguous or conflicting inputs yield None |
| `refuse(ds)` | Return batch unapplied |
| `unsubmitted()` | Pairs of component ID and owned paths whose working bytes or presence differ from accepted code |

| Graph primitive | Definition |
|---|---|
| `closure(ids,edges)` | Reachable IDs including seeds. Pop each unvisited ID once and enqueue its neighbours from `edges(id)` |
| `walk(ids)` | Set closure in both directions through M3 relations, ownership overlaps and shared import scans in the union of pre-pass, staged and pending projections. Include former endpoints, shared artifact links and cited IDs. Return item IDs only |
| `fields(i)` | Item fields except title, text and aliases |
| `layer(i,g)` | Container layer, inherited through the sole container parent for components, else None |
| `parsed(i)`, `system_subject(i)`, `unwanted(i)` | Whole I4 parse succeeds, parsed subject equals “the system” ignoring case, or parse includes `unwanted_tail`. The latter predicates are false on parse failure |
| `valid_shape(i,g)` | I2 identity and file tier for sections, unique entity, closed kind and I3 field constraints, including valid prefixes. Parent IDs partition exactly into M3 permitted sets with required counts |
| `parts(i)` | Required alternative kind sets in M3 realized-by order, tests excluded. Infrastructure containers yield an empty list |
| `inside(p,paths)` | Canonical path `p` equals or descends from a prefix in `paths` |
| `citations(e)` | All contract citation tokens in entry `e` under I3 |
| `names(f,x)` | Finding `f` includes the exact item subject of `x` |
| `emit(check,disposition,detail,*xs)` | Accumulate a finding with I3 subject conversions and a distinct detail per fault and offending edge or position in the innermost evaluation |
| `result()` | Close that evaluation and return its distinct findings |

| Work primitive | Definition |
|---|---|
| `accepted()` | Code snapshot from folding only accepted submissions in line order over empty code via `overlay` |
| `overlay(a,s)` | Apply submitted live artifacts and deletions to snapshot `a`, replacing the tests and assertions of supplied paths, replacing the plan, and using `merge(s,a,g)` at the submitting line’s graph horizon for declarations. Ambiguous rows contribute no evidence |
| `links(a)` | Test tags, signature targets and assertion IDs (a missing assertion ID yields a null target) in snapshot `a`. Each link gives `source` (test, signature or assertion), artifact path, position, `target` and `allowed` kinds (EARS except `REALIZABLE` for signatures) |
| `paths_for(a,ids,g)` | Owned paths and paths linked to the IDs, including tests exercising them and code exercised by included tests, plus plans citing the IDs |
| `fingerprints(a,paths)` | Sorted path, artifact hash, role, authorship and relation data including tests, assertions and declarations for those paths |
| `plan(a)` | Ordered entries of the sole valid plan, empty for absent or malformed input. Accepts snapshot or submission |
| `tags(t,k)` | Set of IDs of complete I4 tokens of kind `k` on test `t` |
| `live_artifact(s,p)` | Unique live row of submission `s` for path `p`, else None |
| `bound_path(p)` | Path in the I7 binding |
| `extract(a)` | Complete unambiguous I7 extraction on code snapshot `a`, or None for unsupported or ambiguous syntax |
| `normalized(xs)` | Map from signature path to defining artifact and normalized signature per I7 |
| `handoff_for(w)`, `attempts(w)` | Handoff with ID `w` or None, prior submissions using it |
| `fresh_work_id()`, `append_work(w)` | Allocate ID unused across work files, or stage a handoff or submission in its I4 file |
| `work()` | Submission history through the horizon, indexed by CHG ID in line order |
| `draft(task,tier,roots,b,seed,paths)` | One bounded attempt returning I3 `draft_result`. Import scans supplied code and evidence paths, retaining the summary even for zero candidates. Failure or timeout sets `ok` false |
| `round_reply(x,b)` | One bounded author and reviewer exchange on `x` and snapshot `b`, yielding a review, a request for an alternative or timeout |

| `send(q)` | Stage open requests on commit. Work and code-link repairs use `out`, record and item repairs use generation, judgments use independent review |

## I6. Basis, evidence and status

**Horizon.** Every nested lookup inherits one ordered log prefix with its settings, records, promotions, lifecycle, accepted inventory and evidence. Replay uses init settings and logged mode updates. A decision cites its actual pre-decision review. Later judgments affect later prefixes only. A promotion freezes its editorial comparison.

```pseudo
def editorial(x):
    if x.base is None:
        return False
    old = item_rev(x.id, x.base)
    if fields(revision_view(old)) != fields(revision_view(x)):
        return False
    for c in lines():
        for r in c.reviews:
            if r.target == ref(x):
                return r.agrees and r.same_meaning
        if ref(x) in c.promoted:
            break
    return False

def equivalent(a,b):                            # refs
    while a.id == b.id and b.revision > a.revision and editorial(state(b)):
        b = item_rev(b.id, state(b).base)
    return a == b

def same(old,new):                              # snapshots
    return (old.records == new.records and old.code == new.code
            and len(old.items) == len(new.items)
            and all(equivalent(a,b) for a,b in zip(old.items,new.items)))

def children(i,g):
    return [j for j in g.values() if i.id in j.derives_from]

def binds(p,i,g):
    if p.kind == "constraint":
        return tier(i.id) != "intent" and p.id not in i.departs_from
    if i.kind not in ("component","container"):
        return False
    return ((p.kind == "product_constraint" and p.layer is not None and p.layer == layer(i,g))
            or (p.kind == "system_requirement" and system_subject(p)))

def relatives(i):
    return i.derives_from + i.depends_on + i.departs_from + i.separates

def basis(ids,g):
    def edges(k):
        i = g[k]
        return ((set(relatives(i)) & g.keys()) | {p.id for p in g.values() if binds(p,i,g)}
                | {p.id for p in children(i,g) if p.kind in ("interface","system_requirement")})
    return closure(set(ids) & g.keys(), edges)

def capture(ids,g,a):
    return snapshot(sorted(ref(g[k]) for k in ids), record_ids(ids),
                    fingerprints(a,paths_for(a,ids,g)))

def slice(ids,g,a):
    design = closure(set(ids) & g.keys(),
                     lambda k: [p.id for p in children(g[k],g) if tier(p.id) == "system"])
    return capture(basis(design,g),g,a)

def context(x):                                # exact subject, including a pending removal
    i,g = revision_view(x),live_graph(x)
    g[x.id] = i
    ids = {i.id} | {j.id for j in children(i,g)}
    ids |= {j.id for j in g.values() if i.id in j.separates}
    b = capture(basis(ids,g),g,accepted())
    # The justification copied from this review at promotion adds no input.
    kept = [k for k in b.records if not any(
        p.id == k and p.justifies == ref(x) for p in records())]
    return snapshot(b.items,kept,b.code)

def independent(r,x):
    if not known(r):
        return False
    a = x.author
    return x.origin == "human" or (known(a) and r.model != a.model and
        (r.family != a.family or not (set(config.families) - {a.family})))

def valid_review(r,x):
    return (x in active() and r.target == ref(x) and independent(r,x)
            and isinstance(r.agrees,bool) and same(r.basis,context(x))
            and (nonblank(r.note) or (r.agrees and tier(x.id) != "system"))
            and (isinstance(r.same_meaning,bool) if x.base is not None else r.same_meaning is None))

def latest_review(x):
    return next((r for r in reversed(history("reviews"))
                 if r.target == ref(x) and same(r.basis,context(x))), None)
```

**Executable evidence.** Recompute membership on the graph under test. A retained passing test requires accepted work. A validated failure on the same inputs remains decisive across administrative corrections. Only changes in the accepted snapshot affect code freshness.

```pseudo
def ids_of(refs):
    return {t.id for t in refs}

def applicable(s,g,a,failure=False):
    ids = ids_of(s.input_revisions)
    if not s.basis or not ids <= g.keys():
        return False
    b = capture(basis(ids,g),g,a)
    if failure:                                 # rationale alone cannot clear a failure
        b = snapshot(b.items,s.basis.records,b.code)
    return same(s.basis,b)

def linked(i,g,a):
    return [t for s in work().values() if s.verdict == "accept" and applicable(s,g,a)
            for t in s.tests if i.id in tags(t,"ears") and t in a.tests
            and any(r.test_id == t.id and r.outcome == "pass" for r in s.valid_runs)]

def current_failure(x):
    g,a = live_graph(x),accepted()
    return any(r.outcome == "fail" and any(
        t.id == r.test_id and x.id in tags(t,"ears") for t in s.tests)
        for s in work().values() if applicable(s,g,a,True) for r in s.valid_runs)

def status(x,fs):
    if disputed(x) or current_failure(x) or any(f.disposition == "block" for f in fs):
        return "drift"
    if x.lifecycle == "pending" or fs or not latest_review(x) or requests_for(x):
        return "unverified"
    return "ok"

def recommend_next(states):
    ids = {x.id for x in states}
    if any(entry_open(q) and (not q.targets or ids & ids_of(q.targets)) for q in entries()):
        return "query attention"
    for x in states:
        for q in requests_for(x):
            if q.kind in ("evidence","code"):
                return "check"
            return "reconcile" if q.kind == "review" else "generate"
    return "reconcile" if any(status(x,findings_about(x)) != "ok" for x in states) else None
```

## I7. Checks

Each `structural`, `realization` and `submission_findings` call opens a private finding set. Inspections and projections are pure. Requests belong to I8 and I9. Checks use the graph and code snapshot passed to them.

```pseudo
def components(g):
    return [i for i in g.values() if i.kind == "component"]

def owners(p,g):
    return [i for i in components(g) if inside(p,i.owns)]

def hosts(c,b,g):
    return (c.kind == "component" and layer(c,g) == "domain"
            and [k for k in c.derives_from if k in g and g[k].kind == "bounded_context"] == [b])

def structural(g,a):                            # graph, ears-form and live code links
    for i in g.values():
        if not valid_shape(i,g):
            emit("graph","block",("shape",[(k,g[k].kind) for k in i.derives_from if k in g]),i)
        for k in relatives(i):
            if k not in g:
                emit("graph","block",("missing",k),i)
        if i.id in closure([k for k in i.derives_from if k in g],
                            lambda k: set(g[k].derives_from) & g.keys()):
            emit("graph","block","cycle",i)
        for k in i.depends_on:
            if k in g and not (g[k].kind == "external_system" or
                    (i.kind == "component" and g[k].kind == "component")):
                emit("graph","block",("dependency",k),i)
        for k in i.departs_from:
            if k in g and (g[k].kind != "constraint" or g[k].constraint_type != "default"):
                emit("graph","block",("departure",k),i)
        for k in i.separates:
            if k in g and g[k].kind != "container":
                emit("graph","block",("separates",k),i)
        if is_ears(i) and not parsed(i):
            emit("ears-form","block","syntax",i)
        if i.kind == "component":
            bs = [k for k in i.derives_from if k in g and g[k].kind == "bounded_context"]
            if layer(i,g) in (None,"infrastructure") or len(bs) != int(layer(i,g) == "domain"):
                emit("graph","block","hosting",i)
        if i.kind == "bounded_context":
            hs = [c for c in components(g) if hosts(c,i.id,g)]
            if len(hs) > 1:
                emit("graph","block","multiple hosts",i,*hs)
    for c in components(g):
        for d in components(g):
            if c.id < d.id and (any(inside(p,d.owns) for p in c.owns)
                                or any(inside(p,c.owns) for p in d.owns)):
                emit("graph","block","overlap",c,d)
    for v in a.artifacts:
        if v.role != "plan" and len(owners(v.ref,g)) != 1:
            emit("graph","block","ownership",v,*owners(v.ref,g))
    earlier = set()
    for p in records():
        if (prefix(p.id) not in ("ADR","PDR") or p.id in earlier
                or not set(p.about) <= known_ids() or not set(p.supersedes) <= earlier
                or (p.decision_id and not any(d.id == p.decision_id for d in history("decisions")))
                or (p.justifies and (p.justifies.id not in p.about or prefix(p.id) != "ADR"
                    or tier(p.justifies.id) != "system" or p.justifies not in history("promoted")))):
            emit("graph","block","record",p)
        earlier.add(p.id)
    for e in plan(a):
        if not citations(e):
            emit("graph","block","citation",e)
        for k in citations(e):
            if k not in g or tier(k) == "system":
                emit("graph","block",("citation",k),e)
    for z in links(a):
        if z.target not in g or g[z.target].kind not in z.allowed:
            emit("coverage" if z.source == "test" else "signatures","block","target",z)
    return result()

def covered(i,tests):
    ts = [t for t in tests if i.id in tags(t,"ears")]
    return (i.untestable_reason is not None and nonblank(i.untestable_reason)) or (
        bool(ts) and (not unwanted(i) or any(i.id in tags(t,"negative") for t in ts)))

def tested(i,tests,a):
    return covered(i,tests) and all(t in tests for t in a.tests if i.id in tags(t,"ears"))

def realization(g,a,blocks):
    for i in g.values():
        if i.lifecycle != "current":
            continue
        for part in parts(i):
            if not any(c.kind in part and not any(names(f,c) for f in blocks)
                       and (i.kind != "bounded_context" or c.kind != "component"
                            or hosts(c,i.id,g)) for c in children(i,g)):
                emit("coverage","incomplete",("uncovered",part),i)
        if is_ears(i) and not tested(i,linked(i,g,a),a):
            emit("coverage","incomplete","tests",i)
    return result()

def inspect_graph(x=None):
    g,a = live_graph(x),accepted()
    fs = structural(g,a)
    return evaluation(ref(x) if x else "current",sorted(ref(i) for i in g.values()),
                      ["graph","ears-form","coverage","signatures"],fs + realization(g,a,fs))

def guards(x):                                 # candidate-specific structural delta
    g,a = live_graph(x),accepted()
    before = structural(live_graph(),a)
    return [f for f in structural(g,a) if names(f,x) or
            (f not in before and (not revision_view(x).removed or f.detail == "ownership"))]

def findings_about(x):
    if x.lifecycle == "pending":
        return guards(x)
    return [f for f in inspect_graph().findings if names(f,x)]
```

**Submission scope.** For ordinary work the task roots are the handoff's governing refs. The returned input set equals the entire issued slice. A hot-fix uses the slice of changed targets. Every submission covers the union of criteria and actual obligations. The latter follow direct work relations and their upstream basis, independently of the wider reconciliation walk.

```pseudo
def criteria(b):
    return {t.id for t in b.items if is_ears(revision_view(t))}

def scope_paths(b):
    return {p for t in b.items for p in revision_view(t).owns}

def slice_current(h,g,a):
    ids = ids_of(h.governing)
    b = slice(ids,g,a)
    return (ids <= g.keys() and same(h.slice,b) and criteria(b) == set(h.criteria)
            and scope_paths(b) == set(h.write_scope)
            and touched_signatures(a,b) == h.signatures)

def touched_signatures(a,b):
    return [d for d in a.declared if inside(d.artifact,scope_paths(b))]

def changed_paths(s,a):
    return {v.ref for v in s.artifacts
            if not any((v.ref,v.rev,v.role) == (u.ref,u.rev,u.role) for u in a.artifacts)}

def targets(paths,a,g):
    tests = [t for t in a.tests if t.artifact in paths or paths.intersection(t.exercises)]
    ids = {c.id for p in paths for c in owners(p,g)}
    ids |= {z.target for z in links(a) if z.path in paths}
    ids |= {k for t in tests for k in tags(t,"ears")}
    ids |= {c.id for t in tests for p in t.exercises for c in owners(p,g)}
    return ids

def impact(s,a,b,g):
    paths = changed_paths(s,a)
    # Include both ends of declaration-only edits and all submitted test targets.
    paths |= {d.artifact for d in a.declared + b.declared
              if d not in a.declared or d not in b.declared}
    paths |= {t.artifact for t in s.tests}
    return targets(paths,a,g) | targets(paths,b,g)

def scope(s,h,a,b,g):
    paths = changed_paths(s,a)
    ids = impact(s,a,b,g)
    if s.hotfix and not ids:
        ids.update(k for e in plan(b) for k in citations(e))
    actual = basis(ids,g)
    need = {k for k in actual if is_ears(g[k])}
    if (not unique([v.ref for v in s.artifacts]) or not plan(s)
            or sum(v.role == "plan" and v.rev is not None for v in s.artifacts) != 1):
        emit("graph","block","inventory or plan",s)
    for v in s.artifacts:
        if any(u.ref == v.ref and u.role != v.role for u in a.artifacts):
            emit("graph","block","changed role",v)
        if v.role != "plan" and v.ref in paths:
            if len(owners(v.ref,g)) != 1 or (h and not inside(v.ref,h.write_scope)):
                emit("graph","block","write scope",v)
    if s.hotfix != (h is None) or attempts(s.work_id) or not nonblank(s.work_id):
        emit("graph","block","work identity",s)
        return ids,need,None
    if h:
        expected = h.slice.items
        need |= set(h.criteria)
        if not slice_current(h,g,a) or not actual <= ids_of(expected):
            emit("graph","incomplete","refresh",s)
            return ids,need,None
    else:
        hot = slice(ids,g,a)
        expected = hot.items
        need |= criteria(hot)
    if s.input_revisions != expected:
        emit("graph","block","governing revisions",s)
        return ids,need,None
    return ids,need,capture(basis(ids_of(expected),g),g,b)

def tagged(t,g):
    ids,neg = tags(t,"ears"),tags(t,"negative")
    return (bool(ids) and len(ids)+len(neg) == len(t.tags) and neg <= ids
            and all(k in g and is_ears(g[k]) for k in ids))

def coverage(s,need,g,b):
    for t in s.tests:
        if not tagged(t,g):
            emit("coverage","block","tags",t)
    for k in need & g.keys():
        i = g[k]
        if not tested(i,s.tests + linked(i,g,b),b):
            emit("coverage","block","tests",i)
```

**Run.** The validated rows are the only source of executable test failures. Missing runs or runner summaries are incomplete. A complete array with an invalid row, duplicate, missing test, skipped obligation or inconsistent summary blocks acceptance.

```pseudo
def inputs_digest(s):
    return hash_json([s.work_id, sorted(s.input_revisions),
                      sorted((a.ref,a.rev) for a in s.artifacts)])

def runners(s,g,a):
    paths = changed_paths(s,a) | {p for t in s.tests for p in t.exercises + [t.artifact]}
    ids = {c.id for p in paths for c in owners(p,g)}
    return [r for r in config.runners if r.scope == "workspace" or r.scope in ids]

def invalid(*xs):
    emit("run","block","invalid_evidence",*xs)

def run(s,g,a):
    valid = []
    scoped = runners(s,g,a)
    digest = inputs_digest(s)
    for v in s.artifacts:
        if not known(v):
            emit("run","incomplete","attribution",v)
    for o in s.runner_outcomes:
        if o.runner not in [p.id for p in scoped]:
            invalid(s,o)
    good = set()
    for p in scoped:
        os = [o for o in s.runner_outcomes if o.runner == p.id]
        rows = [r for r in (s.runs or []) if r.runner == p.id]
        if not os:
            emit("run","incomplete","runner",s,p)
        elif (len(os) != 1 or os[0].inputs != digest or os[0].outcome not in ("pass","fail")
              or (p.family == "tests" and
                  (os[0].outcome == "fail") != any(r.outcome == "fail" for r in rows))):
            invalid(s,*os)
        else:
            if p.family == "tests":
                good.add(p.id)
            elif os[0].outcome == "fail":
                emit("run","block","runner failed",s,p)
    if s.runs is None and (s.tests or any(v.role != "plan" for v in s.artifacts)):
        emit("run","incomplete","runs",s)
    for r in s.runs or []:
        if (not any(t.id == r.test_id for t in s.tests)
                or r.runner not in [p.id for p in scoped if p.family == "tests"]
                or r.inputs != digest or r.outcome not in ("pass","fail")):
            invalid(s,r)
    for t in s.tests:
        v = live_artifact(s,t.artifact)
        code = [live_artifact(s,p) for p in t.exercises]
        rows = [r for r in (s.runs or []) if r.test_id == t.id]
        if (not nonblank(t.id) or sum(u.id == t.id for u in s.tests) != 1
                or not v or v.role != "test" or not code
                or any(not c or c.role != "code" for c in code)):
            invalid(s,t)
        elif not all(known(w) for w in [v]+code):
            emit("run","incomplete","authorship",t)
        elif any(v.family == c.family for c in code):
            invalid(s,t)
        elif s.runs is not None:
            if len(rows) != 1:
                invalid(s,t)
            elif (rows[0].runner in good and rows[0].inputs == digest
                  and rows[0].outcome in ("pass","fail") and s.basis is not None
                  and unique([v.ref for v in s.artifacts]) and tagged(t,g)):
                valid.append(rows[0])
                if rows[0].outcome == "fail":
                    emit("run","block","test failed",t)
    if any(v.role == "code" and bound_path(v.ref) and v.rev for v in s.artifacts):
        if s.ci_evidence is False:
            emit("run","block","inactive assertions",s)
        elif s.ci_evidence is not True:
            emit("run","incomplete","build",s)
    return valid
```

**Declarations.** The merge uses ownership of changed bound paths, including deleted paths. Unchanged components retain their complete declarations. A submitted declaration may also replace a component's surface explicitly by naming it through a live defining artifact.

```pseudo
def replacements(s,a,g):
    paths = {v.ref for v in s.artifacts if v.role == "code" and bound_path(v.ref)
             and v.ref in changed_paths(s,a)}
    paths |= {d.artifact for d in s.declared or []}
    return {c.id for p in paths for c in owners(p,g)}

def merge(s,a,g):                               # declaration part of overlay
    ids = replacements(s,a,g)
    if s.declared is None:
        return a.declared
    return [d for d in a.declared if not any(
        c.id in ids for c in owners(d.artifact,g))] + s.declared

def signatures(s,h,a,b,g):
    ids = replacements(s,a,g)
    for d in s.declared or []:
        v = live_artifact(s,d.artifact)
        if (not v or v.role != "code" or not bound_path(d.artifact)
                or len(owners(d.artifact,g)) != 1 or (h and not inside(d.artifact,h.write_scope))):
            emit("signatures","block","declaration scope",d)
    for d in a.declared:
        if d not in b.declared and h and not inside(d.artifact,h.write_scope):
            emit("signatures","block","removed declaration",d)
    missing = ids and s.declared is None and not a.declared and not any(
        w.verdict == "accept" and w.declared is not None for w in work().values())
    if missing:
        emit("signatures","incomplete","declaration",s)
    for d in b.declared:
        if not d.realizes:
            emit("signatures","block","realization",d)
    if not unique([d.path for d in b.declared]) or not unique([d.path for d in s.extracted]):
        emit("signatures","block","duplicate",s)
    actual = extract(b)
    if actual is None:
        emit("signatures","incomplete","extraction",s)
    elif (normalized(actual) != normalized(s.extracted)
          or (not missing and normalized(actual) != normalized(b.declared))):
        emit("signatures","block","mismatch",s)

def submission_findings(s):
    g,a = live_graph(),accepted()
    b,h = overlay(a,s),handoff_for(s.work_id)
    ids,need,s.basis = scope(s,h,a,b,g)
    coverage(s,need,g,b)
    s.valid_runs = run(s,g,a)
    signatures(s,h,a,b,g)
    fs = result()
    before = structural(g,a)
    relevant = basis(ids | ids_of(s.input_revisions),g)
    fs += [f for f in structural(g,b) if f not in before
           or any(names(f,g[k]) for k in relevant)
           or any(u.type in ("relation","plan_entry","artifact") for u in f.subjects)]
    ids.update(k for e in plan(a)+plan(b) for k in citations(e))
    return evaluation("submission",sorted(ref(i) for i in g.values()),
                      ["graph","ears-form","coverage","run","signatures"],fs),ids | relevant
```

**Rust binding.** Signature keys combine qualified owner path and name. Normalization preserves visibility, ordered parameter types, result and generic constraints while dropping formatting. Bound code is every `.rs` file under a component's `owns[]`. Declarations and `syn` 2 extraction without macro expansion cover every governed `pub` signature. A `pub` item produced by a macro makes the extraction incomplete. Rust `contracts` 0.6.11 assertions carry EARS IDs in their trailing messages. An unwanted condition requires a system response, and a precondition expresses a caller obligation. The tested CI build and manifest preserve every required assertion. `debug_*` assertions need debug assertions enabled, `test_*` assertions need the test harness, and a deliberate violation must trigger the assertion probe. The first matching row sets `ci_evidence`.

| Evidence | `ci_evidence` |
|---|---|
| The assertion-preservation check or the probe fails | `false` |
| The build preserves every required assertion and the probe fires | `true` |
| Any other case | `unknown` |

**`review`.** An independent reviewer judges each revision against the review criteria of M4 and returns an I3 `review`. The engine uses it for status and approval. Submission verdicts rest on decidable and mechanical findings alone.

## I8. Submissions, generation and answers

Initialization creates empty I4 stores and commits `open_change(settings=config, mode=config.mode, seed=seed)` with its own ID as sole root. Every subsequent mutation opens one line before checking or producing work. A standalone generation and an import each own a pass. Model replies, including repairs and alternatives, enter as finite inputs to later passes. Submission passes evaluate evidence. Promotion and editable file ingestion belong to `reconcile` alone.

```pseudo
def verdict(fs):
    if any(f.disposition == "block" for f in fs):
        return "reject"
    return None if fs else "accept"

def check_submission(s):
    c = open_change(entry_tier="code",work_id=s.work_id)
    s.change_id = c.id
    e,ids = submission_findings(s)
    c.checks.append(e)
    s.verdict = verdict(e.findings)
    if s.verdict == "accept":
        match_answers(c,s.answers,s)
    append_work(s)
    if s.verdict != "accept" and (s.hotfix or handoff_for(s.work_id)) and not any(
            f.detail == "work identity" for f in e.findings):
        kind = "handoff" if not s.hotfix else "evidence"
        ask(c,kind,[subject("submission",s.work_id,c.id)],
            capture(basis(impact(s,accepted(),overlay(accepted(),s),live_graph()),live_graph()),
                    live_graph(),accepted()),e.findings)
    reconcile_pass(c,ids,False)
    return s.verdict
```

**Generation.** Each task uses an engine-built snapshot. Import drafts are ordered by tier then parent before child. The engine binds earlier draft refs within the scan alongside current inputs. The first line's seed enters intent tasks even for empty roots. Model failure or invalid output retains the attempt and scan with zero written revisions.

```pseudo
def generation_basis(task,t,roots,g,a):
    for k in roots:
        g[k.id] = revision_view(k)
    ids = ids_of(roots)
    if task != "handoff" and t != "intent":
        ids |= {p.id for p in g.values() if p.kind == "constraint"
                or (t == "system" and (p.kind == "product_constraint"
                    or (p.kind == "system_requirement" and system_subject(p))))}
    return slice(ids,g,a)

def generate(task,t,roots,answer_ids=[],paths=[]):
    c = open_change(entry_tier=None if task in ("handoff","import") else t)
    g,a = live_graph(),accepted()
    ids = ids_of(roots)
    require(len(ids) == len(roots) and all(lookup(k) in active() for k in roots))
    b = generation_basis(task,t,roots,g.copy(),a)
    if task in ("derive","handoff"):
        require(roots and all(lookup(k) == current(k.id) for k in roots))
    if task == "handoff":
        require(ids <= g.keys())
    seed_data = lines()[0].seed if t == "intent" or task == "import" else None
    z = draft(task,t,roots,b,seed_data,paths)
    u = generation(task,t,roots,b,[],z.model,z.family,"failed",z.reason,None,z.summary)
    c.generations.append(u)
    if z.ok and task == "handoff" and known(z):
        w = fresh_work_id()
        h = handoff(c.schema,w,roots,b,touched_signatures(a,b),z.goal,z.reasons,
                    sorted(criteria(b)),sorted(scope_paths(b)),z.invariants)
        append_work(h)
        u.work_id,u.outcome = w,"ok"
        match_answers(c,answer_ids,h)
    elif task != "handoff" and z.ok and admissible(u,z,g):
        origin = {"derive":"downward","repair":"agent","round":"agent"}.get(task,task)
        for i in z.items:
            sources = inputs_for(u,i)
            x = create(i,origin,model_ref(z.model,z.family),sources,z.evidence.get(i.id))
            u.outputs.append(ref(x))
            if origin == "downward":
                x.approved_by = current(roots[0].id).approved_by
        u.outcome = "ok"
        match_answers(c,answer_ids,u)
    reconcile_pass(c,ids | ids_of(u.outputs),False)
    return u

def inputs_for(u,i):
    internal = [k for k in u.outputs if k.id in i.derives_from] if u.task == "import" else []
    return sorted(u.inputs.items + internal)

def admissible(u,z,g):
    if not known(z) or (z.items and u.task != "derive" and not nonblank(z.reason)):
        return False
    if not unique([i.id for i in z.items]):
        return False
    seen = ids_of(u.inputs.items)
    if u.task == "import" and (not z.summary or z.summary.candidates != len(z.items)
                               or set(i.id for i in z.items) & seen):
        return False
    for i in z.items:
        if u.task == "import":
            if not z.evidence.get(i.id) or not set(i.derives_from) <= seen:
                return False
            seen.add(i.id)
        elif tier(i.id) != u.tier:
            return False
        if u.task not in ("import","derive") and not set(i.derives_from) <= seen:
            return False
        if u.task == "derive":
            trigger = u.roots[0].id
            related = set(i.derives_from)
            if i.id in g:
                related |= set(g[i.id].derives_from)
            if trigger not in related or not set(relatives(i)) <= seen:
                return False
    return True
```

**Requests.** A request is keyed by kind, exact subjects, basis and detail. A revision request targets one exact ref. Submission retries cite the evaluated CHG line, even for refused work IDs. A response uses the requested kind and proves the requested result on the applicable inputs. A failed match leaves the claim unapplied. Renewal uses current inputs.

```pseudo
def outstanding():
    answered = {a.id for a in history("answers")}
    return [q for q in history("requests") if q.id not in answered and applies(q)]

def applies(q):
    u = q.subjects[0]
    if u.type == "submission":
        g = live_graph()
        ids = ids_of(q.basis.items)
        return ids <= g.keys() and same(q.basis,capture(basis(ids,g),g,accepted()))
    if u.type != "item":
        return q.detail in structural(live_graph(),accepted())
    x = lookup(item_rev(u.ref,u.revision))
    if x not in active() or not same(q.basis,context(x)):
        return False
    if q.kind == "review":
        return latest_review(x) is None
    if isinstance(q.detail,finding):
        return q.detail in findings_about(x)
    return True

def requests_for(x):
    return [q for q in outstanding() if subject("item",x.id,x.revision) in q.subjects]

def ask(c,k,subjects,b,detail):
    for q in outstanding():
        if (q.kind,q.subjects,q.basis,q.detail) == (k,subjects,b,detail):
            return
    q = request(new_id("REQ"),k,subjects,b,detail)
    c.requests.append(q)
    send(q)

def need(c,x,k,detail):
    ask(c,k,[subject("item",x.id,x.revision)],context(x),detail)

def matches(q,v):
    u = q.subjects[0]
    if u.type == "submission":
        old = work()[u.revision]
        if q.kind == "handoff":
            h = handoff_for(old.work_id)
            return (isinstance(v,handoff) and v.work_id != old.work_id
                    and h and ids_of(h.governing) <= ids_of(v.governing)
                    and ids_of(q.basis.items) <= ids_of(v.slice.items)
                    and slice_current(v,live_graph(),accepted()))
        return (isinstance(v,submission) and v.verdict == "accept" and v.hotfix
                and v.work_id != old.work_id and {p.ref for p in old.artifacts}
                <= {p.ref for p in v.artifacts} and ids_of(q.basis.items) <= ids_of(v.basis.items))
    if u.type != "item":
        return (isinstance(v,submission) and v.verdict == "accept"
                and q.detail not in structural(live_graph(),overlay(accepted(),v)))
    t = item_rev(u.ref,u.revision)
    if q.kind == "review":
        return isinstance(v,review) and v.target == t and valid_review(v,state(t))
    if q.kind in ("code","evidence"):
        return (isinstance(v,submission) and v.verdict == "accept" and t in v.basis.items
                and (q.kind != "code" or (changed_paths(v,accepted())
                    & paths_for(overlay(accepted(),v),{t.id},live_graph())))
                and (not is_ears(revision_view(t)) or covered(revision_view(t),v.tests)))
    if not isinstance(v,generation) or v.outcome != "ok" or t not in v.roots:
        return False
    if q.kind == "derive":
        children_due = {i.id for i in children(revision_view(t),live_graph()) if tier(i.id) == q.detail}
        return (v.task == "derive" and v.roots[0] == t and v.tier == q.detail
                and bool(v.outputs) and children_due <= ids_of(v.outputs))
    if q.kind == "repair":
        return v.task in ("repair","round") and any(
            o.id == t.id and not guards(state(o)) for o in v.outputs)
    return v.task == "derive" and any(t.id in revision_view(o).derives_from
        and revision_view(o).kind in q.detail.detail[1] and not guards(state(o)) for o in v.outputs)

def match_answers(c,ids,v):
    qs = [q for q in outstanding() if q.id in ids]
    if unique(ids) and len(qs) == len(ids) and all(matches(q,v) for q in qs):
        c.answers.extend(answer(q.id,key(v)) for q in qs)
        return True
    return False
```

## I9. Decisions and reconciliation

**Approval.** Import order follows I2, with domain and UX peers. An earlier unresolved candidate in the same scan holds the next tier. An imported child requires the intended current parents, allowing editorial succession.

```pseudo
def direct(x):
    d = decision_for(x)
    return bool(d and d.action == "accept" and ref(x) in d.targets)

def lineage(x):
    u = generation_of(x)
    return (u is not None and u.outcome == "ok" and x.sources == inputs_for(u,revision_view(x))
            and x.author == model_ref(u.model,u.family)
            and set(u.roots) <= set(x.sources))

def import_ready(x):
    u = generation_of(x)
    rank = dict(intent=0,prd=1,usm=2,domain=3,ux=3,system=4)
    if any(state(k).lifecycle == "pending" and rank[tier(k.id)] < rank[tier(x.id)]
           for k in u.outputs):
        return False
    intended = {k.id:k for k in x.sources + u.outputs}
    for p in revision_view(x).derives_from:
        if p not in intended or not current(p) or not equivalent(intended[p],ref(current(p))):
            return False
    return True

def cascade(x):
    if x.origin != "downward" or (x.first_generation and human_owned(tier(x.id))):
        return False
    if not lineage(x) or len(pending(x.id)) != 1:
        return False
    u = generation_of(x)
    if any(not current(k.id) or not equivalent(k,ref(current(k.id))) for k in u.roots):
        return False
    roots = [ref(current(k.id)) for k in u.roots]
    b = generation_basis(u.task,u.tier,roots,live_graph(),accepted())
    return state(u.roots[0]).approved_by == x.approved_by and same(u.inputs,b)

def deferred(x):
    ds = [d for d in history("decisions") if ref(x) in d.targets]
    return bool(ds and ds[-1].action == "defer")

def holds(x):
    reasons = list(guards(x))
    if deferred(x):
        reasons.append("deferred")
    if x.origin != "human":
        if not known(x.author) or not lineage(x):
            reasons.append("replace with attributed generation")
        elif x.origin == "import" and not import_ready(x):
            reasons.append("resolve earlier tiers or replace from current parents")
        if tier(x.id) == "system":
            r = latest_review(x)
            if not r:
                reasons.append("independent design review")
            elif x.origin == "downward" and not (r.agrees and nonblank(r.note)):
                reasons.append("reject or replace by human edit or reviewed alternative")
            elif x.origin != "downward" and (not lineage(x) or not nonblank(generation_of(x).reason)):
                reasons.append("replace with justified proposal")
    return reasons

def approved(x):
    d = decision_for(x)
    if x.lifecycle != "pending" or not d or d.action != "accept" or holds(x):
        return False
    if direct(x):
        return True
    r = latest_review(x)
    return bool(cascade(x) and r and r.agrees and not current_failure(x))

def promote(x,c):
    old = current(x.id)
    if old:
        set_lifecycle(old,"superseded")
    set_lifecycle(x,"current")
    c.promoted.append(ref(x))
    for p in pending(x.id):
        set_lifecycle(p,"retired")
    if tier(x.id) == "system" and x.origin != "human":
        append_adr(x,latest_review(x).note if x.origin == "downward" else generation_of(x).reason)

def digest(since_change_id):
    return [k for c in lines() if not since_change_id or int(c.id[4:]) > int(since_change_id[4:])
            for k in c.promoted if not direct(state(k))]
```

**Attention.** Entries target one revision apiece. A decision can cover several. Only a validated current dispute decision records a review citation.

```pseudo
def replacing(x):
    return any(d.action == "reject" and d.cites and ref(x) in d.targets
               for d in history("decisions"))

def disputed(x):
    r = latest_review(x)
    return replacing(x) or bool(r and not r.agrees and not any(
        d.action == "accept" and d.cites == key(r) and ref(x) in d.targets
        for d in history("decisions")))

def entry_open(q):
    if any(d.entry_id == q.id and d.action != "defer" for d in history("decisions")):
        return False
    if q.type == "report":
        return True
    x = state(q.targets[0])
    if x not in active():
        return False
    if q.type == "deferral":
        return deferred(x) and x.lifecycle == "pending"
    if q.type == "dispute":
        return disputed(x) and not replacing(x)
    if x.lifecycle != "pending" or deferred(x):
        return False
    if q.type == "held":
        return direct(x) and bool(holds(x))
    return not direct(x) and (q.type == "proposal" or not cascade(x) or current_failure(x) or bool(guards(x)))

def raise_entry(c,k,x,reason,refs=[]):
    ts = [ref(x)] if x else []
    q = next((e for e in entries() if e.type == k and e.targets == ts and entry_open(e)
              and (ts or (refs == e.refs and reason in e.reasons))),None)
    if not q:
        options = ["reject","defer"] if k == "held" else ["accept","reject","defer"]
        q = attention_entry(new_id("ATT"),k,ts,refs,[],options)
    if reason not in q.reasons:
        q.reasons.append(reason)
    put(c,q)

def waiting(x):
    return any(ref(x) in q.targets and entry_open(q) for q in entries())

def valid(d):
    if not nonblank(d.by) or not nonblank(d.reason) or d.targets is None:
        return False
    q = entry(d.entry_id)
    if d.entry_id and (not q or not entry_open(q) or d.action not in q.options):
        return False
    if not d.targets:
        return bool(q and q.type == "report" and not d.redirect)
    if d.action == "reject" and (not d.redirect or not set(d.redirect) <= known_ids()):
        return False
    for k in d.targets:
        x = lookup(k)
        if x not in active():
            return False
        if x.lifecycle == "current" and not (q and q.type == "dispute" and disputed(x)):
            return False
    return d.action in ("accept","reject","defer")

def decide(c,ds):
    for d in ds:
        d.targets,d.cites = resolve(d),None
    if (not all(valid(d) for d in ds)
            or not unique([k for d in ds for k in d.targets])
            or not unique([d.entry_id for d in ds if d.entry_id])
            or not unique([k.id for d in ds if d.action == "accept" for k in d.targets])):
        refuse(ds)
        return set()
    ids = set()
    for d in ds:
        d.id = new_id("DEC")
        if d.action == "reject":
            ids.update(d.redirect)
        for k in d.targets:
            x = state(k)
            ids.add(x.id)
            if d.action == "defer":
                raise_entry(c,"deferral" if x.lifecycle == "pending" else "dispute",x,d.reason)
            elif x.lifecycle == "current":
                d.cites = key(latest_review(x))
            elif d.action == "reject":
                set_lifecycle(x,"retired")
            else:
                x.approved_by = d.id
    c.decisions.extend(ds)
    return ids
```

**Pass boundary.** Edits and reviews precede decision validation. Every expansion and predicate sees the same pre-batch snapshot. A pass has a fixed population after intake. Rounds produce judgments or ask for a later alternative. An unresolved dispute escalates in this pass even when an alternative is requested. Its open entry prevents another round budget. Alternatives are proposals for the human.

```pseudo
def reconcile(ids,t,mode,replies,reports,ds):
    c = open_change(entry_tier=t,mode=mode)
    if mode is not None:
        require(mode in MODES)
        config.mode = mode
        ids.update(x.id for x in active() if x.lifecycle == "pending")
    for old,i in edits():
        if old:
            set_lifecycle(old,"retired")
        if i:
            create(i,"human",None,[],None)
    for r,answers in replies:
        x = lookup(r.target)
        if x and valid_review(r,x) and match_answers(c,answers,r):
            c.reviews.append(r)
            ids.add(x.id)
    for p in reports:
        ids.update(p.refs)
        raise_entry(c,"report",None,p.reason,p.refs)
    ids.update(decide(c,ds))
    reconcile_pass(c,ids,True)

def settle(x,c):
    if (not disputed(x) or replacing(x) or deferred(x)
            or any(q.type == "dispute" and ref(x) in q.targets and entry_open(q)
                   for q in entries())):
        return
    u = generation_of(x)
    if u and u.task == "round":
        raise_entry(c,"dispute",x,latest_review(x).note)
        return
    for n in range(config.max_rounds):
        c.rounds = max(c.rounds or 0,n+1)
        r = round_reply(x,context(x))
        if not isinstance(r,review) or not valid_review(r,x):
            if r == "alternative":
                need(c,x,"repair","reviewed alternative")
            break
        c.reviews.append(r)
        if not disputed(x):
            return
    raise_entry(c,"dispute",x,latest_review(x).note)

def continue_work(c,x,fs):
    if disputed(x) and not replacing(x):
        raise_entry(c,"dispute",x,latest_review(x).note)
    r = latest_review(x)
    if not r:
        need(c,x,"review","independent judgment")
    if x.lifecycle == "pending":
        if deferred(x):
            raise_entry(c,"deferral",x,"await decision")
        elif direct(x) and holds(x):
            raise_entry(c,"held",x,holds(x))
        elif not direct(x) and (not cascade(x) or current_failure(x) or guards(x)):
            k = "proposal" if x.origin in ("import","upward","agent") else "approval"
            raise_entry(c,k,x,fs or "direct decision")
        return
    if replacing(x):
        need(c,x,"repair","replacement")
    for f in fs:
        if f.disposition == "block":
            need(c,x,"repair",f)
        elif f.detail == "tests":
            need(c,x,"evidence",f)
        else:
            need(c,x,"realization",f)
    if r and (current_failure(x) or any(d.cites == key(r) and d.action == "accept"
                                       for d in c.decisions)):
        need(c,x,"code",key(r))

def reconcile_pass(c,ids,allow_promotion):
    for k,paths in unsubmitted():
        raise_entry(c,"report",None,paths,[k])
    ids.update(x.id for x in changed_states())
    for p in records():
        if p.id not in history("records"):
            ids.update(p.about)
            ids.update(k for old in records() if old.id in p.supersedes for k in old.about)
            c.records.append(p.id)
    ids = walk(ids)
    pool = [x for x in active() if x.id in ids]
    for x in pool:
        if x.lifecycle == "pending" and not direct(x) and x.origin in ("upward","agent","import"):
            if not any(q.type == "proposal" and ref(x) in q.targets for q in entries()):
                raise_entry(c,"proposal",x,generation_of(x).reason)
    if allow_promotion:
        for x in pool:
            settle(x,c)
        for _ in range(sum(x.lifecycle == "pending" for x in pool)):
            ready = [x for x in pool if approved(x)]
            if not ready:
                break
            promote(min(ready,key=ref),c)         # recompute guards on the new graph
    c.records.extend(p.id for p in records() if p.id not in history("records"))
    for k in c.promoted:
        if not editorial(state(k)):
            for t in TIERS.values():
                if any(tier(i.id) == t and k.id in i.derives_from for i in live_graph().values()):
                    need(c,state(k),"derive",t)
    ids = walk(ids | {x.id for x in changed_states()})
    affected = [x for x in active() if x.id in ids]
    final = inspect_graph()
    c.checks.append(final)
    for f in final.findings:
        if f.disposition == "block" and not any(u.type == "item" for u in f.subjects):
            ask(c,"repair",f.subjects,snapshot([],[],[]),f)
    for x in affected:
        if x.lifecycle == "pending":
            c.checks.append(inspect_graph(x))
        continue_work(c,x,findings_about(x))
    for q in entries():
        if entry_open(q) and ids.intersection(ids_of(q.targets) | set(q.refs)):
            put(c,q)
    for x in affected:
        x.status = status(x,findings_about(x))
    c.items = affected + [x for x in changed_states() if x not in active()]
    c.roots = source_roots(c)
    require(all(x.status == "ok" or waiting(x) or requests_for(x) for x in affected))
    commit(c)
```
