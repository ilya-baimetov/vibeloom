# VibeLoom implementation (v04)

The engine realizes [the methodology](vibeloom-methodology.md) in Python-like `pseudo` with I3 constructors, I5 primitives and `{snake_case}` placeholders.

## I1. Interface

Local CLI and library calls exchange JSON. The `in` port carries submissions, request responses, problem reports and aliases. The `out` port carries handoffs, requests, findings, verdicts and minted IDs.

**Reported evidence.** The M7 reports arrive as the fields of the I3 `submission`. The engine checks their consistency after delivery.

**Context boundary.** Every agent call receives one pack (I6), which holds all it reads of the methodology, the contract and the system design. Code is read in place, from the paths the task names: a handoff's write scope, the code paths of a review's snapshot, and an import's code and evidence paths. Provenance is read in place too: the paths and URLs on the pack's requirements and, for intent work and imports, the seed. The M6 review walk runs outside any task: its agent reads the `attention` projection with `method_text("walk",[])` and records each human answer as an I3 decision.

| Operation | Input | Result |
|---|---|---|
| `init` | Unconfigured project, optional I3 settings and `seed` | Empty tiers and stores, config, first change with settings and seed |
| `import` | Code and evidence paths, one tier, optional exact root refs | Scan summary and attributed pending candidates at that tier via I8 |
| `generate` | A task that writes requirements or `handoff`, target tier, exact root refs, optional request ID | Generation line including failures, revisions or a handoff |
| `check` | Requirement IDs, a submission or a supplement | Read-only findings and status per revision, or recorded evaluation and verdict (I8) |
| `reconcile` | Changed IDs, entry tier, optional mode, reviews, readings, reports and decisions | One pass including requirement-file edits, with any refusals (I9) |
| `query` | `attention` with optional `{since_change_id}`, `status` by IDs, tier or component, or `import` by change ID | Read-only projections below |

| Projection | Content |
|---|---|
| `attention` | Open entries with the latest decision on each target, the paths of `unsubmitted` by component, the findings on decision records, and for the targets and refs of each entry their near requirements (I6 `near` at the requirement's tier), findings, reviews, runs, import evidence and impact. Rank by decreasing count of IDs reached by `walk`, then tier and ID. Include pending and held revisions and `digest` |
| `status` | Mode, counts of components, distinct deciders and disputes, status and findings per revision, record findings, unsubmitted paths, the readings due (I7 `unread`) and `recommend_next`. Component scope uses its slice |
| `import` | Scan summary, outcome, outputs with evidence and counts by confidence |

## I2. Identifiers, tiers and kinds

Permanent IDs use a prefix, a hyphen and the next unused number for that prefix in at least three ASCII digits. A draft names each new requirement by a label: its prefix, a hyphen and a word that is no number. The engine gives the new requirements of an admitted draft their permanent IDs in the draft's order and writes them into its relations.

| Prefix | Identifies | Tier identifier |
|---|---|---|
| `INT` | Intent requirements | `intent` |
| `PRD` | Product requirements | `prd` |
| `DOM` | Domain requirements | `domain` |
| `USM` | Story-map requirements | `usm` |
| `UX` | UX requirements | `ux` |
| `SYS` | System-design requirements | `system` |
| `PDR`, `ADR` | Product and architecture decision records | — |
| `CHG`, `DEC`, `ATT`, `REQ` | Change lines, decisions, attention entries and requests | — |

Code uses `code`, and each part of the product tier has an identifier of its own. `requirement.kind` is the M3 name in lower snake case, e.g. `functional_requirement`. Its tier matches the ID prefix.

```pseudo
TIERS = {"INT": "intent", "PRD": "prd", "DOM": "domain", "USM": "usm", "UX": "ux", "SYS": "system"}
EARS_KINDS = {"functional_requirement", "non_functional_requirement", "product_constraint",
              "acceptance_criterion", "invariant", "interaction", "ux_constraint",
              "system_requirement"}
REALIZABLE = {"aggregate", "entity", "value_object", "invariant", "screen", "interface"}
MODES = {"vibe":   ["intent"],
         "pm":     ["intent", "prd", "domain", "usm", "ux"],
         "ux":     ["intent", "ux", "prd"],
         "dev":    ["intent", "system"],
         "expert": ["intent", "prd", "domain", "usm", "ux", "system"]}

def tier(id):
    return TIERS.get(prefix(id))

def human_decided(t):
    return t in MODES[config.mode]

def is_ears(i):
    return i.kind in EARS_KINDS
```

## I3. Records

Shapes are validated before dispatch. `?` marks optional fields (default None), `[]` arrays. Optional arrays default to empty unless tested against `None`. Ref sets sort uniquely by (ID, revision). Task roots are the M2 governing requirements and keep order, trigger first. A `basis` field holds the snapshot its record was made on. SHA-256 covers RFC 8785 canonical JSON or raw artifact bytes.

```text
config(schema, mode="pm", max_rounds=3, families[]=[], runners[]: runner(id,family,scope)=[])
store(schema, revisions[]: revision(requirement, state: requirement_state))
requirement(id, aliases[], kind, title?, text, derives_from[], provenance[]?, container_layer?, owns[]?,
            depends_on[]?, constraint_type?, words[]?, departs_from{}?, separates[]?,
            untestable_reason?, unrealized_reason?, removed?)
requirement_rev(id, revision)
requirement_state(id, revision, digest, lifecycle, base?, origin, sources?: snapshot,
                  status, rounds=0, round_start?, author?: model_ref(model,family), approved_by?,
                  imported?: import_evidence(confidence,evidence_refs[],uncertainty[]))
decision_record(id, about[], supersedes[], decision_id?, justifies?: requirement_rev, automatic?, text)
```

| Fields | Invariant |
|---|---|
| `schema` | Semantic version on config, store and each JSONL line. Minor additions are optional. Readers ignore unknown fields within the current major and refuse other majors with file and version |
| Settings | `mode` in `MODES`, positive integer `max_rounds`, distinct model families and unique runner IDs. Model and family names compare as exact strings. Runner family is `tests`, `typecheck`, `lint`, `static_analysis`, `security`, `smoke` or `mutation`, scope `workspace` or a path prefix. Init settings stay fixed except logged mode changes |
| Identity | Immutable requirement version per change, aliases included. `requirement_rev` pairs ID with next unused positive revision. `digest` covers the whole requirement. `base` is the current number at creation or null |
| Lifecycle | `pending`, `current`, `superseded`, `retired` (M2). Held is derived. Initial status `unverified`. `removed` marks a removal |
| `requirement_state.rounds` | Dissent rounds plus gap responses (integer 0 to `max_rounds`). `round_start` keys the review that began the count |
| Attribution | `origin` is `human`, `downward`, `upward`, `agent` or `import`. All but humans have author and generation. `sources` is the snapshot of the basis of the requirements the revision relates to, apart from those its generation also writes (I8 `revision_basis`), absent for humans. `approved_by` names a DEC. `imported` applies only to imports, confidence in [0,1] |
| Requirement data | External IDs in `aliases`, display `title`, provenance paths or URLs. M3 fixes tier, form, parent kinds and counts. Relation lists are distinct IDs except `owns` (path prefixes). `departs_from` maps the ID of each default to the ID of the decision record that explains the departure. A supplied `untestable_reason` is nonblank and specific to EARS. A nonblank `unrealized_reason` parks its requirement (`unrealized`) |
| Kind fields | A term requires nonempty `words`, each holding a letter or digit and distinct under I5 `fold`, and only a term carries them. Intent constraints require `constraint_type` of `limit`, `default` or `mandate`. `container_layer` is an M3 container layer, required on containers and optional on product constraints. A component requires `owns` and `depends_on`, possibly empty. Infrastructure containers may have `depends_on`, and so may story-map and UX requirements. Trust boundaries require nonempty `separates` |
| Decision records | Accepted until superseded by a later record. `about` names requirements, possibly empty. `decision_id` links a human rationale, `justifies` links a design justification to the promoted revision. `automatic` is true on the justification the engine appends for a promotion (I9 `promote`) and absent on every other record |

```text
change(id, schema, at, continues[], entry_tier?, settings?: config, mode?, seed?: seed(text,paths[]),
       work_id?, requirements[]: requirement_state, promoted[]: requirement_rev, records[], generations[]: generation,
       checks[]: evaluation(kind, target?: requirement_rev, scope[], inputs[]: requirement_rev, checks[], findings[]: finding),
       reviews[]: review(target: requirement_rev, basis: snapshot, model,family,agrees,same_meaning?,note?,gap?),
       readings[]: reading(basis: snapshot, model,family,seen[]: contradiction(ids[],situation),
                           translation: translation(declarations,facts[]: fact(sentence,formula),
                                                    formulas{}: formula(condition,response)),
                           solved[]: contradiction),
       decisions[]: decision(id,by,action,targets[]: requirement_rev,entry_id?,redirect[]?,reason,cites?),
       attention[]: attention_entry(id,type,targets[]: requirement_rev,refs[],reasons[]: str,options[]),
       requests[]: request(id,kind,subjects[]: subject,basis: snapshot,detail),
       answers[]: answer(id,result), rounds?, cost?: cost(tokens_in,tokens_out,wall_ms))
snapshot(requirements[]: requirement_rev, records[], code[], uses[]: use(requirement,term,word))
pack(task, tier, roots[]: requirement_rev, common[]: requirement_rev, near[]: requirement_rev, records[],
     signatures[]: sig, bases[]: requirement_rev, targets[]: requirement_rev, review?)
generation(task,tier,roots[]: requirement_rev,inputs: snapshot,outputs[]: requirement_rev,model,family,
           outcome,reason?,work_id?,summary?: scan(files[],languages[],tests[],candidates))
finding(check,subjects[]: subject(type,ref,revision?),disposition,detail)
problem_report(reason: str,refs[])
draft_result(ok,model,family,requirements[],evidence,reason?,summary?,goal?,reasons[]?,invariants[]?)
code_snapshot(artifacts[],tests[],declared[],links[]: link(source,path,position,target,allowed))
```

| Fields | Invariant |
|---|---|
| `change` | One line per M2 pass. `continues` holds the CHG IDs of the lines that began the M2 changes it continues, from `continued` |
| `entry_tier`, `work_id` | I2 tier (`code` only for submissions), omitted for handoffs. Work IDs identify tasks |
| `requirements`, `promoted`, `records` | Final states of touched refs, ordered promotions and new record IDs including appended ADRs. New refs start pending even if retired this pass |
| `checks` | One evaluation per check run. `kind` is `graph`, `submission`, `import` or `review`. `target` is the pending revision a graph check projects or the revision an editorial review confirms, absent otherwise. `scope` holds a graph check's realization IDs, an import's paths or the key of the confirming review. Exact inputs, checks and findings. The line fixes code and record horizons |
| `reviews` | Independent M4 judgment. `gap` is a nonblank string naming unmet obligations, separate from `agrees`. Nonblank note for dissent or design. Boolean `same_meaning` iff a base exists. Key `{change_id}/reviews/{index}` |
| `readings` | One model's reading for contradictions (I7). `basis` is I7 `stated` when it was made. `seen` holds what the model found by reading, `translation` its formal reading in the form of the I7 solver table, with one entry in `formulas` for every EARS requirement read, None where the vocabulary cannot express it. The engine sets `solved`, what the solver finds in that translation. A `contradiction` holds two or more distinct IDs of EARS requirements and a nonblank `situation`: one concrete case in the words of the contract, with its values, and what each requirement demands in it. Key `{change_id}/readings/{index}` |
| `decisions` | Human, `accept`, `reject` or `defer`, expanded refs, optional ATT ID, redirect requirement IDs and reason. Redirected requirements are revisited. A decision on a report names no target and redirects nothing. On revisions a reject always redirects, a deferral may, and an accept redirects only through a dispute entry, where redirecting to its own target requests that target's code repair once it is current and has code. `cites` is the review key a dispute or gap decision rules on, pending or current. An accept of a contradiction rules that its requirements hold together. A reject redirects to at least one of its requirements, which is to be replaced, and to any requirement above them that is to gain a child stating the ruling |
| `attention` | `proposal`, `approval`, `held`, `dispute`, `gap`, `contradiction` or `report`. One target except contradictions, whose targets are the revisions that contradict each other, and reports citing IDs in `refs`. Latest row per ATT ID holds options and accumulated reasons (review keys for disputes and gaps, situations for contradictions) |
| `requests`, `answers` | A request is the receipt of an issued obligation, written once. Its REQ ID links subjects, basis and required result to a validated answer (row or submission locator), and I8 `outstanding` derives which requests are still owed. `kind` is `review`, `reading`, `derive`, `realization`, `repair`, `code`, `evidence` or `handoff`, and `matches` (I8) fixes what answers each. A `reading` request has the graph as its subject and names in `detail` the family that is to read, None where none is configured. An `evidence` request on a rejected hot-fix asks for its replacement. `change.rounds` is the highest count reached this pass. `cost` totals model work |
| `pack` | The M2 pack, by the fields in the table below. Refs in ID order, except `roots`, which keep the task's order. I4 fixes the rendering |
| `generations` | One per `derive`, `agent`, `upward`, `repair`, `round`, `import` or `handoff` attempt, `ok` or `failed`. `inputs` is the M2 slice. Scan lists inspected files, languages, indexed tests and candidate count including zero |
| `draft_result` | The result of a generation: whole I3 requirements with distinct IDs, each the exact ID of a requirement of the pack or the I2 label of a new requirement, at the task's tier, related as M2 Generation allows. A derived requirement names the first root among its parents or revises one of that root's children. Every task but `derive` gives a nonblank `reason` with its requirements. An import gives `evidence`, a map from each candidate ID to its `import_evidence`, and the scan `summary`. A handoff gives a nonblank `goal`, nonempty `reasons` and `invariants` of nonblank strings, and no requirements |
| `problem_report` | A nonblank reason and the IDs of the requirements it concerns, possibly none |
| `snapshot` | Requirement refs in ID order, the IDs of the accepted decision records about them, the I5 `fingerprints` of their code and each use of a term's word by one of the requirements (I6 `uses`), as requirement ID, term ID and folded word and in that order |

| `pack` field | Holds |
|---|---|
| `task`, `tier` | The task and its tier |
| `common` | M2 common requirements, as live revisions |
| `roots`, `targets`, `bases`, `review` | M2 targets: the governing requirements in their order, every target requirement, the bases that part names and in `review`, for a `round`, the key of the review it answers and, for a `reading`, the key of its family's last reading |
| `near` | M2 near requirements that are in neither `common` nor `targets` |
| `records`, `signatures` | M2 decision records by ID, and M2 signatures as declarations |

| Subject conversion | Type and key |
|---|---|
| Every subject | `revision` holds a requirement's revision or a submission's evaluating CHG ID and is absent for every other type. `ref` holds the key: the other parts listed for the type, as one string joined by `#` in the order listed, with the empty string for an absent part (a deleted artifact's hash, a code reference's missing target). A key compares as one whole string |
| Revision view, state or ref | `requirement`, ID and revision |
| Artifact, signature, test, runner | `artifact` with path and hash, `signature` with qualified path, `test` or `runner` with ID |
| Submission, test outcome, runner outcome | `submission` with work ID and evaluating CHG ID, adding `test` or `runner` for an outcome. Submission subjects resolve within the evaluating CHG line, array position in detail distinguishes duplicates |
| The whole graph | `graph` with the empty string |
| Decision record, plan entry | `record` with ID, `plan_entry` with path and position |
| Code reference | `relation` with source path, position, relation kind and target, for incoming and retained links alike |

```text
handoff(schema, work_id, governing[]: requirement_rev, slice: snapshot, pack: pack, signatures[]: sig,
        goal,reasons[],criteria[],write_scope[],invariants[])
submission(schema,work_id,hotfix,change_id?,answers[],input_revisions[]: requirement_rev,
           artifacts[]: artifact(ref,rev,role,model?,family?),
           declared[]?: sig(path,artifact,sig,realizes[]),
           tests[]: test(id,artifact,exercises[],tags[]),
           runs[]?: run_outcome(test_id,outcome,runner,inputs),
           runner_outcomes[]?: runner_outcome(runner,outcome,inputs),ci_evidence?,
           basis?: snapshot, criteria[]?, valid_runs[]?, verdict?, follows?)
supplement(work_id,answers[],runs[]?,runner_outcomes[]?,ci_evidence?,authors[]: artifact)
extracted_sig(path,artifact,sig)
```

| Fields | Invariant |
|---|---|
| Handoff | Immutable snapshot under a fresh task ID. `slice` decides currency, `pack` is what the developer reads. Criteria are requirement IDs, signatures the touched declaration, scope the permitted prefixes, invariants the M4 obligations |
| Submission | `answers` lists claimed REQ IDs. Engine sets `change_id`, `basis`, `criteria` (the EARS requirements the work answers for), `valid_runs`, `verdict` (null awaits evidence) and `follows`, the CHG ID of the attempt it supplements. Raw declarations and outcomes remain intact |
| Supplement | Observations for the latest attempt under a work ID while it awaits evidence. `answers` names its evidence request. `runs`, `runner_outcomes` and `ci_evidence` each replace the attempt's when given. `authors` gives the unknown model or family of the artifact at the same path, hash and role, and a known name stays |
| Artifacts | One row per changed or relied-on path. Role `code`, `test` or `plan`. `rev` is content hash or null for deletion. A move includes both paths. Paths are canonical project-relative paths resolved through symlinks within the root. Prefix comparisons use whole path segments |
| Plan | Nonempty Markdown ordered list of work entries. Whole-word requirement IDs are citations |
| Tests | Unique ID per submission. `artifact` names the containing test path, `exercises` the code paths, `tags` all attempted I4 tokens. Identity across runs is path and test ID |
| Runs | `runs` is the complete test result array, possibly empty. `runner_outcomes` holds one outcome for each runner whose scope covers a listed path, test runners included. Outcomes are `pass`, `fail` or `skipped`. `inputs` is the runner's input digest (I7) |
| Signatures | `declared` replaces whole changed component surfaces, including an explicit empty list. `artifact` names the defining path. Extraction is the engine's own (I5 `extract`), one `extracted_sig` per signature, and covers the entire resulting bound surface |

## I4. Files and formats

| Path | Content |
|---|---|
| `spec/intent.md`, `prd.md`, `usm.md`, `domain.md`, `ux.md`, `system.md` | Current requirements of one tier each, plus open human edits |
| `spec/decisions.md` | Decision records |
| `.vibeloom/config.json` | `config` |
| `.vibeloom/requirements.json` | I3 `store` with every revision |
| `.vibeloom/change-log.jsonl`, `submissions.jsonl`, `handoffs.jsonl` | Append-only UTF-8 JSONL |

**Durability.** Queries derive from all listed files, accepted code and working paths. All writes commit atomically, pairing each submission with its evaluation by `change_id`. Missing or unreadable history stops the operation with the file named. Every operation on an initialized project runs `verify_store` on load.

```pseudo
def verify_store(store):
    for v in store.revisions:
        x = v.state
        rows = [y for y in history("requirements") if ref(y) == ref(x)]
        require(v.requirement.id == x.id and rows and rows[-1] == x)
        require(all(y.digest == x.digest == hash_json(v.requirement) for y in rows))
    for k in history("promoted"):
        require(lookup(k) and any(ref(y) == k and y.lifecycle == "current"
                                  for c in lines() if k in c.promoted for y in c.requirements))
```

**Requirement files.** Each requirement opens with `## {id}` and an optional ` — {title}`, followed by a fenced `yaml` block that holds `kind`, `derives_from` (ID list, default `[]`), `aliases` (default `[]`) and the optional fields of `requirement`. The next paragraph supplies `requirement.text`. Requirement state lives only in `requirements.json`. The engine writes a section with the `yaml` keys in I3 field order, fields at their defaults omitted unless the requirement's kind requires them, one blank line between blocks, and reads any key order.

**Decision records.** Humans append them, and the engine appends the justification of a design promotion (I9 `promote`). Each record opens with `## {id}` (`PDR` for contract tiers and for a record about no requirement, `ADR` for design). Fenced `yaml` holds `about` (requirement IDs), optional `supersedes` (earlier record IDs, default `[]`), and optional `decision_id`, `justifies` (`{id}@{revision}`) and `automatic` (`true`). Free prose gives context, decision and consequences. A human reason may seed a PDR. Corrections append superseding records.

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

**Packs.** A pack renders as one Markdown document with the top-level sections `# Method`, `# Common`, `# Task`, `# Near`, `# Decisions`, `# Signatures`, `# Bases` and `# Targets`, in that order, each present even when empty. `# Method` holds `method_text(task,tier)`. `# Task` is a fenced `yaml` block holding `task`, `tier` and `roots`, the roots as `{id}@{revision}` in their order, and for a `round` also `review` (the key of the review it answers), `note` and, when that review names a gap, `gap`, and for a `reading` that follows one of its family also `review` and that reading's `translation`. Requirements appear as requirement-file sections in ID order, each with its `revision` added to the `yaml` block, decision records in file order and signatures as declarations in path order. `# Method` is byte-identical for every pack with the same task and tier, and `# Common` for every pack of one tier while its requirements stay unchanged.

**Test tags.** `test.tags[]` includes every whole `ears:{id}` (verifies) and `negative:{id}` (triggers the unwanted condition and checks the response) token in attributes, runner tags and immediately preceding comments. A token is whole when no letter, digit, `_` or `-` adjoins it. IDs are case-sensitive.

## I5. Primitives

A component runner scope names an I2 ID prospectively and applies when that component owns work. Load calls `load(store)` for every initialized operation.

One ordered prefix includes staged writes. Log values freeze on commit. Graphs map IDs to requirement views joined to working states. Standard Python operations, I3 constructors, value equality and canonical set order apply.

| Boundary | Primitive | Definition |
|---|---|---|
| Transaction | `require(p)` | Abort the whole operation when `p` is false |
|  | `open_change(**kw)` | Stage one CHG with schema, UTC RFC 3339 time, the given fields and empty arrays by default |
|  | `commit(c)` | Freeze the states it touched, total the cost and publish atomically |
| Trace | `lines()` | The change lines in order |
|  | `history(field)` | The named array of every line, concatenated in order |
|  | `key(v)` | The locator of a row: `submissions/{change_id}` once the evaluating change is assigned, `handoffs/{work_id}`, and `{change_id}/{array}/{index}` by occurrence for a logged review, reading or generation |
|  | `review_at(k)` | The review at a locator |
| Values | `new_id(p)` | The next I2 identity for a prefix |
|  | `prefix(id)` | The part of an ID before its hyphen |
|  | `hash_json(v)` | The I3 digest |
|  | `unique(xs)` | All elements are distinct |
|  | `nonblank(v)` | A string with a non-whitespace character |
|  | `known(a)` | An attribution whose model and family are both nonblank |
| Version | `ref(x)` | The `requirement_rev` of a ref, state or view |
|  | `lookup(x)` | The state at an exact ref, or None |
|  | `state(x)` | The state at a ref, which must exist |
|  | `revision_view(x)` | The requirement joined to its state |
|  | `generation_of(x)` | The sole generation with `ref(x)` among its outputs, or None |
|  | `decision_for(x)` | The decision that approved `x`, or None |
| Inventory | `known_ids()` | Every requirement ID allocated so far |
|  | `renamed(i,names)` | Requirement `i` with its ID and each related ID replaced where `names` holds it |
|  | `active()` | The pending and current states |
|  | `pending(id)` | The pending states of one ID |
|  | `current(id)` | The head state of one ID, a removal included, or None |
| Projection | `live_graph(x=None)` | The current views, with `x` in place of its requirement's head when given, then without removals |
|  | `projections()` | The graph at entry and the graph now, each followed by one variant per pending revision |
|  | `changed_states()` | The states that differ from entry, new and terminal ones included |
| Files | `sections()` | Map of requirement IDs to I4 requirements, None for an absent section |
|  | `fields(i,whole=False)` | The requirement as a dictionary, without title, aliases, words, text and `unrealized_reason` unless `whole` |
| Mutation | `create(i,origin,author,sources,imported)` | Store and return a pending I3 state on the current base |
|  | `set_lifecycle(x,L)` | Update the state. On promotion write the head. On retiring a human edit that is still shown, restore the head |
| Provenance | `records()` | The decision records in file order |
|  | `record_ids(ids)` | The IDs of accepted records about any of `ids`, in file order |
|  | `append_adr(x,text)` | Stage a fresh justification about `x`, marked `automatic`, with its exact ref and the approving DEC |
| Attention | `entries()` | Copies of the latest row of each ATT |
|  | `entry(id)` | A copy of the latest row of one ATT, or None |
|  | `put(c,q)` | Upsert entry `q` on line `c` |
|  | `refuse(ds)` | Return the batch unapplied |
|  | `unsubmitted()` | Pairs of a component and its owned paths whose bytes or presence differ from accepted code |
| Graph | `closure(ids,edges)` | The IDs reachable from the seeds, seeds included, each expanded once |
|  | `container_layer(i,g)` | The layer of a container, or of a component's sole parent container, else None |
| Form | `ears(i)` | (subject, whether an unwanted clause is present) on a whole I4 parse, else None |
|  | `fold(s)` | `s` decomposed (Unicode normalization form D), folded by full case folding and composed (form C), with each run of Unicode whitespace as one space and none at its ends |
|  | `whole(w,s)` | `fold(w)` occurs in `fold(s)` with no letter, combining mark or number (Unicode general categories L, M and N) and no underscore adjoining it |
|  | `valid_shape(i)` | The local I2 to I4 schema holds: section uniqueness, tier, closed kind and typed fields |
|  | `parts(i,parents=False)` | The M3 realization kind sets, tests and plan excluded. With `parents`: (groups of minimum, optional maximum and kinds, optional kinds) |
| Evaluation | `emit(check,disposition,detail,*xs)` | Add an I3 finding to the innermost collection, one per fault and offending edge or position |
|  | `solve(t)` | The contradictions an SMT solver finds in translation `t` by the query of the I7 solver table, one for each minimal set of two or more requirements, with `situation` giving the values it has and what each of the requirements makes of them. What the solver leaves undecided within its time limit adds nothing. The result is None, and the reading invalid, where `t` is not well formed or its facts allow no situation that triggers a requirement it has a formula for |
|  | `names(f,x)` | Finding `f` has the exact revision of `x` among its subjects |
|  | `result()` | Close the innermost collection and return its distinct findings |
| Code | `inside(p,paths)` | `p` equals a prefix in `paths` or descends from one, by path segment |
|  | `plan(a)` | The entries of the sole valid plan in snapshot `a`, else `[]` |
|  | `citations(e)` | The I3 citation tokens of entry `e` |
|  | `tags(t,k)` | The set of IDs in the complete I4 tags of kind `k` on test `t` |
| Evidence | `accepted()` | Accepted code: the accepted submissions folded in line order from empty code through I7 `overlay` |
|  | `read_code(s,vs)` | The graph submission `s` was evaluated on, and the assertion links in the exact (ref, rev) bytes of its live rows `vs`. Missing or mismatched accepted bytes abort as missing history under I4 |
|  | `links(a)` | The I3 test, signature and assertion links of snapshot `a`, missing targets included |
|  | `fingerprints(a,paths)` | One row per path of `paths` in path order: the path itself, hash, role, authorship, tests, assertion links and declarations |
| Work | `work()` | The submissions by CHG ID, in line order |
|  | `attempts(w)` | The submissions under a work ID, in line order |
|  | `handoff_for(w)` | The handoff of a work ID, or None |
|  | `fresh_work_id()` | An ID unused in both work files |
|  | `append_work(w)` | Stage a handoff or a submission in its I4 file. An accepted submission keeps each of its live artifacts readable by (ref, rev) after replacement or deletion |
| Binding | `bound_path(p,g)` | `p` is in the I7 binding on graph `g` |
|  | `extract(a)` | The complete I7 extraction of snapshot `a`, or None |
|  | `normalized(xs)` | Map from signature path to its artifact and normalized signature |
| Task | `method_text(task,tier)` | The I6 method content for a task and its tier |
|  | `draft(task,tier,roots,p,seed,paths,requests)` | One attempt on pack `p` and the requested outcomes, decoded to I3 types. Timeout, failure or a decoding error gives `ok` false. I8 judges admissibility. The author receives only the requested outcomes, without the request snapshots, and with an outcome that names a decision that decision and its entry |
| Response | `round_reply(x,b)` | A review, “alternative” or timeout from one bounded exchange on the round and review packs, in fresh contexts on each call |
|  | `send(q)` | Publish open requests on commit: a review request with its review pack for a fresh context, a reading request with its reading pack for a fresh context, a gap request with the keyed review and its latest redirect, and a request whose detail names a decision with that decision and its entry |

```pseudo
def load(store):
    verify_store(store)
    keys = [ref(v.state) for v in store.revisions]
    require(unique(keys) and set(keys) == {ref(x) for x in history("requirements")})

def init(config,seed):
    c = open_change(settings=config,mode=config.mode,seed=seed)
    c.continues = [c.id]
    commit(c)
```

## I6. Inputs

Slices include tests exercising selected code and all code those tests exercise. A tag by itself selects the test file. Reviews use direct links and component ownership.

Requirement slices descend by system edges. Delegation crosses intervening tiers. Opening scope covers potential binders, committed outputs select actual ones. A dependency exposes its interfaces and, where it is a domain requirement, its children in the domain tier: near requirements hold them and a review covers them. A basis follows what a requirement rests on and never what rests on the requirement, with one addition: each system-design requirement in it brings its child interfaces and system requirements, as written. A review rests on less: the requirements one step from its own, above and below, with what they bring (`rests`). It ends where a requirement it read changes and stands through changes further away.

```pseudo
def ids_of(xs):
    return {x.id for x in xs}

def children(i,g):
    return [j for j in g.values() if i.id in j.derives_from]

def relatives(i):
    return i.derives_from + i.depends_on + list(i.departs_from) + i.separates

def uses(i,p):
    said = (i.title,i.text,i.untestable_reason,i.unrealized_reason)
    return sorted(fold(w) for w in p.words if p.id != i.id and any(whole(w,s) for s in said if s))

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
    return (set(relatives(i)) & g.keys()) | binders(tier(i.id),g,i)

def basis(ids,g):
    up = closure(set(ids) & g.keys(),lambda k: inputs(g[k],g))
    return up | {j.id for k in up if tier(k) == "system" for j in children(g[k],g)
                 if j.kind in ("interface","system_requirement")}

def exposed(i,g):
    return {j.id for j in g.values() if (j.kind == "interface" or tier(j.id) == "domain")
            and set(j.derives_from).intersection(i.depends_on) & g.keys()}

def design(ids,g,through=False):
    reached = closure(set(ids) & g.keys(),lambda k: [
        j.id for j in children(g[k],g) if through or tier(j.id) == "system"])
    return set(ids) | {k for k in reached if tier(k) == "system"}

def rests(i,g):
    near = {i.id} | inputs(i,g)
    read = near | exposed(i,g) | {j.id for j in g.values() if i.id in j.derives_from + j.separates} | {
        j.id for k in near if tier(k) == "system" for j in children(g[k],g)
        if j.kind in ("interface","system_requirement")}
    return closure(read,lambda k: [p.id for p in g.values() if p.kind == "term" and uses(g[k],p)])

def proves(ids,g):
    def realizing(k):
        kinds = {x for part in parts(g[k]) for x in part}
        return [j.id for j in children(g[k],g) if j.kind in kinds or is_ears(j)]
    below = closure(ids,realizing)
    return below | {d for k in below for d in g[k].depends_on if d in g}

def capture(ids,g,a,target=None,closed=False):
    members = set(ids) if target or closed else basis(ids,g)
    focus = {target.id} if target else members
    owned = [p for k in focus for p in g[k].owns]
    paths = {v.ref for v in a.artifacts if v.role != "plan" and inside(v.ref,owned)}
    paths.update(z.path for z in links(a) if z.target in focus)
    written = {p.id for p in records() if p.automatic}
    why = [k for k in record_ids(members) if k not in written]
    if target:
        own = next((p.id for p in records() if p.justifies == ref(target)),None)
        why = [k for k in why if k != own]
    else:
        tests = [t for t in a.tests if paths.intersection(t.exercises)]
        paths.update(p for t in tests for p in [t.artifact] + t.exercises)
    said = [use(k,p,w) for k in sorted(members) for p in sorted(members) if g[p].kind == "term"
            for w in uses(g[k],g[p])]
    return snapshot(sorted(ref(g[k]) for k in members),why,fingerprints(a,paths),said)

def context(x):
    g = live_graph() | {x.id:revision_view(x)}
    return capture(rests(g[x.id],g),g,accepted(),x)

def slice(ids,g,a):
    return capture(design(ids,g),g,a)

def generation_basis(task,t,roots,g,a,writes=None):
    g = g | {k.id:revision_view(k) for k in roots}
    ids = design(ids_of(roots),g,task == "handoff")
    if task == "handoff":
        ids |= proves(ids_of(roots),g)
    if writes is None and task != "handoff":
        ids |= binders(t,g)
    elif writes:
        projected = g | {i.id:i for i in writes}
        for i in writes:
            ids |= binders(tier(i.id),projected,i)
    return capture(ids,g,a)
```

Promotion records editorial confirmation as a review evaluation. The justification it appends is provenance of that promotion, and no snapshot holds it (M8). A snapshot holds each use of a term's word by its requirements, so two snapshots are the same only while every such use stands.

```pseudo
def editorial(x):
    return any(e.kind == "review" and e.target == ref(x) for e in history("checks"))

def equivalent(a,b):
    while b.id == a.id and b.revision > a.revision and editorial(b):
        b = requirement_rev(b.id,state(b).base)
    return b == a

def same(old,new):
    return (old.code == new.code and old.uses == new.uses and len(old.requirements) == len(new.requirements)
            and all(equivalent(a,b) for a,b in zip(old.requirements,new.requirements)) and old.records == new.records)

def latest_review(x):
    for r in reversed(history("reviews")):
        if r.target == ref(x) and same(r.basis,context(x)):
            return r

def valid_review(r,x):
    a = x.author
    return (x in active() and r.target == ref(x) and known(r)
            and (x.origin == "human" or (known(a) and r.model != a.model and
                 (r.family != a.family or set(config.families) <= {a.family})))
            and same(r.basis,context(x)) and isinstance(r.agrees,bool)
            and (r.gap is None or nonblank(r.gap))
            and (nonblank(r.note) or (r.agrees and tier(x.id) != "system"))
            and (isinstance(r.same_meaning,bool) if x.base is not None else r.same_meaning is None))
```

**Method text**

| Task | Exact content in source order |
|---|---|
| All | codæ principles, result and problem report shapes, invariants and formats, transitive definitions from codæ and M2 |
| Requirement generation | Each tier’s M3 kinds, legend, relations, subjects, prefix and applicable EARS grammar. System adds container layers and decision record format |
| Review | Same tier content plus M4 criteria |
| Reading | M2 Contradiction and Reading, the M4 `contradictions` check, EARS grammar and the I7 solver table |
| Handoff | M7, M4 verified and its checks, test tags, bindings, configured runners and scopes, I7 `inputs_digest` |
| Walk | M6 decisions, holds and review walk |

```pseudo
def near(ids,t,g):
    out = set()
    for k in ids & g.keys():
        i = g[k]
        out.update(inputs(i,g) | exposed(i,g))
        for j in g.values():
            ps = set(j.derives_from)
            if k in ps or (tier(j.id) == t and ps.intersection(i.derives_from) & g.keys()):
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
              or (t in ("usm","ux","system") and i.kind == "bounded_context")
              or (t == "system" and (tier(i.id) == "system" or i.kind in
                  ("non_functional_requirement","product_constraint")))}
    around = near(targets,t,g)
    touched = []
    if task == "handoff":
        touched = [d for d in a.declared if inside(d.artifact,scope_paths(b))]
        around |= proves(ids_of(roots),g) | {k for d in touched for k in d.realizes if k in g}
    linked = targets if task == "review" else targets | {
        k for k in around if task == "handoff" or t == "system" or tier(k) == t}
    bases = [requirement_rev(x.id,x.base) for x in map(state,roots) if x.base is not None
             and (task == "review" or x.lifecycle == "pending")]
    return pack(task,t,roots,
                sorted(ref(live[k]) for k in common),
                sorted(ref(g[k]) for k in around - targets - common),
                record_ids(common | targets | around),
                [d for d in a.declared if d in touched or linked.intersection(d.realizes)],
                sorted(bases),sorted(ref(g[k]) for k in targets),
                key(latest_review(state(roots[0]))) if task == "round" else None)

def review_pack(x):
    return pack_for("review",tier(x.id),[ref(x)],context(x),live_graph(),accepted())
```

## I7. Checks

Each of `structural`, `realization` and `submission_findings` collects its own findings. A missing parent fails the edge. Live parents still meet kinds and maxima. Minima apply to complete sets. Kinds may change within the ID tier (M5).

```pseudo
def owners(p,g):
    return [i for i in g.values() if i.kind == "component" and inside(p,i.owns)]

def hosts(c,b,g):
    return (c.kind == "component" and container_layer(c,g) == "domain"
            and [k for k in c.derives_from if k in g and g[k].kind == "bounded_context"] == [b])

def structural(g,a):
    components = [i for i in g.values() if i.kind == "component"]
    for i in g.values():
        ps = [(k,g[k].kind) for k in i.derives_from if k in g]
        ok = valid_shape(i)
        if ok:
            groups,allowed = parts(i,True)
            for lo,hi,kinds in groups:
                allowed = allowed | kinds
                n = sum(kind in kinds for k,kind in ps)
                ok &= (hi is None or n <= hi) and (len(ps) < len(i.derives_from) or n >= lo)
            ok &= all(kind in allowed for k,kind in ps)
        if not ok:
            emit("graph","block",("shape",ps),i)
        for k in relatives(i):
            if k not in g:
                emit("graph","block",("missing",k),i)
        if i.id in closure([k for k,_ in ps],lambda k: set(g[k].derives_from) & g.keys()):
            emit("graph","block","cycle",i)
        for k in set(i.depends_on) & g.keys():
            if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")
                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):
                emit("graph","block",("dependency",k),i)
        for k,p in i.departs_from.items():
            if k in g and (g[k].kind != "constraint" or g[k].constraint_type != "default"):
                emit("graph","block",("departure",k),i)
            if p not in record_ids([i.id]):
                emit("graph","block",("departure record",k),i)
        for k in set(i.separates) & g.keys():
            if g[k].kind != "container":
                emit("graph","block",("separates",k),i)
        if is_ears(i) and not ears(i):
            emit("ears-form","block","syntax",i)
        if i.kind == "component":
            at = container_layer(i,g)
            if at in (None,"infrastructure") or sum(t == "bounded_context" for k,t in ps) != int(at == "domain"):
                emit("graph","block","hosting",i)
        if i.kind == "bounded_context":
            hs = [c for c in components if hosts(c,i.id,g)]
            if len(hs) > 1:
                emit("graph","block","multiple hosts",i,*hs)
    for c in components:
        for d in components:
            if c.id < d.id and (any(inside(p,d.owns) for p in c.owns)
                                or any(inside(p,c.owns) for p in d.owns)):
                emit("graph","block","overlap",c,d)
    terms = [i for i in g.values() if i.kind == "term"]
    for p in terms:
        for q in terms:
            if p.id < q.id and {fold(w) for w in p.words} & {fold(w) for w in q.words}:
                emit("graph","block","word",p,q)
    for v in a.artifacts:
        if v.role != "plan" and len(owners(v.ref,g)) != 1:
            emit("graph","block","ownership",v,*owners(v.ref,g))
    earlier,replaced = set(),{k for p in records() for k in p.supersedes}
    for p in records():
        design = {tier(k) == "system" for k in p.about}
        if p.id not in replaced and (
                len(design) > 1 or prefix(p.id) != ("ADR" if True in design else "PDR") or p.id in earlier
                or not set(p.about) <= known_ids() or not set(p.supersedes) <= earlier
                or (p.decision_id and not any(d.id == p.decision_id for d in history("decisions")))
                or (p.justifies and (p.justifies.id not in p.about or prefix(p.id) != "ADR"
                    or tier(p.justifies.id) != "system" or p.justifies not in history("promoted")))
                or (p.automatic and (not p.justifies or state(p.justifies).origin == "human"))):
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

def covered(i,tests,a=None):
    ts = [t for t in tests if i.id in tags(t,"ears")]
    if a and any(t not in ts and i.id in tags(t,"ears") for t in a.tests): return False
    return nonblank(i.untestable_reason) or bool(ts and (
        not (ears(i) and ears(i)[1]) or any(i.id in tags(t,"negative") for t in ts)))

def planned(g,a,blocks):
    if any(u.type == "plan_entry" for f in blocks for u in f.subjects):
        return set()
    cited = {k for e in plan(a) for k in citations(e)}
    def parents(k):
        return [p for p in g[k].derives_from if p in g and g[p].kind in ("epic","flow")]
    return {i.id for i in g.values() if i.kind == "story" and cited & closure([i.id],parents)}

def unrealized(g):
    out = {i.id for i in g.values() if nonblank(i.unrealized_reason)}
    while True:
        more = {i.id for i in g.values() if i.id not in out
                and set(i.derives_from) & g.keys() and set(i.derives_from) & g.keys() <= out}
        if not more: return out
        out |= more

def realization(g,a,blocks,ids):
    stories,quiet = planned(g,a,blocks),unrealized(g)
    def stands(c):
        return not any(names(f,c) and f.detail[:1] != ("missing",) for f in blocks)
    for k in ids & g.keys():
        i = g[k]
        if i.lifecycle != "current" or i.id in quiet: continue
        if i.kind == "story" and i.id not in stories:
            emit("coverage","incomplete","plan",i)
        for part in parts(i):
            if not any(c.kind in part and stands(c) for c in children(i,g)):
                emit("coverage","incomplete",("uncovered",part),i)
        if is_ears(i) and not covered(i,linked(i,g,a),a):
            emit("coverage","incomplete","tests",i)
    return result()

def inspect_graph(ids,x=None):
    g,a = live_graph(x),accepted()
    fs = structural(g,a)
    return evaluation("graph",ref(x) if x else None,sorted(ids),sorted(ref(i) for i in g.values()),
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

**Submission projection**

```pseudo
def overlay(a,s):
    rows = {v.ref:v for v in a.artifacts}
    given = {v.ref for v in s.artifacts}
    for v in s.artifacts:
        if sum(u.ref == v.ref for u in s.artifacts) == 1:
            if v.rev is None:
                rows.pop(v.ref,None)
            else:
                rows[v.ref] = v
    vs = [v for v in s.artifacts if v.rev is not None and v == live_artifact(s,v.ref)]
    g,zs = read_code(s,vs)
    ds = a.declared
    if s.declared is not None:
        ids = replacements(s,a,g)
        ds = [d for d in ds if not ids.intersection(ids_of(owners(d.artifact,g)))] + s.declared
    tests = [t for t in a.tests if t.artifact not in given]
    tests.extend(t for t in s.tests if live_artifact(s,t.artifact))
    return code_snapshot(list(rows.values()),tests,ds,[z for z in a.links if z.path not in given]+zs)

def live_artifact(s,p):
    rows = [v for v in s.artifacts if v.ref == p]
    return rows[0] if len(rows) == 1 and rows[0].rev is not None else None

def criteria(ids,g):
    return {k for k in proves(ids,g) if is_ears(g[k])}

def scope_paths(b):
    return {p for t in b.requirements for p in revision_view(t).owns}

def slice_current(h,g,a):
    b = generation_basis("handoff",None,[ref(g[k.id]) for k in h.governing if k.id in g],g,a)
    return same(h.slice,b)

def changed(a,b):
    paths = {v.ref for v in a.artifacts + b.artifacts if v.role != "plan"}
    return {p for p in paths if fingerprints(a,[p]) != fingerprints(b,[p])}

def plan_changed(s,a):
    return any(v.role == "plan" and v not in a.artifacts for v in s.artifacts)

def impact(s,a,b,g):
    paths = changed(a,b) | {t.artifact for t in s.tests}
    ids = {c.id for p in paths for c in owners(p,g)}
    for code in (a,b):
        ids.update(z.target for z in links(code) if z.path in paths)
        for t in code.tests:
            if t.artifact in paths or paths.intersection(t.exercises):
                ids.update(tags(t,"ears"))
                ids.update(c.id for p in t.exercises for c in owners(p,g))
    return ids

def wrote(a,b):
    paths = changed(a,b)
    before,after = ([(z.source,z.path,z.target) for z in links(code)] for code in (a,b))
    return {z[2] for z in before + after if before.count(z) != after.count(z)} | {
        k for t in b.tests if t.artifact in paths for k in tags(t,"ears")}

def guard(t,s,a):
    return not s.hotfix and t in a.tests and not tags(t,"ears").intersection(s.criteria)

def supplements(q,s):
    return subject("submission",s.work_id,s.follows) in q.subjects

def scope(s,h,a,b,g,replan):
    ids = impact(s,a,b,g)
    if replan and not plan(b):
        emit("graph","block","plan",s)
    cited = {k for e in plan(b) for k in citations(e)} if replan else set()
    mine = wrote(a,b) & g.keys()
    need = set(h.criteria) & g.keys() if h else {k for k in mine if is_ears(g[k])}
    if not unique([v.ref for v in s.artifacts]):
        emit("graph","block","inventory",s)
    for v in s.artifacts:
        if any(u.ref == v.ref and u.role != v.role for u in a.artifacts):
            emit("graph","block","changed role",v)
    for p in sorted(changed(a,b)):
        if h and not inside(p,h.write_scope):
            emit("graph","block",("write scope",p),s)
    if (s.hotfix != (h is None) or not nonblank(s.work_id) or
            (attempts(s.work_id) and not any(q.id in s.answers and supplements(q,s)
                                             for q in outstanding()))):
        emit("graph","block","work identity",s)
        return ids,need,None
    if h:
        expected = h.slice.requirements
        own = [t for t in h.pack.common if any(t.id in d.realizes for d in h.signatures)]
        allowed = need | {t.id for t in expected + h.pack.near + own if in_force([t]) and not is_ears(g[t.id])}
        if not slice_current(h,g,a) or not cited <= ids_of(expected) or not mine <= allowed:
            emit("graph","block","refresh",s)
            return ids,need,None
    else:
        expected = slice(ids | cited,g,a).requirements
    if s.input_revisions != expected:
        emit("graph","block","governing revisions",s)
        return ids,need,None
    return ids,need,capture(ids_of(expected),g,b)

def tagged(t,g):
    ids,neg = tags(t,"ears"),tags(t,"negative")
    return (bool(ids) and len(ids)+len(neg) == len(t.tags) and neg <= ids
            and all(k in g and is_ears(g[k]) for k in ids)
            and all(ears(g[k]) and ears(g[k])[1] for k in neg))

def inputs_digest(s):
    return hash_json([s.work_id, sorted(s.input_revisions),
                      sorted(((a.ref,a.rev) for a in s.artifacts),key=lambda pair: pair[0])])

def covers(r,paths):
    return r.scope == "workspace" or any(inside(p,[r.scope]) or inside(r.scope,[p]) for p in paths)

def runners(s):
    return [r for r in config.runners if covers(r,{v.ref for v in s.artifacts})]

def run(s,g,a,b):
    valid,good = [],set()
    scoped = {p.id:p for p in runners(s)}
    digest,rows = inputs_digest(s),s.runs or []
    def sound(r):
        return r.inputs == digest and r.outcome in ("pass","fail")
    for v in s.artifacts:
        if not known(v):
            emit("run","incomplete","attribution",v)
    for o in s.runner_outcomes:
        if o.runner not in scoped:
            invalid(s,o)
    for k,p in scoped.items():
        os = [o for o in s.runner_outcomes if o.runner == k]
        failed = any(r.runner == k and r.outcome == "fail" for r in rows)
        if not os:
            emit("run","incomplete","runner",s,p)
        elif len(os) != 1 or not sound(os[0]) or (p.family == "tests" and failed != (os[0].outcome == "fail")):
            invalid(s,*os)
        elif p.family == "tests":
            good.add(k)
        elif os[0].outcome == "fail":
            emit("run","block","runner failed",s,p)
    if s.runs is None and (s.tests or any(v.role != "plan" for v in s.artifacts)):
        emit("run","incomplete","runs",s)
    for r in rows:
        if (r.test_id not in ids_of(s.tests) or not sound(r)
                or r.runner not in scoped or scoped[r.runner].family != "tests"):
            invalid(s,r)
    for t in b.tests:
        if t not in s.tests and reaches(changed(a,b),t,g):
            emit("run","block","not run",t)
    for t in s.tests:
        v = live_artifact(s,t.artifact)
        code = [live_artifact(s,p) for p in t.exercises]
        rs = [r for r in rows if r.test_id == t.id]
        if (not nonblank(t.id) or sum(u.id == t.id for u in s.tests) != 1 or not v
                or v.role != "test" or not code or any(not c or c.role != "code" for c in code)):
            invalid(s,t)
        elif not all(known(w) for w in [v]+code):
            emit("run","incomplete","authorship",t)
        elif any(v.family == c.family for c in code) or (s.runs is not None and len(rs) != 1):
            invalid(s,t)
        elif (rs and rs[0].runner in good and sound(rs[0]) and s.basis
              and unique([v.ref for v in s.artifacts]) and (guard(t,s,a) or tagged(t,g))):
            valid.append(rs[0])
            if rs[0].outcome == "fail":
                emit("run","block","test failed",t)
    build = {"Cargo.toml","Cargo.lock","config.toml","build.rs"}
    if (any(v.role == "code" and bound_path(v.ref,g) and v.rev for v in s.artifacts)
            or (any(p.split("/")[-1] in build for p in changed(a,b))
                and any(v.role == "code" and bound_path(v.ref,g) for v in a.artifacts))):
        if s.ci_evidence is False:
            emit("run","block","inactive assertions",s)
        elif s.ci_evidence is not True:
            emit("run","incomplete","build",s)
    return valid

def invalid(*xs):
    emit("run","block","invalid_evidence",*xs)

def replacements(s,a,g):
    paths = {v.ref for v in s.artifacts if v.role == "code" and bound_path(v.ref,g)
             and v not in a.artifacts}
    paths |= {d.artifact for d in s.declared or []}
    return {c.id for p in paths for c in owners(p,g)}

def signatures(s,a,b,g):
    ids = replacements(s,a,g)
    for d in s.declared or []:
        v = live_artifact(s,d.artifact)
        if not v or v.role != "code" or not bound_path(d.artifact,g):
            emit("signatures","block","declaration scope",d)
    missing = bool(ids) and s.declared is None and not a.declared and not any(
        w.verdict == "accept" and w.declared is not None for w in work().values())
    if missing:
        emit("signatures","incomplete","declaration",s)
    for d in b.declared:
        if not d.realizes:
            emit("signatures","block","realization",d)
    actual = extract(b)
    if not unique([d.path for d in b.declared]) or not unique([d.path for d in actual or []]):
        emit("signatures","block","duplicate",s)
    if actual is None:
        emit("signatures","incomplete","extraction",s)
    elif not missing and normalized(actual) != normalized(b.declared):
        emit("signatures","block","mismatch",s)

def submission_findings(s):
    g,a = live_graph(),accepted()
    b,h = overlay(a,s),handoff_for(s.work_id)
    replan = plan_changed(s,a)
    ids,need,s.basis = scope(s,h,a,b,g,replan)
    s.criteria = sorted(need)
    for t in s.tests:
        if not guard(t,s,a) and not tagged(t,g):
            emit("coverage","block","tags",t)
    for k in need - unrealized(g):
        if not covered(g[k],s.tests + linked(g[k],g,b),b):
            emit("coverage","block","tests",g[k])
    s.valid_runs = run(s,g,a,b)
    signatures(s,a,b,g)
    fs = result()
    before,after = structural(g,a),structural(g,b)
    relevant = ids_of(s.input_revisions) & g.keys()
    fs += [f for f in after if f not in before
           or any(names(f,g[k]) for k in relevant)
           or any(u.type == "relation" or (replan and u.type == "plan_entry")
                  for u in f.subjects)]
    if s.basis and any(f.detail == "runner failed" for f in fs):
        ids.update(ids_of(s.basis.requirements))
    if replan and not fs:
        ids |= planned(g,a,before) ^ planned(g,b,after)
    return evaluation("submission",None,[],sorted(ref(i) for i in g.values()),
                      ["graph","ears-form","coverage","run","signatures"],fs),ids

```

A test's outcome follows its requirement and what was run. A pass counts for a requirement its test names where the submission answered for the requirement (`criteria`), while what the requirement says (`says`) stands as the check of that submission read it and no accepted work has reached the test (`reaches`). Accepted work that reaches the test keeps the pass by running the test again. A failure counts where its own submission changed none of what was run, and it lasts until accepted work does or the requirement changes its meaning.

```pseudo
def says(i,g):
    m = closure({i.id},lambda k: [p.id for p in g.values() if uses(g[k],p) or (
        is_ears(g[k]) and (p.id in g[k].depends_on or p.id in g[k].derives_from
                           and p.kind in ("aggregate","screen","container","component")))])
    return [(g[k],[uses(g[k],g[p]) for p in sorted(m)]) for k in sorted(m)]

def shown(s,i,g):
    c = next(c for c in lines() if c.id == s.change_id)
    then = {k.id:revision_view(k) for k in c.checks[0].inputs}
    was,now = says(then[i.id],then),says(i,g)
    return all(equivalent(ref(a),ref(b)) and u == v for (a,u),(b,v) in zip(was,now))

def linked(i,g,a):
    code,held = code_snapshot([],[],[],[]),[]
    for s in work().values():
        if s.verdict != "accept": continue
        b = overlay(code,s)
        stood,held = held,[t for t in held if not reaches(changed(code,b),t,g)]
        code = b
        mine = [t for t in s.tests if i.id in tags(t,"ears")]
        if mine and shown(s,i,g):
            held += [t for t in mine if i.id in s.criteria or t in stood]
    return [t for t in held if t in a.tests]

def reaches(paths,t,g):
    hit = {c.id for p in paths for c in owners(p,g)}
    return bool(paths.intersection([t.artifact] + t.exercises)
                or hit & basis({c.id for p in t.exercises for c in owners(p,g)},g))

def touches(paths,s,k,g):
    if len(k) == 2:
        return any(reaches(paths,t,g) for t in s.tests if t.id == k[1])
    return any(covers(r,[p]) and ids_of(owners(p,g)) & ids_of(s.basis.requirements)
               for r in config.runners if r.id == k[2] for p in paths)

def failures(x):
    g,a,failed = live_graph(x),code_snapshot([],[],[],[]),[]
    for s in work().values():
        if not s.basis: continue
        b = overlay(a,s)
        paths = changed(a,b)
        if s.verdict == "accept":
            failed = [(p,k) for p,k in failed if not touches(paths,p,k,g)]
            a = b
            continue
        c = next(c for c in lines() if c.id == s.change_id)
        seen = [(c.id,r.test_id) for r in s.valid_runs if r.outcome == "fail" and any(
                    t.id == r.test_id and x.id in tags(t,"ears") for t in s.tests)]
        if x.id in ids_of(s.basis.requirements):
            seen += [(c.id,"runner",f.subjects[-1].ref) for f in c.checks[0].findings
                     if f.detail == "runner failed" and any(
                         r.id == f.subjects[-1].ref and covers(r,revision_view(x).owns) for r in config.runners)]
        if any(equivalent(i,ref(x)) for i in c.checks[0].inputs):
            failed += [(s,k) for k in seen if not touches(paths,s,k,g)]
    return [k for p,k in failed]
```

**Contradictions**

A reading judges what all EARS requirements say together, as the graph will stand once its pending revisions are in force. A revision that is read while it is pending is read once: its promotion leaves what was read unchanged. Two families read, each in a fresh context, or as many as are configured. What a model sees goes to a human at once. What the solver finds goes to a human where it follows from every translation, so that the error of one translator stays out.

```pseudo
def drafted():
    g = {}
    for x in sorted(active(),key=lambda y:(y.id,y.revision)):
        g.pop(x.id,None)
        if not revision_view(x).removed:
            g[x.id] = revision_view(x)
    return g

def statements(g):
    return {k for k in g if is_ears(g[k])}

def stated():
    g = drafted()
    return capture({j.id for k in statements(g) for j,_ in says(g[k],g)},g,code_snapshot([],[],[],[]),closed=True)

def made():
    b = stated()
    return [r for r in history("readings") if same(r.basis,b)]

def unread():
    if len(statements(drafted())) < 2: return []
    read = {r.family for r in made()}
    if not config.families: return [] if read else [None]
    return [f for f in config.families[:2] if f not in read]

def reading_pack(family):
    b,last = stated(),[r for r in history("readings") if family in (None,r.family)]
    return pack("reading",None,[],[],[],b.records,[],[],b.requirements,key(last[-1]) if last else None)

def valid_reading(r):
    ids = statements(drafted())
    return (known(r) and (r.family in unread() or None in unread()) and same(r.basis,stated())
            and set(r.translation.formulas) == ids and solve(r.translation) is not None
            and all(nonblank(p.situation) and len(p.ids) > 1 and unique(p.ids) and set(p.ids) <= ids
                    for p in r.seen))

def contradictions():
    rs = made()
    both = [] if unread() else [p for p in rs[0].solved if all(
        any(set(p.ids) == set(q.ids) for q in r.solved) for r in rs[1:])]
    return [p for r in rs for p in r.seen] + both
```

| Solver | Rule |
|---|---|
| Language | SMT-LIB 2, settled by Z3 |
| Vocabulary | `declarations` declares one symbol, named in the words of the contract, for each term, aggregate, entity, value object and actor the requirements speak of and for each property and action they give it. Requirements that use one term share its symbol, and distinct meanings have distinct symbols. The name of a symbol of the outcome, what the system then does, ends in `!`. Every other symbol belongs to the situation, what holds before the system responds |
| Formula | `condition` joins the `Where`, `While`, `When` and `If` clauses and is true where there are none. `response` states what the requirement then demands of the outcome, for an invariant in every state |
| Facts | `facts` holds what the requirements take for granted and leave unsaid, each as one sentence and one formula, such as that a refused request changes nothing. The situation of a contradiction that rests on a fact quotes its sentence |
| Query | Requirements contradict each other where some situation that the facts allow meets every condition, and no outcome in it meets the facts and every response. The condition is met in that situation, so requirements whose triggers never occur together do not contradict each other |
| Result | Each minimal set found. A result without contradictions shows none of the requirements to be free of them |
| Carrying on | A formula stands while what its requirement says stands. A reading starts from its family's last translation and translates what changed |

**Rust binding**

| Part | Rule |
|---|---|
| Surface | Component-owned `.rs`, every `pub` signature by qualified owner and name. `syn` 2 without expansion. Public signatures that a macro produces make extraction incomplete |
| Equality | Visibility, ordered parameter types, result and generic constraints modulo formatting |
| Assertions | `contracts` 0.6.11 trailing messages name EARS IDs. Preconditions bind callers. Unwanted conditions require responses |
| `ci_evidence` | True for tested build and manifest preserving assertions and triggering a deliberate violation probe, false if either fails, unknown otherwise. `debug_*` requires debug assertions, `test_*` the test harness |

## I8. Work and responses

Import calls `generate("import",t,roots,paths=paths)` for its tier with the roots it was given, possibly none, and the `generate` operation takes every other task. Both pass the same admission. The draft receives request outcomes with its pack.

```pseudo
def revision_basis(i,own,g,a):
    return capture(set(relatives(i)) - own,g,a)

def admissible(u,z,g,p):
    if not z.ok or not known(z): return False
    if u.task == "handoff":
        return not z.requirements and nonblank(z.goal) and all(
            xs and all(nonblank(v) for v in xs) for xs in (z.reasons,z.invariants))
    own = ids_of(z.requirements)
    if len(own) != len(z.requirements) or (own and u.task != "derive" and not nonblank(z.reason)):
        return False
    read = ids_of(p.targets + p.common + p.near)
    scan = u.task == "import"
    if scan and (not z.summary or z.summary.candidates != len(own) or own & known_ids()):
        return False
    eligible = read | own if scan else read
    for i in z.requirements:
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

def generate(task,t,roots,answer_ids=[],paths=[]):
    scan_task = task == "import"
    c = open_change(entry_tier=None if task == "handoff" else t)
    g,a = live_graph(),accepted()
    require(len(ids_of(roots)) == len(roots) and all(lookup(k) in active() for k in roots))
    if task in ("derive","handoff"):
        require(roots and all(lookup(k) == current(k.id) for k in roots))
    if task == "handoff":
        require(ids_of(roots) <= g.keys())
    if task == "upward":
        require(roots)
    if task == "round":
        require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))
    b = generation_basis(task,t,roots,g,a)
    p = pack_for(task,t,roots,b,g,a)
    seed = lines()[0].seed if t == "intent" or scan_task else None
    qs = [q for q in outstanding() if q.id in answer_ids]
    def addressed(u):
        h = handoff_for(u.ref)
        return ids_of(h.governing) <= ids_of(roots) if h else requirement_rev(u.ref,u.revision) in roots
    require(all(addressed(u) for q in qs for u in q.subjects))
    z = draft(task,t,roots,p,seed,paths,qs)
    u = generation(task,t,roots,b,[],z.model,z.family,"failed",z.reason,None,z.summary)
    c.generations.append(u)
    if admissible(u,z,g,p):
        u.outcome = "ok"
        if task == "handoff":
            u.work_id = fresh_work_id()
            scope = sorted(scope_paths(b))
            h = handoff(c.schema,u.work_id,roots,b,p,[d for d in a.declared if inside(d.artifact,scope)],
                        z.goal,z.reasons,sorted(criteria(ids_of(roots),g)),scope,z.invariants)
            append_work(h)
            match_answers(c,answer_ids,h)
        else:
            names = {i.id:new_id(prefix(i.id)) for i in z.requirements if i.id not in known_ids()}
            requirements = [renamed(i,names) for i in z.requirements]
            u.inputs = generation_basis(task,t,roots,g,a,requirements)
            origin = {"derive":"downward","repair":"agent","round":"agent"}.get(task,task)
            view = g | {k.id:revision_view(k) for k in roots}
            for i,drafted in zip(requirements,z.requirements):
                x = create(i,origin,model_ref(z.model,z.family),revision_basis(i,ids_of(requirements),view,a),
                           z.evidence[drafted.id] if scan_task else None)
                u.outputs.append(ref(x))
                if sources(x):
                    x.approved_by = sources(x)[-1].approved_by
            match_answers(c,answer_ids,u,qs)
    if scan_task:
        c.checks.append(evaluation("import",None,paths,u.inputs.requirements,[],[]))
    reconcile_pass(c,ids_of(u.outputs),False)
    return u

def check_supplement(n):
    p = (attempts(n.work_id) or [None])[-1]
    require(p and p.verdict is None)
    def named(v):
        u = next((u for u in n.authors if (u.ref,u.rev,u.role) == (v.ref,v.rev,v.role)),v)
        return artifact(v.ref,v.rev,v.role,v.model if nonblank(v.model) else u.model,
                        v.family if nonblank(v.family) else u.family)
    return check_submission(submission(
        p.schema,p.work_id,p.hotfix,None,n.answers,p.input_revisions,[named(v) for v in p.artifacts],
        p.declared,p.tests,p.runs if n.runs is None else n.runs,n.runner_outcomes or p.runner_outcomes,
        p.ci_evidence if n.ci_evidence is None else n.ci_evidence),p)

def check_submission(s,p=None):
    c = open_change(entry_tier="code",work_id=s.work_id)
    s.change_id,s.follows = c.id,p.change_id if p else None
    e,ids = submission_findings(s)
    c.checks.append(e)
    s.verdict = ("reject" if any(f.disposition == "block" for f in e.findings)
                 else None if e.findings else "accept")
    match_answers(c,s.answers,s)
    append_work(s)
    if s.verdict != "accept" and all(f.detail != "work identity" for f in e.findings):
        kind = "handoff" if s.verdict == "reject" and not s.hotfix else "evidence"
        g,a = live_graph(),accepted()
        b,h = overlay(a,s),handoff_for(s.work_id)
        roots = (ids_of(s.input_revisions) if s.verdict is None else impact(s,a,b,g) if s.hotfix else
                 ids_of(h.governing) | wrote(a,b) | {i.id for p in changed(a,b) for i in owners(p,g)})
        ask(c,kind,[subject("submission",s.work_id,c.id)],
            capture(roots,g,a),e.findings)
    reconcile_pass(c,ids,False)
    return s.verdict
```

**Responses** match the prefix before staging. Locators include the staged response.

```pseudo
def outstanding():
    done = ids_of(history("answers"))
    return [q for q in history("requests") if q.id not in done and matches(q)]

def requests_for(x):
    return [q for q in outstanding() if subject("requirement",x.id,x.revision) in q.subjects]

def asked(x,k,detail,answered=False):
    done = ids_of(history("answers"))
    return any((q.id in done) == answered and (q.kind,q.detail) == (k,detail)
               and subject("requirement",x.id,x.revision) in q.subjects for q in history("requests"))

def fulfilled(x,k,detail):
    return asked(x,k,detail,True)

def ask(c,k,subjects,b,detail):
    for q in outstanding():
        if (q.kind,q.subjects,q.detail) == (k,subjects,detail) and same(q.basis,b):
            return
    q = request(new_id("REQ"),k,subjects,b,detail)
    c.requests.append(q)
    send(q)

def need(c,x,k,detail):
    ask(c,k,[subject("requirement",x.id,x.revision)],context(x),detail)

def code_paths(a,id):
    paths = {z.path for z in links(a) if z.target == id}
    paths.update(p for t in a.tests if id in tags(t,"ears") for p in t.exercises)
    return {v.ref for v in a.artifacts if v.role == "code" and (
        v.ref in paths or id in ids_of(owners(v.ref,live_graph())))}

def matches(q,v=None):
    u,k,d = q.subjects[0],q.kind,q.detail
    if u.type == "graph":
        if v is None: return same(q.basis,stated()) and d in unread()
        return isinstance(v,reading) and d in (None,v.family)
    g,a = live_graph(),accepted()
    ok = isinstance(v,submission) and v.verdict == "accept"
    if u.type == "submission":
        old,ids = work()[u.revision],ids_of(q.basis.requirements)
        if v is None:
            return attempts(u.ref)[-1] == old and same(q.basis,capture(ids,g,a))
        if old.verdict is None:
            return isinstance(v,submission) and supplements(q,v)
        if k == "handoff":
            h = handoff_for(u.ref)
            return (isinstance(v,handoff) and v.work_id != u.ref
                    and ids_of(h.governing) <= ids_of(v.governing)
                    and ids <= ids_of(v.slice.requirements) and slice_current(v,g,a))
        return (ok and v.hotfix and v.work_id != u.ref and ids <= ids_of(v.basis.requirements)
                and {p.ref for p in old.artifacts} <= {p.ref for p in v.artifacts})
    if u.type != "requirement":
        return d in structural(g,a) if v is None else ok and d not in structural(g,overlay(a,v))
    t = requirement_rev(u.ref,u.revision)
    x = state(t)
    due = {i.id for i in children(t,g) if tier(i.id) == d}
    if v is None:
        return x in active() and same(q.basis,context(x)) and (k,d) in owes(x,findings_about(x))
    if k == "review":
        return isinstance(v,review) and v.target == t
    if k in ("code","evidence"):
        if not ok: return False
        b,i = overlay(a,v),revision_view(t)
        if k == "evidence" and d.detail == "plan":
            return plan_changed(v,a) and t.id in planned(g,b,[])
        return (t in v.basis.requirements and (not is_ears(i) or (t.id in v.criteria and covered(i,v.tests)))
                and (k != "code" or changed(a,b) & (code_paths(a,t.id) | code_paths(b,t.id))))
    if not isinstance(v,generation) or v.outcome != "ok" or t not in v.roots:
        return False
    clean = [revision_view(o) for o in v.outputs if not guards(state(o))]
    if k == "repair":
        return t.id in ids_of(clean) and v.task == ("round" if d == "reviewed alternative" else "repair")
    if k == "derive":
        return (v.task == "derive" and v.roots[0] == t and v.tier == d
                and len(clean) == len(v.outputs) and due <= ids_of(clean))
    return v.task == "derive" and any(t.id in i.derives_from and
        (isinstance(d,str) or i.kind in d.detail[1]) for i in clean)

def match_answers(c,ids,v,qs=None):
    if qs is None:
        qs = [q for q in outstanding() if q.id in ids] if ids else []
    if unique(ids) and len(qs) == len(ids) and all(matches(q,v) for q in qs):
        if isinstance(v,review):
            c.reviews.append(v)
        if isinstance(v,reading):
            c.readings.append(v)
        for q in qs:
            c.answers.append(answer(q.id,key(v)))
            if q.kind == "realization" and isinstance(q.detail,str) and prefix(q.detail) == "CHG":
                u = q.subjects[0]
                count_round(c,state(requirement_rev(u.ref,u.revision)))
        return True
    return False
```

## I9. Reconciliation

**Authority**

```pseudo
def direct(x):
    d = decision_for(x)
    return bool(d and d.action == "accept" and ref(x) in d.targets)

def lineage(x):
    u = generation_of(x)
    return (u is not None and u.outcome == "ok" and x.sources is not None
            and x.author == model_ref(u.model,u.family))

def in_force(keys):
    return all(current(k.id) and equivalent(k,ref(current(k.id))) for k in keys)

def import_ready(x):
    rank = dict(intent=0,prd=1,domain=2,usm=3,ux=4,system=5)
    intended = {k.id:k for k in x.sources.requirements + generation_of(x).outputs}
    earlier = [k for k in revision_view(x).depends_on if rank[tier(k)] < rank[tier(x.id)]]
    return (not any(y.origin == "import" and y.lifecycle == "pending" and rank[tier(y.id)] < rank[tier(x.id)]
                    for y in active())
            and in_force([intended[p] for p in earlier])
            and in_force([intended[p] for p in revision_view(x).derives_from]))

def meant(x):
    while editorial(x):
        x = state(requirement_rev(x.id,x.base))
    return x

def sources(x):
    u,i = generation_of(x),revision_view(x)
    if x.base is None:
        return [state(u.roots[0])] if x.origin == "downward" else []
    if x.origin not in ("downward","agent"):
        return []
    old,g = requirement_rev(x.id,x.base),live_graph()
    at = {k:n for n,c in enumerate(lines()) for k in c.promoted}
    seen = [k for r in history("reviews") if r.target == old and r.agrees for k in r.basis.requirements]
    views = [revision_view(old)] + ([] if human_decided(tier(x.id)) else [i])
    ups = [current(k) for k in {k for v in views for k in set(relatives(v)) | binders(tier(x.id),g,v) | exposed(v,g)}]
    return sorted((meant(s) for s in ups if s and at[ref(meant(s))] > at[old]
                   and not any(equivalent(k,ref(s)) for k in seen)),key=lambda s:at[ref(s)])

def unwritten(u,g):
    for k in u.outputs:
        if in_force([k]):
            g = {j:v for j,v in g.items() if j != k.id}
            if state(k).base is not None:
                g[k.id] = revision_view(requirement_rev(k.id,state(k).base))
    return g

def cascade(x):
    if (not lineage(x) or len(pending(x.id)) != 1 or opposed(x) or (x.base is None and human_decided(tier(x.id)))
            or x.approved_by not in [s.approved_by for s in sources(x)]):
        return False
    u,i = generation_of(x),revision_view(x)
    if i.unrealized_reason != (revision_view(requirement_rev(x.id,x.base)).unrealized_reason if x.base else None):
        return False
    g,a = unwritten(u,live_graph()),accepted()
    roots = [ref(current(k.id)) for k in u.roots]
    writes = list(map(revision_view,u.outputs))
    return (in_force([k for k in u.outputs if k.id in relatives(i)])
            and same(u.inputs,generation_basis(u.task,u.tier,roots,g,a,writes))
            and same(x.sources,revision_basis(i,ids_of(writes),g | {k.id:revision_view(k) for k in roots},a)))

def deferral(x):
    ds = [d for d in history("decisions") if ref(x) in d.targets and not on_contradiction(d)]
    return ds[-1] if ds and ds[-1].action == "defer" else None

def holds(x):
    reasons = [str(f) for f in guards(x)]
    if deferral(x):
        reasons.append("deferred")
    if x.origin == "human":
        return reasons
    if not known(x.author) or not lineage(x):
        return reasons + ["replace with attributed generation"]
    if x.origin == "import" and not import_ready(x):
        reasons.append("resolve earlier tiers or replace from current parents")
    if tier(x.id) == "system":
        r = latest_review(x)
        if not r:
            reasons.append("independent design review")
        elif x.origin == "downward" and not r.agrees:
            reasons.append("reject or replace by human edit or reviewed alternative")
        elif x.origin != "downward" and not nonblank(generation_of(x).reason):
            reasons.append("replace with justified proposal")
    return reasons

def eligibility(x):
    unmet = holds(x)
    if direct(x):
        return not unmet,"held" if unmet else None,unmet
    fs,r = [str(f) for f in guards(x)],latest_review(x)
    k = "proposal" if x.origin in ("import","upward","agent") else "approval"
    return (bool(cascade(x) and not unmet and r and r.agrees),
            None if cascade(x) and not fs and not deferral(x) else k,fs or ["direct decision"])

def rewording(x):
    old = current(x.id)
    return bool(old and fields(revision_view(old)) == fields(revision_view(x)))

def approved(x):
    return (x.lifecycle == "pending" and eligibility(x)[0]
            and (latest_review(x) is not None or not rewording(x)))

def promote(x,c):
    old,r = current(x.id),latest_review(x)
    if old:
        if r and r.agrees and r.same_meaning and fields(revision_view(old)) == fields(revision_view(x)):
            c.checks.append(evaluation("review",ref(x),[key(r)],r.basis.requirements,["review"],[]))
        set_lifecycle(old,"superseded")
    set_lifecycle(x,"current")
    c.promoted.append(ref(x))
    for p in pending(x.id):
        set_lifecycle(p,"retired")
    if tier(x.id) == "system" and x.origin != "human":
        append_adr(x,r.note if x.origin == "downward" else generation_of(x).reason)
        c.records.append(records()[-1].id)

def digest(since_change_id):
    return [k for c in lines() if not since_change_id or int(c.id[4:]) > int(since_change_id[4:])
            for k in c.promoted if not direct(state(k))]
```

**Rulings** bind one issue on one review. Replacement binds the revision.

```pseudo
def rulings(k):
    return [d for d in history("decisions") if d.cites and entry(d.entry_id).type == k]

def on_contradiction(d):
    return bool(d.entry_id) and entry(d.entry_id).type == "contradiction"

def ruled_out(x):
    return [d for d in history("decisions") if on_contradiction(d) and d.action == "reject"
            and x.id in d.redirect and any(equivalent(k,ref(x)) for k in d.targets)]

def replacing(x):
    return bool(ruled_out(x)) or any(d.action == "reject" and ref(x) in d.targets
               for d in rulings("dispute"))

def unresolved(r,k):
    if not r or not (r.gap if k == "gap" else not r.agrees): return False
    if k == "dispute" and replacing(state(r.target)): return False
    if k == "gap" and r.target.id in unrealized(live_graph()): return False
    return not any(d.action == "accept" and d.cites == key(r) for d in rulings(k))

def entry_open(q):
    if any(d.entry_id == q.id and d.action != "defer" for d in history("decisions")):
        return False
    if q.type == "report": return True
    if q.type == "contradiction":
        return all(k in map(ref,active()) or in_force([k]) for k in q.targets)
    x = state(q.targets[0])
    if x not in active(): return False
    if q.type in ("dispute","gap"):
        r = latest_review(x)
        return unresolved(r,q.type) and key(r) in q.reasons and not replacing(x)
    return x.lifecycle == "pending" and eligibility(x)[1] == q.type

def raise_entry(c,k,x,reasons,refs=[]):
    ts = [ref(x)] if x else []
    q = next((e for e in entries() if e.type == k and e.targets == ts and entry_open(e)
              and (ts or (refs == e.refs and reasons == e.reasons))),None)
    if not q:
        barred = k == "held" or (k == "dispute" and x.lifecycle == "pending"
                                 and x.origin == "downward" and tier(x.id) == "system")
        options = ["reject","defer"] if barred else ["accept","reject","defer"]
        q = attention_entry(new_id("ATT"),k,ts,refs,[],options)
    q.reasons.extend(s for s in reasons if s not in q.reasons)
    put(c,q)

def oppose(c,p):
    g = drafted()
    ts = sorted(ref(g[k]) for k in p.ids)
    def about(q):
        return len(q.targets) == len(ts) and all(equivalent(a,b) for a,b in zip(q.targets,ts))
    q = next((e for e in entries() if about(e)),None) or attention_entry(
        new_id("ATT"),"contradiction",ts,[],[],["accept","reject","defer"])
    if entry_open(q) and p.situation not in q.reasons:
        q.reasons.append(p.situation)
        put(c,q)
    return set(p.ids)

def opposed(x):
    return any(q.type == "contradiction" and entry_open(q) and any(equivalent(k,ref(x)) for k in q.targets)
               and (x.lifecycle == "pending" or in_force(q.targets)) for q in entries())

def waiting(x,k=None):
    return any(ref(x) in q.targets and (not k or q.type == k) and entry_open(q) for q in entries())

def valid(d):
    q = entry(d.entry_id)
    if not nonblank(d.by) or not nonblank(d.reason) or d.action not in ("accept","reject","defer"):
        return False
    given = []
    for k in d.targets:
        xs = [x for x in pending(k) if x.origin == "human"] if isinstance(k,str) else [lookup(k)]
        if len(xs) != 1 or not xs[0]: return False
        given.append(ref(xs[0]))
    if d.entry_id and (not q or not entry_open(q) or d.action not in q.options or
                       (given and given != q.targets)):
        return False
    d.targets,d.cites = list(q.targets) if q else given,None
    if not d.targets:
        return bool(q and q.type == "report" and not d.redirect)
    if d.action == "reject" and not d.redirect: return False
    if d.action == "reject" and on_contradiction(d) and not set(d.redirect) & ids_of(d.targets): return False
    if d.redirect and (not set(d.redirect) <= known_ids() or
                       (d.action == "accept" and (not q or q.type != "dispute"))):
        return False
    return all(state(k).lifecycle == "pending" or (q and q.type in ("dispute","gap","contradiction"))
               for k in d.targets)

def decide(c,ds):
    if (not all(valid(d) for d in ds)
            or not unique([k for d in ds if not on_contradiction(d) for k in d.targets])
            or not unique([d.entry_id for d in ds if d.entry_id])
            or not unique([k.id for d in ds if d.action == "accept" and not on_contradiction(d) for k in d.targets])):
        refuse(ds)
        return set()
    ids = set()
    for d in ds:
        d.id = new_id("DEC")
        ids.update(d.redirect or [])
        for k in d.targets:
            x = state(k)
            ids.add(x.id)
            if on_contradiction(d):
                if x.lifecycle == "pending" and d.action == "reject" and x.id in d.redirect:
                    set_lifecycle(x,"retired")
                continue
            x.rounds,x.round_start = 0,None
            if d.entry_id and entry(d.entry_id).type in ("dispute","gap"):
                d.cites = key(latest_review(x))
            if x.lifecycle == "current": continue
            if d.action == "reject":
                set_lifecycle(x,"retired")
            elif d.action == "accept":
                x.approved_by = d.id
    c.decisions.extend(ds)
    return ids
```

**Work due**

```pseudo
def sync_rounds(x):
    r = latest_review(x)
    if r and ((r.agrees and not r.gap) or (
            x.rounds and not r.agrees and not same(review_at(x.round_start).basis,r.basis))):
        x.rounds,x.round_start = 0,None
    return r

def count_round(c,x):
    r = sync_rounds(x)
    if not x.rounds:
        x.round_start = key(r)
    x.rounds += 1
    c.rounds = max(c.rounds or 0,x.rounds)

def settle(x,c):
    r = sync_rounds(x)
    if (not unresolved(r,"dispute") or waiting(x,"dispute")
            or (x.lifecycle == "pending" and deferral(x))):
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

def pending_below(x,kinds=None):
    drafts = [revision_view(y) for y in active() if y.lifecycle == "pending"]
    return any(x.id in i.derives_from and not i.removed and (kinds is None or i.kind in kinds)
               for i in drafts)

def owes(x,fs,c=None):
    r,out = latest_review(x),[]
    if not r:
        out.append(("review","independent judgment"))
    if asked(x,"repair","reviewed alternative") and unresolved(r,"dispute"):
        out.append(("repair","reviewed alternative"))
    if x.lifecycle == "pending":
        return out
    if replacing(x):
        if not pending(x.id):
            out.append(("repair",ruled_out(x)[-1].id if ruled_out(x) else "replacement"))
    elif unresolved(r,"gap") and not waiting(x,"gap") and not pending_below(x):
        out.append(("realization",key(r)))
    for f in fs:
        if f.disposition == "block":
            if not pending(x.id):
                out.append(("repair",f))
        elif f.detail in ("tests","plan"):
            out.append(("evidence",f))
        elif not waiting(x,"gap") and not pending_below(x,f.detail[1]):
            out.append(("realization",f))
    chain = [x]
    while editorial(chain[-1]):
        chain.append(state(requirement_rev(x.id,chain[-1].base)))
    out += [("realization",d.id) for d in history("decisions") if on_contradiction(d) and d.action == "reject"
            and x.id in d.redirect and x.id not in ids_of(d.targets)
            and ((c and d in c.decisions) or any(asked(v,"realization",d.id) for v in chain))]
    for t in sorted({tier(i.id) for i in children(x,live_graph())}):
        if ((c and ref(x) in c.promoted and not editorial(x)) or any(asked(v,"derive",t) for v in chain)
                ) and not any(fulfilled(v,"derive",t) for v in chain):
            out.append(("derive",t))
    if revision_view(x).removed:
        return out
    if code_paths(accepted(),x.id):
        out += [("code",d.cites) for d in rulings("dispute") if d.action == "accept" and ref(x) in d.targets
                and x.id in (d.redirect or []) and not fulfilled(x,"code",d.cites)]
    return out + [("code",k) for k in failures(x)]

def continue_work(c,x,fs):
    r = settle(x,c)
    if x.lifecycle == "pending":
        _,k,reasons = eligibility(x)
        if k:
            raise_entry(c,k,x,([generation_of(x).reason] if k == "proposal" else []) + reasons)
    elif (unresolved(r,"gap") and not waiting(x,"gap") and not pending_below(x)
          and x.rounds >= config.max_rounds):
        raise_entry(c,"gap",x,[key(r)])
    for k,d in owes(x,fs,c):
        need(c,x,k,d)

def status(x,fs):
    r = latest_review(x)
    if replacing(x) or unresolved(r,"dispute") or failures(x) or any(f.disposition == "block" for f in fs):
        return "drift"
    if x.lifecycle == "pending" or fs or not r or unresolved(r,"gap") or opposed(x) or requests_for(x):
        return "unverified"
    return "ok"

def recommend_next(states):
    if any(approved(x) for x in states):
        return "reconcile"
    ids = {x.id for x in states}
    if (unsubmitted() or any(f.detail == "record" for f in structural(live_graph(),accepted()))
            or any(entry_open(q) and (not q.targets or ids & ids_of(q.targets)) for q in entries())):
        return "query attention"
    for x in states:
        for q in requests_for(x):
            return {"code":"check","evidence":"check","review":"reconcile"}.get(q.kind,"generate")
    return "reconcile" if unread() or any(status(x,findings_about(x)) != "ok" for x in states) else None
```

**Pass**

```pseudo
def walk(ids):
    out,quiet = set(ids),[unrealized(g) for g in projections()]
    for g in projections():
        out.update(i.id for i in g.values() if rests(i,g) & ids)
        out.update(k for i in g.values() if ids.intersection(i.derives_from) for k in i.derives_from)
    return out | (set().union(*quiet) - set.intersection(*quiet))

def affected(ids):
    seeds = set(ids)
    for x in changed_states():
        seeds.add(x.id)
        if x.base and (x.lifecycle == "pending" or ref(x) in lines()[-1].promoted):
            before = revision_view(requirement_rev(x.id,x.base))
            after = revision_view(x)
            for name in ("derives_from","depends_on","departs_from","separates"):
                prior = set() if before.removed else set(getattr(before,name))
                seeds.update(prior ^ (set() if after.removed else set(getattr(after,name))))
    reached = walk(seeds)
    tests = {k for s in work().values() if s.basis and ids_of(s.basis.requirements) & reached
             for t in s.tests for k in tags(t,"ears")}
    out = reached | tests
    for s in work().values():
        if s.basis and ids_of(s.basis.requirements) & reached and any(
                o.outcome == "fail" for o in s.runner_outcomes):
            out.update(ids_of(s.basis.requirements))
    for x in active():
        if x.lifecycle == "pending" and lineage(x):
            u = generation_of(x)
            if ids_of(u.outputs + u.inputs.requirements + x.sources.requirements) & reached:
                out.add(x.id)
    return out

def reconcile(ids,t,mode,replies,reports,ds):
    c = open_change(entry_tier=t,mode=mode)
    if mode is not None:
        require(mode in MODES)
        config.mode = mode
        ids.update(x.id for x in active() if x.lifecycle == "pending")
    for k,i in sections().items():
        old = next((p for p in pending(k) if p.origin == "human"),None)
        live = live_graph().get(k)
        shown = revision_view(old) if old else live
        now = fields(live,True) if live else None
        want = fields(i,True) if i else None
        if want != (fields(shown,True) if shown and not shown.removed else None):
            if old:
                set_lifecycle(old,"retired")
            if want != now:
                create(i or requirement(**(now | {"removed":True})),"human",None,None,None)
            c.continues = [c.id]
    for r,answers in replies:
        if isinstance(r,reading):
            if valid_reading(r) and match_answers(c,answers,r):
                r.solved = solve(r.translation)
                for p in contradictions():
                    ids.update(oppose(c,p))
            continue
        x = lookup(r.target)
        if x and valid_review(r,x) and match_answers(c,answers,r):
            ids.add(x.id)
    for p in reports:
        ids.update(p.refs)
        raise_entry(c,"report",None,[p.reason],p.refs)
    if reports or mode is not None:
        c.continues = [c.id]
    ids.update(decide(c,ds))
    reconcile_pass(c,ids,True)

def continued(c):
    targets = {r.target for r in c.reviews} | {k for d in c.decisions for k in d.targets}
    targets.update(u.roots[0] for u in c.generations if u.task == "derive")
    entries = {d.entry_id for d in c.decisions}
    answers = ids_of(c.answers)
    out = set(c.continues)
    for p in lines()[:-1]:
        if (any(q.id in answers for q in p.requests) or any(q.id in entries for q in p.attention)
                or any(u.work_id == c.work_id for u in p.generations if c.work_id)
                or any(ref(x) in targets for x in p.requirements)):
            out.update(p.continues)
        targets -= {ref(x) for x in p.requirements}
        entries -= ids_of(p.attention)
    return sorted(out or {c.id})

def reconcile_pass(c,ids,allow_promotion):
    for p in records():
        if p.id not in history("records"):
            ids.update(p.about)
            ids.update(k for old in records() if old.id in p.supersedes for k in old.about)
            c.records.append(p.id)
            c.continues = [c.id]
    scope = affected(ids)
    while allow_promotion:
        pool = [x for x in active() if x.id in scope and x.lifecycle == "pending"]
        for x in pool:
            settle(x,c)
        ready = [x for x in pool if approved(x)]
        if not ready: break
        promote(min(ready,key=lambda x:(x.id,-int(x.approved_by[4:]))),c)
        scope |= affected(ids)
    final = inspect_graph(scope)
    c.checks.append(final)
    for f in final.findings:
        if f.disposition == "block" and not any(u.type in ("requirement","record") for u in f.subjects):
            ask(c,"repair",f.subjects,snapshot([],[],[],[]),f)
    touched = [x for x in active() if x.id in scope]
    for x in touched:
        if x.lifecycle == "pending":
            c.checks.append(inspect_graph(scope,x))
        continue_work(c,x,findings_about(x,final))
    for f in unread():
        ask(c,"reading",[subject("graph","")],stated(),f)
    for q in entries():
        d = deferral(state(q.targets[0])) if q.targets else None
        redirects = set(d.redirect or []) if d else set()
        if entry_open(q) and scope.intersection(ids_of(q.targets) | set(q.refs) | redirects):
            put(c,q)
    for x in touched:
        x.status = status(x,findings_about(x,final))
        require(x.status == "ok" or waiting(x) or opposed(x) or requests_for(x) or approved(x)
                or (x.lifecycle == "current" and (pending(x.id) or pending_below(x))))
    c.requirements = touched + [x for x in changed_states() if x not in active()]
    c.continues = continued(c)
    commit(c)
```
