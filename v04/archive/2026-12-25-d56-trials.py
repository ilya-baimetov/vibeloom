"""D56 trials: two narrowings of what a review rests on. For measurement only; neither is canon.

Usage, from the repository root:

    python3 v04/archive/2026-12-25-d56-trials.py v04/vibeloom-implementation.md {out_dir}

It writes two trial texts of the implementation into {out_dir}:

    narrow-basis.md               a child interface or system requirement stands in the basis of its
                                  parent as itself, and the basis does not go on through it
    narrow-basis-and-context.md   the same, and a review's context takes the children and boundaries
                                  of the item as themselves, without the basis of each

Each trial text runs on the harness of the canon as the canon does:

    python3 v04/archive/2026-12-25-d54-fixtures.py {out_dir}/narrow-basis.md

On the canon of D56 the first holds 366 of 367 cases and the second 361 of 367. The cases that fail
state the rule each trial changes.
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


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
