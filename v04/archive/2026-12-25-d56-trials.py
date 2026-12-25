"""D56 trials: changes that were tried and are not canon. For measurement and for Ilya's ruling.

Usage, from the repository root:

    python3 v04/archive/2026-12-25-d56-trials.py v04/vibeloom-implementation.md {out_dir}

It writes four trial texts of the implementation into {out_dir}:

    narrow-basis.md               a child interface or system requirement stands in the basis of its
                                  parent as itself, and the basis does not go on through it
    narrow-basis-and-context.md   the same, and a review's context takes the children and boundaries
                                  of the item as themselves, without the basis of each
    orphan-removal.md             a revision's sources are compared on the graph with its roots, as they
                                  were recorded, so the removal of a removed item's child can take force
                                  under the accept of that removal
    authority.md                  the same, and an upstream accept covers an agent's revision only where
                                  an accepted change directly upstream calls for it (note, section 8)

Each trial text runs on the harness of the canon as the canon does:

    python3 v04/archive/2026-12-25-d54-fixtures.py {out_dir}/narrow-basis.md

On the canon of D56 they hold 366, 361, 367 and 322 of 367 cases. The cases that fail state the rule
each trial changes.

The pairs fit the implementation of D56 (`git show 32d2360:v04/vibeloom-implementation.md`). The narrow
basis became D57 in a stricter form, and the other three are rebuilt on that canon in
`2026-12-25-d57-trials.py`.
"""
import pathlib
import sys

BASIS = [(
    "    return closure(set(ids) & g.keys(),lambda k: inputs(g[k],g))\n",
    "    up = closure(set(ids) & g.keys(),lambda k: (set(relatives(g[k])) & g.keys()) | binders(tier(k),g,g[k]))\n"
    "    return up | {k for i in up for k in inputs(g[i],g)}\n",
)]

CONTEXT = [(
    "def capture(ids,g,a,target=None):\n    members = basis(ids,g)\n",
    "def capture(ids,g,a,target=None,beside=()):\n    members = basis(ids,g) | (set(beside) & g.keys())\n",
), (
    "    return capture({x.id} | below | exposed(g[x.id],g),g,accepted(),x)\n",
    "    return capture({x.id},g,accepted(),x,below | exposed(g[x.id],g))\n",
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


def apply(text, pairs):
    for old, new in pairs:
        if text.count(old) != 1:
            raise SystemExit(f"expected one place for: {old!r}")
        text = text.replace(old, new)
    return text


def main(source, out_dir):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    text = pathlib.Path(source).read_text(encoding="utf-8")
    narrow = apply(text, BASIS)
    (out / "narrow-basis.md").write_text(narrow, encoding="utf-8")
    (out / "narrow-basis-and-context.md").write_text(apply(narrow, CONTEXT), encoding="utf-8")
    orphan = apply(text, ORPHAN)
    (out / "orphan-removal.md").write_text(orphan, encoding="utf-8")
    (out / "authority.md").write_text(apply(orphan, AUTHORITY), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
