# VibeLoom implementation (v04)

[Methodology](vibeloom-methodology.md) defines the obligations. Logic uses Python-like `pseudo`. Braces mark placeholders `{snake_case}` or host names such as `{project-root}`. Shapes use `name(field, …)`, entities `PRD-REQ-012`, fields `item.status`.

## I1. Boundary and adapters

| Port | Direction | Carries |
|---|---|---|
| `in` | Host → VibeLoom | Submissions including artifact changes and hot-fixes, evidence, problem reports, host IDs |
| `out` | VibeLoom → host | Handoffs, repair and evidence requests, findings, verdicts, minted IDs |

Each `adapter-{host}.md` maps these ports. Human decisions enter through `reconcile`. Report reasons include every reported item ID as a separate word (I2).

```pseudo
def adapter_conforms(adapter):
    return all([
        adapter.entity_map,       # objects → I8 prefixes, including gaps
        adapter.id_aliasing,      # aliases and missing-ID minting
        adapter.event_map,        # events → in
        adapter.evidence_map,     # signatures, producers, runs, CI, unknowns
        adapter.handoff_map,      # out → host tasks
        adapter.token_map,        # host → canon placeholders
        not adapter.orchestrates
    ])
```

## I2. Items, IDs, status

```text
item(id, aliases[], text, derives_from[], revision, status, untestable_reason?)
item_rev(id, revision)
item_state(id, revision, status, author?: model_ref(model, family), approved_by?)
```

IDs use a listed prefix, hyphen and ≥3 ASCII digits, permanently unique. `CHG`, `DEC`, `QUE` identify changes, decisions and queue entries. I8 lists the other prefixes.

Changing `(item.text, item.derives_from, item.untestable_reason)` creates a fresh per-item revision.

| Prefix | Permitted parents | Required |
|---|---|---|
| `INT-TRT` | ∅ | Root |
| `PRD-REQ` | `INT-TRT` | ≥1 |
| `USM-STR` | `PRD-REQ`, `USM-STR` | ≥1, every chain reaches `PRD-REQ` |
| `DOM-ENT`, `DOM-INV`, `UX-SCR`, `UX-REQ` | `USM-STR`, `PRD-REQ` | ≥1 `USM-STR` |
| `SYS-CMP` | `PRD-REQ`, `DOM-ENT`, `DOM-INV`, `UX-SCR`, `UX-REQ` | ≥1 |
| `SYS-REQ` | All permitted `SYS-CMP` parents plus `SYS-CMP` | ≥1 |

Affected items include changes, both endpoints of edited edges and their transitive dependencies and dependants via `derives_from[]`, tags and `realizes[]` in both graphs.

Replay follows line and array order. `lines_from(c)` includes `c` through the evolving open line, whose `items[]` includes touched revisions as examined. Closing a line lists each item's current revision first when present. `first_seen` compares `(id, revision)` against earlier lines. `first_touched_revision(i, h)` is the first revision of `i` listed so far on the open line `h`. `ancestors` follows every transitive parent using retained revisions and `head`.

Each `code` line pairs by ordinal with one submission evaluated before its reviews. `changed_artifacts` compares `(ref, rev)` against the preceding evaluation per ref, including additions and removals in scope. `targets` follows old and new tags and `realizes[]`, including tests exercising changed code.

Only human authors omit `author`. Absent or blank attribution is unknown. Empty arrays are present.

```pseudo
def known(a):
    return present(a) and not unknown(a.model) and not unknown(a.family)

def attributed(s):
    return absent(s.author) or known(s.author)

def head(i, h):
    if h is open_line():                          # the revision closing h will list first
        return (current_revision(i) or first_touched_revision(i, h)
                or head(i, previous(h)))          # reflects promote immediately; matches replay
    return next((x.revision for c in newest_first_through(h)
                 for x in c.items if x.id == i), None)

def resurface_deferrals(x, change):
    for q in open_deferred_entries():             # open entries carrying a defer
        if target(x) in q.targets or (not q.targets and x.id in q.reason.split()):
            append_once(change.queue, q)          # retain QUE identity

def fresh(r):
    c = line_of(r)
    parents = ancestors(r.item_id, r.revision, c)
    for h in lines_from(c):
        if any(head(p, h) != head(p, previous(h)) for p in parents):
            return False
        for x in h.items:
            if first_seen(x, h) and (x.id in parents or
                    (x.id == r.item_id and x.revision != r.revision)):
                return False
        if h != c and h.entry_tier == "code":
            if any(r.item_id in targets(a, h) for a in changed_artifacts(h)):
                return False
    return True

def current_failure(item):
    return any(r.outcome == "fail"
               for s in submissions_on_current_inputs(item)
               if bound(s)
               for t in submitted_tests(s)
               if has_tag(t, "ears", item.id)
               and unique_test_id(t, submitted_tests(s))
               for r in s.runs if r.test_id == host_test_id(t))

def confirmed_mismatch(item):
    return any(f.disposition == "block" and f.check != "run"
               for f in current_findings(item))

def status(item):
    if disputed(item) or current_failure(item) or confirmed_mismatch(item):
        return "drift"
    if (pending(item) or current_findings(item)
            or not all_applicable_checks_complete(item)):
        return "unverified"
    return "ok"
```

`submissions_on_current_inputs` and `current_findings` match the exact revision and current artifacts. Completeness requires all applicable evidence, including independent review and passing coverage runs.

Every affected revision gets a logged status. `unverified` and `drift` require an open request, queue target or deferral.

## I3. Submissions and verdict

`out` carries governing revisions, design, signatures, goal, reasons and completion criteria. Plans return ordered prose entries citing contract IDs.

```text
submission(work_id, input_revisions[]: item_rev,
           artifacts[]: artifact(ref, rev, model, family),
           declared[]?: sig(path, sig, realizes[]),
           extracted[]: extracted_sig(path, sig),
           runs[]?: run_outcome(test_id, outcome), ci_evidence, verdict?)
```

`work_id` is opaque. `(artifact.ref, artifact.rev)` identifies immutable content. Adapters expose submitted tests, producers and exercised code artifacts.

Declarations and restricted `syn` extraction cover all governed Rust `pub` signatures. Key by qualified owner path and name. Normalize formatting, retaining visibility, ordered parameter types, return type and generic constraints.

`last_accepted_rust_declaration()` returns the latest accepted effective Rust declaration or absence. Null denotes a withheld verdict.

```pseudo
def verdict(findings):
    if any(f.disposition == "block" for f in findings):
        return "reject"
    if any(f.disposition == "incomplete" for f in findings):
        request_missing_evidence_through_out(findings)
        return None
    return "accept"

def check_submission(s, findings, effective_declaration):  # I5 results
    s.declared, s.verdict = effective_declaration, verdict(findings)
    append_submission(s)                          # submissions.jsonl
    c = change(entry_tier="code", items=affected_states(s), findings=findings)
    reconcile_pass(c, [])                         # I2 traversal; one paired line
    return s.verdict
```

## I4. Test evidence and Rust

`test_id` is the host reference. `structured_tags` reads all attempted `ears` and `negative` tokens, including malformed ones, from attributes, runner tags or immediately preceding comments.

`exact_I4_token` and `has_tag` match `ears:{id}` or `negative:{id}` literally, with case-sensitive I2 IDs. Only `ears:{id}` establishes targets. `negative:{id}` checks the unwanted-condition response.

Present `runs[]`, including `[]`, is complete. Outcomes are `pass`, `fail`, `skipped`. Evidence binds work, governing revisions and exercised artifact versions.

Rust `contracts` 0.6.11 assertions carry EARS IDs in trailing messages. Unwanted conditions require system responses. Preconditions express caller obligations.

`ci_evidence` is true when the tested CI build and manifest preserve all required assertions (`debug_*` requires debug assertions, `test_*` test-harness execution) and deliberate violation fires the probe. Either failure gives false, otherwise missing evidence gives unknown.

## I5. Checks

Checks run independently. `emit` records an I7 finding. Live IDs resolve with candidates substituted for bases.

```pseudo
def graph(items, records, plan):
    for x in items + records:
        if (not matches_I2_id_and_prefix(x)
                or distinct_entities_claim(x.id)
                or reassigned_or_reused(x.id)):
            emit("block", x)
    for i in items:
        if not attributed(state(i)):
            emit("incomplete", i)
        if file_of(i) != file_for_prefix(i.id):
            emit("block", i)
        if (any(not live(p) for p in i.derives_from)
                or not satisfies_I2_parent_table(i)
                or in_derivation_cycle(i)):
            emit("block", i)
    for rec in provenance_records(records):
        if (absent(rec.about) or not isinstance(rec.about, list) or not rec.about
                or any(x not in known_item_ids() for x in rec.about)
                or not isinstance(rec.supersedes, list)
                or any(x not in earlier_provenance_ids(rec)
                       for x in rec.supersedes)):
            emit("block", rec)
    for entry in plan:
        ids = contract_citations(entry)
        if not ids or any(not live_contract_id(x) for x in ids):
            emit("block", entry)

def ears_form(items):
    for i in items:
        if ears_prefix(i.id) and not full_parse_I8(i.text):
            emit("block", i)

def coverage(items, tests):
    for t in tests:
        tags = structured_tags(t)
        if any(not exact_I4_token(x) or not live_ears_id(tag_id(x))
               for x in tags):
            emit("block", t)
        positive = valid_tag_ids(tags, "ears")
        if not positive or any(x not in positive
                               for x in valid_tag_ids(tags, "negative")):
            emit("block", t)
    for i in items:
        if present(i.untestable_reason) and not trim(i.untestable_reason):
            emit("block", i)
        if not ears_prefix(i.id) or present(i.untestable_reason):
            continue
        linked = [t for t in tests if has_tag(t, "ears", i.id)]
        if not linked or (has_if(i) and not any(
                has_tag(t, "negative", i.id) for t in linked)):
            emit("incomplete" if open_test_handoff(i) else "block", i)

def unique_test_id(t, tests):
    k = host_test_id(t)
    return present(k) and sum(host_test_id(u) == k for u in tests) == 1

def bound(s):
    return (present(s.runs)
            and exact_current_governing_revisions(s.input_revisions)
            and run_inputs_match(s.work_id, s.artifacts, s.input_revisions))

def invalid_run_evidence(x):
    emit("block", x)
    request_corrected_evidence_through_out(x)

def run(s, tests):
    for a in s.artifacts:
        if not known(a):
            emit("incomplete", a)
    for t in tests:
        if not unique_test_id(t, tests):
            invalid_run_evidence(t)
        a = producer_artifact(t)
        code = tested_code_artifacts(t)
        if unknown(a) or unknown(code) or not code:
            emit("incomplete", t)
            continue
        for c in code:
            if unknown(a.family) or unknown(c.family):
                emit("incomplete", t)
            elif a.family == c.family:
                invalid_run_evidence(t)
    if not bound(s):
        emit("incomplete", s)
    else:
        for t in tests:
            if unique_test_id(t, tests) and valid_tag_ids(structured_tags(t), "ears"):
                rows = [r for r in s.runs if r.test_id == host_test_id(t)]
                if len(rows) != 1 or rows[0].outcome not in ("pass", "fail"):
                    invalid_run_evidence(t)
                elif rows[0].outcome == "fail":
                    emit("block", t)
    if governs_rust(s):
        if unknown(s.ci_evidence):
            emit("incomplete", s)
        elif not s.ci_evidence:
            invalid_run_evidence(s)

def signatures(s):
    if not governs_rust(s):
        return
    d = s.declared if present(s.declared) else last_accepted_rust_declaration()
    if absent(d):
        emit("incomplete", s)
    else:
        if duplicate_paths(d):
            emit("block", s)
        for x in d:
            if not x.realizes or any(
                    not live(p) or prefix(p) not in ("DOM-ENT", "DOM-INV", "UX-SCR")
                    for p in x.realizes):
                emit("block", x)
    if duplicate_paths(s.extracted):
        emit("block", s)
    if not complete_unambiguous_supported_extraction(s):
        emit("incomplete", s)
    elif present(d) and normalized_path_map(d) != normalized_path_map(s.extracted):
        emit("block", s)
    return d
```

`state` resolves `(id, revision)` to `item_state`. `known_item_ids` includes pending and historical IDs. `earlier_provenance_ids` follows file order. `contract_citations` includes all claimed references.

`valid_tag_ids` resolves exact I4 tokens of the requested kind to live EARS items. `open_test_handoff` means outstanding test work for that item.

`bound` requires known, equal work IDs, complete governing revision sets and exercised artifact versions. `submitted_tests` covers the submitted inventory.

`governs_rust` selects governed Rust submissions. Complete extraction uniquely resolves every public signature in supported syntax. `normalized_path_map` uses I3 keys and forms. `declared=[]` denotes an empty surface.

**`review`** judges M5 criteria and M3 subjects for status and approval. Verdicts use mechanical findings only.

## I6. Reconciliation and decisions

`reconcile_pass` executes M5, one pass per `reconcile` call. `max_rounds` (default 3) and `families[]` are engine settings.

**Revisions and records.**
- **Pending revisions.** A pending revision is an `item` plus its `item_state` (I2, stored per I8), keyed by `item_rev(id, revision)`, with `base` when it revises a current item.
- **Authors.** `generate` (I7) is the agents' write path, and it sets `author`. An absent `author` marks a human edit. `spec_edits()` reads the item files of I8.
- **`spec/` contents.** `promote` writes the new current text to `spec/` (I8). Retiring a human edit restores the current text wherever `spec/` still shows that edit.
- **`approved_by`.** A direct `accept` sets it on the revision it names. `derive_children` sets it on every revision it generates, using the accept that made the source current. `downward(s)` holds when the first logged `item_state` of `s` carries an `approved_by` set by `derive_children`, that is, a decision whose targets name an upstream revision and leave `s` out.
- **`proposal_reason(s)`** is the reason `generate` returned, or for a human edit the engine's diff summary. `reconcile_pass` raises a queue entry for every agent-initiated `s` it examines, before promotion, so the change line persists the reason even when a direct accept promotes `s` in the same pass; promotion then closes the entry.
- **Reviews.** A returned review is logged when its request's inputs are still current, and requested again otherwise. `fresh(r)` (I2) then decides its currency.
- **Superseded and retired.**
  - A pending revision is superseded once its `base` stops being current, and the pass retires it.
  - A current target is superseded once its item has a newer current revision.
  - Rejected proposals and vetoed revisions are retired. A vetoed revision stays current and `drift` until a newer revision supersedes it.
- **Digest.** `in_digest(t)` holds for a current revision whose `approved_by` decision names an ancestor rather than `t`. It holds until an `accept` or `reject` names `t`.
- **Decision effects.** `is_veto` and `upholds`, including where `disputed` calls `upholds`, read the log as it stood just before their decision. A veto persists as `retire` in `.vibeloom/items.json`. With log-only `fresh` (I2), a replay after a restart gives the same result.

**Queue.**
- `raise_queue` reuses an open entry that has the same nonempty targets. Options default to `accept`, `reject` and `defer`.
- An entry closes when an `accept` or `reject` names its `id` through `queue_id`, or, when it has targets, once every target is superseded, retired or promoted. Problem reports raise targetless entries, so for a current revision the only open entry targeting exactly it is the one `settle` raised.
- A deferral keeps its entry open. `resurface_deferrals` lists it on the change line of every pass that touches its targets or, for a targetless entry, an item whose I2 ID its reason cites.

```pseudo
def approved(s):                                  # s: pending contract or SYS-* revision
    d = decision_by_id(s.approved_by)             # DEC-* in change.decisions[]
    if d is None or d.action != "accept" or held(s):
        return False
    if directly_targets(d, s):
        return True                               # human acceptance, incl. human spec/ edits
    r = latest_review(s)
    return (initiating_revision_current(s, d)     # the revision d made current, from which s derived
            and only_open_proposal(s)
            and r is not None and r.agrees
            and not current_failure(s))           # I2

def held(s):                                      # guards every promotion path
    if deferred(s):
        return True                               # until a later human decision names s
    if s.author is None:
        return False                              # human edit
    if not attributed(s):                         # I2
        return True
    if not is_sys(s.id):
        return False
    r = latest_review(s)
    if downward(s):                               # an agreeing review's note justifies, on either path
        return r is None or not (r.agrees and nonblank(r.note))
    return r is None or not nonblank(proposal_reason(s))

def awaiting_cascade_review(s):
    d = decision_by_id(s.approved_by)
    return (d is not None and not directly_targets(d, s)
            and initiating_revision_current(s, d) and latest_review(s) is None)

def latest_review(x):                             # latest current independent review of exactly x
    rs = [r for r in reviews_of(x.id, x.revision)
          if fresh(r) and independent(r, x.author)]                  # I2
    return rs[-1] if rs else None

def independent(r, author):
    if unknown(r.model) or unknown(r.family):
        return False
    return author is None or (r.model != author.model
                              and (r.family != author.family or families == [author.family]))

def is_veto(d, x):                                # on the log just before d
    return d.action == "reject" and is_current(x) and (in_digest(x) or disputed(x))

def upholds(d, x):                                # on the log just before d
    return (d.action == "accept" and is_current(x) and disputed(x)
            and present(d.queue_id)
            and queue_targets(d.queue_id) == [target(x)])  # the entry settle raised for x

def vetoed(x):                                    # persisted by apply_decision
    return retired(x) and is_current(x)

def deferred(x):
    ds = decisions_naming(x)
    return bool(ds) and ds[-1].action == "defer"

def disputed(x):                                  # read by status (I2)
    if vetoed(x):
        return True                               # drift until a newer revision
    r = latest_review(x)
    return (r is not None and not r.agrees
            and not any(upholds(d, x) and logged_after(d, r) for d in decisions_naming(x)))

def contested(x):
    return (disputed(x) or current_failure(x)
            or any(f.disposition == "block" for f in current_findings(x)))   # I2
```

```pseudo
def shares_an_item(ds):                           # competing accepts, also within one decision
    ids = [t.id for d in ds if d.action == "accept" for t in d.targets if is_pending(t)]
    return len(ids) != len(set(ids))

def valid(d):                                     # reconcile guards; d.targets already expanded
    if d.action == "reject" and not d.redirect:
        return False
    if any(superseded(t) or retired(t) for t in d.targets):
        return False
    return all(latest_review(t) for t in map(state, d.targets)
               if upholds(d, t))                  # upholding cites a review

def apply_decision(d):                            # effects evaluated before d is logged
    for t in map(state, d.targets):               # item_state (I5), so author is known
        if is_pending(t) and d.action == "accept":
            t.approved_by = d.id                  # promotion runs through approved()
        elif is_pending(t) and d.action == "reject":
            retire(t)
        elif is_veto(d, t):
            retire(t)                             # persisted veto: stays current and drift
        elif upholds(d, t):
            request_repair(t, cite=latest_review(t))  # code presumed wrong
    if d.action == "defer":
        return []
    return [t.id for t in d.targets] + (d.redirect or [])

def settle(x, change):                            # x: contested current item or pending revision
    if vetoed(x):
        request_repair(x)                         # generate proposes a replacement for the human
        return []
    rounds = 0
    while disputed(x) and not round_proposals(x) and rounds < max_rounds:
        rounds += 1
        review_round(x)                           # author answers; reviewer logs a review, or generate proposes
    change.rounds = max(change.rounds or 0, rounds)
    if round_proposals(x):
        return [p.id for p in round_proposals(x)] # decided in the pending loop
    if disputed(x):
        raise_queue(change, [target(x)], dispute(x))
    elif latest_review(x):
        request_repair(x, cite=latest_review(x))  # failure or block; code via out, spec via generate
    else:
        request_review(x)
    return []

def reconcile_pass(change, reports):
    seeds = [x.id for x in change.items] + [r.item_id for r in change.reviews]
    for x in spec_edits():                        # revision tuple (I2) matching neither current nor an open human edit
        seeds.append(add_pending(x, author=None, base=current_revision(x.id)))  # supersedes x's earlier open edit
    for d in change.decisions:
        d.targets = expand(d)                     # queue_id → open targets; a target without revision
                                                  # names its item's open human edit; logged expanded
    if shares_an_item(change.decisions) or not all(valid(d) for d in change.decisions):
        refuse(change.decisions)                  # returned to the human; the rest of the pass runs
        change.decisions = []
    for p in reports:                             # problem reports through in (I1)
        raise_queue(change, [], " ".join([p.reason] + [t.id for t in p.targets]))  # targetless; reason cites the IDs
    for d in change.decisions:
        seeds += apply_decision(d)
    touched, settled = [], []
    while seeds:
        affected = walk_both_ways(seeds)          # I2 traversal
        touched += affected + pending_revisions(affected)  # I7 items[]
        seeds = []
        for x in affected + pending_revisions(affected):
            if superseded(x):
                retire(x)
                continue
            request_current_evidence(x)           # via out or generate: reviews, tests, runs, attribution, notes, reasons
            resurface_deferrals(x, change)
            if contested(x) and x not in settled:
                settled.append(x)
                seeds += settle(x, change)
        for s in pending_revisions(affected):
            if superseded(s):
                retire(s)                         # rechecked after each promotion
                continue
            d = decision_by_id(s.approved_by)
            if s.author is not None and not downward(s):
                raise_queue(change, [target(s)], proposal_reason(s))  # logs the reason; closes on promotion
            if approved(s):
                promote(s)                        # current in items.json and spec/
                change.items.insert(0, state(s))  # open line lists it first, so I2 head sees it now
                derive_children(s, d)             # generate, incl. first generation of a child tier
                seeds.append(s.id)
            elif not (awaiting_cascade_review(s) or (d and directly_targets(d, s))):
                raise_queue(change, [target(s)], proposal_reason(s))
    for x in touched:
        x.status = status(x)                      # I2
    write_change_line(change)                     # I7
```

## I7. Interface and change log

**Operations**, local JSON over `spec/` and `.vibeloom/`:

| Operation | Input | Result |
|---|---|---|
| `generate` | Target tier, source IDs and revisions | Pending revisions with `author`, plus a reason for an agent-initiated proposal; or a host handoff through `out` (I1, I3) |
| `check` | Item IDs or a `submission` (I3). Artifact changes, hot-fixes included, arrive as submissions | I5 findings, `status` per item (I2), and `verdict`. Evaluating a submission (`check_submission`, I3) runs `reconcile_pass` over its affected items and writes their `code` change line |
| `reconcile` | Changed IDs and `entry_tier` (`intent` to `system`), reviews, problem reports, human decisions. Reads `spec/` | The `change` line and any refused decisions (I6) |
| `query attention` | Project | Open entries and digest with deferrals, pending revisions and holds, rebuilt from the log and `items.json` |

**Change log (`.vibeloom/change-log.jsonl`, I8).** One `change` per line; `item_state` as in I2.

```text
change(id, entry_tier?, items[]: item_state,
       findings[]: finding(check, item_ids[], disposition, detail),
       reviews[]: review(item_id, revision, model, family, agrees, note?),
       decisions[]: decision(id, action, targets[]: target(id, revision, base?), queue_id?, redirect[]?, reason),
       queue[]: queue_entry(id, targets[]: target, reason, options[]), rounds?)
```

- **`entry_tier`:** `intent`, `prd`, `usm`, `domain`, `ux`, `system` for spec changes, `code` exclusively for `check_submission` (I3), absent otherwise.
- **`items[]`:** every `item_state` the pass touched, including pending revisions.
- **`finding`:**
  - `check` is `graph`, `ears-form`, `coverage`, `run` or `signatures`;
  - `disposition` is `block` or `incomplete`.
- **`decision`:**
  - `action` is `accept`, `reject` or `defer`;
  - `redirect[]` holds at least one item ID on `reject`.
- **`queue_entry.options[]`:** drawn from `accept`, `reject` and `defer`.

## I8. Files and EARS grammar

`spec/` shows current items plus open human edits. `.vibeloom/items.json` retains revisions, current snapshots, pending and retired states. Sibling `change-log.jsonl` and `submissions.jsonl` are append-only UTF-8 JSONL. Host paths persist.

| Prefix | File | EARS |
|---|---|---|
| `INT-TRT` | `spec/intent.md` | — |
| `PRD-REQ` | `spec/prd.md` | Yes |
| `USM-STR` | `spec/usm.md` | — |
| `DOM-ENT` | `spec/domain.md` | — |
| `DOM-INV` | `spec/domain.md` | Yes |
| `UX-SCR` | `spec/ux.md` | — |
| `UX-REQ` | `spec/ux.md` | Yes |
| `SYS-CMP` | `spec/system.md` | — |
| `SYS-REQ` | `spec/system.md` | Yes |
| `PDR`, `ADR` | `spec/decisions.md` | — |

**Items.** I6 reads the six item files. YAML frontmatter optionally holds provenance. Items open with `## {id}` plus optional ` — {title}`. An optional fenced `yaml` block holds `derives_from` (ID list, default `[]`) and optional `untestable_reason` (string). The next paragraph is `item.text`.

**Provenance.** Humans directly or agents through `generate` append `## {id}` records (`PDR-{nnn}` contract, `ADR-{nnn}` design). Fenced `yaml` requires `about` (nonempty item-ID list) and permits `supersedes` (earlier record-ID list, default `[]`). Context, decision and consequences are unchecked. Later `supersedes` citations imply `superseded`, otherwise `accepted`. Optional ADR and PDR prefill uses promoted design justifications and human decision reasons respectively.

**EARS grammar** (Mavin et al. 2009). `ears-form` matches the entire paragraph. Keywords match case-insensitively at word boundaries. `SP` is one or more ASCII spaces. Lexical fields contain at least one character after trimming.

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

The parser returns `has_if` exactly when `unwanted_tail` matches.
