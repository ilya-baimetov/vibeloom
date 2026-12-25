"""D57 trials: changes that were tried on the canon of D57 and are not canon. For measurement and for Ilya's ruling.

Usage, from the repository root:

    python3 v04/archive/2026-12-25-d57-trials.py v04/vibeloom-implementation.md {out_dir}

It writes six trial texts of the implementation into {out_dir}, and two copies of the harness:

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
    parking-fixtures.py   the harness with the one primitive that the parking trial changes: I5 `fields` leaves
                          the reason out, as the trial text says in its I5 row

Each trial text runs on the harness of the canon as the canon does, the parking trial on its own copy, and the
direct review on either:

    python3 v04/archive/2026-12-25-d54-fixtures.py {out_dir}/rewording.md
    python3 {out_dir}/parking-fixtures.py {out_dir}/parking.md
    python3 {out_dir}/direct-review-fixtures.py {out_dir}/direct-review.md

On the canon of D57 they hold 372, 377, 382, 336, 314 and 382 of 382 cases. The cases that fail state the rule each trial changes. The narrow
context is measured in section 4 of the D57 note, the direct review in its own note.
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
    harness = pathlib.Path(__file__).with_name("2026-12-25-d54-fixtures.py").read_text(encoding="utf-8")
    (out / "parking-fixtures.py").write_text(apply(harness, HARNESS, first=True), encoding="utf-8")
    cases = pathlib.Path(__file__).with_name("2026-12-25-d57-direct-review-cases.py").read_text(encoding="utf-8")
    (out / "direct-review-fixtures.py").write_text(direct_review(harness, cases), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
