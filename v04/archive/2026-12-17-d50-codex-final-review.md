# D50 · Final review

**I would hold the handoff to Ilya.** Fix E1 first. A human rationale citing an older decision can enter on an
editorial promotion line and escape the inherited approval check. I reproduced approval of a pending child
after that record arrived. Next, preserve unfinished derivations across editorial revisions (E2) and close
the two scope gaps (E3, C1). Keep the merged text as the working base. Its historical binding fix holds.

## B · Findings

I read [I5–I9][I] against I1–I4, [the methodology][M] and [codæ §§2–4][K]. I checked the [build list][D],
[rewrite notes][N] and [merged notes][P]. **Listed** means the behavior or coverage gap was recorded there
or in the [harness][H]. A **new** finding can concern a neighboring path in a listed mechanism.
I found no reference from I5–I9 to a downstream adapter, template or host. The Rust binding supplies
the language rules M2 requires. I made no Part B edits to the engine or the harness.

| Lens | Blocker | Major | Minor |
|---|---:|---:|---:|
| Edge-case-hunter | 1 | 5 | 1 |
| Verification-gap | 0 | 11 | 4 |
| Canon criteria | 0 | 3 | 2 |

I numbers below are lines of the merged implementation, H numbers lines of the edited harness.
IDs identify the evidence and exact edit for each finding. All runs used the merged harness.
I ran the nine executable E and C edits together in memory, including both changes at I1236.
All 246 cases still passed. I replayed each trigger against that combined version. I also added the
ten proposed verification tests in memory. All 256 passed on both the original and combined versions.
Prose changes at the primitive boundary are proposals, with the observed behavior stated separately.

### Edge-case-hunter

| ID | Severity | Status | Section, function and line | Observed consequence |
|---|---|---|---|---|
| [E1](#e1) | blocker | new | I6 `same` 410–411 | A human ADR fails to end approval. |
| [E2](#e2) | major | listed 7 | I9 `continue_work` 1357–1361 | An editorial successor loses work due. |
| [E3](#e3) | major | new | I7 `scope` 711–712 | A return relies on an unseen, changed ancestor. |
| [E4](#e4) | major | new | I7 `inputs_digest` 732 | A mixed duplicate path aborts evaluation. |
| [E5](#e5) | major | new | I9 `affected` 1413–1415 | Expired runner failure leaves false drift. |
| [E6](#e6) | minor | listed 34 | I9 `raise_entry` 1236 | Second redirect misses its deferral. |
| [E7](#e7) | major | listed 12 | I7 `structural` 562–565 | Retained negative tag loses its condition. |

#### E1

Run the variant of `case_human_record_at_promotion` that supplies
`decision_id=e.ns["current"](k).approved_by` to `record`. ADR-001 cites DEC-001 and justifies the human
SYS-004@2. The pass approves it with DEC-002. After `e.review(u.outputs[0])`, `approved(x)` returns
true, then false with the edit. M6 permits the editorial change. The independent human rationale
changes the inputs. This is a distinct trigger from item 49 and the no-DEC case in A1.

I9 1471–1484 consumes human records first. I9 1187–1189 then appends exactly one ADR per nonhuman
design promotion, in promotion order. Pair that suffix with those promotions. This removes the inference
from co-occurrence without introducing a field. Keep this ordering explicit if promotion changes.

```diff
-    appended = {p.id for p in records() if p.justifies in joins and p.decision_id
-                and any(p.id in c.records and p.justifies in c.promoted for c in lines())}
+    def automatic(c):
+        refs = [k for k in c.promoted if tier(k.id) == "system" and state(k).origin != "human"]
+        return zip(refs,c.records[len(c.records)-len(refs):])
+    appended = {p for c in lines() for k,p in automatic(c) if k in joins}
```

#### E2

Write INT-001 as “Store everything” through `e.files` and `full_pass` with a direct accept.
The pass requests PRD derivation. Add a period, take the edit in with `full_pass`, then accept with
an agreeing `e.reply(t)` on that pending ref. Its status was `ok` with no derive request. After the edit
it was `unverified` with a PRD request. M5 still requires the earlier meaning change to be carried down.
Follow editorial bases only and honor answers already given along that chain.

```diff
-    for t in tiers:
-        if ((ref(x) in c.promoted and not editorial(x)) or any(
-                q.kind == "derive" and q.detail == t and subject("item",x.id,x.revision) in q.subjects
-                for q in history("requests"))) and not fulfilled(x,"derive",t):
+    chain = [x]
+    while editorial(chain[-1]):
+        chain.append(state(item_rev(x.id,chain[-1].base)))
+    chain_targets = {subject("item",v.id,v.revision) for v in chain}
+    for t in tiers:
+        if ((ref(x) in c.promoted and not editorial(x)) or any(
+                q.kind == "derive" and q.detail == t and chain_targets.intersection(q.subjects)
+                for q in history("requests"))) and not any(fulfilled(v,"derive",t) for v in chain):
```

#### E3

In the first return of `case_external_signature`, add story USM-003 under USM-001, use USM-003
as UX-002’s parent and change that story’s meaning after handoff. Neither pack nor slice names USM-003.
The return was accepted with USM-003@2 in its evidence basis. The edit returns `refresh` and still passes
the original case. The current graph cannot prove which version of an unseen parent governed the work.
I would require these additional parents as governing roots on refresh under M7 (item 8 and C50).
Even unchanged external parents outside the allowed set then require explicit scope.

```diff
-        if not slice_current(h,g,a) or not cited <= ids_of(expected) or not actual <= basis(allowed,g):
+        if not slice_current(h,g,a) or not cited <= ids_of(expected) or not actual <= allowed:
```

#### E4

Supply `e.submit({}, artifacts=rows, expect="reject")` with two `artifact` rows for
`src/a/lib.rs`, role `code`, author `("a","b")`, revisions `None` and `"2"`.
I7 693 flags inventory. I7 743 then sorts a string against None and raises TypeError.
The edit rejects with an inventory finding. Valid inventory has one row per path, preserving its digest.

```diff
-                      sorted((a.ref,a.rev) for a in s.artifacts)])
+                      sorted(((a.ref,a.rev) for a in s.artifacts),key=lambda pair: pair[0])])
```

#### E5

After `case_runner_drift`, take `o=e.others[0]`, add capability INT-002 and accept hash b at
`src/lib.rs` with the retained declaration. Repeat the failed lint return at b with SYS-002 and INT-002
as governing roots. Review SYS-002 through `full_pass` and observe drift. Change only INT-002 through
a directly accepted file edit. The line omits SYS-002. Its failures are empty and status recomputes to
`ok`, while the stored status stays `drift`. With the edit the line includes SYS-002 and records `ok`.
This concerns a component failure with a nonempty basis. Revisit the whole affected failure basis.
The conservative check also revisits failed test runners. I7 876–892 still decides which failures count.

```diff
-    out = reached | tests
+    out = reached | tests
+    for s in work().values():
+        if s.basis and ids_of(s.basis.items) & reached and any(
+                o.outcome == "fail" for o in s.runner_outcomes):
+            out.update(ids_of(s.basis.items))
```

#### E6

Open INT-004 as a human capability via `full_pass`. Defer its exact ref twice directly,
first redirecting to INT-001, then INT-002. A pass on INT-002 alone returned no attention.
The edit returns the deferral, as M6 requires. Keep accumulated reasons and update the cited IDs.
I9 1497–1499 already consults decisions made through an entry.

```diff
-    q.reasons.extend(s for s in reasons if s not in q.reasons)
+    if k == "deferral":
+        q.refs = list(refs or [])
+    q.reasons.extend(s for s in reasons if s not in q.reasons)
```

#### E7

Change PRD-001 to “If busy, then the system shall retry.” Accept `src/a/lib.rs` with a test
from `verifies(path,"PRD-001",negative=["PRD-001"])`. Directly accept “The system shall retry.”
through the file and `full_pass`. The revision promoted even though `tagged` now returned false.
The edit holds it and the live tag stays valid. M3 requires an unwanted condition for the negative tag.
This strict M6 choice may require staging an intermediate change to retire the last such test.

```diff
-    for z in links(a):
+    for t in a.tests:
+        for k in tags(t,"negative") & g.keys():
+            if not ears(g[k]) or not ears(g[k])[1]:
+                emit("coverage","block",("negative",k),g[k],t)
+    for z in links(a):
```

### Canon criteria

| ID | Severity | Status | Section, function and line | Observed consequence |
|---|---|---|---|---|
| [C1](#c1) | major | new | I8 `generate` 953–954, I5 `draft` 294 | Requests expose unrelated inputs. |
| [C2](#c2) | major | new | I5 `read_code` 282, `append_work` 289 | Replay depends on unlisted history. |
| [C3](#c3) | major | listed 20 | I9 `raise_entry` 1236, `entry_open` 1214–1216 | A path doubles as a marker. |
| [C4](#c4) | minor | new | I5 `key` 236, I8 `match_answers` 1099 | A locator precedes its logged occurrence. |
| [C5](#c5) | minor | new | I5 `fingerprints` 284, I6 `same` 399 | Path identity is implicit. |

#### C1

Append PDR-001 about PRD-002, take that item's realization request from `full_pass`, then pass
its ID to a USM derivation rooted only at PRD-001 rewriting USM-001. The draft received PDR-001 in
`e.goals[0].basis.records` although neither the pack nor the slice held PRD-002 or its record.
Generation succeeded and answered nothing. With the edit it aborted before any pack reached draft.
That protects I1’s read boundary and codæ scoped generation. Reject incompatible claims before drafting.
Keep result validation in `matches`. I5 should also restrict what the author sees of eligible requests.

I5 `draft` 294, replace “I8 judges admissibility” with “I8 judges admissibility. Give the author only
the requested outcomes, without the request snapshots.”

```diff
-    z = draft(task,t,roots,p,seed,paths,qs)
+    def intended(q):
+        u = q.subjects[0]
+        if u.type == "submission":
+            h = handoff_for(u.ref)
+            return (task == q.kind == "handoff" and h and ids_of(h.governing) <= ids_of(roots)
+                    and ids_of(q.basis.items) <= ids_of(b.items))
+        if u.type != "item": return False
+        k = item_rev(u.ref,u.revision)
+        if k not in roots: return False
+        if q.kind == "derive": return task == "derive" and k == roots[0] and t == q.detail
+        if q.kind == "realization": return task == "derive"
+        return (q.kind == "repair" and t == tier(k.id)
+                and task == ("round" if q.detail == "reviewed alternative" else "repair"))
+    require(unique(answer_ids) and len(qs) == len(answer_ids) and all(intended(q) for q in qs))
+    z = draft(task,t,roots,p,seed,paths,qs)
```

#### C2

Observe `read_code` during `case_repaired_by_deletion`. On the last fold, CHG-003 still
contributes the PRD-001 assertion in `src/a/bad.rs` before CHG-008 removes the file. The harness
keeps the old contents in `Engine.content`. I3 151–158 has hashes and lacks assertion rows.
I4 171–181 does not say how to recover past bytes. The binding fix supplies the correct graph,
but replay of I7 628–629 and 877–881 also needs that content.

| Primitive | Old | New |
|---|---|---|
| `append_work` | Stage a handoff or a submission in its I4 file | Same sentence plus the retention rule below |
| `read_code` | The graph submission `s` was evaluated on, and the assertion links in its live rows `vs` | See below |

Append “On acceptance retain immutable access to each live submitted artifact by (ref,rev), even
after replacement or deletion.” Replace the read definition with “The graph from the submission
evaluation’s inputs and the assertion links from the exact (ref,rev) bytes of vs. Missing or mismatched
accepted bytes abort as missing history under I4.” This leaves storage choice open.

#### C3

Change SYS-002’s prefixes to `["src/a","unsubmitted"]`, set `e.differences` to
`[("SYS-002",["unsubmitted"])]` and take the report from `full_pass`. Clear the differences.
The single reason `["unsubmitted"]` keeps the report open as a manual report at I1215.
The edit preserves both positions, so `entry_open` turns false. This retains the M2 loss-of-cause
rule without adding a discriminator. At I1236 put E6’s deferral update before this branch.

```diff
-    q.reasons.extend(s for s in reasons if s not in q.reasons)
+    if k == "report":
+        q.reasons = list(reasons)
+    else:
+        q.reasons.extend(s for s in reasons if s not in q.reasons)
```

#### C4

Log `(key(v),v.change_id in work())` for submission calls to `key` during
`case_repaired_by_deletion`. The result was `("submissions/CHG-008", False)`.
I8 992–993 deliberately matches against the prefix before append. Keep that order.

Replace “The locator of a logged row, by occurrence” with “For a submission, submissions/{change_id}
once its evaluating CHG ID is assigned. For a handoff, handoffs/{work_id}. For a logged review or
generation, {change_id}/{array}/{index} by occurrence.”

#### C5

Give PRD-001 an untestable reason, accept `src/b/a.py` at h, review SYS-004, then move the file
to `src/b/b.py` at h. The review lapses. Dropping only the first field of each harness fingerprint
while keeping path order preserves the review, contrary to M2 evidence currency.

Replace “Hash, role, authorship, tests, assertions and declarations for `paths`, sorted by path” with
“One row per selected path in path order, containing the path itself, hash, role, authorship, tests,
assertion links and declarations.”

### Verification-gap

I searched the repository for the merged filenames, the functions below and their consumers. I found one
harness for this pair. I read its case bodies, helpers and mutation tables. Each of the following
18 single edits passed **all 246 cases** in a separate run. For each I ran the proposed case below
with `lawful` on the original, then observed an assertion failure on the variant. These are additional
probes outside the 58 archived survivors. None of the demonstration edits is a proposed engine change.

The table gives section, line, consumer, regression run and proposed test. B marks broken verification
where a helper bypasses or shares the behavior. G marks a regression gap with no effective assertion.
The exact test edit for each row is an insertion before H4520. Keep `def run(source, stop=False):`
and insert the named function from the code block before it. Insert shared functions only once.
The real-pass tests use `use_pass` to restore the implementation on just that project.

| ID | Severity | Status | Site → consumer | Run and evidence | Add `case_` |
|---|---|---|---|---|---|
| V1 | minor | listed | I5 `init` 306 → 117 | B · Drop origin. H874 creates the line directly. | trace |
| V2 | major | listed | I8 `generate` 982 → 1506 | B · Omit pass. H493 hides lost PRD review request. | trace |
| V3 | minor | new | I9 `continued` 1463 → 1505 | G · Use p.id. Shared origins lost. H1930 checks keys. | trace |
| V4 | major | new | I8 `check_submission` 1000 → 1478 | B · Skip pass or promote. H493 stubs both. | release |
| V5 | minor | listed | I9 `recommend_next` 1384 → 25 | G · Recommend reconcile while held. Uncalled H56. | release |
| V6 | major | new | I6 `valid_review` 423 → 1443 | B · Skip family. H2267 also fails on model. | gate |
| V7 | major | new | I9 `reconcile` 1428 → 1477 | B · Drop pending IDs on mode change. H3099 tests cascade. | gate |
| V8 | major | new | I9 `decide` 1267 → 1450 | G · Allow rival accepts. H1958 checks inheritance. | competing |
| V9 | major | new | I7 `inputs_digest` 731 → 743 | B · Omit refs. H1057 signs with the same function. | inputs |
| V10 | major | new | I7 `run.sound` 745 → 766 | G · Skip digest check. H1057 never replays old runs. | inputs |
| V11 | major | new | I7 `signatures` 827 → 842 | G · Omit declaration. H4257 deletes code too. | surface |
| V12 | major | new | I7 `applicable` 866 → 881 | G · PDR clears failure. H3741 checks immediate drift. | failure |
| V13 | major | new | I5 `load` 302 → 225 | B · Allow repeats or always abort. H3834 omits refs. | inventory_pair |
| V14 | minor | listed | I9 `digest` 1192–1193 → 24 | G · Repeat cutoff or include direct. H55. | boundary |
| V15 | major | listed | I8 `generate` 967 → 1099 | G · Skip handoff answer. H3732 ends at reject. | replacement |

```python
def use_pass(e):
    n = dict(e.ns)
    for block in _compiled(e.source):
        exec(block, n)
    for k in ("structural", "realization", "submission_findings"):
        n[k] = e.ns[k]
    e.ns["reconcile_pass"] = n["reconcile_pass"]


def case_trace(e):
    o = Engine(e.source)
    e.others.append(o)
    n = o.ns
    seed = n["seed"]("start", ["spec"])
    n["init"](n["config"], seed)
    c, = o.log
    assert c.continues == [c.id] and c.seed == seed and c.settings == n["config"] and c.mode == "pm"
    o.files["INT-001"] = o.item("INT-001", "capability")
    a = full_pass(o)
    o.files["INT-002"] = o.item("INT-002", "capability")
    b = full_pass(o)
    c = full_pass(o, decisions=[o.decision("accept", ["INT-001", "INT-002"])])
    q = next(q for q in c.requests if q.kind == "realization")
    k = q.subjects[0].ref
    use_pass(o)
    i = o.item("PRD-001", "functional_requirement", [k], "The system shall store contacts.")
    o.drafts.append(o.result([i]))
    n["generate"]("derive", "prd", [rev(o, k)], [q.id])
    z = o.log[-1]
    assert [ans.id for ans in z.answers] == [q.id]
    assert any(t.kind == "review" and t.subjects[0].ref == i.id for t in z.requests)
    assert c.continues == z.continues == [a.id, b.id]


def case_release(e):
    e.change("PRD-001", "The system shall work.", untestable_reason="manual")
    p = "src/a/lib.rs"
    e.submit({p: "v"})
    e.files["SYS-002"] = e.item("SYS-002", "component", ["SYS-001", "PRD-001"],
                                owns=["other"], depends_on=["SYS-004"])
    c = full_pass(e, decisions=[e.decision("accept", ["SYS-002"])])
    t = e.edit("SYS-002")
    x = e.ns["state"](t)
    assert not e.ns["approved"](x) and any(q.type == "held" for q in c.attention)
    assert e.ns["recommend_next"]([x]) == "query attention"
    use_pass(e)
    e.submit({p: None})
    assert t.id in ids(e.log[-1].items) and e.ns["approved"](x)
    assert e.ns["recommend_next"]([x]) == "reconcile"
    assert full_pass(e, [t.id]).promoted == [t]


def case_gate(e):
    o = Engine(e.source)
    e.others.append(o)
    n = o.ns
    n["config"] = type(n["config"])("0.4.0", families=["gpt", "gemini"])
    o.start()
    o.add("INT-001", "capability")
    i = o.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall read.")
    u, _ = o.generate("derive", "prd", [rev(o, "INT-001")], [i])
    t, = u.outputs
    assert not full_pass(o, replies=[(o.reply(t, by=("other", "gpt")), [])]).reviews
    r = o.reply(t, by=("other", "gemini"))
    c = full_pass(o, replies=[(r, [])])
    assert c.reviews == [r] and not c.promoted
    use_pass(o)
    assert o.reconcile(mode="vibe").promoted == [t]


def case_competing(e):
    case_inherited_approval_needs_a_sole_pending_revision(e)
    ds = [e.decision("accept", [e.ns["ref"](x)]) for x in e.ns["pending"]("INT-005")]
    c = full_pass(e, decisions=ds)
    assert e.refusals == [ds] and not c.decisions and not c.promoted


def case_inputs(e):
    p = "src/a/lib.rs"
    s = e.submit({p: "v"}, tests=verifies(p, "PRD-001"))
    expected = e.ns["hash_json"]([s.work_id, sorted(s.input_revisions), sorted((a.ref, a.rev) for a in s.artifacts)])
    assert s.runs[0].inputs == s.runner_outcomes[0].inputs == expected
    r = e.submit({p: "v2"}, runs=s.runs, expect="reject")
    assert not r.valid_runs and [f.detail for f in e.log[-1].checks[0].findings] == ["invalid_evidence"]


def case_surface(e):
    p = "src/a/lib.rs"
    sig = e.ns["sig"]("a::run", p, "pub fn run()", ["SYS-003"])
    e.submit({p: "1"}, declared=[sig], tests=verifies(p, "PRD-001"))
    e.submit({p: "2"}, declared=[], expect="reject")
    assert [f.detail for f in e.log[-1].checks[0].findings] == ["mismatch"]


def case_failure(e):
    p = "src/a/lib.rs"
    e.submit({p: "v"}, tests=verifies(p, "PRD-001"))
    f = e.submit({}, failing=["t1"], expect="reject")
    x = e.ns["current"]("PRD-001")
    assert e.ns["failures"](x) == [(f.change_id, "t1")]
    e.record("PDR-001", [x.id], "why")
    c = full_pass(e)
    assert x.status == "drift" and any(q.kind == "code" and q.detail == (f.change_id, "t1") for q in c.requests)


def case_inventory_pair(e):
    o = bare(e)
    i = o.item("INT-001", "capability")
    o.files[i.id] = i
    c = full_pass(o)
    v = o.ns["revision"](i, c.items[0])
    o.ns["load"](o.ns["store"]("0.4.0", [v]))
    try:
        o.ns["load"](o.ns["store"]("0.4.0", [v, v]))
    except Abort:
        return
    raise AssertionError("duplicate stored ref")


def case_boundary(e):
    before = e.log[-1].id
    t = e.promote(derived_scenario(e, ["INT-001"])[0].outputs[0])
    at = e.log[-1].id
    e.change("INT-002", "new capability")
    assert e.ns["digest"](before) == [t] and e.ns["digest"](at) == []


def case_replacement(e):
    case_plan_scope(e)
    q, = e.ns["outstanding"]()
    assert q.kind == "handoff"
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "replan", ["why"], ["inv"]))
    u = e.ns["generate"]("handoff", "system", [rev(e, "SYS-004")], [q.id])
    assert [(a.id, a.result) for a in e.log[-1].answers] == [(q.id, "handoffs/" + u.work_id)]
    assert q not in e.ns["outstanding"]()
```

## A1 · Swept edits

**46 of the original 58 edits fail a case.** Of those, 44 fail assertions and two raise errors.
Twelve remain **not shown**. Zero showed a text error in the distinguishing case.
E1 is a separate input found while testing the same-line rule. I added 22 cases in H4272–4519.
Each uses engine operations and finishes under `lawful`. Both seeds produced the same first failures
in an isolated replay of the new cases. The [original mutation log][L] identifies the exact edit by
line. T denotes a token edit and N a node edit. References A–H below name runs on the actual variant.

| Log | Site | Edit | Failing case or attempt |
|---|---|---|---|
| T354 | same 409 | ID and range → or | `case_editorial_record_window` |
| T355 | same 409 | Upper ≤ → ≥ | `case_editorial_record_window` |
| T356 | same 409 | Lower < → ≤ | `case_editorial_record_window` |
| T357 | same 410 | Join and DEC → or | `case_editorial_record_window` |
| T358 | same 411 | Line check joined by or | `case_editorial_record_window` |
| T359 | same 411 | Record or promotion | `case_later_human_justification` |
| T360 | pack_for 477 | Common ∩ targets | `case_pack_records_and_target_signature` |
| T361 | pack_for 480 | Last round root | not shown · A |
| T362 | generate 957 | Success or non-handoff | not shown · B |
| T363 | generate 957 | Always recompute | not shown · B |
| T364 | generate 979 | Skip restore | `case_projection_of_new_binder` |
| N366 | binders 331 | Drop departure exception | `case_default_departure_in_slice` |
| N367 | binders 336 | Drop parse guard | `case_unparsed_pending_system_requirement` |
| N368 | design 348 | Drop live seed filter | `case_design_seeds_and_descent` |
| N369 | design 350 | Drop system filter | `case_design_seeds_and_descent` |
| N370 | design 350 | Skip first reached | `case_design_seeds_and_descent` |
| N371 | capture 355 | First prefix only | `case_owned_paths_and_later_justification` |
| N372 | capture 360 | First record only | `case_owned_paths_and_later_justification` |
| N373 | capture 364 | First test only | `case_slice_follows_both_tests` |
| N374 | generation_basis 382 | Bind first write only | `case_projected_requirement_in_both_orders` |
| N375 | generation_basis 381 | Drop projected writes | `case_projected_requirement_in_both_orders` |
| N376 | generation_basis 383 | Drop live binder filter | not shown · C |
| N377 | generation_basis 381 | Project first write only | `case_projected_requirement_in_both_orders` |
| N378 | generation_basis 381 | Skip first projected write | `case_projected_requirement_in_both_orders` |
| N379 | editorial 391 | Drop check type | `case_graph_check_does_not_confirm_meaning` |
| N380 | equivalent 394 | Drop ID guard | not shown · D |
| N381 | same 408 | Skip first pair | `case_first_pair_is_design` |
| N382 | same 408 | Drop entire join filter | `case_editorial_record_window` |
| N383 | same 408 | Skip first promotion | not shown · E |
| N384 | same 410 | First record only | `case_editorial_record_window` |
| N385 | same 409 | Drop ID comparison | `case_editorial_record_window` |
| N386 | same 409 | Drop revision range | `case_editorial_record_window` |
| N387 | same 410 | Drop join membership | `case_editorial_record_window` |
| N388 | same 410 | Drop DEC requirement | `case_human_record_at_promotion` |
| N389 | same 410 | Drop line check | `case_later_human_justification` |
| N390 | same 411 | Drop record membership | `case_later_human_justification` |
| N391 | same 411 | Drop promotion membership | `case_later_human_justification` |
| N392 | same 411 | Skip first line | not shown · E |
| N393 | near 449 | Drop live dependency check | `case_interface_of_missing_dependency` |
| N394 | pack_for 471 | Omit targets from links | `case_pack_records_and_target_signature` |
| N395 | pack_for 457 | Skip first graph value | `case_first_child_in_pack` |
| N396 | pack_for 477 | Only around records | `case_pack_records_and_target_signature` |
| N397 | pack_for 477 | Omit target records | `case_pack_records_and_target_signature` |
| N398 | pack_for 477 | Omit common records | `case_pack_records_and_target_signature` |
| N399 | generate 953 | Always query outstanding | not shown · F |
| N400 | generate 957 | Drop success guard | not shown · G |
| N401 | generate 957 | Drop task guard | not shown · G |
| N402 | generate 953 | Drop requested-ID filter | `case_second_request_only` |
| N403 | generate 953 | First outstanding only | `case_second_request_only` |
| N404 | generate 957 | Replace handoff literal | not shown · G |
| N405 | import_ready 1129 | Drop intended-key guard | not shown · H |
| N406 | promote 1185 | First rival only | `case_promotion_retires_every_rival` |
| N407 | promote 1182 | Replace superseded | `case_promotion_retires_every_rival` |
| N408 | promote 1188 | Always draft reason | `case_downward_justification` |
| N409 | promote 1188 | Replace downward | `case_downward_justification` |
| N410 | replacing 1203 | Drop target check | `case_second_dispute_requests_replacement` |
| N411 | replacing 1204 | First dispute only | `case_second_dispute_requests_replacement` |
| N412 | unresolved 1208 | Drop dispute-kind guard | `case_second_dispute_requests_replacement` |

**Error paths.** Removing the parse guard subscripts None on a pending EARS syntax fault (TypeError).
Removing the live seed filter looks up USM-999 before returning the citation finding (KeyError).
Neither result counts as an assertion failure.

### A1.b · Strongest runs with no observable difference

The following are candidates for Ilya’s decision. I left both excuse tables unchanged.
For each row I reran the named sequence on the original and the edited text. The call counts came
from observers in memory. They distinguish cost, while a case should detect an observable result.

- **A · T361.** Ran `case_round_has_one_root_even_when_two_dissent` followed by
  `case_round_on_a_later_revision_names_its_review`. Two roots aborted. Both versions returned review
  locators CHG-005/reviews/0 and CHG-008/reviews/0. I949 admits one round root.
- **B · T362, T363.** In `case_failed_and_handoff_inputs` I counted calls to `generation_basis` across
  a failed agent draft carrying an item, a handoff refused for carrying one and a successful empty-item
  handoff. Both edits made six calls versus three. All returned failed, failed, ok with identical inputs.
  I979 restores failures. For a valid handoff empty writes select the opening scope again.
- **C · N376.** `case_projection_of_new_binder` co-imported a new constraint and its product constraint.
  Both input lists contained INT-003 alone. I345 already excludes the new ID without I383.
- **D · N380.** Compared INT-001@1 to INT-002@7 after six confirmed spelling changes. Both returned
  false, while INT-002@1 matched the seventh revision. Base traversal never changes ID. I396 still
  compares the full ref. Keeping the guard saves that walk.
- **E · N383, N392.** Started empty with `bare`, promoted the first capability through `full_pass`,
  then added a requirement, an application container and a generated editorial update of it. The slice
  gained ADR-001. `same(old,new,True)` held on both variants and the original. The first promotion
  cannot lie above an earlier promoted base. The first line is initialization with no records or promotions.
- **F · N399.** `case_second_request_only` kept two requests outstanding, named only the second,
  then passed no IDs. The edit performed a seventh lookup instead of six. Both sent no goals on
  the second call. Filtering by the empty list returns an empty list.
- **G · N400, N401, N404.** Replayed B. Removing `z.ok` made four calls. Removing the task check
  or changing its literal made five. Outcomes and all inputs stayed identical for the reasons in B.
- **H · N405.** Imported INT-004 then a requirement parented by pending root INT-001@2, co-imported
  INT-004 and live INT-002. Before promotion, after promoting INT-004 and after promoting the root,
  readiness was false, false, true on both versions. I920–929 admits only visible or earlier parents.
  I970–973 captures the former, including pending roots. I1127 puts the batch back.

## A2 · Stale edits

**146 re-targeted, zero removed.** The [archived run][L] lists 127 NAMED and 19 HARNESS misses.
Every behavior still has a deciding line. Fifteen HARNESS labels follow their logic into NAMED.
The other four remain in HARNESS. The location is the start of the unique old string. The [harness][H]
contains the literal pair under each unchanged label. Both seeds ran the full tables.

Two re-targeted edits initially survived all original cases. V12.1 now fails `case_slice_two_hops`.
The new component is reachable only through its container. G56 now fails `case_shape_hold_then_correction`.
The malformed constraint is held before a valid replacement retires it. These two additions are
outside the 58-row denominator. The missing-root edit V20.1 fails on a lookup error after bypassing refusal.

### Originally NAMED

| Label | Disposition | Site and reason |
|---|---|---|
|import ID check removed|re-targeted|I922. Import checks allocated IDs.|
|every revision records the first one's relatives|re-targeted|I972. Creation computes each output’s basis.|
|design closure over a revision's relatives|re-targeted|I910. Capture now closes the basis internally.|
|design limited to one hop|re-targeted|I348. Design now handles both traversals.|
|roots sorted in place|re-targeted|I455. Pack builds targets before reading the trigger.|
|pack near dropped from read set|re-targeted|I920. Read union changed order.|
|slice dropped from read set|re-targeted|I920. Read union changed order.|
|any existing parent allowed|re-targeted|I926. Admission splits parents from other relations.|
|repair, round, upward exempt|re-targeted|I926. One guard covers both relation tests.|
|drafted for every task|re-targeted|I924. Eligible holds forward references.|
|earlier instead of drafted|re-targeted|I924. Read grows in draft order.|
|any root as trigger in admissible|re-targeted|I932. Admission inlines both parent lists.|
|any root as trigger in cascade|re-targeted|I1138. Cascade names the trigger source.|
|removal returns early in cascade|re-targeted|I1140. Removal still reaches both comparisons.|
|trigger-parent check removed from cascade|re-targeted|I1138. Parent and authority now share a guard.|
|a revision's own inputs not compared in cascade|re-targeted|I1145. Cascade compares the sources with inheritance.|
|the generation's slice not compared in cascade|re-targeted|I1144. Cascade rebuilds the slice from outputs.|
|revisions written together are inputs of one another|re-targeted|I910. Revision basis excludes the whole batch.|
|a co-written relative need not be in force|re-targeted|I1143. Batch in_force filter.|
|every co-written revision must be in force|re-targeted|I1143. Batch in_force filter.|
|a handoff draft is taken unchecked|re-targeted|I915. Handoff content is checked in admissible.|
|roots not projected into a revision's inputs|re-targeted|I970. Generate now projects roots before creation.|
|inherited approval waits only for the parents written with it|re-targeted|I1143. Batch in_force filter.|
|only the generation's first revision is waited for|re-targeted|I1143. Batch in_force filter.|
|sources leave out only the items written earlier|re-targeted|I972. Creation has the prefix of outputs.|
|one editorial revision at most|re-targeted|I394. Equivalent now tests b first.|
|in force by the latest revision's editorial flag|re-targeted|I1122. In-force now checks a list of refs.|
|import_ready checks the first parent only|re-targeted|I1128. Both import checks use parents.|
|any current revision of a co-imported parent will do|re-targeted|I1130. Batch distinguishes co-imported parents.|
|secondary roots left out of the generation's slice|re-targeted|I377. Design is seeded from roots.|
|every root added to a revision's sources|re-targeted|I972. Only the creation site still has roots.|
|the current trigger's decision, not the generating one's|re-targeted|I1138. Exact source DEC.|
|the slice compared only for a removal|re-targeted|I1144. The comparison now includes writes.|
|the slice compared by its items alone|re-targeted|I1144. Keep editorial equivalence on item refs.|
|design descendants left out of a derivation's slice|re-targeted|I377. Generation calls design directly.|
|a pending root projected only where no revision is live|re-targeted|I970. Projection precedence moved to generate.|
|repair, upward and round revisions record the whole slice|re-targeted|I972. Inputs now hold the committed slice.|
|departures left out of a revision's sources|re-targeted|I910. Capture closes over remaining relatives.|
|a revision's sources recorded in reverse|re-targeted|I910. Capture now returns sorted sources.|
|a human edit recorded with empty sources|re-targeted|I1439. Creation now handles a missing section inline.|
|separates not checked at admission|re-targeted|I926. Eligible gates nonparent relations.|
|repair, round and upward may relate to any live item|re-targeted|I924. Extend read before computing eligible.|
|a handoff stores reasons and invariants swapped|re-targeted|I965. Scope is now precomputed.|
|a handoff draft may leave its invariants empty|re-targeted|I916. One loop checks both lists.|
|a failed handoff draft is published|re-targeted|I913. Admissible checks draft success.|
|import evidence dropped at creation|re-targeted|I973. Creation indexes evidence only for imports.|
|a rootless import may reuse an ID|re-targeted|I922. Freshness now covers all allocated IDs.|
|inherited approval never compares the trigger's decision|re-targeted|I1138. Cascade compares a local source.|
|a handoff stores no signatures|re-targeted|I964. Handoff selects signatures inline.|
|an import needs no reason|re-targeted|I918. Admission tests nonempty output IDs.|
|only a derivation is held to its tier|re-targeted|I930. Keep the separate read restriction.|
|a rewritten child counts by its old parents alone|re-targeted|I933. Admission inlines the parent union.|
|a handoff sorts its governing items|re-targeted|I964. Work ID now lives on the generation.|
|a draft need not name its model|re-targeted|I913. Attribution gates all drafts in admissible.|
|a revision does not wait for a default written with it (check 3, E44)|re-targeted|I1143. Batch in_force filter.|
|a ruling answers every review of its targets (V3.1)|re-targeted|I1209. Rulings now read history internally.|
|a ruling answers the review at the same place of any line (V4.1)|re-targeted|I1209. Full locator check.|
|only the last ruling counts (V4.2)|re-targeted|I1209. Unresolved reads all rulings by kind.|
|a review of any revision of the item is its latest (V5.1)|re-targeted|I416. Latest review now loops over rows.|
|the latest review is sought on the last line that holds reviews (V6.1)|re-targeted|I415. All reviews in order.|
|a review stands on identical inputs alone (V7.1)|re-targeted|I416. The loop uses editorial equivalence.|
|a review stands whatever its records and code (V8.1)|re-targeted|I416. The loop compares the entire basis.|
|a review's context leaves out children at other tiers (V9.1)|re-targeted|I369. Context selects children inline.|
|a review's context takes test links alone (V10.1)|re-targeted|I357. Review uses focus.|
|a slice takes the design one hop down (V12.1)|re-targeted|I373. Slice now relies on capture for closure.|
|a revision waits for the last co-written relative alone (V13.1)|re-targeted|I1143. Batch in_force filter.|
|any confirming review makes a revision editorial (V14.1)|re-targeted|I1180. Promotion head.|
|equivalence walks revision numbers, not bases (V15.1)|re-targeted|I395. Equivalent follows stored bases.|
|a review pack names the revision before, not the base (V16.1)|re-targeted|I472. Bases are built from states.|
|records are compared by count (V17.1)|re-targeted|I404. Same has a record equality fast path.|
|the design is agent-owned in every mode (V18.1)|re-targeted|I1133. First generation is gated in cascade.|
|two revisions of one item as roots (V19.1)|re-targeted|I941. Generate counts distinct IDs inline.|
|a root that never existed is skipped (V20.1)|re-targeted|I941. Generate looks up active roots directly.|
|drafted items are unique by content, not by ID (V21.1)|re-targeted|I918. Admission counts output IDs.|
|a blank reason counts as a reason (V22.1)|re-targeted|I918. Admission checks the reason separately.|
|a round needs no reason (V22.2)|re-targeted|I918. Admission tests nonempty output IDs.|
|a rewritten item needs no tie to the trigger (V23.1)|re-targeted|I932. The inline trigger test covers rewrites.|
|only an import's first parent comes earlier (V25.1)|re-targeted|I926. Read grows after each import candidate.|
|a scan may count fewer candidates than drafted (V26.1)|re-targeted|I922. Scan checks the ID count.|
|an empty import fails (V27.2)|re-targeted|I959. All tasks share the success branch.|
|an empty import needs no scan (V27.3)|re-targeted|I922. Scan now flags an import.|
|import evidence is taken by position (V28.1)|re-targeted|I973. Outputs index the draft order.|
|a retired candidate holds later ones back (V30.1)|re-targeted|I1129. Rank check is now positive.|
|a handoff may omit its goal (V31.1)|re-targeted|I915. Handoff validation moved into admission.|
|a handoff lists the pack's signatures as its own (V32.1)|re-targeted|I964. Handoff filters declarations inline.|
|a handoff keeps one criterion (V33.1)|re-targeted|I965. Handoff stores all criteria before scope.|
|a pack shows the signatures of every common item (V34.1)|re-targeted|I471. Around now holds near IDs.|
|pack targets keep the roots' order (V35.1)|re-targeted|I479. Targets now include derived children.|
|near items are taken at the root's own tier (V36.1)|re-targeted|I448. Near now compares sibling tiers.|
|a review pack takes the bases of current targets alone (V37.2)|re-targeted|I473. Bases use mapped states.|
|rulings are read from the last line that holds decisions (G4.1)|re-targeted|I1200. History read moved here.|
|a review's context leaves out the file that declares its item (G5.1)|re-targeted|I357. Review uses focus.|
|a review skips a record that justified any revision of its item (G6.1)|re-targeted|I361. Exact ref exclusion.|
|a boundary is read with the first container it separates alone (G7.1)|re-targeted|I369. Child and boundary set.|
|an editorial revision is compared with the revision before, not its base (G8.1)|re-targeted|I1180. Promotion head.|
|records are compared by count and first entry (G9.1)|re-targeted|I404. Same compares the ordered IDs.|
|a first generation waits wherever its tier is still empty (G10.1)|re-targeted|I1133. First-tier gate.|
|expert mode owns no design (G10.2)|re-targeted|I1133. Cascade asks who owns the tier.|
|dev mode holds every design revision back (G11.1)|re-targeted|I1133. Cascade checks first generation even in dev.|
|a revision waits for the first and last outputs alone (G12.1)|re-targeted|I1143. Batch in_force filter.|
|a retired revision is a root (G13.1)|re-targeted|I941. Generate checks every root is active.|
|a retired revision with no current one beside it is a root (G13.2)|re-targeted|I941. Active root check.|
|roots are distinct from their neighbours alone (G14.1)|re-targeted|I941. Generate counts distinct root IDs.|
|drafted IDs are distinct from their neighbours alone (G15.1)|re-targeted|I918. Counts output IDs.|
|a repair or a proposal needs no reason (G16.1)|re-targeted|I918. Admission tests nonempty output IDs.|
|a derivation rewrites a child of any root (G17.1)|re-targeted|I932. Admission checks old parents inline.|
|a round's pack names the task agent (G20.1)|re-targeted|I474. Pack constructor now branches on import.|
|an import's draft is given no paths (G21.1)|re-targeted|I954. Draft now receives requests too.|
|only an import's last parent comes earlier (G22.1)|re-targeted|I926. Read grows after each import candidate.|
|an empty import may count candidates (G23.1)|re-targeted|I922. Scan checks zero against the ID count.|
|an empty import owes a reason (G23.2)|re-targeted|I918. Reason is gated by output IDs.|
|import evidence is taken in sorted order (G24.1)|re-targeted|I973. Creation indexes evidence by ID.|
|a candidate waits only for those drafted before it (G25.2)|re-targeted|I1129. Rank is checked across the batch.|
|a retired parent candidate counts as in force (G26.1)|re-targeted|I1130. In-force takes a list of intended refs.|
|a handoff may leave its model blank (G27.1)|re-targeted|I913. Attribution is shared by all tasks.|
|a handoff's reasons and invariants pair up (G28.1)|re-targeted|I915. Admission checks the two lists independently.|
|a handoff says nothing twice (G28.2)|re-targeted|I916. Admission checks each handoff list.|
|a handoff keeps product and design criteria alone (G29.1)|re-targeted|I965. Handoff uses a precomputed scope.|
|a handoff pack shows product criteria alone (G29.2)|re-targeted|I468. Pack adds criteria to around.|
|a pack shows a declaration by its first target alone (G30.1)|re-targeted|I478. Pack intersects all targets.|
|a pack lists common and near items in reverse (G31.1)|re-targeted|I475. Disjoint sorted sets.|
|a pack lists bases in the roots' order (G32.1)|re-targeted|I479. Pack sorts the completed list.|
|siblings are shown only at the root's own tier (G33.1)|re-targeted|I448. Near tests a shared parent.|
|a pack names the tier of its first root (G33.2)|re-targeted|I474. Pack chooses the tier by task.|
|a slice skips external systems and trust boundaries (G34.1)|re-targeted|I349. Shared descent loop.|
|a slice skips trust boundaries (beside G34)|re-targeted|I349. Design now shares the descent with handoff.|
|a review reads one linked file of its item (E45)|re-targeted|I357. Review uses focus.|

### Originally HARNESS

| Label | Disposition | Site and reason |
|---|---|---|
|paths_for takes every owned path|re-targeted|I355. I6 capture selects owners.|
|paths_for counts plan artifacts|re-targeted|I356. I6 capture excludes plans.|
|paths_for skips links|re-targeted|I357. I6 capture collects direct links.|
|paths_for skips the tests of a path|re-targeted|I364. I6 capture adds test paths.|
|paths_for skips what a test exercises|re-targeted|I364. I6 capture adds exercises.|
|every EARS statement is about the system|re-targeted|I336. I6 binders now checks the subject.|
|every text parses as EARS|re-targeted|H847. The parse now returns a pair.|
|every shape is valid (check 3, G56)|re-targeted|H849. Shape is now local.|
|a file is compared with the current content, not the open edit|re-targeted|I1432. Computes shown item.|
|a file that says what is current is a new edit|re-targeted|I1438. I9 reconcile tests whether the edit was undone.|
|a deleted section is no edit|re-targeted|I1438. I9 reconcile creates removals.|
|an agent's pending revision counts as the open edit|re-targeted|I1430. I9 reconcile selects human edits.|
|a bare ID means any pending revision|re-targeted|I1248. I9 valid resolves bare IDs.|
|a decision on an entry may name other targets|re-targeted|I1252. I9 valid compares supplied targets.|
|a deleted file stays in the accepted code|re-targeted|I625. I7 overlay removes deleted paths.|
|the tests of a resubmitted file are kept beside the new|re-targeted|I634. I7 overlay replaces tests.|
|the assertions of a resubmitted file are kept|re-targeted|I636. I7 overlay replaces assertions.|
|one file is taken in per pass (check 3, G49)|re-targeted|H636. Sections now supplies the files.|
|a text that says shall parses (check 3, G53)|re-targeted|H847. EARS now returns a parse pair.|

## Mutation runs

I ran the following from the worktree root. Both runs passed 246 of 246 cases and exited 1 because
the mutation reporter flags all 12 survivors in A1.b. No STALE, INVALID or other SURVIVED entries.
The pre-existing UNPINNED entry is V15. The node summary wraps at a space.

```sh
m=v04/archive/2026-12-17-d50-merged
PYTHONHASHSEED=1 python3 -B -u "$m-fixtures.py" "$m-implementation.md" --mutate
PYTHONHASHSEED=2 python3 -B -u "$m-fixtures.py" "$m-implementation.md" --mutate
```

### PYTHONHASHSEED=1

- `176 of 176 named edits fail a case`
- `token sweep: 438 of 444 distinct edits fail a case, 2 are excused, 1 listed as unpinned, 3 survive`
- `node sweep: 475 edits, 419 fail a case's assertion, 45 raise an error in their first failing case,
  2 are excused, 9 survive`
- `102 of 102 edits to the harness fail a case`

### PYTHONHASHSEED=2

- `176 of 176 named edits fail a case`
- `token sweep: 438 of 444 distinct edits fail a case, 2 are excused, 1 listed as unpinned, 3 survive`
- `node sweep: 475 edits, 419 fail a case's assertion, 45 raise an error in their first failing case,
  2 are excused, 9 survive`
- `102 of 102 edits to the harness fail a case`

## Harness changes

| Location | Change | Reason |
|---|---|---|
| H936-938 `Engine.record` | Optional `decision_id=None`, passed to I3 | Exercise human ADRs linked to a DEC. |
| H408 `lawful` | Docstring only | The malformed edit is corrected before the end check. |
| I5 primitives | None | Existing primitives suffice. |

Without the optional DEC, the later human justification fails the DEC test before reaching the two
same-line membership tests. The helper still appends human records through the existing path. Its
default preserves all prior calls. No other helper changed. No case writes engine state, log rows or
accepted code by hand in the new section. The existing `HAND_SET` list, assertions, sweep operators,
`EXCUSED`, `EXCUSED_NODES` and `UNPINNED` are unchanged. I updated the module description and
re-targeted the mutation tables. Part B’s additional tests and corrections appear only in this review.

[I]: 2026-12-17-d50-merged-implementation.md
[H]: 2026-12-17-d50-merged-fixtures.py
[L]: 2026-12-17-d50-merged-mutation.txt
[P]: 2026-12-17-d50-merged-notes.md
[D]: 2026-12-17-d49-report.md#13-the-build-list-in-one-table
[N]: 2026-12-17-d50-codex-rewrite-notes.md#build-list
[M]: ../vibeloom-methodology.md
[K]: ../codæ.md
