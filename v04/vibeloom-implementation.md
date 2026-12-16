# VibeLoom implementation (v04)

This file specifies the v04 engine that realizes [the methodology](vibeloom-methodology.md). Methodology concepts keep their names here. Engine logic is Python-like `pseudo`. Braces mark placeholders such as `{snake_case}`, record shapes are written `name(field, …)`, IDs look like `PRD-012`, and field references look like `item_state.status`. Record constructors carry the names of their I3 shapes, such as `item_rev(id, revision)`; every other function used in `pseudo` is defined either by its own `pseudo` or in I5.

## I1. Interface

The engine exchanges work with the host through two ports, and humans and agents use it through six operations. Each operation is local JSON over `spec/` and `.vibeloom/` (I4).

| Port | Direction | Carries |
|---|---|---|
| `in` | Host → VibeLoom | `submission` records (I3), hot-fixes included; `problem_report` records; responses to requests; external IDs for items, which become `item.aliases` |
| `out` | VibeLoom → host | `handoff` records, `request` records, findings, verdicts, minted IDs |

| Operation | Input | Result |
|---|---|---|
| `init` | Optional `mode`, `max_rounds`, `families[]`, `runners[]` (defaults in I3 `config`) and `seed` (intent prose and provenance paths) | `.vibeloom/config.json`, empty item files and a first change line that records the mode and the seed, for a directory without a configuration |
| `import` | Code paths and evidence references | Pending revisions for every tier with `origin` `import`, each with `author` and `item_state.imported`, and one reason; written as `generate` writes |
| `generate` | Target tier, source IDs and revisions; the engine adds their slice and the `accepted` decision records about any slice item (I3) | Pending revisions with `author`, removals included, plus a reason for an agent-initiated proposal; or a `handoff` through `out` |
| `check` | Item IDs, or a `submission` | For item IDs, read-only: their `findings_about` and `status` (I6, I7). For a submission: its `submission_findings`, its `verdict` (I8) and the `code` change line that records them |
| `reconcile` | Changed IDs, `entry_tier`, reviews, problem reports, human decisions and an optional new `mode`. Also reads `spec/` | One `change` line (I3) and any refused decisions (I9) |
| `query` | `attention` with an optional `{since_change_id}`, or `status` with item IDs or a tier | `attention`: each open attention entry, ordered by impact (the number of items `walk_both_ways` reaches from its targets and refs, largest first, then by tier from intent down), with its deferrals and its review cut (its targets' basis, their current findings, reviews and runs, and `walk_both_ways` of its targets as impact), the pending and held revisions, and `digest(since_change_id)`. `status`: per item its status, findings and uncovered realizations; `unsubmitted_changes()`; the counts of components, distinct `decision.by` and disputes on which an agent bases a mode recommendation; and `recommend_next(items)` for the queried items. `status` also returns the mode in force and the findings of `record_findings()`. Both are read-only and derived from the authoritative files of I4 and the accepted code. The review cut of an import candidate includes its `imported` evidence |


## I2. Identifiers, tiers and kinds

An ID is a prefix, a hyphen and a sequence of at least three ASCII digits, allocated as the next unused number for its prefix and never reused. It permanently identifies one entity.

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
BOUND_LANGUAGES = {"rust"}                        # languages with a built binding in v04

def tier(id):
    return TIERS.get(prefix(id))

def human_owned(t):                               # the mode in force when called
    return t in MODES[config.mode]

def is_ears(i):
    return i.kind in EARS_KINDS
```

## I3. Records

**Items.**

```text
item(id, aliases[], kind, title?, text, derives_from[], provenance[]?, layer?, owns[]?,
     depends_on[]?, constraint_type?, departs_from[]?, separates[]?, untestable_reason?,
     removed?)
item_rev(id, revision)
item_state(id, revision, digest, lifecycle, base?, origin, sources[]: item_rev,
           first_generation, status, author?: model_ref(model, family), approved_by?,
           imported?: import_evidence(confidence, evidence_refs[], uncertainty[]))
```

- A revision is one `item` together with its `item_state`. `items.json` holds every revision as one JSON object with those two parts. `revision` is a positive integer, allocated per item as the next unused number and never reused. `lifecycle` is `pending`, `current`, `superseded` or `retired` (M2; held is derived, I9). Every lifecycle transition appears on the change line of the pass that made it, retirement of an undone human edit included. `digest` is the SHA-256 of the canonical JSON (RFC 8785) of the `item`; the engine verifies it whenever it loads a revision, so a logged promotion fixes the exact content approved. A new revision starts with `status` `unverified`.
- `item_rev(id, revision)` is a reference to a revision, and `target(id, revision, base?)` is the same reference with the base it revises; two references are equal when their `id` and `revision` are equal.
- `aliases[]` holds the external IDs that other tools give the item. `title` is display text.
- `provenance[]` lists the paths or URLs of the provenance attached to the item, such as the exemplars of a trait or the mockups of a screen. It stays unchecked and enters every slice that holds the item.
- `layer` is required on a container (`presentation`, `application`, `domain` or `infrastructure`) and optional on a product constraint that binds one container layer.
- `constraint_type` is required on an intent constraint: `limit`, `default` or `mandate`. `departs_from[]` lists the defaults an item departs from; a decision record about the item keeps the reason. `separates[]` lists the containers a trust boundary separates.
- `owns[]` lists a component's code path prefixes; `depends_on[]` lists the IDs of the components and external systems it depends on. Both are required on a component, possibly empty; an infrastructure-layer container may carry `depends_on[]`, naming external systems only, for the platform services it consumes. `untestable_reason`, when present, is nonblank and appears only on an EARS item.
- A change to any field other than `id` and `aliases` creates a fresh revision. A revision with `removed` true is a removal; once current, its item leaves the graph.
- `base` names the current revision this revision revises; it is absent on an item's first revision.
- `origin` is `human`, `downward`, `upward`, `agent` or `import`, the revision origins of M6. `sources[]` holds the exact revisions a generated revision was derived from or proposed against, and is empty on a human edit. `first_generation` is true when the revision was created before any item of its tier had first become current.
- `author` is absent exactly when `origin` is `human`. `approved_by` names the accepting decision (I9). `imported` is present exactly when `origin` is `import`.

**Change line.** Each line of `.vibeloom/change-log.jsonl` holds one `change`.

```text
change(id, schema, at, root?, entry_tier?, mode?, seed?, work_id?, items[]: item_state,
       generations[]: generation(task, inputs[]: item_rev, outputs[]: item_rev, model, family,
                                 outcome, summary?),
       findings[]: finding(check, subjects[]: subject(type, ref, revision?), disposition,
                           detail?),
       reviews[]: review(item_id, revision, model, family, agrees, same_meaning?, note?),
       decisions[]: decision(id, by, action, targets[]: target(id, revision, base?), entry_id?,
                             redirect[]?, reason),
       attention[]: attention_entry(id, type, targets[]: target, refs[], reason, options[]),
       requests[]: request(id, kind, subjects[]: subject, detail?), answers[],
       rounds?, cost?: cost(tokens_in, tokens_out, wall_ms))
```

- `change(…)` allocates `id` with `new_id("CHG")`, sets `schema` to the engine's version and `at` to the UTC time of the call (RFC 3339), and starts every array it is not given empty.
- `schema` is the record format's semantic version. Minor versions add optional fields only, and readers ignore unknown fields. A reader refuses a record whose major version it does not support; the engine keeps a reader for every earlier major version. Every JSONL line and `config.json` carry it.
- `entry_tier` is `intent`, `prd`, `usm`, `domain`, `ux` or `system` for spec changes and `code` exclusively for `check_submission` (I8); it is absent otherwise. `mode` records the mode set by this call: by `init`, or by a mode change. `work_id` names the submission a `code` line evaluates. `seed` holds the intent prose and provenance paths given to `init`; the first intent `generate` reads it. `root` is absent on the line where a change enters, and every later line that continues it, by answering its requests or deciding its attention entries, carries that line's `CHG` ID (the earliest one when it continues several).
- `items[]` holds one `item_state` for each distinct `(id, revision)` the pass touched, pending revisions included. Each revision the pass promoted also gets a second entry at the front.
- `generations[]` records every `generate` call of the pass: `task` (`derive`, `repair`, `round`, `import` or `handoff`), the exact input revisions, the revisions written, the model and family, and `outcome` (`ok` or `failed`). A failed generation writes no revision; its record stays. An `import` generation's `summary` records what the scan covered: files, languages, tests indexed and candidates proposed.
- `finding.check` is `graph`, `ears-form`, `coverage`, `run` or `signatures`; `finding.disposition` is `block` or `incomplete`. A `subject` names what the finding is about; its `type` is `item` (ID and revision), `artifact` (ref and rev), `test` (test ID), `signature` (path), `submission` (`work_id`), `record` (decision record ID), `plan_entry` (position) `relation` (an accepted code relation), `runner` (runner ID, with the submission) or `location` (artifact ref and position of an incoming code-contract reference). `emit` converts each value it is given into its subject: a run row becomes its `test`, a runner outcome its `runner`. `detail` is `uncovered` on realization findings and `invalid_evidence` on run evidence that the engine refuses as evidence.
- A review always records `agrees`. `note` is required when `agrees` is false and on a system-design revision; `same_meaning` is required when the revision has a base and absent otherwise.
- `review.same_meaning` is the reviewer's comparison of the revision with its base, true when the meaning is unchanged. The first independent review that records it fixes the revision's classification (`editorial`, I6); a later correction takes a fresh revision.
- `decision.by` names the human who decided. `decision.action` is `accept`, `reject` or `defer`. `targets[]` is stored in expanded form, and `entry_id` is kept. `redirect[]` holds at least one item ID on a `reject` with targets. `reason` holds the human's note.
- `attention_entry.type` is `dispute`, `proposal`, `held`, `deferral` or `report`. `targets[]` holds the revisions a decision on it acts on; `refs[]` holds the IDs it only reports, such as a problem report's items. `reason` holds each distinct reason raised for the entry, one per line; `options[]` is drawn from `accept`, `reject` and `defer`. A line that raises a reason again lists the whole entry with its accumulated reasons, and the latest listing of an entry is the one in force.
- `request.kind` is `repair`, `review`, `evidence`, `reason` or `handoff`. A response through `in` or `generate` names the `request.id` it answers, and the change line that records the response lists it in `answers[]`. A request is open until a line answers it or one of its subject revisions is superseded or retired; an open request for the same kind and subjects is reused.
- `rounds` is the most model rounds that any `settle` call ran in this pass. `cost` sums the model calls of the pass.

**Work records.** `submissions.jsonl` and `handoffs.jsonl` hold one record per line.

```text
handoff(schema, work_id, governing[]: item_rev, slice[]: item_rev, decision_records[],
        signatures[]: sig, goal, reasons, criteria[], write_scope[], invariants)
submission(schema, work_id, hotfix, change_id?, answers[], input_revisions[]: item_rev,
           artifacts[]: artifact(ref, rev, role, model, family),
           declared[]?: sig(path, artifact, sig, realizes[]),
           extracted[]: extracted_sig(path, artifact, sig),
           tests[]: test(id, artifact, exercises[], tags[]),
           runs[]?: run_outcome(test_id, outcome, runner, inputs),
           runner_outcomes[]?: runner_outcome(runner, outcome, inputs), ci_evidence, verdict?)
problem_report(reason, refs[])
```

- A handoff is appended to `handoffs.jsonl` when `generate` sends it. `handoff.governing[]` is the exact revision set the work is based on, and a submission that answers it carries the same set as `input_revisions[]`. `handoff.criteria[]` lists the EARS items the work satisfies; `slice[]` holds the governing items, their ancestors, every constraint that binds them (a product constraint naming a container layer binds every container of that layer and its components) and the system-design items that derive from any of them, each with its `provenance[]`; `decision_records[]` holds the IDs of the `accepted` decision records about any item in `slice[]`; `write_scope[]` is the `owns[]` of every component in `slice[]`; `invariants` restates M4 for the host. A handoff is an immutable snapshot of its slice: `slice_current(h)` (I5) decides whether returned work still rests on it.
- `generate` mints each handoff's `work_id`, and the submission that answers the handoff carries it with `hotfix` false. A hot-fix has `hotfix` true and a fresh `work_id` that names no handoff. `change_id` names the `code` line that evaluated the submission; the engine sets it. `answers[]` lists the request IDs the submission answers.
- `artifacts[]` lists every artifact the submission changes or relies on, each `ref` once. `role` is `code`, `test` or `plan`. A deleted artifact has a null `rev`, and a move is a deletion plus a creation. The engine, not the host, decides which artifacts changed (`changed`, I5). The accepted code is, for each `ref`, the `rev` in the latest accepted submission that carries it. `artifact.rev` is the SHA-256 of the artifact's bytes, so each `(artifact.ref, artifact.rev)` identifies immutable content.
- The plan arrives as the one artifact with `role` `plan`: a Markdown ordered list in which each entry is one unit of work, and the IDs an entry contains, matched as whole words, are its contract citations.
- `test.id` is a test reference unique within the submission, `test.artifact` the `ref` of the `test` artifact that contains the test, `test.exercises[]` the refs of the `code` artifacts it exercises, and `test.tags[]` every token attached to it that begins with `ears:` or `negative:`, malformed ones included (I4).
- `runs[]`, when supplied, is the complete set of test outcomes, the empty set `[]` included, one row per test. `outcome` is `pass`, `fail` or `skipped`; `runner` names a configured runner of family `tests`. `runner_outcomes[]` holds exactly one outcome per runner in scope, test runners included; a test runner's outcome summarizes its rows. `inputs` is the SHA-256 that the runner computes over the canonical JSON (RFC 8785) of `work_id`, `input_revisions[]` sorted by `(id, revision)` and the `(ref, rev)` pairs of `artifacts[]` sorted by `ref`; the engine compares it with `inputs_digest(s)`.
- A null `verdict` means the engine awaits evidence.

**Decision records.**

```text
decision_record(id, about[], supersedes[], decision_id?, justifies?: item_rev, text)
```

A record is `superseded` once a later record lists it in `supersedes[]`, and `accepted` otherwise. An empty `about[]` records a process decision. `decision_id` names the human decision whose reasoning the record keeps, and is required on a record written from one. `justifies` names the exact system-design revision whose promotion the record justifies, and is required on a record written at that promotion.

**Configuration.**

```text
config(schema, mode = "pm", max_rounds = 3, families[] = [], runners[]: runner(id, family, scope) = [])
```

`mode` is a key of `MODES`, and `max_rounds` is a positive integer. `families[]` lists the configured model families as a set. A runner names one executable validation obligation: its `family` is `tests`, `typecheck`, `lint`, `static_analysis`, `security` or `smoke`, and its `scope` is `workspace` or a component ID. Submitted evidence names the runner, its inputs and its outcome; the engine verifies the evidence and computes the check.

## I4. Files and formats

| Path | Content |
|---|---|
| `spec/intent.md`, `prd.md`, `usm.md`, `domain.md`, `ux.md`, `system.md` | Current items of one tier each, plus open human edits |
| `spec/decisions.md` | Decision records |
| `.vibeloom/config.json` | `config` |
| `.vibeloom/items.json` | Every revision with its `item_state`: current, pending and retired |
| `.vibeloom/change-log.jsonl`, `submissions.jsonl`, `handoffs.jsonl` | Append-only UTF-8 JSONL |

**Durability.** Every file above is authoritative; `query` results are derived from them and the accepted code. Each operation commits all its writes atomically: the engine stages every file it changes and commits them together, so a restart sees each operation whole or not at all. A submission and the `code` line that evaluates it are committed together and refer to each other through `change_id` and `work_id`. Missing or unreadable history stops the engine with an error naming the file.


**Item files.** Each item opens with `## {id}` and an optional ` — {title}`, followed by a fenced `yaml` block that holds `kind`, `derives_from` (ID list, default `[]`), `aliases` (default `[]`) and the optional fields of `item`. The next paragraph supplies `item.text`. Item state lives only in `items.json`.

**Decision records.** Humans append records directly and agents through `generate`. Each record opens with `## {id}`, a `PDR` ID for contract tiers or an `ADR` ID for system design. Its fenced `yaml` block holds `about` (an ID list), optional `supersedes` (earlier record IDs, default `[]`), and optional `decision_id` and `justifies` (`{id}@{revision}`). Context, decision and consequences follow as free-form prose. When a system-design revision is promoted with a justification, `generate` appends an ADR that holds it; a human decision reason may seed a PDR. Records are never edited after they are appended; a correction is a new record that supersedes the old one.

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

**Test tags.** A tag token is `ears:{id}` or `negative:{id}`, matched as an entire token with a case-sensitive ID. `ears:{id}` names an EARS item the test verifies; `negative:{id}` marks a test that triggers that item's unwanted condition and checks the required response. `test.tags[]` carries every such token found in the test's attributes, its runner tags and the comments immediately preceding it.

## I5. Functions

Each function below is used in `pseudo` and defined here; the others are defined by their own `pseudo`. "The log" is the change log, read in recorded order.

**Presence and identity**

| Function | Meaning |
|---|---|
| `present(v)`, `absent(v)` | `v` is supplied, empty arrays included; `absent` is the complement |
| `unknown(v)` | `v` is missing, blank or explicitly unknown |
| `nonblank(v)` | `v` is present and has at least one character after trimming |
| `prefix(id)` | The part of `id` before its hyphen |
| `new_id(p)` | A fresh ID with prefix `p` |
| `well_formed_id(x)` | `x.id` matches I2 and, for an item, its prefix's tier matches `x.kind` |
| `distinct_entities_claim(id)` | Two different entities carry `id` |
| `reassigned_or_reused(id)` | `id` moved to another entity, or returned after retirement |
| `kind(id)` | The kind of `id`'s revision in the graph under evaluation |
| `layer_of(c)` | For a component, the `layer` of its container |
| `append_once(xs, x)` | Appends `x` when its identity is new to `xs`: an attention entry's `ATT` ID (a later call replaces the listed entry with `x`), an `item_state`'s `(id, revision)`, a finding's `(check, subjects, disposition, detail)` |

**Revisions**

| Function | Meaning |
|---|---|
| `state(x)` | The `item_state` of `(x.id, x.revision)` |
| `revision_view(x)` | The `item` and `item_state` of reference `x` read as one record (I3) |
| `structural_fields(x)` | Every field of the `item` part of `revision_view(x)` except `text`, `title` and `aliases`; revision identity and `item_state` are not compared |
| `target_of(x)` | The `target` record for the exact revision of `x`, with its base when present |
| `current_revision(i)` | The current revision of `i`, or `None` before its first promotion |
| `is_current(x)` | `x` is its item's current revision |
| `pending(x)` | `x` awaits promotion or retirement |
| `superseded(x)` | A pending `x` whose `base` is no longer its item's current revision (for a new item: once the item has one), or a current `x` whose item has a newer current revision |
| `retired(x)` | `x` is marked retired in `items.json` |
| `base_of(i, b)` | The revision that revision `b` of item `i` revised, or `None` for the item's first revision |
| `pending_revisions(xs)` | The open pending revisions of the items in `xs` |
| `sole_pending_revision(s)` | `s` is the only pending revision of its item |
| `known_item_ids()` | Every item ID ever minted: pending, current and historical |
| `ever_current(i)` | Some revision of `i` has been current |
| `graph_with(xs)` | The graph under evaluation: the current revision of every live item, with each revision in `xs` in place of its item's current revision; a removal in `xs` takes its item out. It holds one revision per item |
| `live(x)` | `x` names an item in the graph under evaluation; a current removal fails it |
| `live_contract_id(x)`, `live_ears_id(x)` | `live(x)`, and its tier is a contract tier, or its kind is an EARS kind |
| `live_children(i, g)` | The items of graph `g` that derive from `i` |
| `hosts(c, b)` | Component `c` is in the domain layer and its only bounded-context parent is `b` |
| `components(xs)` | The items of kind `component` among `xs` |
| `add_pending(x, author, base)` | Stores `x` as pending, retires the item's earlier open human edit, and returns the item ID |
| `retire(x)` | Marks `x` retired in `items.json`. For a human edit it restores the current text wherever `spec/` still shows that edit, a section that a rejected removal took out included |
| `promote(s)` | Makes `s` current in `items.json` and writes it to `spec/`; a promoted removal takes the item's section out of `spec/` |

**Log and replay**

| Function | Meaning |
|---|---|
| `open_line()` | The change line being built |
| `previous(h)` | The line before `h`, or the start of the log |
| `lines_from(c)` | Every line from `c` through the open line |
| `lines_after(i)` | The lines after `CHG` ID `i`; the whole log for an absent `i` |
| `newest_first_through(h)` | The lines from `h` backwards |
| `line_of(r)` | The line that logged review `r` |
| `first_seen(x, h)` | `h` is the first line that contains `(x.id, x.revision)` |
| `basis(i, revision, c)` | The items revision `revision` of `i` rests on: every transitive parent, every `depends_on` target and every constraint that binds it, using retained revisions and `head` at `c` |
| `promoted_on(c)` | Each `item_state` that line `c` lists twice, which marks one promotion |
| `reviews_of(id, revision)` | The logged reviews of that exact revision, in log order |
| `logged_after(d, r)` | Decision `d` comes after review `r` in log order |
| `decision_by_id(i)` | The decision with `DEC` ID `i`, logged or in the current call; `None` for an absent `i` |
| `decisions_naming(x)` | The decisions whose expanded targets include `x`, in log order, those of the current call included |
| `decisions_on_entry(q)` | The decisions whose `entry_id` is `q.id`, those of the current call included |
| `directly_targets(d, s)` | The expanded `d.targets` include `item_rev(s.id, s.revision)` |
| `sources_current(s)` | Every revision in `state(s).sources` is current, or reaches its item's current revision through editorial revisions (`equivalent`) |
| `open_entries()` | The attention entries for which `entry_open` holds, those on the open line included |
| `open_deferred_entries()` | The open entries whose latest decision is `defer` |
| `entry_targets(q)` | The targets of attention entry `q` |
| `unchanged_since(t, q)` | `t` is in the same state, pending or current, that it was in when `q` was first raised |
| `reason_logged(s)` | Some entry, logged or on the open line, targets `target_of(s)` and carries `proposal_reason(s)` |
| `evidence_key(x)` | One comparable value of `x`'s revision, its current findings, its latest independent review and `current_failure(x)` |
| `proposal_reason(s)` | The reason `generate` returned, the engine's diff summary for a human edit, or a note naming the source for a derived child |
| `dispute(x)` | The entry reason for `x`, citing the latest review's note |
| `round_proposals(x)` | The pending revisions that `generate` proposed during the rounds on `x` |

**Graph and evidence**

| Function | Meaning |
|---|---|
| `walk_both_ways(ids)` | The affected items: the given items and both endpoints of edited relations, followed transitively in both directions along `derives_from`, `depends_on`, `departs_from`, `separates`, layer and system-wide binding, test tags, `realizes`, code-contract IDs and ownership, through the graphs before and after the change, visiting each item once |
| `affected_states(s)` | The `item_state` records that `walk_both_ways` reaches from the items that the changed artifacts of `s` target |
| `from_spec(i)` | `i` was read from an item file: a current revision or an open human edit. Generated revisions are written to their tier's file when promoted |
| `file_of(i)` | The file whose section holds `i` |
| `allowed_dependencies(i)` | `component` and `external_system` for a component; `external_system` for an infrastructure-layer container; nothing otherwise |
| `constraint_type(p)` | The `constraint_type` of `p`'s revision in the graph under evaluation |
| `file_for_tier(t)` | The I4 item file of tier `t` |
| `satisfies_kinds_table(i)` | `i`'s parents match its kind's row in the methodology's kinds table in kinds and counts, and its fields match I3 |
| `in_derivation_cycle(i)` | `i` lies on a cycle of `derives_from` |
| `realizations(i)` | The "Realized by" parts of `i.kind` in the methodology's kinds table, tests excluded, as a list of alternative kind sets; an infrastructure-layer container has none |
| `overlaps(p, q)` | One path prefix contains the other |
| `owner(ref)` | The component with `inside(ref, owns)`, or `None` |
| `changed(s, role)` | The artifacts of `s` with that `role` whose `rev` differs from the `rev` the accepted code holds for that `ref`, or that the accepted code lacks; a null `rev` is a deletion |
| `plan_of(s)` | The entries of the `plan` artifact of `s`, or `[]` |
| `handoff_of(w)` | The handoff with `work_id` `w`, or `None` |
| `obligations(s)` | The revision views of the EARS items `s` must cover: its handoff's `criteria[]`, or for a hot-fix every live EARS item its changed artifacts target; empty when ordinary work names no handoff (`scope` has already blocked it) |
| `inside(ref, scope)` | Some path prefix in `scope` contains `ref` |
| `decision_records(records)` | The PDR and ADR records among `records` |
| `earlier_record_ids(rec)` | The decision records above `rec` in `spec/decisions.md` |
| `contract_citations(entry)` | The IDs that the plan entry contains, matched as whole words |
| `parses_ears(text)` | The whole text matches the I4 grammar |
| `has_if(i)` | The parse of `i.text` matched `unwanted_tail` |
| `exact_token(x)` | `x` is an entire I4 tag token with a well-formed, case-sensitive ID |
| `tag_id(x)` | The ID inside tag token `x` |
| `has_tag(t, k, id)` | `t.tags` contains the exact token `{k}:{id}` |
| `valid_tag_ids(tags, k)` | The live EARS IDs of the exact tokens of kind `k` in `tags` |
| `open_test_handoff(i)` | A handoff whose `criteria[]` include `i` has no accepted submission yet |
| `artifact_of(s, ref)` | The artifact of `s` with that `ref`, or `None` |
| `governing_revisions(s)` | For delegated work, its handoff's `governing[]`; for a hot-fix, the current revisions of the items its changed artifacts target in the accepted code, with their `basis`; `None` when ordinary work names no handoff |
| `exact_current_governing_revisions(s)` | `s.input_revisions` equals `governing_revisions(s)`, and each is current or `equivalent` to the current revision |
| `slice(xs)` | The slice of governing revisions `xs` (M2), as `handoff.slice[]` defines it (I3); `generate` and `slice_current` both use it |
| `slice_current(h)` | `slice(h.governing)` computed now holds the same items as `h.slice`, each at a revision `equivalent` to the snapshot's, the accepted decision records about them are exactly `h.decision_records`, and the write scope is unchanged |
| `valid_runs(s)` | The rows of `s.runs` whose `runner` is an in-scope runner of family `tests`, whose `inputs` equal `inputs_digest(s)` and whose `test_id` names a test of `s` |
| `inputs_digest(s)` | The SHA-256 of the canonical JSON of `s.work_id`, the sorted `s.input_revisions` and the sorted `(ref, rev)` pairs of `s.artifacts` |
| `runners_in_scope(s)` | The configured runners whose `scope` is `workspace` or the owner of a changed code or test artifact of `s`, or of code a submitted test exercises |
| `unsubmitted_changes()` | Each component with the governed code paths it owns whose bytes differ from the `rev` in the latest accepted submission that carries them, or that no accepted submission carries |
| `governs_bound_code(s)` | `s` contains governed code in a language of `BOUND_LANGUAGES` |
| `effective_declaration()` | The declaration of the whole governed bound surface: for each signature path, its latest accepted declaration, without paths whose code the accepted code no longer holds; `None` before the first accepted declaration |
| `duplicate_paths(xs)` | Two signatures in `xs` share a key: the qualified owner path and name |
| `complete_unambiguous_supported_extraction(s)` | Every governed public signature resolves uniquely in the syntax the binding supports |
| `overlay(d, s)` | Declaration `d` with the declaration of every component whose bound code `s` changes replaced by that component's signatures in `s.declared`; `None` when both are absent |
| `contract_refs(s)` | The EARS IDs carried by code-contract messages in the changed bound code of `s`, each with its location |
| `normalized_path_map(xs)` | Each signature key mapped to its normalized signature: formatting normalized; visibility, ordered parameter types, return type and generic constraints kept |
| `targets(a, h)` | The items reached from changed artifact `a` on line `h`: old and new tags and `realizes` references, the targets of tests that exercise changed code, and `owner(a.ref)` |
| `changed_artifacts(h)` | Each `(ref, rev)` that line `h` changed in the accepted code, compared with the accepted code before `h`, additions and removals included; only lines of accepted submissions change it |
| `submissions_on_current_inputs(i)` | The submissions whose governing revisions include the exact revision of `i`, or one `equivalent` to it, and whose artifacts all match the accepted code; for each test only the latest such outcome counts |
| `accepted_relations()` | Each relation the accepted code holds: test tags, signature `realizes` and code-contract IDs, with its source, its `target` ID and the kinds `allowed` for it (live EARS kinds for tags and contract IDs, `REALIZABLE` for `realizes`) |
| `record_findings()` | The findings of `item_findings(graph_with([]), spec_records(), current_plan())` whose subjects are decision records, plan entries or code relations |
| `findings_about(x)` | The findings of `item_findings(graph_with([x] if pending(x) else []), spec_records(), current_plan())` that name the exact revision `x` among their subjects |
| `current_findings(i)` | `findings_about(i)` evaluated now, together with the logged findings, from submissions whose artifacts all match the accepted code and from `code_relations`, whose subjects name the exact revision of `i` or a test, artifact, signature or relation that `targets` reaches `i` from |
| `linked_tests(i, s?)` | The tests that name `i` with `ears:{id}` in accepted submissions on current inputs, without the tests in artifacts that submission `s` changes or deletes |
| `touched_revisions(c)` | The distinct item revisions that `c.items` lists, retired ones excluded |
| `spec_records()` | The decision records in `spec/decisions.md` |
| `current_plan()` | `plan_of` the latest accepted submission that carries a plan |
| `all_applicable_checks_complete(i)` | `i` has a current independent review; an EARS item without `untestable_reason` also has a passing run of a test in `linked_tests(i)`; and no request about `i` is open |

**Requests and operations**

| Function | Meaning |
|---|---|
| `generate_children(s)` | Asks `generate` for the downward children whose content must change because of `s`, removals included, stores them as pending revisions with `author`, `origin` `downward`, `sources[]` set to `s` and the current revisions of the child's other parents and of every constraint that binds it, and `first_generation` from `first_generation(c)`, logs the call in `change.generations`, and returns them. It folds any outstanding spec repair request for a child's current revision into the derivation, and a later response to a folded request is discarded. Existing pending revisions remain subject to `sole_pending_revision` |
| `request_repair(x, cite?)`, `request_review(x)`, `request_current_evidence(x)` | Each opens an I3 `request` in `change.requests` for the evidence `x` still needs, a missing realization included, or reuses an open request for it. Code, tests and runs are requested through `out`; spec text, reviews, notes and reasons through `generate`. Repairing a spec item means `generate` proposes a replacement revision |
| `request_missing_evidence(fs)`, `request_corrected_evidence(x)` | Ask the host through `out` for the evidence that `fs` lack, or a correction of `x` |
| `review_round(x)` | One model round: the author answers, then the reviewer logs a review or `generate` proposes a revision |
| `spec_edits()` | Compares the six item files with current revisions and open human edits, an absent section matching a current removal. Before decision expansion, a file state that matches the item's current revision again retires its open human edit, a pending removal or restoration included. A present section whose fields differ from both the current revision and the open human edit yields a revision. A missing section of a live item yields a removal unless the open human edit is already that removal |
| `expand(d)` | Returns the open targets of `d.entry_id`, or `d.targets` when no entry is named; a target that omits its revision resolves to its item's open human edit |
| `refuse(ds)` | Returns the decisions `ds` to the human unapplied |
| `held_reason(s)` | The rows of the M6 held table that hold `s` now, as text |
| `open_requests(xs)` | The open I3 requests whose subjects include any of `xs` |
| `request_handoff_refresh(h)` | Opens a `handoff` request: `generate` issues a new handoff for the same task on the current slice |
| `with_reason(q, r)` | Attention entry `q` with its `reason` replaced by `r` |
| `emit(disposition, *subjects, detail?)` | Adds one I3 finding naming every given subject, under the running check, to the innermost open evaluation. `item_findings` and `submission_findings` each open their own evaluation |
| `emitted()` | Closes the innermost open evaluation and returns its findings |
| `append_submission(s)` | Appends `s` to `submissions.jsonl` |
| `write_change_line(c)` | Appends `c` to the change log |
| `change(…)` | Constructs an I3 `change` |

## I6. History and status

**Replay.** The engine reads lines and arrays in recorded order. The open line keeps one `items[]` entry per distinct touched `(id, revision)` pair, input entries included; repeated examination reuses that entry. Each promotion adds the extra entry that I9 inserts at the front, so a promoted pair occurs twice on its promotion line. Each item's current revision appears first among its entries when the line closes.

**Submission history.** Each `code` line names its submission by `work_id` and the submission names the line by `change_id`; the engine evaluates the submission before recording the line's reviews.

```pseudo
def known(a):
    return present(a) and not unknown(a.model) and not unknown(a.family)

def attributed(s):                               # s: an item_state
    if s.origin == "human":
        return absent(s.author)
    return known(s.author)

def editorial(i, b):                              # revision b of item i keeps its base's meaning
    x, a = item_rev(i, b), base_of(i, b)
    if a is None or structural_fields(x) != structural_fields(item_rev(i, a)):
        return False                              # only text, title and aliases may differ
    r = next((r for r in reviews_of(i, b)          # the first explicit comparison is final
              if independent(r, state(x).author) and present(r.same_meaning)), None)
    return r is not None and r.agrees and r.same_meaning

def equivalent(i, a, b):                          # b is a, or reaches a through editorial revisions
    while b is not None and b != a and editorial(i, b):
        b = base_of(i, b)
    return a == b

def head(i, h):                                   # i's current revision when line h closes
    if h is open_line():
        return current_revision(i)                # reflects promotion immediately
    return next((x.revision for c in newest_first_through(h)
                 for x in promoted_on(c) if x.id == i), None)

def resurface_deferrals(x, change):
    for q in open_deferred_entries():
        if target_of(x) in q.targets or x.id in q.refs:
            append_once(change.attention, q)

def fresh(r):
    c = line_of(r)
    parents = basis(r.item_id, r.revision, c)
    for h in lines_from(c):
        if any(not equivalent(p, head(p, previous(h)), head(p, h)) for p in parents):
            return False
        for x in h.items:
            if first_seen(x, h) and ((x.id in parents and not editorial(x.id, x.revision)) or
                    (x.id == r.item_id and x.revision != r.revision)):
                return False
        if h != c and h.entry_tier == "code":
            if any(r.item_id in targets(a, h) for a in changed_artifacts(h)):
                return False
    return True

def current_failure(item):                       # failing execution on current inputs
    return any(r.outcome == "fail"
               for s in submissions_on_current_inputs(item)
               if bound(s)
               for t in s.tests
               if has_tag(t, "ears", item.id)
               and unique_test_id(t, s.tests)
               for r in valid_runs(s)
               if r.test_id == t.id)

def confirmed_mismatch(item):                    # invalid evidence leaves the item unverified
    return any(f.disposition == "block" and f.detail != "invalid_evidence"
               for f in current_findings(item))

def status(item):
    if disputed(item) or current_failure(item) or confirmed_mismatch(item):
        return "drift"
    if (pending(item) or current_findings(item)
            or not all_applicable_checks_complete(item)):
        return "unverified"
    return "ok"

def recommend_next(items):                        # for query status; an operation name
    ids = {i.id for i in items}
    if any(set(entry_targets(q.id)) & set(map(target_of, items)) or ids & set(q.refs)
           or not q.targets and not q.refs for q in open_entries()):
        return "query attention"                  # then the review walk
    if any(status(i) == "drift" or pending(i) for i in items):
        return "reconcile"
    if any(f.detail == "uncovered" for i in items for f in current_findings(i)):
        return "generate"
    if any(r.kind in ("evidence", "repair", "handoff") for r in open_requests(items)):
        return "check"                            # a submission the host still owes
    if any(r.kind in ("review", "reason") for r in open_requests(items)):
        return "reconcile"                        # the pass that collects them
    return None
```

The engine logs every affected revision's status. Each `unverified` or `drift` revision has an open request, attention target or deferral.

## I7. Checks

Each check runs independently. `item_findings` is a pure function of one graph under evaluation (`graph_with`, I5), which holds one revision per item: `check`, `held`, `current_findings` and the end of every reconciliation pass reach it through `findings_about`. A current revision is evaluated in the current graph and a pending one in the graph with it in place of its base, so a removal candidate takes its item out and carries attribution, approval and review obligations alone. `submission_findings` evaluates one submission before its verdict.

```pseudo
def item_findings(g, records, plan):             # g: the graph under evaluation
    graph(g, records, plan)
    ears_form(g)
    realization(g)                                # test execution is evaluated per submission
    code_relations(g)                             # accepted code against this graph
    return emitted()

def submission_findings(s):
    scope(s)
    plan_check(plan_of(s))
    coverage(s, obligations(s), s.tests)
    run(s, s.tests)
    d = signatures(s)                             # the effective declaration
    return emitted(), d

def graph(g, records, plan):                      # check "graph"
    for x in g + records:
        if (not well_formed_id(x)
                or distinct_entities_claim(x.id)
                or reassigned_or_reused(x.id)):
            emit("block", x)
    for i in g:
        if not attributed(state(i)):
            emit("incomplete", i)
        refs = i.derives_from + (i.depends_on or []) + (i.departs_from or []) + (i.separates or [])
        if ((from_spec(i) and file_of(i) != file_for_tier(tier(i.id)))
                or any(not live(p) for p in refs)
                or any(kind(p) not in allowed_dependencies(i) for p in (i.depends_on or []))
                or any(kind(p) != "constraint" or constraint_type(p) != "default"
                       for p in (i.departs_from or []))
                or any(kind(p) != "container" for p in (i.separates or []))
                or not satisfies_kinds_table(i)
                or in_derivation_cycle(i)):
            emit("block", i)
    for c in components(g):
        bcs = [p for p in c.derives_from if kind(p) == "bounded_context"]
        if (layer_of(c) == "infrastructure"
                or len(bcs) != (1 if layer_of(c) == "domain" else 0)):
            emit("block", c)
    for b in (i for i in g if i.kind == "bounded_context"):
        hs = [c for c in components(g) if hosts(c, b.id)]
        if len(hs) > 1:
            emit("block", b, *hs)                 # every participant carries the finding
    cs = sorted(components(g), key=lambda c: c.id)
    for a, b in ((a, b) for n, a in enumerate(cs) for b in cs[n + 1:]):
        if any(overlaps(p, q) for p in a.owns for q in b.owns):
            emit("block", a, b)
    for rec in decision_records(records):
        if (not isinstance(rec.about, list)
                or any(x not in known_item_ids() for x in rec.about)
                or not isinstance(rec.supersedes, list)
                or any(x not in earlier_record_ids(rec) for x in rec.supersedes)):
            emit("block", rec)
    plan_check(plan)

def plan_check(plan):                             # check "graph", for plan entries
    for entry in plan:
        ids = contract_citations(entry)
        if not ids or any(not live_contract_id(x) for x in ids):
            emit("block", entry)

def scope(s):                                     # check "graph", for a submission
    h = handoff_of(s.work_id)
    if (h is None) != s.hotfix or (h and sorted(s.input_revisions) != sorted(h.governing)):
        emit("block", s)                          # ordinary work answers exactly one handoff
    elif h and not slice_current(h):            # checks needing a missing handoff are skipped
        emit("incomplete", s)                     # the task's slice changed under it
        request_handoff_refresh(h)
    for a in changed(s, "code") + changed(s, "test") + [artifact_of(s, x.artifact)
                                                       for x in s.declared or []]:
        if owner(a.ref) is None or (h is not None and not inside(a.ref, h.write_scope)):
            emit("block", a)                      # declarations obey the write scope too

def ears_form(g):                                 # check "ears-form"
    for i in g:
        if is_ears(i) and not parses_ears(i.text):
            emit("block", i)

def coverage(s, items, tests):                    # check "coverage"; items: the obligations
    for t in tests:
        if any(not exact_token(x) or not live_ears_id(tag_id(x)) for x in t.tags):
            emit("block", t)
        positive = valid_tag_ids(t.tags, "ears")
        if not positive or any(x not in positive
                               for x in valid_tag_ids(t.tags, "negative")):
            emit("block", t)
    for i in items:
        if present(i.untestable_reason):
            continue
        linked = [t for t in tests if has_tag(t, "ears", i.id)] + linked_tests(i, s)
        if not linked or (has_if(i) and not any(
                has_tag(t, "negative", i.id) for t in linked)):
            emit("incomplete" if open_test_handoff(i) else "block", i)

def realizes_part(i, c, alternatives):
    if c.kind not in alternatives:
        return False
    if i.kind == "bounded_context" and c.kind == "component":
        return hosts(c, i.id)                     # only a valid host realizes a bounded context
    return True

def realization(g):                               # check "coverage"; detail "uncovered"
    for i in g:
        if not is_current(i):
            continue
        if any(not any(realizes_part(i, c, alternatives) for c in live_children(i, g))
               for alternatives in realizations(i)):
            emit("incomplete", i, detail="uncovered")
        if is_ears(i) and absent(i.untestable_reason) and not linked_tests(i):
            emit("incomplete", i, detail="uncovered")

def code_relations(g):                            # checks "coverage" and "signatures"
    for x in accepted_relations():                # tags, realizes and code-contract IDs
        if not live(x.target) or kind(x.target) not in x.allowed:
            emit("block", x)                      # reconcile_pass requests the repair

def unique_test_id(t, tests):
    return present(t.id) and sum(u.id == t.id for u in tests) == 1

def bound(s):
    return present(s.runs) and exact_current_governing_revisions(s)

def invalid_run_evidence(*subjects):
    emit("block", *subjects, detail="invalid_evidence")
    request_corrected_evidence(subjects[0])

def run(s, tests):                                # check "run"
    refs = [a.ref for a in s.artifacts]
    if len(refs) != len(set(refs)):
        invalid_run_evidence(s)
    for a in s.artifacts:
        if not known(a):
            emit("incomplete", a)
    for t in tests:
        if not unique_test_id(t, tests):
            invalid_run_evidence(t)
        a = artifact_of(s, t.artifact)            # supplies the test's authorship
        code = [artifact_of(s, x) for x in t.exercises]
        if (a is None or a.role != "test" or not code
                or any(c is None or c.role != "code" for c in code)):
            invalid_run_evidence(t)
        elif not known(a) or not all(known(c) for c in code):
            emit("incomplete", t)
        elif any(a.family == c.family for c in code):
            invalid_run_evidence(t)               # tests come from another family
    if not bound(s):
        emit("incomplete", s)
    else:
        for r in s.runs:
            if r not in valid_runs(s):
                invalid_run_evidence(s, r)        # unknown runner, test or inputs
        for t in tests:
            if unique_test_id(t, tests) and valid_tag_ids(t.tags, "ears"):
                rows = [r for r in valid_runs(s) if r.test_id == t.id]
                if len(rows) != 1 or rows[0].outcome not in ("pass", "fail"):
                    invalid_run_evidence(t)
                elif rows[0].outcome == "fail":
                    emit("block", t)
        scoped = [x.id for x in runners_in_scope(s)]
        for o in s.runner_outcomes or []:
            if o.runner not in scoped:
                invalid_run_evidence(s, o)
        for x in runners_in_scope(s):             # each runner in scope reports exactly once
            outs = [o for o in s.runner_outcomes or [] if o.runner == x.id]
            if not outs:
                emit("incomplete", s)
            elif len(outs) > 1 or outs[0].inputs != inputs_digest(s):
                invalid_run_evidence(s, outs[0])
            elif outs[0].outcome != "pass":
                emit("block", s, outs[0])
    if governs_bound_code(s):
        if unknown(s.ci_evidence):
            emit("incomplete", s)
        elif not s.ci_evidence:
            invalid_run_evidence(s)

def signatures(s):                                # check "signatures"
    if not governs_bound_code(s):
        return
    d = overlay(effective_declaration(), s)       # this submission's declarations applied
    if absent(d):
        emit("incomplete", s)
    else:
        if duplicate_paths(d):
            emit("block", s)
        for x in d:
            if not x.realizes or any(not live(p) or kind(p) not in REALIZABLE
                                     for p in x.realizes):
                emit("block", x)
    if duplicate_paths(s.extracted):
        emit("block", s)
    if not complete_unambiguous_supported_extraction(s):
        emit("incomplete", s)
    elif present(d) and normalized_path_map(d) != normalized_path_map(s.extracted):
        emit("block", s)
    for x in contract_refs(s):                    # IDs carried by code contracts
        if not live_ears_id(x.id):
            emit("block", x)
    return d
```

`declared[]` holds the complete declaration of every component whose bound code the submission changes, an empty list meaning the component exposes no signature; `extracted[]` covers the whole governed bound surface after the submission. `sig.artifact` names the code artifact that holds the signature.

**Rust binding.** v04 builds one binding. Bound code is every `.rs` file under a component's `owns[]`. Declarations and `syn` 2 extraction without macro expansion cover every governed `pub` signature; a `pub` item produced by a macro makes the extraction incomplete. Rust `contracts` 0.6.11 assertions carry EARS IDs in their trailing messages: an unwanted condition requires a system response, and a precondition expresses a caller obligation. The tested CI build and manifest preserve every required assertion: `debug_*` assertions need debug assertions enabled, `test_*` assertions need the test harness, and a deliberate violation must trigger the assertion probe. The first matching row sets `ci_evidence`.

| Evidence | `ci_evidence` |
|---|---|
| The assertion-preservation check or the probe fails | `false` |
| The build preserves every required assertion and the probe fires | `true` |
| Any other case | `unknown` |

**`review`.** An independent reviewer judges each revision against the review criteria of M4 and returns an I3 `review`. The engine uses it for status and approval; submission verdicts rest on decidable and mechanical findings alone.

## I8. Submissions and verdict

```pseudo
def verdict(findings):
    if any(f.disposition == "block" for f in findings):
        return "reject"
    if any(f.disposition == "incomplete" for f in findings):
        request_missing_evidence(findings)
        return None
    return "accept"

def check_submission(s):
    c = change(entry_tier="code", work_id=s.work_id, answers=s.answers)  # the open line from here
    findings, d = submission_findings(s)          # requests it opens land on c
    c.items, c.findings = affected_states(s), findings
    s.declared, s.verdict, s.change_id = d, verdict(findings), c.id
    append_submission(s)                          # committed with the code line (I4)
    reconcile_pass(c, [], allow_promotion=(s.verdict == "accept"))  # a rejected one changes no spec
    return s.verdict
```

## I9. Reconciliation and decisions

`reconcile_pass` evaluates `reconciled`. Each `reconcile` call runs one pass. `config.max_rounds` and `config.families` are its settings.

**Revisions.** Every revision is stored in `items.json` under `item_rev(id, revision)` (I3). `generate` is the agents' write path and sets `author`, `origin` and `sources[]`. Lifecycle follows M2; `superseded` and `retired` (I5) decide it.

**Approval.** A direct `accept` sets `approved_by` on the revision it names. `derive_children` sets each child's `approved_by` to the accept behind its source, which opens the upstream path.
- Each child stores `origin` `downward`, its exact `sources[]` and `first_generation`, all fixed when it is created. Whether a first-generation child needs a direct accept is decided at promotion, under the mode in force for that pass.
- An import candidate has `origin` `import` and waits for a direct accept. A candidate whose parents are not live is held by `graph`, so candidates become current top-down.

For an upward, agent-initiated or import revision, the pass logs `proposal_reason` on an attention entry before evaluating `approved(s)`, so the reason persists when a direct accept promotes `s` in the same call; promotion closes the entry.

**Reviews.** A returned review is logged when the inputs of its request are still current; otherwise the engine requests the review again. Once a review is logged, `fresh(r)` decides whether it is still current.

**Decision timing.** `expand`, `valid` and `conflicting` read one snapshot: the log as it stood before the call's decisions. A batch becomes visible to every other predicate only once it has validated. `answers_dispute` and `upholds` read the log as it stood just before their decision, also when `disputed` calls them later, so `replacement_requested` terminates and replay after a restart gives the same result.

**Mode.** A `reconcile` call with a new `mode` writes it to `config.json` and logs it on its change line before the pass begins; it applies even when the call's decisions are refused, because a mode change is not a decision. Replay reads the mode in force from the latest logged `mode`.

```pseudo
def first_generation(c):                          # stored on c when c is created
    t = tier(c.id)
    return not any(tier(i) == t and ever_current(i) for i in known_item_ids())

def derive_children(s, d):                        # s was just promoted; d is the accept behind s
    for c in generate_children(s):
        c.approved_by = d.id                      # the upstream path, where it applies

def needs_direct_accept(s):                       # under the mode in force at promotion
    return s.origin != "downward" or (s.first_generation and human_owned(tier(s.id)))

def approved(s):                                  # s: a pending revision
    d = decision_by_id(s.approved_by)
    if d is None or d.action != "accept" or held(s):
        return False
    if directly_targets(d, s):
        return True                               # direct accept, every human edit included
    r = latest_review(s)
    return (not needs_direct_accept(s)
            and sources_current(s)
            and sole_pending_revision(s)
            and r is not None and r.agrees
            and not current_failure(s))

def held(s):                                      # guards every promotion path
    if deferred(s):
        return True                               # until a later human decision names s
    if any(f.disposition == "block" and f.check in ("graph", "ears-form")
           for f in findings_about(s)):
        return True                               # lifts once the finding clears
    if s.origin == "human":
        return False                              # human edit
    if not attributed(s):
        return True
    if tier(s.id) != "system":
        return False
    r = latest_review(s)
    if s.origin == "downward":                    # an agreeing review's note justifies
        return r is None or not (r.agrees and nonblank(r.note))
    return r is None or not nonblank(proposal_reason(s))

def awaiting_cascade_review(s):                   # promotes under its upstream accept once reviewed
    d = decision_by_id(s.approved_by)
    return (d is not None and not directly_targets(d, s) and not needs_direct_accept(s)
            and sources_current(s) and latest_review(s) is None)

def latest_review(x):                             # latest current independent review of exactly x
    rs = [r for r in reviews_of(x.id, x.revision)
          if fresh(r) and independent(r, x.author)]
    return rs[-1] if rs else None

def independent(r, author):
    if unknown(r.model) or unknown(r.family):
        return False
    others = set(config.families) - {author.family} if author else set()
    return author is None or (r.model != author.model
                              and (r.family != author.family or not others))

def answers_dispute(d, x):                        # on the log just before d
    return (is_current(x) and disputed(x) and present(d.entry_id)
            and entry_targets(d.entry_id) == [target_of(x)])  # the entry settle raised for x

def upholds(d, x):                                # on the log just before d
    return d.action == "accept" and answers_dispute(d, x)

def replacement_requested(x):                     # the human rejected x's dispute entry
    return any(d.action == "reject" and answers_dispute(d, x)
               for d in decisions_naming(x))

def deferred(x):
    ds = decisions_naming(x)
    return bool(ds) and ds[-1].action == "defer"

def disputed(x):                                  # read by status (I6)
    if is_current(x) and replacement_requested(x):
        return True                               # drift until a newer revision is current
    r = latest_review(x)
    return (r is not None and not r.agrees
            and not any(upholds(d, x) and logged_after(d, r) for d in decisions_naming(x)))

def contested(x):
    return (disputed(x) or current_failure(x)
            or any(f.disposition == "block" for f in current_findings(x)))

def digest(since_change_id):                      # read-only, for query attention
    return [x for c in lines_after(since_change_id) for x in promoted_on(c)
            if not directly_targets(decision_by_id(x.approved_by), x)]

def entry_open(q):                                # derived from the log
    if any(d.action != "defer" for d in decisions_on_entry(q)):
        return False                              # answered through entry_id
    if q.type == "report":
        return True                               # a report waits for a decision
    if q.type == "dispute":
        return any(is_current(t) and disputed(state(t)) for t in q.targets)
    if q.type == "held":
        return any(pending(t) and held(state(t)) for t in q.targets)
    return any(unchanged_since(t, q) for t in q.targets)  # proposal, deferral

def raise_entry(change, type, targets, reason, refs=[]):
    q = next((e for e in open_entries() if e.type == type and e.targets == targets
              and (targets or (e.refs == refs and reason in e.reason.split("\n")))), None)
    if q is None:
        q = attention_entry(new_id("ATT"), type, targets, refs, reason,
                            ["accept", "reject", "defer"])
    elif reason not in q.reason.split("\n"):
        q = with_reason(q, q.reason + "\n" + reason)  # relisted whole on this line (I3)
    append_once(change.attention, q)

def conflicting(ds):                              # the batch is validated as one unit
    named = [(t.id, t.revision) for d in ds for t in d.targets]
    entries = [d.entry_id for d in ds if present(d.entry_id)]
    accepted = [t.id for d in ds if d.action == "accept" for t in d.targets if pending(t)]
    return (len(named) != len(set(named)) or len(entries) != len(set(entries))
            or len(accepted) != len(set(accepted)))

def valid(d):                                     # d.targets already expanded
    if present(d.entry_id) and d.entry_id not in [q.id for q in open_entries()]:
        return False                              # unknown or closed entry
    if absent(d.entry_id) and not d.targets:
        return False
    if d.action == "reject" and d.targets and not d.redirect:
        return False                              # a report entry's reject only closes it
    if any(superseded(t) or retired(t) for t in d.targets):
        return False
    for t in map(state, d.targets):
        if not pending(t) and not answers_dispute(d, t):
            return False                          # a current revision is decided through its dispute entry
    return all(latest_review(t) for t in map(state, d.targets)
               if upholds(d, t))                  # upholding cites a review

def apply_decision(d, change):                    # effects evaluated before d is logged
    if d.action == "defer" and d.targets and absent(d.entry_id):
        raise_entry(change, "deferral", d.targets, d.reason)  # a deferral stays visible
    if d.action == "defer" or (present(d.entry_id) and not entry_targets(d.entry_id)):
        return []                                 # a report entry's decision only closes the entry
    for t in map(state, d.targets):
        if pending(t) and d.action == "accept":
            t.approved_by = d.id                  # promotion runs through approved()
        elif pending(t):
            retire(t)                             # reject
        elif upholds(d, t):
            request_repair(t, cite=latest_review(t))  # code presumed wrong
    return [t.id for t in d.targets] + (d.redirect or [])  # a reject on a dispute reaches settle

def settle(x, change):                            # x: contested current item or pending revision
    if replacement_requested(x):
        request_repair(x)                         # a human request comes first; x stays drift
        return []
    if is_current(x) and any(p.origin == "downward" and awaiting_cascade_review(p)
                             for p in pending_revisions([x])):
        return []                                 # the pending downward revision is the repair
    rounds = 0
    while disputed(x) and not round_proposals(x) and rounds < config.max_rounds:
        rounds += 1
        review_round(x)
    change.rounds = max(change.rounds or 0, rounds)
    if round_proposals(x):
        return [p.id for p in round_proposals(x)] # decided on a later iteration
    if disputed(x):
        raise_entry(change, "dispute", [target_of(x)], dispute(x))
    elif not contested(x):
        return []                                 # the rounds resolved it
    elif latest_review(x):
        request_repair(x, cite=latest_review(x))  # failure or block: code via out, spec via generate
    else:
        request_review(x)
    return []

def reconcile_pass(change, reports, allow_promotion=True):
    seeds = [x.id for x in change.items] + [r.item_id for r in change.reviews]
    if allow_promotion:                           # an evaluation-only pass records, never promotes
        for x in spec_edits():
            seeds.append(add_pending(x, author=None, base=current_revision(x.id)))
    for d in change.decisions:
        d.targets = expand(d)                     # logged in expanded form
    if conflicting(change.decisions) or not all(valid(d) for d in change.decisions):
        refuse(change.decisions)                  # all returned to the human; the pass continues
        change.decisions = []
    for p in reports:                             # problem reports, from agents or humans
        raise_entry(change, "report", [], p.reason, refs=p.refs)
    for c, paths in unsubmitted_changes():        # code changed outside any submission
        raise_entry(change, "report", [], " ".join(["unsubmitted code change:"] + paths),
                    refs=[c.id])
    for d in change.decisions:
        seeds += apply_decision(d, change)
    settled = set()
    while seeds:                                  # ends: each iteration promotes, retires or settles
                                                  # a new (revision, evidence) pair, all finite
        affected = walk_both_ways(seeds)
        pend = pending_revisions(affected)
        seeds = []
        for x in affected + pend:
            append_once(change.items, state(x))   # one entry per distinct (id, revision)
            if superseded(x):
                retire(x)
                continue
            request_current_evidence(x)
            resurface_deferrals(x, change)
            k = (x.id, x.revision, evidence_key(x))
            if contested(x) and k not in settled:
                settled.add(k)
                seeds += settle(x, change)
        for s in pend:
            if superseded(s):
                retire(s)                         # rechecked after each promotion
                continue
            d = decision_by_id(s.approved_by)
            if s.origin in ("upward", "agent", "import") and not reason_logged(s):
                raise_entry(change, "proposal", [target_of(s)], proposal_reason(s))  # logged first
            if allow_promotion and approved(s):
                promote(s)
                change.items.insert(0, state(s))  # second, leading listing marks the promotion
                if not editorial(s.id, s.revision):
                    derive_children(s, d)         # an editorial revision changes nothing below
                seeds.append(s.id)
            elif d and directly_targets(d, s) and held(s):
                raise_entry(change, "held", [target_of(s)], held_reason(s))  # accepted, still held
            elif not (awaiting_cascade_review(s) or (d and directly_targets(d, s))):
                raise_entry(change, "proposal", [target_of(s)], proposal_reason(s))  # waits on a human
    for x in touched_revisions(change):
        for f in findings_about(x):
            append_once(change.findings, f)       # the spec findings the pass ends with
    for f in record_findings():
        append_once(change.findings, f)           # decision records, plan entries, code relations
        if f.disposition == "block" and f.subjects[0].type == "relation":
            request_repair(f.subjects[0])         # accepted code repaired through out
    for x in change.items:
        x.status = status(x)
    write_change_line(change)
```
