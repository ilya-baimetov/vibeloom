# VibeLoom implementation (v04)

[Methodology](vibeloom-methodology.md) defines the obligations. Engine logic uses Python-like `pseudo`. Braces mark placeholders such as `{snake_case}`. Record shapes use `name(field, …)`, IDs use `PRD-REQ-012` and field references use `item.status`.

## I1. Boundary and adapters

| Port | Direction | Carries |
|---|---|---|
| `in` | Host → VibeLoom | Submissions including artifact changes and hot-fixes, evidence, problem reports, host IDs |
| `out` | VibeLoom → host | Handoffs, repair and evidence requests, findings, verdicts, minted IDs |

Each `adapter-{host}.md` maps the host to these ports. Human decisions enter through `reconcile`. Each problem report's reason includes every reported item ID as a separate word (I2).

```pseudo
def adapter_conforms(adapter):
    return all([
        adapter.entity_map,       # host objects → I8 prefixes, including gaps
        adapter.id_aliasing,      # host aliases and missing-ID minting
        adapter.event_map,        # host events → in
        adapter.evidence_map,     # signatures, producers, runs, CI, unknowns
        adapter.handoff_map,      # out → host tasks
        adapter.token_map,        # host names → canon placeholders
        not adapter.orchestrates
    ])
```

## I2. Items, IDs, status

```text
item(id, aliases[], text, derives_from[], revision, status, untestable_reason?, removed?)
item_rev(id, revision)
item_state(id, revision, status, author?: model_ref(model, family), approved_by?)
```

An ID consists of a listed prefix, a hyphen and at least three ASCII digits. Each ID permanently identifies one entity. `CHG`, `DEC` and `QUE` identify changes, decisions and queue entries respectively. I8 lists the other prefixes.

Changing `item.text`, `item.derives_from`, `item.untestable_reason` or `item.removed` creates a fresh revision of that item. A revision with `removed` true is a removal; once it is current, its item leaves the graph.

| Prefix | Permitted parents | Required |
|---|---|---|
| `INT-TRT` | ∅ | Root |
| `PRD-REQ` | `INT-TRT` | ≥1 |
| `USM-STR` | `PRD-REQ`, `USM-STR` | ≥1, every chain reaches `PRD-REQ` |
| `DOM-ENT`, `DOM-INV`, `UX-SCR`, `UX-REQ` | `USM-STR`, `PRD-REQ` | ≥1 `USM-STR` |
| `SYS-CMP` | `PRD-REQ`, `DOM-ENT`, `DOM-INV`, `UX-SCR`, `UX-REQ` | ≥1 |
| `SYS-REQ` | All permitted `SYS-CMP` parents plus `SYS-CMP` | ≥1 |

**Affected items.** The engine starts with changed items and both endpoints of edited edges. It follows `derives_from[]`, test tags and `realizes[]` transitively in both directions through the graphs before and after the change.

**Replay.** The engine reads lines and arrays in recorded order. The open line keeps one `items[]` entry per distinct touched `(id, revision)` pair, including input entries. Repeated examination reuses that entry. Each promotion adds the extra entry that I6 inserts at the front. A promoted pair therefore occurs twice on its promotion line. Each item's current revision appears first among its entries when the line closes.

- `lines_from(c)` includes every line from `c` through the open line; `newest_first_through(h)` reads backwards from `h`; `previous(h)` is the line before `h`, or the start of the log.
- `current_revision(i)` returns the current revision of `i`, or `None` before its first promotion.
- `open_line()` is the change line being built; `line_of(r)` is the line that logged review `r`.
- `first_touched_revision(i, h)` returns the first revision of `i` listed so far on `h` or `None`.
- `first_seen(x, h)` identifies the first line containing `(x.id, x.revision)`.
- `ancestors(i, revision, c)` follows every transitive parent using retained revisions and `head` at `c`.

**Submission history.** The engine pairs `code` lines with submissions in file order and evaluates each submission before recording its line's reviews. `changed_artifacts(h)` compares each `(ref, rev)` with the preceding evaluation of that reference, including additions and removals in scope. `targets(a, h)` follows old and new tags and `realizes[]` references, including targets of tests exercising changed code.

**Attribution.** Human edits omit `author`. `present` includes empty arrays, and `absent` is its complement. `unknown` covers missing, blank or explicitly unknown values.

```pseudo
def known(a):
    return present(a) and not unknown(a.model) and not unknown(a.family)

def attributed(s):
    return absent(s.author) or known(s.author)

def editorial(i, b):                              # revision b of item i keeps its base's meaning (M5)
    x = state(item_rev(i, b))
    if base_of(i, b) is None or removal_transition(i, b):
        return False
    r = next((r for r in reviews_of(i, b)          # I6; the first explicit comparison is final
              if independent(r, x.author) and present(r.same_meaning)), None)
    return r is not None and r.agrees and r.same_meaning

def equivalent(i, a, b):                          # b is a, or reaches a through editorial revisions
    while b is not None and b != a and editorial(i, b):
        b = base_of(i, b)
    return a == b

def head(i, h):
    if h is open_line():
        return (current_revision(i) or first_touched_revision(i, h)
                or head(i, previous(h)))          # reflects promotion immediately
    return next((x.revision for c in newest_first_through(h)
                 for x in c.items if x.id == i), None)

def resurface_deferrals(x, change):
    for q in open_deferred_entries():             # open entries whose latest decision is defer
        if target(x) in q.targets or (not q.targets and x.id in q.reason.split()):
            append_once(change.queue, q)          # I6

def fresh(r):
    c = line_of(r)
    parents = ancestors(r.item_id, r.revision, c)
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

`target(x)` constructs the I7 target for the exact revision, including its base when present. `pending(item)` identifies a revision awaiting promotion or retirement. I6 defines `disputed`.

`submissions_on_current_inputs` selects run evidence for the exact revision, or a revision `equivalent` to it, and current artifacts. `current_findings` selects findings for the exact revision and current artifacts. `all_applicable_checks_complete` requires all applicable evidence, including independent review and passing coverage runs.

The engine logs every affected revision's status. Each `unverified` or `drift` revision requires an open request, queue target or deferral.

## I3. Submissions and verdict

A handoff through `out` carries governing revisions, design, signatures, goal, reasons, completion criteria and the `accepted` PDR and ADR records whose `about` names a governing item. The host returns plans as ordered prose entries citing contract IDs.

```text
submission(work_id, input_revisions[]: item_rev,
           artifacts[]: artifact(ref, rev, model, family),
           declared[]?: sig(path, sig, realizes[]),
           extracted[]: extracted_sig(path, sig),
           runs[]?: run_outcome(test_id, outcome), ci_evidence, verdict?)
```

The host supplies an opaque `work_id`. Each `(artifact.ref, artifact.rev)` identifies immutable content. Adapters expose submitted tests, their producers and the code artifacts they exercise.

Declarations and restricted `syn` extraction cover every governed Rust `pub` signature. The engine keys signatures by qualified owner path and name. It normalizes formatting while preserving visibility, ordered parameter types, return type and generic constraints.

`last_accepted_rust_declaration()` returns the latest accepted effective Rust declaration or `None`. A null `verdict` means the engine awaits evidence.

```pseudo
def verdict(findings):
    if any(f.disposition == "block" for f in findings):
        return "reject"
    if any(f.disposition == "incomplete" for f in findings):
        request_missing_evidence_through_out(findings)  # asks the host for outstanding evidence
        return None
    return "accept"

def check_submission(s, findings, effective_declaration):  # I5 results
    s.declared, s.verdict = effective_declaration, verdict(findings)
    append_submission(s)                          # appends s to submissions.jsonl
    c = change(entry_tier="code", items=affected_states(s), findings=findings)
    reconcile_pass(c, [])                         # I6 writes the paired code line
    return s.verdict
```

`affected_states(s)` returns the `item_state` records reached by the I2 traversal. `change(...)` constructs the I7 record.

## I4. Test evidence and Rust

`host_test_id(t)` returns the host reference used as `run_outcome.test_id`. `structured_tags(t)` reads every attempted `ears` and `negative` token, including malformed tokens, from attributes, runner tags or immediately preceding comments.

`exact_I4_token(x)` matches an entire `ears:{id}` or `negative:{id}` token with a case-sensitive I2 ID. `tag_id(x)` extracts that ID. `has_tag(t, kind, id)` tests for the exact token.

Only `ears:{id}` establishes a test target. `negative:{id}` identifies a test that triggers the unwanted condition and checks the required response.

A supplied `runs[]` represents the complete set of outcomes, including the empty set `[]`. Outcomes are `pass`, `fail` or `skipped`. Run evidence identifies the work, governing revisions and exercised artifact versions.

Rust `contracts` 0.6.11 assertions carry EARS IDs in trailing messages. Unwanted conditions require system responses. Preconditions express caller obligations.

The tested CI build and manifest must preserve every required assertion. `debug_*` assertions require debug assertions to be enabled. `test_*` assertions require execution under the test harness. A deliberate violation must trigger the assertion probe.

The first matching row determines `ci_evidence`.

| Evidence | `ci_evidence` |
|---|---|
| Either the assertion-preservation check or the probe fails | `false` |
| The build preserves every required assertion and the probe fires | `true` |
| All remaining cases require more evidence | `unknown` |

## I5. Checks

The checks run independently. `emit` records an I7 finding for the subject. The engine resolves live IDs against the graph with each candidate revision in place of its base, and a removal candidate takes its item out of that graph. `graph`, `ears_form` and `coverage` check the live items of the graph under evaluation, so a removal carries attribution, approval and review obligations alone.

```pseudo
def graph(items, records, plan):
    for x in items + records:
        if (not matches_I2_id_and_prefix(x)       # I2 syntax and prefix for this entity
                or distinct_entities_claim(x.id)
                or reassigned_or_reused(x.id)):   # includes reuse after retirement
            emit("block", x)
    for i in items:
        if not attributed(state(i)):
            emit("incomplete", i)
        if file_of(i) != file_for_prefix(i.id):   # actual file versus I8 assignment
            emit("block", i)
        if (any(not live(p) for p in i.derives_from)
                or not satisfies_I2_parent_table(i)  # prefixes, counts and USM chains
                or in_derivation_cycle(i)):
            emit("block", i)
    for rec in provenance_records(records):       # PDR and ADR
        if (absent(rec.about) or not isinstance(rec.about, list) or not rec.about
                or any(x not in known_item_ids() for x in rec.about)
                or not isinstance(rec.supersedes, list)
                or any(x not in earlier_provenance_ids(rec)
                       for x in rec.supersedes)):
            emit("block", rec)
    for entry in plan:
        ids = contract_citations(entry)            # every claimed contract reference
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
    request_corrected_evidence_through_out(x)     # asks the host to correct the evidence

def run(s, tests):
    for a in s.artifacts:
        if not known(a):
            emit("incomplete", a)
    for t in tests:
        if not unique_test_id(t, tests):
            invalid_run_evidence(t)
        a = producer_artifact(t)                  # artifact supplying the test's authorship
        code = tested_code_artifacts(t)            # artifacts exercised by t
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

**Graph and form.** `state(i)` resolves `(i.id, i.revision)` to `item_state`. `prefix(id)` is the part of the ID before its numeric suffix. `known_item_ids()` includes pending and historical IDs. `earlier_provenance_ids(rec)` follows file order.

`live` requires an item in the graph under evaluation, so a current removal fails it. `live_contract_id` and `live_ears_id` additionally require contract and EARS membership respectively.

**Coverage.** `valid_tag_ids` returns live EARS IDs from exact I4 tokens of the requested kind. `has_if` identifies the I8 unwanted-condition clause. `open_test_handoff` identifies outstanding test work for the item.

**Runs.** `submitted_tests(s)` is the test inventory submitted with `s`. `exact_current_governing_revisions` requires the complete current revision set; a revision `equivalent` (I2) to the current one counts as current. `run_inputs_match` requires known, matching work IDs, governing revision sets and exercised artifact versions across the submission and run evidence.

**Signatures.** `governs_rust(s)` holds when `s` contains governed Rust code; it scopes the CI evidence in `run` and the whole of `signatures`. `duplicate_paths` detects repeated I3 keys. `complete_unambiguous_supported_extraction` requires unique resolution of every governed public signature in supported syntax. `normalized_path_map` maps I3 keys to normalized signatures. `declared=[]` denotes an empty surface.

**`review`.** An independent reviewer judges the M5 reconciliation criteria and M3 subject requirements. The engine uses that judgment for status and approval. Mechanical findings alone determine submission verdicts.

## I6. Reconciliation and decisions

`reconcile_pass` evaluates `reconciled` (M5). Each `reconcile` call runs one pass. `max_rounds` (default 3) and `families[]` (the configured model families) are engine settings.

**Revisions.** A pending revision is an `item` with its `item_state` (I2). It is stored in `.vibeloom/items.json` under `item_rev(id, revision)`, and its `base` names the current revision it revises. `generate` (I7) is the agents' write path and sets `author`. A revision whose `author` is absent is a human edit. `promote` makes a revision current in `items.json` and writes it to `spec/`; a promoted removal takes the item's section out of `spec/`.

A pending revision is superseded once its `base` stops being current. A current revision is superseded once its item has a newer current revision. Superseded pending revisions and rejected proposals are retired.

**Approval.** A direct `accept` sets `approved_by` on the revision it names. `derive_children` sets each child's `approved_by` to the accept behind its source, which opens the upstream path (M2).
- `derive_children` evaluates `first_generation` when it creates the child.
- A first-generation child waits with `approved_by` absent until a direct accept names it. The child's first logged `item_state` records this, so replay gives the same result.
- System-design children always take the upstream path.

`proposal_reason(s)` is the reason `generate` returned, the engine's diff summary for a human edit, or a note naming the source for a derived child. For an agent-authored revision outside the downward path, the pass logs it on a queue entry before evaluating `approved(s)`, so it persists when a direct accept promotes `s` in the same call; promotion closes the entry.

**Reviews.** A returned review is logged when the inputs of its request are still current. Otherwise the engine requests the review again. Once a review is logged, `fresh(r)` (I2) decides whether it is still current.

**Decision timing.** `answers_dispute` and `upholds` read the log as it stood just before their decision, also when `disputed` calls them later, so `replacement_requested` terminates and replay after a restart gives the same result.

**Digest.** `digest(since_change_id)` is a read-only view. It lists the revisions that were promoted under an upstream accept on change lines after `since_change_id`. It finds them through the promotion listing of I2 and I7.

```pseudo
CONTRACT_TIERS = [("INT-TRT", "intent"), ("PRD-REQ", "prd"), ("USM-STR", "usm"),
                  ("DOM-ENT", "domain"), ("DOM-INV", "domain"),
                  ("UX-SCR", "ux"), ("UX-REQ", "ux")]     # SYS-* is system design

def contract_tier(id):                            # M2 contract tier, or None for SYS-*
    return next((t for p, t in CONTRACT_TIERS if p == prefix(id)), None)

def first_generation(c):                          # evaluated when c is created
    tier = contract_tier(c.id)
    return tier is not None and not any(
        contract_tier(i) == tier and current_revision(i) for i in known_item_ids())

def derive_children(s, d):                        # s was just promoted; d is the accept behind s
    for c in generate_children(s):
        if not first_generation(c):
            c.approved_by = d.id                  # upstream path; a first generation waits for a direct accept

def downward(s):                                  # derived under an upstream accept
    d = decision_by_id(first_logged_state(s).approved_by)
    return d is not None and not directly_targets(d, s)

def approved(s):                                  # s: pending contract or SYS-* revision
    d = decision_by_id(s.approved_by)
    if d is None or d.action != "accept" or held(s):
        return False
    if directly_targets(d, s):
        return True                               # direct accept, including every human edit
    r = latest_review(s)
    return (initiating_revision_current(s, d)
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
    if downward(s):                               # an agreeing review's note justifies
        return r is None or not (r.agrees and nonblank(r.note))
    return r is None or not nonblank(proposal_reason(s))

def awaiting_cascade_review(s):                   # promotes under its upstream accept once reviewed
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

def answers_dispute(d, x):                        # on the log just before d
    return (is_current(x) and disputed(x) and present(d.queue_id)
            and queue_targets(d.queue_id) == [target(x)])  # the entry settle raised for x

def upholds(d, x):                                # on the log just before d
    return d.action == "accept" and answers_dispute(d, x)

def replacement_requested(x):                     # the human rejected x's dispute entry
    return any(d.action == "reject" and answers_dispute(d, x)
               for d in decisions_naming(x))

def deferred(x):
    ds = decisions_naming(x)
    return bool(ds) and ds[-1].action == "defer"

def disputed(x):                                  # read by status (I2)
    if is_current(x) and replacement_requested(x):
        return True                               # drift until a newer revision is current
    r = latest_review(x)
    return (r is not None and not r.agrees
            and not any(upholds(d, x) and logged_after(d, r) for d in decisions_naming(x)))

def contested(x):
    return (disputed(x) or current_failure(x)
            or any(f.disposition == "block" for f in current_findings(x)))   # I2

def digest(since_change_id):                      # read-only view for query attention (I7)
    return [x for c in lines_after(since_change_id) for x in promoted_on(c)
            if not directly_targets(decision_by_id(x.approved_by), x)]

def entry_open(q):                                # derived from the log
    if any(d.action != "defer" for d in decisions_on_entry(q)):
        return False                              # answered through queue_id
    return not q.targets or any(unchanged_since(t, q) for t in q.targets)

def raise_queue(change, targets, reason):
    q = next((e for e in open_entries() if targets and e.targets == targets), None)
    if q is None:
        q = queue_entry(new_id("QUE"), targets, reason, ["accept", "reject", "defer"])
    elif reason not in q.reason.split("\n"):
        q.reason = q.reason + "\n" + reason       # a reused entry keeps every reason
    append_once(change.queue, q)

def shares_an_item(ds):                           # competing accepts, also within one decision
    ids = [t.id for d in ds if d.action == "accept" for t in d.targets if pending(t)]
    return len(ids) != len(set(ids))

def valid(d):                                     # d.targets already expanded
    if d.action == "reject" and not d.redirect:
        return False
    if any(superseded(t) or retired(t) for t in d.targets):
        return False
    for t in map(state, d.targets):
        if not pending(t) and not answers_dispute(d, t):
            return False                          # a current revision is decided through its dispute entry
    return all(latest_review(t) for t in map(state, d.targets)
               if upholds(d, t))                  # upholding cites a review

def apply_decision(d):                            # effects evaluated before d is logged
    if d.action == "defer" or (present(d.queue_id) and not queue_targets(d.queue_id)):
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
    if is_current(x) and any(downward(p) and not superseded(p) for p in pending_revisions([x])):
        return []                                 # the pending downward revision is the repair
    if replacement_requested(x):
        request_repair(x)                         # generate proposes a replacement; x stays drift
        return []
    rounds = 0
    while disputed(x) and not round_proposals(x) and rounds < max_rounds:
        rounds += 1
        review_round(x)
    change.rounds = max(change.rounds or 0, rounds)
    if round_proposals(x):
        return [p.id for p in round_proposals(x)] # decided on a later iteration
    if disputed(x):
        raise_queue(change, [target(x)], dispute(x))
    elif latest_review(x):
        request_repair(x, cite=latest_review(x))  # failure or block: code via out, spec via generate
    else:
        request_review(x)
    return []

def reconcile_pass(change, reports):
    seeds = [x.id for x in change.items] + [r.item_id for r in change.reviews]
    for x in spec_edits():
        seeds.append(add_pending(x, author=None, base=current_revision(x.id)))
    for d in change.decisions:
        d.targets = expand(d)                     # logged in expanded form
    if shares_an_item(change.decisions) or not all(valid(d) for d in change.decisions):
        refuse(change.decisions)                  # all returned to the human; the pass continues
        change.decisions = []
    for p in reports:                             # problem reports through in (I1)
        raise_queue(change, [], " ".join([p.reason] + [t.id for t in p.targets]))
    for d in change.decisions:
        seeds += apply_decision(d)
    settled = []
    while seeds:
        affected = walk_both_ways(seeds)          # I2 affected items
        pend = pending_revisions(affected)
        seeds = []
        for x in affected + pend:
            append_once(change.items, state(x))   # one entry per distinct (id, revision)
            if superseded(x):
                retire(x)
                continue
            request_current_evidence(x)
            resurface_deferrals(x, change)        # I2
            if contested(x) and x not in settled:
                settled.append(x)
                seeds += settle(x, change)
        for s in pend:
            if superseded(s):
                retire(s)                         # rechecked after each promotion
                continue
            d = decision_by_id(s.approved_by)
            if s.author is not None and not downward(s) and not reason_logged(s):
                raise_queue(change, [target(s)], proposal_reason(s))  # reason logged before approval
            if approved(s):
                promote(s)
                change.items.insert(0, state(s))  # second, leading listing marks the promotion
                derive_children(s, d)
                seeds.append(s.id)
            elif not (awaiting_cascade_review(s) or (d and directly_targets(d, s))):
                raise_queue(change, [target(s)], proposal_reason(s))  # waits on a human
    for x in change.items:
        x.status = status(x)                      # I2
    write_change_line(change)                     # I7
```

**Helpers.** I2 defines `fresh`, `attributed`, `editorial`, `equivalent`, `current_failure`, `resurface_deferrals` and `status` in pseudo, and it gives `pending` a meaning. I5 gives `known_item_ids` a meaning. The remaining helpers mean the following.
- `decision_by_id(i)`: the decision with `DEC` ID `i`, logged or in the current call; `None` for an absent `i`.
- `directly_targets(d, s)`: the expanded `d.targets` include `item_rev(s.id, s.revision)`.
- `initiating_revision_current(s, d)`: the revision that `d` made current, from which `s` derives, is still current.
- `generate_children(s)`: asks `generate` for the downward children whose content must change because of `s`, including removals, stores them as pending revisions with `author`, and returns them. For each such child, it folds any outstanding spec repair request for the child's current revision into the downward derivation, and a later response to a folded request is discarded. Existing pending revisions remain subject to `only_open_proposal`.
- `base_of(i, b)`: the revision that revision `b` of item `i` revised, or `None` for the item's first revision.
- `removal_transition(i, b)`: revision `b` of item `i` and its base differ in `removed`, an absent flag counting as false.
- `first_logged_state(s)`: the `item_state` of `s` on the first line that lists it, including the open line.
- `reviews_of(id, revision)`: the logged reviews of that exact revision, in log order.
- `decisions_naming(x)`: the decisions whose expanded targets include `x`, in log order. They include decisions applied in the current call.
- `decisions_on_entry(q)`: the decisions whose `queue_id` is `q.id`. They include decisions applied in the current call.
- `open_entries()`: the queue entries for which `entry_open` holds. They include the entries on the open line's `change.queue`.
- `unchanged_since(t, q)`: `t` is in the same state, pending or current, that it was in when `q` was first raised.
- `is_sys(id)`: the prefix is `SYS-CMP` or `SYS-REQ`.
- `pending_revisions(xs)`: the open pending revisions of the items in `xs`.
- `only_open_proposal(s)`: `s` is the sole pending revision of its item.
- `nonblank(v)`: `v` is present and has at least one character after trimming.
- `logged_after(d, r)`: `d` comes after review `r` in log order.
- `queue_targets(q)`: the targets of queue entry `q`.
- `round_proposals(x)`: the pending revisions that `generate` proposed during the rounds on `x`.
- `dispute(x)`: the entry reason, citing the latest review's note.
- `reason_logged(s)`: some entry, logged or on the open line, targets `target(s)` and carries `proposal_reason(s)`.
- `append_once(xs, x)`: appends `x` when its identity is new to `xs`. The identity of a queue entry is its `QUE` ID. The identity of an `item_state` is its `(id, revision)` pair.
- `spec_edits()`: compares the six I8 item files with current revisions and open human edits, treating an absent section as matching a current removal. Before decision expansion, a file state that matches the item's current revision again retires its open human edit, a pending removal or restoration included. A present section whose revision tuple (I2) differs from both the current revision and the open human edit yields a revision. A missing section of a live item yields a removal unless the open human edit is already that removal.
- `expand(d)`: sets `d.targets` to the open targets of `d.queue_id` and keeps `queue_id`. It resolves a target that omits its revision to its item's open human edit.
- `add_pending(x, author, base)`: stores `x` as pending, retires the item's earlier open human edit, and returns the item ID.
- `retire(x)`: marks `x` as retired in `items.json`. For a human edit, it restores the current text wherever `spec/` still shows that edit, including a section that a rejected removal took out.
- `request_repair(x, cite?)`, `request_review(x)` and `request_current_evidence(x)`: each opens a request for the evidence that `x` still needs, or reuses an open request for it.
  - Requests for code, tests and runs go through `out`.
  - Requests for spec text, reviews, notes and reasons go through `generate`.
  - Repairing a spec item means `generate` proposes a replacement revision.
- `review_round(x)`: one model round. The author answers, and then the reviewer logs a review or `generate` proposes a revision.
- `lines_after(i)`: the change lines after `CHG` ID `i` in file order; the whole log for an absent `i`.
- `promoted_on(c)`: each `item_state` that line `c` lists twice, which marks one promotion (I2, I7).

## I7. Interface and change log

**Operations.** Each operation is local JSON over `spec/` and `.vibeloom/`.

| Operation | Input | Result |
|---|---|---|
| `generate` | Target tier, source IDs and revisions, with the `accepted` PDR and ADR records about them | Pending revisions with `author`, including removals, plus a reason for an agent-initiated proposal; or a host handoff through `out` (I1, I3) |
| `check` | Item IDs, or a `submission` (I3). Artifact changes, hot-fixes included, arrive as submissions | I5 findings, `status` per item (I2) and `verdict`. `check_submission` (I3) runs `reconcile_pass` over the affected items and writes their `code` change line |
| `reconcile` | Changed IDs, `entry_tier` (`intent` to `system`), reviews, problem reports and human decisions. Also reads `spec/` | The `change` line and any refused decisions (I6) |
| `query attention` | Project, and optionally `{since_change_id}` | Open queue entries with their deferrals, pending and held revisions, and `digest(since_change_id)` (I6). Read-only, rebuilt from the log and `items.json` |

**Change log (`.vibeloom/change-log.jsonl`, I8).** Each line holds one `change`. `item_state` is defined in I2.

```text
change(id, entry_tier?, items[]: item_state,
       findings[]: finding(check, item_ids[], disposition, detail),
       reviews[]: review(item_id, revision, model, family, agrees, same_meaning?, note?),
       decisions[]: decision(id, action, targets[]: target(id, revision, base?), queue_id?, redirect[]?, reason),
       queue[]: queue_entry(id, targets[]: target, reason, options[]), rounds?)
```

- **`entry_tier`:** `intent`, `prd`, `usm`, `domain`, `ux` or `system` for spec changes; `code` exclusively for `check_submission` (I3); absent otherwise.
- **`items[]`:** one `item_state` for each distinct `(id, revision)` the pass touched, including pending revisions. Each revision the pass promoted also gets a second entry at the front.
- **`finding`:**
  - `check` is `graph`, `ears-form`, `coverage`, `run` or `signatures`;
  - `disposition` is `block` or `incomplete`.
- **`decision`:**
  - `action` is `accept`, `reject` or `defer`;
  - `targets[]` is stored in expanded form, and `queue_id` is kept;
  - `redirect[]` holds at least one item ID on `reject`.
- **`queue_entry`:**
  - `reason` holds each distinct reason raised for the entry, one per line;
  - `options[]` is drawn from `accept`, `reject` and `defer`.
- **`review.same_meaning`:** the reviewer's comparison of the revision with its base, true when the meaning is unchanged. The first independent review that records it fixes the revision's classification (I2 `editorial`); a later correction takes a fresh revision.
- **`rounds`:** the most model rounds that any `settle` call ran in this pass.

## I8. Files and EARS grammar

`spec/` contains current items and open human edits. `.vibeloom/items.json` retains revisions, current snapshots, pending states and retired states. Its sibling files `change-log.jsonl` and `submissions.jsonl` store append-only UTF-8 JSONL. Host paths persist.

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

**Items.** I6 reads the six item files. YAML frontmatter may hold provenance. Each item opens with `## {id}` and an optional ` — {title}`. An optional fenced `yaml` block holds `derives_from` (ID list, default `[]`) and an optional `untestable_reason` string. The next paragraph supplies `item.text`.

**Provenance.** Humans append records directly and agents through `generate`. Each record opens with `## {id}`, using `PDR-{nnn}` for contract decisions or `ADR-{nnn}` for system design.

The fenced `yaml` block requires `about`, a list of at least one item ID. Optional `supersedes` lists earlier record IDs and defaults to `[]`. Context, decision and consequences are free-form prose.

A later `supersedes` citation gives a record status `superseded`. All other records have status `accepted`. Optional ADR and PDR prefill uses promoted design justifications and human decision reasons respectively.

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

The parser returns `has_if` exactly when `unwanted_tail` matches.
