# VibeLoom implementation (v04)

The engine realizes [the methodology](vibeloom-methodology.md) in Python-like `pseudo` with I3 constructors, I5 primitives and `{snake_case}` placeholders.

## I1. Interface

Local CLI and library calls exchange JSON. The `in` port carries submissions, request responses, problem reports and aliases. The `out` port carries handoffs, requests, findings, verdicts and minted IDs.

**Reported evidence.** The M7 reports arrive as the fields of the I3 `submission`. The engine checks their consistency after delivery.

**Context boundary.** Every agent call receives one pack (I6), which holds all it reads of the method, the contract and the system design. Code is read in place, from the paths the task names: a handoff's write scope, the code paths of a review's snapshot, and an import's code and evidence paths. Provenance is read in place too: the paths and URLs on the pack's items and, for intent work and imports, the seed. The M6 review walk runs outside any task: its agent reads the `attention` projection with `method_text("walk",[])` and records each human answer as an I3 decision.

| Operation | Input | Result |
|---|---|---|
| `init` | Unconfigured project, optional I3 settings and `seed` | Empty tiers and stores, config, first change with settings and seed |
| `import` | Code and evidence paths | Scan summary and attributed pending candidates via I8 |
| `generate` | Task, target tier, exact root refs, optional request ID | Generation line including failures, revisions or a handoff |
| `check` | Item IDs or submission | Read-only findings and status per revision, or recorded evaluation and verdict (I8) |
| `reconcile` | Changed IDs, entry tier, optional mode, reviews, reports and decisions | One pass including item-file edits, with any refusals (I9) |
| `query` | `attention` with optional `{since_change_id}`, `status` by IDs, tier or component, or `import` by change ID | Read-only projections below |

| Projection | Content |
|---|---|
| `attention` | Open entries with deferrals and review cuts for targets and refs (basis, findings, reviews, runs, import evidence and impact). Rank by decreasing count of IDs reached by `walk`, then tier and ID. Include pending and held revisions and `digest` |
| `status` | Mode, counts of components, distinct deciders and disputes, status and findings per revision, record findings, unsubmitted paths and `recommend_next`. Component scope uses its slice |
| `import` | Scan summary, outcome, outputs with evidence and counts by confidence |

## I2. Identifiers, tiers and kinds

Permanent IDs use a prefix, a hyphen and the next unused number for that prefix in at least three ASCII digits.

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

Code uses `code`. `item.kind` is the M3 name in lower snake case, e.g. `functional_requirement`. Its tier matches the ID prefix.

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

def human_owned(t):
    return t in MODES[config.mode]

def is_ears(i):
    return i.kind in EARS_KINDS
```

## I3. Records

Shapes are validated before dispatch. `?` marks optional fields (default None), `[]` arrays. Optional arrays default to empty unless tested against `None`. Ref sets sort uniquely by (ID, revision). Task roots are the M2 governing items and keep order, trigger first. A `basis` field holds the snapshot its record was made on. SHA-256 covers RFC 8785 canonical JSON or raw artifact bytes.

```text
config(schema, mode="pm", max_rounds=3, families[]=[], runners[]: runner(id,family,scope)=[])
store(schema, revisions[]: revision(item, state: item_state))
item(id, aliases[], kind, title?, text, derives_from[], provenance[]?, container_layer?, owns[]?,
     depends_on[]?, constraint_type?, departs_from[]?, separates[]?, untestable_reason?, removed?)
item_rev(id, revision)
item_state(id, revision, digest, lifecycle, base?, origin, sources?: snapshot,
           first_generation, status, rounds=0, round_start?, author?: model_ref(model,family), approved_by?,
           imported?: import_evidence(confidence,evidence_refs[],uncertainty[]))
decision_record(id, about[], supersedes[], decision_id?, justifies?: item_rev, text)
```

| Fields | Invariant |
|---|---|
| `schema` | Semantic version on config, store and each JSONL line. Minor additions are optional. Readers ignore unknown fields within the current major and refuse other majors with file and version |
| Settings | `mode` in `MODES`, positive integer `max_rounds`, distinct model families and unique runner IDs. Model and family names compare as exact strings. Runner family is `tests`, `typecheck`, `lint`, `static_analysis`, `security` or `smoke`, scope `workspace` or a component ID. Init settings stay fixed except logged mode changes |
| Identity | Immutable item version per change, aliases included. `item_rev` pairs ID with next unused positive revision. `digest` covers the whole item. `base` is the current number at creation or null |
| Lifecycle | `pending`, `current`, `superseded`, `retired` (M2). Held is derived. Initial status `unverified`. `removed` marks a removal |
| `item_state.rounds` | Dissent rounds plus gap responses (integer 0 to `max_rounds`). `round_start` keys the review that began the count |
| Attribution | `origin` is `human`, `downward`, `upward`, `agent` or `import`. All but humans have author and generation. `sources` is the snapshot of the basis of the items the revision relates to, apart from those its generation also writes (I8 `revision_basis`), absent for humans. `approved_by` names a DEC. `imported` applies only to imports, confidence in [0,1] |
| Item data | External IDs in `aliases`, display `title`, provenance paths or URLs. M3 fixes tier, form, parent kinds and counts. Relation lists are distinct IDs except `owns` (path prefixes). A supplied `untestable_reason` is nonblank and specific to EARS |
| Kind fields | Intent constraints require `constraint_type` of `limit`, `default` or `mandate`. `container_layer` is an M3 container layer, required on containers and optional on product constraints. A component requires `owns` and `depends_on`, possibly empty. Infrastructure containers may have `depends_on`. Trust boundaries require nonempty `separates`. `departs_from` names defaults |
| Decision records | Accepted until superseded by a later record. `about` names items, possibly empty. `decision_id` links a human rationale, `justifies` links a design justification to the promoted revision |

```text
change(id, schema, at, continues[], entry_tier?, settings?: config, mode?, seed?: seed(text,paths[]),
       work_id?, items[]: item_state, promoted[]: item_rev, records[], generations[]: generation,
       checks[]: evaluation(scope, inputs[]: item_rev, checks[], findings[]: finding),
       reviews[]: review(target: item_rev, basis: snapshot, model,family,agrees,same_meaning?,note?,gap?),
       decisions[]: decision(id,by,action,targets[]: item_rev,entry_id?,redirect[]?,reason,cites?),
       attention[]: attention_entry(id,type,targets[]: item_rev,refs[],reasons[]: str,options[]),
       requests[]: request(id,kind,subjects[]: subject,basis: snapshot,detail),
       answers[]: answer(id,result), rounds?, cost?: cost(tokens_in,tokens_out,wall_ms))
snapshot(items[]: item_rev, records[], code[])
pack(task, tiers[], roots[]: item_rev, common[]: item_rev, near[]: item_rev, records[],
     signatures[]: sig, bases[]: item_rev, targets[]: item_rev, review?)
generation(task,tier,roots[]: item_rev,inputs: snapshot,outputs[]: item_rev,model,family,
           outcome,reason?,work_id?,summary?: scan(files[],languages[],tests[],candidates))
finding(check,subjects[]: subject(type,ref,revision?),disposition,detail)
problem_report(reason: str,refs[])
draft_result(ok,model,family,items[],evidence,reason?,summary?,goal?,reasons[]?,invariants[]?)
code_snapshot(artifacts[],tests[],declared[],links[]: link(source,path,position,target,allowed))
```

| Fields | Invariant |
|---|---|
| `change` | One line per M2 pass. `continues` holds the CHG IDs of the lines that began the M2 changes it continues, from `continued` |
| `entry_tier`, `work_id` | I2 tier (`code` only for submissions), omitted for handoffs and multi-tier imports. Work IDs identify tasks |
| `items`, `promoted`, `records` | Final states of touched refs, ordered promotions and new record IDs including appended ADRs. New refs start pending even if retired this pass |
| `checks` | Graph or projection with realization IDs, or submission. Exact inputs, checks and findings. The line fixes code and record horizons |
| `reviews` | Independent M4 judgment. `gap` is a nonblank string naming unmet obligations, separate from `agrees`. Nonblank note for dissent or design. Boolean `same_meaning` iff a base exists. Key `{change_id}/reviews/{index}` |
| `decisions` | Human, `accept`, `reject` or `defer`, expanded refs, optional ATT ID, redirect item IDs and reason. Redirected items are revisited. A decision on a report names no target and redirects nothing. On revisions a reject always redirects, a deferral may, and an accept redirects only through a dispute entry, where redirecting to its own target requests that target's code repair once it is current and has code. `cites` is the review key a dispute or gap decision rules on, pending or current |
| `attention` | `proposal`, `approval`, `held`, `dispute`, `gap`, `deferral` or `report`. One target except reports citing IDs in `refs`. Latest row per ATT ID holds options and accumulated reasons (review keys for disputes and gaps) |
| `requests`, `answers` | REQ IDs link subjects, basis and required result to validated answers (row or submission locator). `kind` is `review`, `derive`, `realization`, `repair`, `code`, `evidence` or `handoff`, and `matches` (I8) fixes what answers each. An `evidence` request on a rejected hot-fix asks for its replacement. `change.rounds` is the highest count reached this pass. `cost` totals model work |
| `pack` | The M2 pack, by the fields in the table below. Refs in ID order, except `roots`, which keep the task's order. I4 fixes the rendering |
| `generations` | One per `derive`, `agent`, `upward`, `repair`, `round`, `import` or `handoff` attempt, `ok` or `failed`. `inputs` is the M2 slice. Scan lists inspected files, languages, indexed tests and candidate count including zero |
| `draft_result` | The result of a generation: whole I3 items with distinct IDs, at the task's tier or at any tier for an import, related as M2 Generation allows. A derived item names the first root among its parents or revises one of that root's children. Every task but `derive` gives a nonblank `reason` with its items. An import gives `evidence`, a map from each candidate ID to its `import_evidence`, and the scan `summary`. A handoff gives a nonblank `goal`, nonempty `reasons` and `invariants` of nonblank strings, and no items |
| `problem_report` | A nonblank reason and the IDs of the items it concerns, possibly none |
| `snapshot` | Item refs in ID order, the IDs of the accepted decision records about them and the I5 `fingerprints` of their code |

| `pack` field | Holds |
|---|---|
| `task`, `tiers` | The task and its tier, or every tier for an import |
| `common` | M2 common items, as live revisions |
| `roots`, `targets`, `bases`, `review` | M2 targets: the governing items in their order, every target item, the bases that part names and, for a `round`, the key of the review it answers |
| `near` | M2 near items that are in neither `common` nor `targets` |
| `records`, `signatures` | M2 decision records by ID, and M2 signatures as declarations |

| Subject conversion | Type and key |
|---|---|
| Every subject | `revision` holds an item's revision or a submission's evaluating CHG ID and is absent for every other type. `ref` holds the key: the other parts listed for the type, as one string joined by `#` in the order listed, with the empty string for an absent part (a deleted artifact's hash, a code reference's missing target). A key compares as one whole string |
| Revision view, state or ref | `item`, ID and revision |
| Artifact, signature, test, runner | `artifact` with path and hash, `signature` with qualified path, `test` or `runner` with ID |
| Submission, test outcome, runner outcome | `submission` with work ID and evaluating CHG ID, adding `test` or `runner` for an outcome. Submission subjects resolve within the evaluating CHG line, array position in detail distinguishes duplicates |
| Decision record, plan entry | `record` with ID, `plan_entry` with path and position |
| Code reference | `relation` with source path, position, relation kind and target, for incoming and retained links alike |

```text
handoff(schema, work_id, governing[]: item_rev, slice: snapshot, pack: pack, signatures[]: sig,
        goal,reasons[],criteria[],write_scope[],invariants[])
submission(schema,work_id,hotfix,change_id?,answers[],input_revisions[]: item_rev,
           artifacts[]: artifact(ref,rev,role,model?,family?),
           declared[]?: sig(path,artifact,sig,realizes[]),
           extracted[]: extracted_sig(path,artifact,sig),
           tests[]: test(id,artifact,exercises[],tags[]),
           runs[]?: run_outcome(test_id,outcome,runner,inputs),
           runner_outcomes[]?: runner_outcome(runner,outcome,inputs),ci_evidence?,
           basis?: snapshot, valid_runs[]?, verdict?)
```

| Fields | Invariant |
|---|---|
| Handoff | Immutable snapshot under a fresh task ID. `slice` decides currency, `pack` is what the developer reads. Criteria are item IDs, signatures the touched declaration, scope the permitted prefixes, invariants the M4 obligations |
| Submission | `answers` lists claimed REQ IDs. Engine sets `change_id`, `basis`, `valid_runs` and `verdict` (null awaits evidence). Raw declarations and outcomes remain intact |
| Artifacts | One row per changed or relied-on path. Role `code`, `test` or `plan`. `rev` is content hash or null for deletion. A move includes both paths. Paths are canonical project-relative paths resolved through symlinks within the root. Prefix comparisons use whole path segments |
| Plan | Nonempty Markdown ordered list of work entries. Whole-word item IDs are citations |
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

**Item files.** Each item opens with `## {id}` and an optional ` — {title}`, followed by a fenced `yaml` block that holds `kind`, `derives_from` (ID list, default `[]`), `aliases` (default `[]`) and the optional fields of `item`. The next paragraph supplies `item.text`. Item state lives only in `items.json`. The engine writes a section with the `yaml` keys in I3 field order, fields at their defaults omitted unless the item's kind requires them, one blank line between blocks, and reads any key order.

**Decision records.** Humans append directly and agents through `generate`. Each record opens with `## {id}` (`PDR` for contract tiers and for a record about no item, `ADR` for design). Fenced `yaml` holds `about` (item IDs), optional `supersedes` (earlier record IDs, default `[]`), and optional `decision_id` and `justifies` (`{id}@{revision}`). Free prose gives context, decision and consequences. A human reason may seed a PDR. Corrections append superseding records.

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
   all fields: standalone word "shall", whitespace other than the ASCII space
   phrase: comma, terminal period, or period, "!" or "?" followed by SP
   entity: comma, period, semicolon, "!", "?", or initial standalone word
           Where, While, When, If, then or the
   response: terminal period, or period, "!" or "?" followed by SP
   The optional article takes precedence whenever present. *)
```

**Packs.** A pack renders as one Markdown document with the top-level sections `# Method`, `# Common`, `# Task`, `# Near`, `# Decisions`, `# Signatures`, `# Bases` and `# Targets`, in that order, each present even when empty. `# Method` holds `method_text(task,tiers)`. `# Task` is a fenced `yaml` block holding `task`, `tiers` and `roots`, the roots as `{id}@{revision}` in their order, and for a `round` also `review` (the key of the review it answers), `note` and, when that review names a gap, `gap`. Items appear as item-file sections in ID order, each with its `revision` added to the `yaml` block, decision records in file order and signatures as declarations in path order. `# Method` is byte-identical for every pack with the same task and tiers, and `# Common` for every pack of one tier while its items stay unchanged.

**Test tags.** `test.tags[]` includes every whole `ears:{id}` (verifies) and `negative:{id}` (triggers the unwanted condition and checks the response) token in attributes, runner tags and immediately preceding comments. A token is whole when no letter, digit, `_` or `-` adjoins it. IDs are case-sensitive.

## I5. Primitives

`x` may denote a ref, state or revision view sharing `(id, revision)`. Graphs map IDs to views. Snapshots of code hold live data. Views track staged lifecycle updates. Inputs are finite. Records compare by value, sets serialize in canonical key order. Standard operations have their usual meanings.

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
| `commit(c)` | Set `c.cost` to the model work of the pass, append the line and atomically publish I4 writes |
| `lines()`, `history(field)` | Ordered lines through the horizon including staged prefix, or concatenated named arrays |
| `key(r)`, `review_at(k)` | Locator of the row instance, including staged rows, or review at that key |
| `generation_of(x)` | Sole logged generation with `ref(x)` in outputs, or None |
| `continued(c)` | Union of `continues` from the lines of answered requests, returned handoffs, prior attempts continued with evidence, decided entries, decision and review targets and derivation triggers. Add this CHG ID for independent inputs (including edits and reports) or an empty union. Incidental traversal adds nothing |
| `decision_for(x)` | Decision with ID `x.approved_by` or None |
| `entries()`, `entry(id)` | Copies of latest rows by ATT ID, or one copy or None |
| `put(c,q)` | Upsert attention entry `q` by ID on `c` |
| `resolve(d)` | Pure expansion of open entry targets or supplied targets. Bare item IDs resolve to their sole human edit. Unknown, closed, ambiguous or conflicting inputs yield None |
| `refuse(ds)` | Return batch unapplied |
| `unsubmitted()` | Pairs of component ID and owned paths whose working bytes or presence differ from accepted code |

| Graph primitive | Definition |
|---|---|
| `closure(ids,edges)` | Reachable IDs including seeds. Pop each unvisited ID once and enqueue its neighbours from `edges(id)` |
| `projections()` | Live graphs at pass entry and now, each with its variants projecting one pending revision at that horizon |
| `fields(i)` | Item fields except title, text and aliases |
| `container_layer(i,g)` | Container layer, inherited through the sole container parent for components, else None |
| `parsed(i)`, `system_subject(i)`, `unwanted(i)` | Whole I4 parse succeeds, parsed subject equals “the system” ignoring case, or parse includes `unwanted_tail`. The latter predicates are false on parse failure |
| `valid_shape(i,g)` | I2 identity and file tier for sections, unique entity, closed kind and I3 field constraints, including valid prefixes. Parent IDs partition exactly into M3 permitted sets with required counts |
| `parts(i)` | Required alternative kind sets in M3 realized-by order, tests and plan citations excluded. Infrastructure containers yield an empty list |
| `inside(p,paths)` | Canonical path `p` equals or descends from a prefix in `paths` |
| `citations(e)` | All contract citation tokens in entry `e` under I3 |
| `names(f,x)` | Finding `f` includes the exact item subject of `x` |
| `emit(check,disposition,detail,*xs)` | Accumulate a finding with I3 subject conversions and a distinct detail per fault and offending edge or position in the innermost evaluation |
| `result()` | Close that evaluation and return its distinct findings |

| Work primitive | Definition |
|---|---|
| `accepted()` | Code snapshot from folding only accepted submissions in line order over empty code via `overlay` |
| `overlay(a,s)` | Overlay artifact updates and deletions by path on snapshot `a`, replacing tests and assertions for supplied paths. Declarations use `merge(s,a,g)` at the submission horizon. Ambiguous rows supply zero evidence |
| `links(a)` | Test tags, signature targets and assertion IDs (a missing assertion ID yields a null target) in snapshot `a`. Each link gives `source` (test, signature or assertion), artifact path, position, `target` and `allowed` kinds (EARS except `REALIZABLE` for signatures) |
| `paths_for(a,ids,g)` | Set of code and test paths owned or directly linked to the IDs, tests exercising them and code exercised by those tests |
| `fingerprints(a,paths)` | Sorted path, artifact hash, role, authorship and relation data including tests, assertions and declarations for those paths |
| `plan(a)` | Ordered entries if snapshot `a` has exactly one live plan in I3 format, else `[]` |
| `tags(t,k)` | Set of IDs of complete I4 tokens of kind `k` on test `t` |
| `live_artifact(s,p)` | Unique live row of submission `s` for path `p`, else None |
| `bound_path(p)` | Path in the I7 binding |
| `extract(a)` | Complete unambiguous I7 extraction on code snapshot `a`, or None for unsupported or ambiguous syntax |
| `normalized(xs)` | Map from signature path to defining artifact and normalized signature per I7 |
| `handoff_for(w)`, `attempts(w)` | Handoff by work ID or None, submissions under that ID in line order |
| `fresh_work_id()`, `append_work(w)` | Allocate ID unused across work files, or stage a handoff or submission in its I4 file |
| `work()` | Submission history through the horizon, indexed by CHG ID in line order |
| `method_text(task,tiers)` | The M2 method part of a pack for one task and its tiers, holding exactly the I6 content and identical on every call |
| `draft(task,tier,roots,p,seed,paths)` | One bounded attempt in a fresh context on pack `p`, returning I3 `draft_result`. Import scans supplied code and evidence paths, retaining the summary even for zero candidates. Failure, timeout or a result that is not an I3 `draft_result` sets `ok` false |
| `round_reply(x,b)` | One bounded author and reviewer exchange on `x` and snapshot `b`, each side in a fresh context, the author on the `round` pack of `x` and the reviewer on `review_pack(x)` (I6), yielding a review, a request for an alternative or timeout |
| `send(q)` | Stage open requests on commit. A review request goes with `review_pack` of its subject (I6). Work and code-link repairs use `out`, record and item repairs use generation, judgments use independent review. Gap requests carry the keyed review and its latest gap redirect |

## I6. Basis, packs, evidence and status

**Horizon.** Nested lookups share one log prefix, including initial settings, mode updates, records, promotions, lifecycle, accepted code and evidence. Review citations use the pre-decision prefix. Promotion freezes the editorial comparison.

```pseudo
def editorial(x):
    if x.base is None:
        return False
    old = item_rev(x.id, x.base)
    if fields(revision_view(old)) != fields(revision_view(x)):
        return False
    confirmed = False
    for c in lines():
        for r in c.reviews:
            if r.target == ref(x):
                confirmed = r.agrees and r.same_meaning
        if ref(x) in c.promoted:
            break
    return confirmed

def equivalent(a,b):  # refs
    while a.id == b.id and b.revision > a.revision and editorial(state(b)):
        b = item_rev(b.id, state(b).base)
    return a == b

def same(old,new):  # snapshots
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
    return ((p.kind == "product_constraint" and p.container_layer is not None
             and p.container_layer == container_layer(i,g))
            or (p.kind == "system_requirement" and system_subject(p)))

def relatives(i):
    return i.derives_from + i.depends_on + i.departs_from + i.separates

def basis_inputs(i,g):
    return ((set(relatives(i)) & g.keys()) | {p.id for p in g.values() if binds(p,i,g)}
            | {p.id for p in children(i,g) if p.kind in ("interface","system_requirement")})

def basis(ids,g):
    return closure(set(ids) & g.keys(),lambda k: basis_inputs(g[k],g))

def walk(ids):
    out = set(ids)
    for g in projections():
        reverse = {k:set() for k in g}
        for i in g.values():
            for k in basis_inputs(i,g):
                reverse[k].add(i.id)
        for k in closure(ids & g.keys(),reverse.get):
            out.add(k)
            out.update(g[k].derives_from + g[k].separates)
    return out

def capture(ids,g,a):
    return snapshot(sorted(ref(g[k]) for k in ids),record_ids(ids),
                    fingerprints(a,paths_for(a,ids,g)))

def design(ids,g):  # the IDs with their system-design descendants
    return closure(set(ids) & g.keys(),
                   lambda k: [p.id for p in children(g[k],g) if tier(p.id) == "system"])

def slice(ids,g,a):
    return capture(basis(design(ids,g),g),g,a)

def context(x):  # includes pending removals
    i,g = revision_view(x),live_graph(x)
    g[x.id] = i
    ids = {i.id} | {j.id for j in children(i,g)}
    ids |= {j.id for j in g.values() if i.id in j.separates}
    ids,a = basis(ids,g),accepted()
    paths = {z.path for z in links(a) if z.target == i.id}
    if i.kind == "component":
        paths.update(v.ref for v in a.artifacts if v.role != "plan" and inside(v.ref,i.owns))
    skip = {p.id for p in records() if p.justifies == ref(x)}
    return snapshot(sorted(ref(g[k]) for k in ids),[k for k in record_ids(ids) if k not in skip],
                    fingerprints(a,paths))
```

**Packs.** `method_text(task,tiers)` holds exactly this content.

| Task | Method text |
|---|---|
| Every task | The codæ principle statements, the I3 shapes and I4 formats of the task's result and of a problem report, with their field invariants, and the codæ and M2 definition of each term this content uses, closed over the terms those definitions use and ordered as their tables are |
| `derive`, `agent`, `upward`, `repair`, `round`, `import` | For each tier of the pack: its M3 kinds with their legend, the relations its items hold, its EARS subjects and its I2 prefix. The EARS grammar where a tier has EARS kinds. Container layers and the decision record format at the system tier |
| `review` | The tier content above and the M4 review criteria |
| `handoff` | M7, the M4 `verified` rule with the checks that evaluate it, test tags, the binding of every bound language, the configured runners with their scopes and the I7 `inputs_digest` definition |
| `walk` | The M6 decision table, held conditions and review walk |

```pseudo
def surface(i,g):  # what a dependent reads of its dependencies
    return {p.id for k in set(i.depends_on) & g.keys()
            for p in children(g[k],g) if p.kind == "interface"}

def near(ids,t,g):  # what the targets relate to, their children and siblings at tier t
    out = set()
    for i in [g[k] for k in ids & g.keys()]:
        out |= basis_inputs(i,g) | surface(i,g) | {j.id for j in children(i,g)}
        out |= {j.id for k in i.derives_from if k in g
                for j in children(g[k],g) if tier(j.id) == t}
    return out

def pack_for(task,t,roots,b,g,a):
    live,g = g,dict(g)
    for k in roots:
        g[k.id] = revision_view(k)
    t = None if task == "import" else t
    ids = ids_of(roots) & g.keys()
    if task == "derive":  # existing children are rewritten
        ids |= {j.id for k in ids for j in children(g[k],g) if tier(j.id) == t}
    if task == "handoff":
        ids = design(ids,g)
    common = {p.id for p in live.values() if
              (tier(p.id) == "intent" if t == "intent" else p.kind in ("constraint","term"))
              or (t == "system" and (tier(p.id) == "system" or p.kind in (
                  "non_functional_requirement","product_constraint","bounded_context")))}
    read = near(ids,t,g)
    touched = touched_signatures(a,b) if task == "handoff" else []
    if task == "handoff":
        read |= criteria(b) | {k for d in touched for k in d.realizes if k in g}
    if task == "review":
        read |= ids_of(b.items) & g.keys()
    linked = ids if task == "review" else ids | read
    read -= ids | common
    r = latest_review(state(roots[0])) if task == "round" else None
    return pack(task,sorted(set(TIERS.values())) if t is None else [t],roots,
                sorted(ref(live[k]) for k in common),sorted(ref(g[k]) for k in read),
                record_ids(ids | common | read),
                [d for d in a.declared if d in touched or set(d.realizes) & linked],
                sorted(item_rev(k.id,state(k).base) for k in roots if state(k).base is not None
                       and (task == "review" or state(k).lifecycle == "pending")),
                sorted(ref(g[k]) for k in ids),key(r) if r else None)

def review_pack(x):
    return pack_for("review",tier(x.id),[ref(x)],context(x),live_graph(),accepted())

def independent(r,x):
    if not known(r):
        return False
    a = x.author
    return x.origin == "human" or (known(a) and r.model != a.model and
        (r.family != a.family or not (set(config.families) - {a.family})))

def valid_review(r,x):
    return (x in active() and r.target == ref(x) and independent(r,x)
            and isinstance(r.agrees,bool) and same(r.basis,context(x))
            and (r.gap is None or nonblank(r.gap))
            and (nonblank(r.note) or (r.agrees and tier(x.id) != "system"))
            and (isinstance(r.same_meaning,bool) if x.base is not None else r.same_meaning is None))

def latest_review(x):
    return next((r for r in reversed(history("reviews"))
                 if r.target == ref(x) and same(r.basis,context(x))), None)
```

**Executable evidence and status**

```pseudo
def ids_of(refs):
    return {t.id for t in refs}

def applicable(s,g,a,failure=False):
    ids = ids_of(s.input_revisions)
    if not s.basis or not ids <= g.keys():
        return False
    b = capture(basis(ids,g),g,a)
    if failure:
        b = snapshot(b.items,s.basis.records,b.code)
    return same(s.basis,b)

def linked(i,g,a):
    return [t for s in work().values() if s.verdict == "accept" and applicable(s,g,a)
            for t in s.tests if i.id in tags(t,"ears") and t in a.tests
            and any(r.test_id == t.id and r.outcome == "pass" for r in s.valid_runs)]

def failing_runs(x):
    # A failure must match accepted code at the attempt and after each later acceptance.
    g,a = live_graph(x),code_snapshot([],[],[],[])
    failed = []
    for s in work().values():
        if s.verdict == "accept":
            a = overlay(a,s)
            failed = [(p,k) for p,k in failed if applicable(p,g,a,True)]
        elif applicable(s,g,a,True):
            for r in s.valid_runs:
                if r.outcome == "fail" and any(
                        t.id == r.test_id and x.id in tags(t,"ears") for t in s.tests):
                    failed.append((s,(s.change_id,r.test_id)))
    return [k for p,k in failed if not fulfilled(x,"code",k)]

def current_failure(x):
    return bool(failing_runs(x))

def status(x,fs):
    if disputed(x) or current_failure(x) or any(f.disposition == "block" for f in fs):
        return "drift"
    r = latest_review(x)
    if x.lifecycle == "pending" or fs or not r or unresolved(r,"gap") or requests_for(x):
        return "unverified"
    return "ok"

def recommend_next(states):
    if any(approved(x) for x in states):
        return "reconcile"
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

`structural`, `realization` and `submission_findings` each open a private finding set. Inspections and projections are pure.

```pseudo
def components(g):
    return [i for i in g.values() if i.kind == "component"]

def owners(p,g):
    return [i for i in components(g) if inside(p,i.owns)]

def hosts(c,b,g):
    return (c.kind == "component" and container_layer(c,g) == "domain"
            and [k for k in c.derives_from if k in g and g[k].kind == "bounded_context"] == [b])

def structural(g,a):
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
            at = container_layer(i,g)
            if at in (None,"infrastructure") or len(bs) != int(at == "domain"):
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

def planned(g,a,blocks):
    if any(u.type == "plan_entry" for f in blocks for u in f.subjects):
        return set()
    cited = {k for e in plan(a) for k in citations(e)}
    def parents(k):
        return [p for p in g[k].derives_from if p in g and g[p].kind in ("epic","flow")]
    return {i.id for i in g.values() if i.kind == "story" and cited & closure([i.id],parents)}

def realization(g,a,blocks,ids):
    stories = planned(g,a,blocks)
    for k in ids & g.keys():
        i = g[k]
        if i.lifecycle != "current":
            continue
        if i.kind == "story" and i.id not in stories:
            emit("coverage","incomplete","plan",i)
        for part in parts(i):
            if not any(c.kind in part and not any(names(f,c) for f in blocks)
                       and (i.kind != "bounded_context" or c.kind != "component"
                            or hosts(c,i.id,g)) for c in children(i,g)):
                emit("coverage","incomplete",("uncovered",part),i)
        if is_ears(i) and not tested(i,linked(i,g,a),a):
            emit("coverage","incomplete","tests",i)
    return result()

def inspect_graph(ids,x=None):
    g,a = live_graph(x),accepted()
    fs = structural(g,a)
    return evaluation((ref(x) if x else "current",sorted(ids)),sorted(ref(i) for i in g.values()),
                      ["graph","ears-form","coverage","signatures"],fs + realization(g,a,fs,ids))

def guards(x):  # structural delta
    g,a = live_graph(x),accepted()
    before = structural(live_graph(),a)
    return [f for f in structural(g,a) if names(f,x) or
            (f not in before and (not revision_view(x).removed or f.detail == "ownership"))]

def findings_about(x,inspection=None):
    if x.lifecycle == "pending":
        return guards(x)
    e = inspection or inspect_graph({x.id})
    return [f for f in e.findings if names(f,x)]
```

**Submission scope.** Checks use the full basis. Only direct impact seeds propagation.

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

def plan_changed(s,a):
    paths = changed_paths(s,a)
    return any(v.role == "plan" and v.ref in paths for v in s.artifacts)

def path_ids(paths,a,g):
    tests = [t for t in a.tests if t.artifact in paths or paths.intersection(t.exercises)]
    ids = {c.id for p in paths for c in owners(p,g)}
    ids |= {z.target for z in links(a) if z.path in paths}
    ids |= {k for t in tests for k in tags(t,"ears")}
    ids |= {c.id for t in tests for p in t.exercises for c in owners(p,g)}
    return ids

def impact(s,a,b,g):
    paths = changed_paths(s,a) - {v.ref for v in s.artifacts if v.role == "plan"}
    # Include both ends of declaration-only edits and all submitted test targets.
    paths |= {d.artifact for d in a.declared + b.declared
              if d not in a.declared or d not in b.declared}
    paths |= {t.artifact for t in s.tests}
    return path_ids(paths,a,g) | path_ids(paths,b,g)

def supplements(q,s):
    u = q.subjects[0]
    if q.kind != "evidence" or u.type != "submission" or u.ref != s.work_id:
        return False
    p = attempts(u.ref)[-1]
    def fixed(v):
        return (v.hotfix,v.input_revisions,v.tests,v.extracted,
                [(a.ref,a.rev,a.role) for a in v.artifacts])
    return p.change_id == u.revision and p.verdict is None and fixed(p) == fixed(s)

def scope(s,h,a,b,g,replan):
    paths = changed_paths(s,a)
    ids = impact(s,a,b,g)
    if replan and not plan(b):
        emit("graph","block","plan",s)
    roots = ids | ({k for e in plan(b) for k in citations(e)} if replan and s.hotfix else set())
    actual = basis(roots,g)
    need = {k for k in actual if is_ears(g[k])}
    if not unique([v.ref for v in s.artifacts]):
        emit("graph","block","inventory",s)
    for v in s.artifacts:
        if any(u.ref == v.ref and u.role != v.role for u in a.artifacts):
            emit("graph","block","changed role",v)
        if v.role != "plan" and v.ref in paths:
            if len(owners(v.ref,g)) != 1 or (h and not inside(v.ref,h.write_scope)):
                emit("graph","block","write scope",v)
    if (s.hotfix != (h is None) or not nonblank(s.work_id) or
            (attempts(s.work_id) and not any(q.id in s.answers and supplements(q,s)
                                             for q in outstanding()))):
        emit("graph","block","work identity",s)
        return ids,need,None
    if h:
        expected = h.slice.items
        need |= set(h.criteria)
        if not slice_current(h,g,a) or not actual <= ids_of(expected):
            emit("graph","block","refresh",s)
            return ids,need,None
    else:
        hot = slice(roots,g,a)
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

**Run evidence**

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

**Component declarations and submission evaluation**

```pseudo
def replacements(s,a,g):
    paths = {v.ref for v in s.artifacts if v.role == "code" and bound_path(v.ref)
             and v.ref in changed_paths(s,a)}
    paths |= {d.artifact for d in s.declared or []}
    return {c.id for p in paths for c in owners(p,g)}

def merge(s,a,g):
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
    missing = bool(ids) and s.declared is None and not a.declared and not any(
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
    replan = plan_changed(s,a)
    ids,need,s.basis = scope(s,h,a,b,g,replan)
    coverage(s,need,g,b)
    s.valid_runs = run(s,g,a)
    signatures(s,h,a,b,g)
    fs = result()
    before,after = structural(g,a),structural(g,b)
    relevant = basis(ids | ids_of(s.input_revisions),g)
    fs += [f for f in after if f not in before
           or any(names(f,g[k]) for k in relevant)
           or any(u.type in ("relation","artifact") or (replan and u.type == "plan_entry")
                  for u in f.subjects)]
    if replan and not fs:
        ids |= planned(g,a,before) ^ planned(g,b,after)
    return evaluation("submission",sorted(ref(i) for i in g.values()),
                      ["graph","ears-form","coverage","run","signatures"],fs),ids
```

**Rust binding**

| Part | Rule |
|---|---|
| Bound code | Every `.rs` file under a component's `owns[]` |
| Signature key | Qualified owner path and name |
| Normalization | Preserves visibility, ordered parameter types, result and generic constraints, and drops formatting |
| Declaration and extraction | Declarations and `syn` 2 extraction without macro expansion cover every governed `pub` signature. A `pub` item produced by a macro makes the extraction incomplete |
| Code contracts | Rust `contracts` 0.6.11 assertions carry EARS IDs in their trailing messages. An unwanted condition requires a system response, and a precondition expresses a caller obligation |
| Tested build | The tested CI build and manifest preserve every required assertion. `debug_*` assertions need debug assertions enabled, `test_*` assertions need the test harness, and a deliberate violation must trigger the assertion probe |

The first matching row sets `ci_evidence`.

| Evidence | `ci_evidence` |
|---|---|
| The assertion-preservation check or the probe fails | `false` |
| The build preserves every required assertion and the probe fires | `true` |
| Any other case | `unknown` |

## I8. Submissions, generation and answers

Initialization creates empty I4 stores and commits `open_change(settings=config, mode=config.mode, seed=seed)`, which continues only itself. Each mutation owns one pass. Only `reconcile` ingests edits and promotes.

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
    match_answers(c,s.answers,s)
    append_work(s)
    if s.verdict != "accept" and all(f.detail != "work identity" for f in e.findings):
        kind = "handoff" if s.verdict == "reject" and not s.hotfix else "evidence"
        g,a = live_graph(),accepted()
        roots = ids_of(s.input_revisions) if s.verdict is None else impact(s,a,overlay(a,s),g)
        ask(c,kind,[subject("submission",s.work_id,c.id)],
            capture(basis(roots,g),g,a),e.findings)
    reconcile_pass(c,ids,False)
    return s.verdict
```

**Generation.** Import drafts follow tier order, parents before children. The first line supplies intent provenance even for empty roots. A round governs the one revision whose current dissent it answers, while that dissent is unresolved.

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

def revision_basis(i,own,roots,g,a):  # what a revision relates to besides the items its generation also writes
    for k in roots:
        g[k.id] = revision_view(k)
    return capture(basis(set(relatives(i)) - own,g),g,a)

def briefed(z):  # a handoff draft
    return (known(z) and not z.items and nonblank(z.goal)
            and all(v and all(nonblank(s) for s in v) for v in (z.reasons,z.invariants)))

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
    if task == "round":  # it answers the open dissent on one revision
        require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))
    seed_data = lines()[0].seed if t == "intent" or task == "import" else None
    p = pack_for(task,t,roots,b,g,a)
    z = draft(task,t,roots,p,seed_data,paths)
    u = generation(task,t,roots,b,[],z.model,z.family,"failed",z.reason,None,z.summary)
    c.generations.append(u)
    if z.ok and task == "handoff" and briefed(z):
        w = fresh_work_id()
        h = handoff(c.schema,w,roots,b,p,touched_signatures(a,b),z.goal,z.reasons,
                    sorted(criteria(b)),sorted(scope_paths(b)),z.invariants)
        append_work(h)
        u.work_id,u.outcome = w,"ok"
        match_answers(c,answer_ids,h)
    elif task != "handoff" and z.ok and admissible(u,z,g,p):
        origin = {"derive":"downward","repair":"agent","round":"agent"}.get(task,task)
        own = {i.id for i in z.items}
        for i in z.items:
            x = create(i,origin,model_ref(z.model,z.family),revision_basis(i,own,roots,g.copy(),a),
                       z.evidence.get(i.id))
            u.outputs.append(ref(x))
            if origin == "downward":
                x.approved_by = current(roots[0].id).approved_by
        u.outcome = "ok"
        match_answers(c,answer_ids,u)
    reconcile_pass(c,ids_of(u.outputs),False)
    return u

def admissible(u,z,g,p):
    if not known(z) or (z.items and u.task != "derive" and not nonblank(z.reason)):
        return False
    if not unique([i.id for i in z.items]):
        return False
    read = ids_of(u.inputs.items + p.common + p.near + p.targets)  # the slice and the pack
    drafted = {i.id for i in z.items} if u.task == "import" else set()
    if u.task == "import" and (not z.summary or z.summary.candidates != len(z.items)
                               or drafted & read):
        return False
    earlier = set()
    for i in z.items:
        if not (set(relatives(i)) <= read | drafted and set(i.derives_from) <= read | earlier):
            return False
        if u.task == "import":
            if not z.evidence.get(i.id):
                return False
            earlier.add(i.id)
        elif tier(i.id) != u.tier:
            return False
        if u.task == "derive":  # a new child or a rewritten one
            parents = i.derives_from + (g[i.id].derives_from if i.id in g else [])
            if u.roots[0].id not in parents:
                return False
    return True
```

**Requests.** Each revision request targets an exact ref. Code request detail is the ruling’s cited review key or the failing run’s `(change_id,test_id)`. Evidence follow-ups cite the latest attempt’s REQ ID.

```pseudo
def outstanding():
    answered = {a.id for a in history("answers")}
    return [q for q in history("requests") if q.id not in answered and applies(q)]

def applies(q):
    u = q.subjects[0]
    if u.type == "submission":
        g = live_graph()
        ids = ids_of(q.basis.items)
        return (attempts(u.ref)[-1].change_id == u.revision and ids <= g.keys()
                and same(q.basis,capture(basis(ids,g),g,accepted())))
    if u.type != "item":
        return q.detail in structural(live_graph(),accepted())
    x = lookup(item_rev(u.ref,u.revision))
    if x not in active() or not same(q.basis,context(x)):
        return False
    if q.kind == "review":
        return latest_review(x) is None
    if q.kind == "code":
        if isinstance(q.detail,str):
            return not fulfilled(x,"code",q.detail)
        return q.detail in failing_runs(x)
    if q.kind == "realization":
        if waiting(x,"gap"):
            return False
        if isinstance(q.detail,str):
            r = latest_review(x)
            return unresolved(r,"gap") and key(r) == q.detail
    if isinstance(q.detail,finding):
        return q.detail in findings_about(x)
    return True

def requests_for(x):
    return [q for q in outstanding() if subject("item",x.id,x.revision) in q.subjects]

def fulfilled(x,k,detail):
    done = {a.id for a in history("answers")}
    return any(q.id in done and (q.kind,q.detail) == (k,detail)
               and subject("item",x.id,x.revision) in q.subjects for q in history("requests"))

def ask(c,k,subjects,b,detail):
    for q in outstanding():
        if (q.kind,q.subjects,q.detail) == (k,subjects,detail) and same(q.basis,b):
            return
    q = request(new_id("REQ"),k,subjects,b,detail)
    c.requests.append(q)
    send(q)

def need(c,x,k,detail):
    ask(c,k,[subject("item",x.id,x.revision)],context(x),detail)

def code_paths(a,id):
    paths = paths_for(a,{id},live_graph())
    return {v.ref for v in a.artifacts if v.role == "code" and v.ref in paths}

def matches(q,v):
    u = q.subjects[0]
    if u.type == "submission":
        old = work()[u.revision]
        if old.verdict is None:
            return isinstance(v,submission) and supplements(q,v)
        if q.kind == "handoff":
            h = handoff_for(old.work_id)
            return (isinstance(v,handoff) and v.work_id != old.work_id
                    and h is not None and ids_of(h.governing) <= ids_of(v.governing)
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
    if q.kind == "evidence" and q.detail.detail == "plan":
        return (isinstance(v,submission) and v.verdict == "accept" and plan_changed(v,accepted())
                and t.id in planned(live_graph(),overlay(accepted(),v),[]))
    if q.kind in ("code","evidence"):
        return (isinstance(v,submission) and v.verdict == "accept" and t in v.basis.items
                and (q.kind != "code" or bool(changed_paths(v,accepted())
                    & code_paths(overlay(accepted(),v),t.id)))
                and (not is_ears(revision_view(t)) or covered(revision_view(t),v.tests)))
    if not isinstance(v,generation) or v.outcome != "ok" or t not in v.roots:
        return False
    if q.kind == "derive":
        children_due = {i.id for i in children(revision_view(t),live_graph()) if tier(i.id) == q.detail}
        return (v.task == "derive" and v.roots[0] == t and v.tier == q.detail
                and bool(v.outputs) and children_due <= ids_of(v.outputs))
    if q.kind == "repair":
        task = "round" if q.detail == "reviewed alternative" else "repair"
        return v.task == task and any(
            o.id == t.id and not guards(state(o)) for o in v.outputs)
    return v.task == "derive" and any(t.id in revision_view(o).derives_from
        and (isinstance(q.detail,str) or revision_view(o).kind in q.detail.detail[1])
        and not guards(state(o)) for o in v.outputs)

def sync_rounds(x):
    r = latest_review(x)
    if not r or (r.agrees and not r.gap) or (
            x.rounds and not same(review_at(x.round_start).basis,r.basis)):
        x.rounds,x.round_start = 0,None
    return r

def count_round(c,x):
    r = sync_rounds(x)
    if not x.rounds:
        x.round_start = key(r)
    x.rounds += 1
    c.rounds = max(c.rounds or 0,x.rounds)

def match_answers(c,ids,v):
    qs = [q for q in outstanding() if q.id in ids]
    if unique(ids) and len(qs) == len(ids) and all(matches(q,v) for q in qs):
        for q in qs:
            c.answers.append(answer(q.id,key(v)))
            if q.kind == "realization" and isinstance(q.detail,str):
                u = q.subjects[0]
                count_round(c,state(item_rev(u.ref,u.revision)))
        return True
    return False
```

## I9. Decisions and reconciliation

**Approval and promotion**

```pseudo
def direct(x):
    d = decision_for(x)
    return bool(d and d.action == "accept" and ref(x) in d.targets)

def lineage(x):
    u = generation_of(x)
    return (u is not None and u.outcome == "ok" and x.sources is not None
            and x.author == model_ref(u.model,u.family))

def in_force(t):  # the ref is current, or only editorial revisions follow it
    h = current(t.id)
    return bool(h and equivalent(t,ref(h)))

def import_ready(x):
    u = generation_of(x)
    rank = dict(intent=0,prd=1,usm=2,domain=3,ux=3,system=4)
    if any(state(k).lifecycle == "pending" and rank[tier(k.id)] < rank[tier(x.id)]
           for k in u.outputs):
        return False
    intended = {k.id:k for k in x.sources.items + u.outputs}
    return all(p in intended and in_force(intended[p]) for p in revision_view(x).derives_from)

def cascade(x):
    if x.origin != "downward" or (x.first_generation and human_owned(tier(x.id))):
        return False
    if not lineage(x) or len(pending(x.id)) != 1:
        return False
    u,i = generation_of(x),revision_view(x)
    if not (i.removed or u.roots[0].id in i.derives_from):
        return False
    if not all(in_force(k) for k in u.outputs if k.id in relatives(i)):
        return False
    roots,g,a = [ref(current(k.id)) for k in u.roots],live_graph(),accepted()
    return (state(u.roots[0]).approved_by == x.approved_by
            and same(u.inputs,generation_basis(u.task,u.tier,roots,g,a))
            and same(x.sources,revision_basis(i,ids_of(u.outputs),roots,g,a)))

def deferred(x):
    ds = [d for d in history("decisions") if ref(x) in d.targets]
    return bool(ds and ds[-1].action == "defer")

def holds(x):
    reasons = [str(f) for f in guards(x)]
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

**Attention**

```pseudo
def rulings(ds,k):
    return [d for d in ds if d.cites and entry(d.entry_id).type == k]

def replacing(x):
    return any(d.action == "reject" and ref(x) in d.targets
               for d in rulings(history("decisions"),"dispute"))

def unresolved(r,k):
    return bool(r and (r.gap if k == "gap" else not r.agrees) and not any(
        d.action == "accept" and d.cites == key(r) for d in rulings(history("decisions"),k)))

def disputed(x):
    return replacing(x) or unresolved(latest_review(x),"dispute")

def entry_open(q):
    if any(d.entry_id == q.id and d.action != "defer" for d in history("decisions")):
        return False
    if q.type == "report":
        return True
    x = state(q.targets[0])
    if x not in active():
        return False
    if q.type in ("dispute","gap"):
        r = latest_review(x)
        return unresolved(r,q.type) and key(r) in q.reasons and not replacing(x)
    if q.type == "deferral":
        return deferred(x) and x.lifecycle == "pending"
    if x.lifecycle != "pending" or deferred(x):
        return False
    if q.type == "held":
        return direct(x) and bool(holds(x))
    return not direct(x) and (q.type == "proposal" or not cascade(x) or current_failure(x) or bool(guards(x)))

def raise_entry(c,k,x,reasons,refs=[]):
    ts = [ref(x)] if x else []
    q = next((e for e in entries() if e.type == k and e.targets == ts and entry_open(e)
              and (ts or (refs == e.refs and reasons == e.reasons))),None)
    if not q:
        options = ["reject","defer"] if k == "held" else ["accept","reject","defer"]
        q = attention_entry(new_id("ATT"),k,ts,refs,[],options)
    q.reasons.extend(s for s in reasons if s not in q.reasons)
    put(c,q)

def waiting(x,k=None):
    return any(ref(x) in q.targets and (not k or q.type == k) and entry_open(q) for q in entries())

def valid(d):
    if not nonblank(d.by) or not nonblank(d.reason) or d.targets is None:
        return False
    q = entry(d.entry_id)
    if d.entry_id and (not q or not entry_open(q) or d.action not in q.options):
        return False
    if not d.targets:
        return bool(q and q.type == "report" and not d.redirect)
    if d.action == "reject" and not d.redirect:
        return False
    if d.redirect and (not set(d.redirect) <= known_ids()
                       or (d.action == "accept" and (not q or q.type != "dispute"))):
        return False
    return d.action in ("accept","reject","defer") and all(
        lookup(k) in pending(k.id) or (q and q.type in ("dispute","gap") and k in q.targets)
        for k in d.targets)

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
        ids.update(d.redirect or [])
        for k in d.targets:
            x = state(k)
            ids.add(x.id)
            x.rounds,x.round_start = 0,None
            if d.entry_id and entry(d.entry_id).type in ("dispute","gap"):
                d.cites = key(latest_review(x))
            if x.lifecycle == "current":
                continue
            if d.action == "defer":
                raise_entry(c,"deferral",x,[d.reason])
            elif d.action == "reject":
                set_lifecycle(x,"retired")
            else:
                x.approved_by = d.id
    c.decisions.extend(ds)
    return ids
```

**Pass boundary.** One snapshot per decision batch. Intake fixes the population. Alternatives enter later passes as proposals.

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
            create(i,"human",None,None,None)
    for r,answers in replies:
        x = lookup(r.target)
        if x and valid_review(r,x) and match_answers(c,answers,r):
            c.reviews.append(r)
            ids.add(x.id)
    for p in reports:
        ids.update(p.refs)
        raise_entry(c,"report",None,[p.reason],p.refs)
    ids.update(decide(c,ds))
    reconcile_pass(c,ids,True)

def settle(x,c):
    r = sync_rounds(x)
    if (not unresolved(r,"dispute") or replacing(x) or waiting(x,"dispute")
            or (x.lifecycle == "pending" and deferred(x))):
        return r
    u = generation_of(x)
    alternative = x.lifecycle == "pending" and u and u.task == "round"
    for _ in range(0 if alternative else config.max_rounds - x.rounds):
        count_round(c,x)
        v = round_reply(x,context(x))
        if not isinstance(v,review) or not valid_review(v,x):
            if v == "alternative":
                need(c,x,"repair","reviewed alternative")
            break
        c.reviews.append(v)
        r = sync_rounds(x)
        if r.agrees:
            return r
    raise_entry(c,"dispute",x,[key(r)])
    return r

def continue_work(c,x,fs):
    r = settle(x,c)
    if not r:
        need(c,x,"review","independent judgment")
    if x.lifecycle == "pending":
        if deferred(x):
            return
        if direct(x) and holds(x):
            raise_entry(c,"held",x,holds(x))
        elif not direct(x) and (not cascade(x) or current_failure(x) or fs):
            k = "proposal" if x.origin in ("import","upward","agent") else "approval"
            raise_entry(c,k,x,[str(f) for f in fs] or ["direct decision"])
        return
    if replacing(x):
        need(c,x,"repair","replacement")
    elif unresolved(r,"gap") and not waiting(x,"gap"):
        if x.rounds >= config.max_rounds:
            raise_entry(c,"gap",x,[key(r)])
        else:
            need(c,x,"realization",key(r))
    for f in fs:
        if f.disposition == "block":
            need(c,x,"repair",f)
        elif f.detail in ("tests","plan"):
            need(c,x,"evidence",f)
        elif not waiting(x,"gap"):
            need(c,x,"realization",f)
    if x.lifecycle != "current" or revision_view(x).removed:
        return
    if code_paths(accepted(),x.id):
        for d in rulings(history("decisions"),"dispute"):
            if (d.action == "accept" and ref(x) in d.targets and x.id in (d.redirect or [])
                    and not fulfilled(x,"code",d.cites)):
                need(c,x,"code",d.cites)
    for k in failing_runs(x):
        need(c,x,"code",k)

def reconcile_pass(c,ids,allow_promotion):
    for k,paths in unsubmitted():
        raise_entry(c,"report",None,sorted(paths),[k])
    ids.update(x.id for x in changed_states())
    for p in records():
        if p.id not in history("records"):
            ids.update(p.about)
            ids.update(k for old in records() if old.id in p.supersedes for k in old.about)
            c.records.append(p.id)
    ids = walk(ids)
    pool = [x for x in active() if x.id in ids and x.lifecycle == "pending"]
    for x in pool:
        if not direct(x) and x.origin in ("upward","agent","import"):
            if not any(q.type == "proposal" and ref(x) in q.targets for q in entries()):
                raise_entry(c,"proposal",x,[generation_of(x).reason])
        if allow_promotion:
            settle(x,c)
    if allow_promotion:
        for _ in pool:
            ready = [x for x in pool if approved(x)]
            if not ready:
                break
            promote(min(ready,key=lambda x: (x.id,-int(x.approved_by[4:]))),c)
    c.records.extend(p.id for p in records() if p.id not in history("records"))
    for k in c.promoted:
        if not editorial(state(k)):
            for t in TIERS.values():
                if any(tier(i.id) == t and k.id in i.derives_from for i in live_graph().values()):
                    need(c,state(k),"derive",t)
    if c.promoted:
        ids |= walk(ids_of(c.promoted))
    affected = [x for x in active() if x.id in ids]
    final = inspect_graph(ids)
    c.checks.append(final)
    for f in final.findings:
        if f.disposition == "block" and not any(u.type == "item" for u in f.subjects):
            ask(c,"repair",f.subjects,snapshot([],[],[]),f)
    for x in affected:
        if x.lifecycle == "pending":
            c.checks.append(inspect_graph(ids,x))
        continue_work(c,x,findings_about(x,final))
    for q in entries():
        if entry_open(q) and ids.intersection(ids_of(q.targets) | set(q.refs)):
            put(c,q)
    for x in affected:
        x.status = status(x,findings_about(x,final))
    c.items = affected + [x for x in changed_states() if x not in active()]
    c.continues = continued(c)
    require(all(x.status == "ok" or waiting(x) or requests_for(x)
                or (not allow_promotion and approved(x)) for x in affected))
    commit(c)
```
