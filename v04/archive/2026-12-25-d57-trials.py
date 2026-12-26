"""D57 trials: changes that were tried on the canon of D57 and are not canon. For measurement and for Ilya's ruling.

D59 took `direct-review.md` into the canon. The pairs below apply to the canon as it stood from 79c3870 to 6186803.
D60 took ORPHAN, AUTHORITY, REWORDING and PARKING into the canon, through `2026-12-25-d60-four-small-choices.py`,
where they applied to the canon of D59 (fe691af) unchanged.

Usage, from the repository root:

    python3 v04/archive/2026-12-25-d57-trials.py v04/vibeloom-implementation.md {out_dir}

It writes eight trial texts of the implementation into {out_dir}, and two copies of the harness:

    direct-review.md      a review rests on what its reviewer reads: the item, what it relates to and what
                          binds it, its children and boundaries and what its dependencies cover. A system-design
                          item among the relations and binders brings its child interfaces and system
                          requirements, and every item read brings the terms it uses. What those items rest on
                          does not follow. A change reaches the items whose review rests on it, and
                          the other parents of its children, whose realization rests on whether those stand
                          (note `2026-12-25-d57-direct-review.md`)
    direct-review-fixtures.py
                          the harness with the cases and named edits of `2026-12-25-d57-direct-review-cases.py`:
                          ten cases restated for the rule of this trial, and new ones

    narrow-context.md     a review's context takes the children and boundaries of its item, and what its
                          dependencies expose, as written: without the basis of each
    orphan-removal.md     a revision's sources are compared on the graph with its roots, as they were recorded,
                          so the removal of a removed item's child can take force under the accept of that removal
    authority.md          the same, and an upstream accept covers an agent's revision only where an accepted
                          change directly upstream calls for it (D56 note, section 8)
    rewording.md          a directly accepted revision that keeps the structure of the current one takes force
                          with its review, so the review can confirm that the meaning is unchanged (D56 note, section 9)
    parking.md            an item may state why it is not realized yet. The reason stands in for the realization,
                          the tests and the plan entry of the item and of everything that descends from such items
                          alone. It counts as wording, and no upstream accept covers a revision that states,
                          changes or withdraws it (D56 note, section 10)
    story-delivery.md     a delivery answers for what it governs, for what realizes that and for what those
                          depend on, and for nothing above. It runs every accepted test again that runs on the
                          code it changes. Evidence for an item comes from a delivery that answered for it and
                          stands until the meaning of what that delivery rested on changes
                          (note `2026-12-25-d57-story-delivery.md`)
    direct-review-and-story-delivery.md
                          the first and the last of these together
    parking-fixtures.py   the harness with the one primitive that the parking trial changes: I5 `fields` leaves
                          the reason out, as the trial text says in its I5 row

Each trial text runs on the harness of the canon as the canon does, the parking trial on its own copy, and the
direct review on either:

    python3 v04/archive/2026-12-25-d54-fixtures.py {out_dir}/rewording.md
    python3 {out_dir}/parking-fixtures.py {out_dir}/parking.md
    python3 {out_dir}/direct-review-fixtures.py {out_dir}/direct-review.md

On the canon of D57 they hold 372, 377, 382, 336, 314, 382, 371 and 361 of 382 cases, in the order above. The cases that fail state the rule
each trial changes. The narrow context is measured in section 4 of the D57 note, the direct review and the story delivery each in its own note.
The trials of D56 on the canon of D56 are in `2026-12-25-d56-trials.py`. Its first trial, the narrow basis,
became D57 in a stricter form.
"""
import ast
import pathlib
import sys

CONTEXT = [(
    "def capture(ids,g,a,target=None):\n    members = basis(ids,g)\n",
    "def capture(ids,g,a,target=None,beside=()):\n    members = basis(ids,g) | (set(beside) & g.keys())\n",
), (
    "    return capture({x.id} | below | exposed(g[x.id],g),g,accepted(),x)\n",
    "    return capture({x.id},g,accepted(),x,below | exposed(g[x.id],g))\n",
)]

DIRECT = [(
    "def capture(ids,g,a,target=None):\n    members = basis(ids,g)\n",
    """def rests(i,g):
    near = {i.id} | inputs(i,g)
    read = near | exposed(i,g) | {j.id for j in g.values() if i.id in j.derives_from + j.separates} | {
        j.id for k in near if tier(k) == "system" for j in children(g[k],g)
        if j.kind in ("interface","system_requirement")}
    return closure(read,lambda k: [p.id for p in g.values() if p.kind == "term" and uses(g[k],p)])

def capture(ids,g,a,target=None):
    members = set(ids) if target else basis(ids,g)
""",
), (
    """    below = {i.id for i in g.values() if x.id in i.derives_from + i.separates}
    return capture({x.id} | below | exposed(g[x.id],g),g,accepted(),x)
""",
    """    return capture(rests(g[x.id],g),g,accepted(),x)
""",
), (
    """        hit = {i.id for i in g.values() if basis({i.id},g) & ids}
        for i in g.values():
            if i.id in hit:
                out.update([i.id] + i.derives_from + i.separates)
            elif exposed(i,g) & hit:
                out.add(i.id)
""",
    """        out.update(i.id for i in g.values() if rests(i,g) & ids)
        out.update(k for i in g.values() if ids.intersection(i.derives_from) for k in i.derives_from)
""",
)]

ORPHAN = [(
    "            and same(x.sources,revision_basis(i,ids_of(writes),g,a)))\n\ndef deferral(x):",
    "            and same(x.sources,revision_basis(i,ids_of(writes),g | {k.id:revision_view(k) for k in roots},a)))"
    "\n\ndef deferral(x):",
)]

AUTHORITY = [(
    """def first_generation(x):
    held = [n for n,c in enumerate(lines()) if ref(x) in map(ref,c.items)]
    born = held[0] if held else len(lines()) - 1
    return not any(tier(k.id) == tier(x.id) for c in lines()[:born] for k in c.promoted)

""",
    """def sources(x):
    u,i = generation_of(x),revision_view(x)
    if x.origin not in ("downward","agent"):
        return []
    if x.base is None:
        s = state(u.roots[0]) if u.roots else None
        return [s] if s and x.origin == "downward" and s.id in i.derives_from else []
    old,g = item_rev(x.id,x.base),live_graph()
    at = {k:n for n,c in enumerate(lines()) for k in c.promoted}
    seen = [k for r in history("reviews") if r.target == old and r.agrees for k in r.basis.items]
    ups = [current(k) for k in set(relatives(i) + relatives(revision_view(old)))
           | binders(tier(x.id),g,i) | exposed(i,g)]
    return sorted((s for s in ups if s and at[ref(s)] > at[old]
                   and not any(equivalent(k,ref(s)) for k in seen)),key=lambda s:at[ref(s)])

""",
), (
    """    if (x.origin != "downward" or (first_generation(x) and human_owned(tier(x.id)))
            or not lineage(x) or len(pending(x.id)) != 1):
        return False
    u,i = generation_of(x),revision_view(x)
    source = state(u.roots[0])
    if source.approved_by != x.approved_by or not (i.removed or source.id in i.derives_from):
        return False
""",
    """    if (not lineage(x) or len(pending(x.id)) != 1 or (x.base is None and human_owned(tier(x.id)))
            or x.approved_by not in [s.approved_by for s in sources(x)]):
        return False
    u,i = generation_of(x),revision_view(x)
""",
), (
    """                if origin == "downward":
                    x.approved_by = state(roots[0]).approved_by
                u.outputs.append(ref(x))
""",
    """                u.outputs.append(ref(x))
                if sources(x):
                    x.approved_by = sources(x)[-1].approved_by
""",
)]

REWORDING = [(
    """def approved(x):
    return x.lifecycle == "pending" and eligibility(x)[0]
""",
    """def rewording(x):
    old = current(x.id)
    return bool(old and fields(revision_view(old)) == fields(revision_view(x)))

def approved(x):
    return (x.lifecycle == "pending" and eligibility(x)[0]
            and (latest_review(x) is not None or not rewording(x)))
""",
)]

PARKING = [(
    "separates[]?, untestable_reason?, removed?)",
    "separates[]?, untestable_reason?, unrealized_reason?, removed?)",
), (
    "| The item as a dictionary, without title, aliases, words and text unless `whole` |",
    "| The item as a dictionary, without title, aliases, words, text and `unrealized_reason` unless `whole` |",
), (
    "    said = (i.title,i.text,i.untestable_reason)\n",
    "    said = (i.title,i.text,i.untestable_reason,i.unrealized_reason)\n",
), (
    """def realization(g,a,blocks,ids):
    stories = planned(g,a,blocks)""",
    """def unrealized(g):
    out = {i.id for i in g.values() if nonblank(i.unrealized_reason)}
    while True:
        more = {i.id for i in g.values() if i.id not in out
                and set(i.derives_from) & g.keys() and set(i.derives_from) & g.keys() <= out}
        if not more: return out
        out |= more

def realization(g,a,blocks,ids):
    stories,quiet = planned(g,a,blocks),unrealized(g)""",
), (
    """        i = g[k]
        if i.lifecycle != "current": continue
        if i.kind == "story" and i.id not in stories:""",
    """        i = g[k]
        if i.lifecycle != "current" or i.id in quiet: continue
        if i.kind == "story" and i.id not in stories:""",
), (
    """    for k in need:
        if not covered(g[k],s.tests + linked(g[k],g,b),b):""",
    """    for k in need - unrealized(g):
        if not covered(g[k],s.tests + linked(g[k],g,b),b):""",
), (
    "    g,a = unwritten(u,live_graph()),accepted()\n    roots = [ref(current(k.id)) for k in u.roots]\n",
    "    if i.unrealized_reason != (revision_view(item_rev(x.id,x.base)).unrealized_reason if x.base else None):\n"
    "        return False\n"
    "    g,a = unwritten(u,live_graph()),accepted()\n    roots = [ref(current(k.id)) for k in u.roots]\n",
)]

DELIVERY = [(
    # I3: the engine records what an accepted delivery answered for
    "           basis?: snapshot, valid_runs[]?, verdict?, follows?)\n",
    "           basis?: snapshot, criteria[]?, valid_runs[]?, verdict?, follows?)\n",
), (
    "Engine sets `change_id`, `basis`, `valid_runs`, `verdict` (null awaits evidence)",
    "Engine sets `change_id`, `basis`, `criteria` (the EARS items the work answers for), `valid_runs`, `verdict` (null awaits evidence)",
), (
    # I6: what a delivery proves
    "def capture(ids,g,a,target=None):\n",
    """def proves(ids,g):
    def realizing(k):
        kinds = {x for part in parts(g[k]) for x in part}
        return [j.id for j in children(g[k],g) if j.kind in kinds or is_ears(j)]
    below = closure(set(ids) & g.keys(),realizing)
    return below | {d for k in below for d in g[k].depends_on if d in g}

def capture(ids,g,a,target=None):
""",
), (
    "    ids = design(ids_of(roots),g,task == \"handoff\")\n    if writes is None and task != \"handoff\":\n",
    "    ids = design(ids_of(roots),g,task == \"handoff\")\n    if task == \"handoff\":\n        ids |= proves(ids_of(roots),g)\n    if writes is None and task != \"handoff\":\n",
), (
    "        around |= criteria(b) | {k for d in touched for k in d.realizes if k in g}\n",
    "        around |= proves(ids_of(roots),g) | {k for d in touched for k in d.realizes if k in g}\n",
), (
    # I7: criteria, currency
    "def criteria(b):\n    return {t.id for t in b.items if is_ears(revision_view(t))}\n",
    "def criteria(ids,g):\n    return {k for k in proves(ids,g) if is_ears(g[k])}\n",
), (
    "same(h.slice,b) and criteria(b) == set(h.criteria)\n",
    "same(h.slice,b) and criteria(ids_of(h.governing),g) == set(h.criteria)\n",
), (
    # I7: what a submission wrote, what it must keep, what it answers for
    "def supplements(q,s):\n",
    """def wrote(a,b):
    paths = changed(a,b)
    before,after = ({(z.source,z.path,z.target) for z in links(code)} for code in (a,b))
    return {z[2] for z in before ^ after} | {
        k for code in (a,b) for t in code.tests if t.artifact in paths for k in tags(t,"ears")}

def kept(a,b,g):
    paths = changed(a,b)
    hit = {c.id for p in paths for c in owners(p,g)}
    return [t for t in b.tests if t.artifact not in paths and (paths.intersection(t.exercises)
            or hit & basis({c.id for p in t.exercises for c in owners(p,g)},g))]

def supplements(q,s):
""",
), (
    "    roots = ids | cited\n    actual = basis(roots,g)\n    need = {k for k in actual if is_ears(g[k])}\n",
    "    mine = wrote(a,b) & g.keys()\n    told = mine | {k for t in s.tests for k in tags(t,\"ears\") if k in g}\n    need = set(h.criteria) if h else {k for k in told if is_ears(g[k])}\n",
), (
    """        expected = h.slice.items
        need |= set(h.criteria)
        linked = {k for d in h.signatures for k in d.realizes}
        shown = h.pack.near + h.pack.common + h.pack.targets
        allowed = ids_of(expected) | {t.id for t in shown if t.id in linked and in_force([t])}
        if not slice_current(h,g,a) or not cited <= ids_of(expected) or not actual <= basis(allowed,g):
""",
    """        expected = h.slice.items
        shown = h.pack.near + h.pack.common + h.pack.targets
        allowed = need | {t.id for t in expected + shown if in_force([t]) and not is_ears(g[t.id])}
        if not slice_current(h,g,a) or not cited <= ids_of(expected) or not mine <= allowed:
""",
), (
    "        hot = slice(roots,g,a)\n        expected = hot.items\n        need |= criteria(hot)\n",
    "        expected = slice(ids | cited,g,a).items\n",
), (
    "    return ids,need,capture(ids_of(expected) | actual,g,b)\n",
    "    return ids,need,capture(ids_of(expected),g,b)\n",
), (
    # I7: every accepted test that runs on changed code runs again
    "    for t in s.tests:\n        v = live_artifact(s,t.artifact)\n",
    "    for t in kept(a,b,g):\n        if t not in s.tests:\n            emit(\"run\",\"block\",\"not run\",t)\n    for t in s.tests:\n        v = live_artifact(s,t.artifact)\n",
), (
    "    ids,need,s.basis = scope(s,h,a,b,g,replan)\n",
    "    ids,s.criteria,s.basis = scope(s,h,a,b,g,replan)\n    need = s.criteria\n",
), (
    # I7: evidence stands on meaning; code is kept by every later delivery
    "    if failure:\n        b.records = s.basis.records\n    return same(s.basis,b)\n",
    "    if failure:\n        b.records = s.basis.records\n    else:\n        b.code = s.basis.code\n    return same(s.basis,b)\n",
), (
    "    return [t for s in work().values() if s.verdict == \"accept\" and applicable(s,g,a)\n",
    "    return [t for s in work().values() if s.verdict == \"accept\" and i.id in s.criteria and applicable(s,g,a)\n",
), (
    # I8: a request for evidence is answered by a delivery that answers for the item
    "        return (t in v.basis.items and (not is_ears(i) or covered(i,v.tests))\n",
    "        return (t in v.basis.items and (not is_ears(i) or (t.id in v.criteria and covered(i,v.tests)))\n",
), (
    "z.goal,z.reasons,sorted(criteria(b)),scope,z.invariants)\n",
    "z.goal,z.reasons,sorted(criteria(ids_of(roots),g)),scope,z.invariants)\n",
)]

HARNESS = [(
    'if whole or f not in ("title", "text", "aliases", "words")}',
    'if whole or f not in ("title", "text", "aliases", "words", "unrealized_reason")}',
)]


def apply(text, pairs, first=False):
    for old, new in pairs:
        if text.count(old) != 1 and not (first and old in text):
            raise SystemExit(f"expected one place for: {old!r}")
        text = text.replace(old, new, 1)
    return text


def spans(source, nodes):
    "The text of each node, from the start of its first line to the end of its last."
    lines = source.splitlines(keepends=True)
    return ["".join(lines[n.lineno - 1:n.end_lineno]) for n in nodes]


def direct_review(harness, cases):
    """The harness with the cases and named edits of the direct review. A case takes the place of the one it restates,
    a new one stands after the last, and the edits come before the harness's own."""
    parts = ast.parse(cases)
    given = {t.id: n.value for n in parts.body if isinstance(n, ast.Assign) for t in n.targets}
    instead = {new: old for old, new in ast.literal_eval(given["INSTEAD"]).items()}
    own = {n.name: n for n in ast.parse(harness).body if isinstance(n, ast.FunctionDef)}
    new, written = [], [n for n in parts.body if isinstance(n, ast.FunctionDef)]
    for case, text in zip(written, spans(cases, written)):
        old = own.get(instead.get(case.name, case.name))
        if old:
            harness = apply(harness, [(spans(harness, [old])[0], text)])
        else:
            new.append(text)
        own = {n.name: n for n in ast.parse(harness).body if isinstance(n, ast.FunctionDef)}
    named = next(n.value for n in ast.parse(harness).body if isinstance(n, ast.Assign) and n.targets[0].id == "NAMED")
    starts = {k.value: k.lineno for k in named.keys}
    order = sorted(starts.values()) + [named.end_lineno]
    lines = harness.splitlines(keepends=True)
    for label in ast.literal_eval(given["DROPPED"]):
        first = starts[label]
        for n in range(first, order[order.index(first) + 1]):
            lines[n - 1] = ""
    rows = lambda name: name + " = {\n" + "".join(spans(cases, [given[name]])[0].splitlines(keepends=True)[1:-1])
    return apply("".join(lines), [("\nNAMED = {\n", "\n" + rows("NAMED")),
                                  ("\nEXCUSED_NODES = {\n", "\n" + rows("EXCUSED_NODES")),
                                  ("def run(source, stop=False, limit=0):\n",
                                   "".join(t + "\n\n" for t in new) + "def run(source, stop=False, limit=0):\n"),
                                  ('"context", "near"', '"context", "rests", "near"')])


def main(source, out_dir):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    text = pathlib.Path(source).read_text(encoding="utf-8")
    (out / "direct-review.md").write_text(apply(text, DIRECT), encoding="utf-8")
    (out / "narrow-context.md").write_text(apply(text, CONTEXT), encoding="utf-8")
    orphan = apply(text, ORPHAN)
    (out / "orphan-removal.md").write_text(orphan, encoding="utf-8")
    (out / "authority.md").write_text(apply(orphan, AUTHORITY), encoding="utf-8")
    (out / "rewording.md").write_text(apply(text, REWORDING), encoding="utf-8")
    (out / "parking.md").write_text(apply(text, PARKING), encoding="utf-8")
    (out / "story-delivery.md").write_text(apply(text, DELIVERY), encoding="utf-8")
    (out / "direct-review-and-story-delivery.md").write_text(apply(apply(text, DIRECT), DELIVERY), encoding="utf-8")
    harness = pathlib.Path(__file__).with_name("2026-12-25-d54-fixtures.py").read_text(encoding="utf-8")
    (out / "parking-fixtures.py").write_text(apply(harness, HARNESS, first=True), encoding="utf-8")
    cases = pathlib.Path(__file__).with_name("2026-12-25-d57-direct-review-cases.py").read_text(encoding="utf-8")
    (out / "direct-review-fixtures.py").write_text(direct_review(harness, cases), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
