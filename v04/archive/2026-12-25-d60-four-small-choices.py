"""D60: the four small choices of D56 on the canon of D59 (fe691af). Applied on 2026-12-26: the two canon files are
what this script writes from the files of fe691af.

    python3 -B v04/archive/2026-12-25-d60-four-small-choices.py {a checkout of fe691af} {out}

It writes `implementation.md` and `methodology.md` into {out}: the two canon files with the lines of D60. The harness
beside this script, `2026-12-25-d54-fixtures.py`, states the rules of D60:

    python3 -B v04/archive/2026-12-25-d54-fixtures.py v04/vibeloom-implementation.md

What Ilya chose (card answer, 2026-12-25 21:53Z: "One-step reviews and the four small D56 choices go into the canon
now"), with the sections of `2026-12-25-d56-findings-of-the-simulated-run.md` that hold each rule and its probe:

1. Authority (section 8). A human decides each new item in the tiers they own. A new item elsewhere takes the accept
   of the parent it was derived from. A rewrite or a removal takes the accept of a change directly upstream of the
   item that no agreeing review of the replaced revision has met. Everything else an agent writes is a proposal.
   So a dependent's rewrite rides on the accept of the model change that called for it.
2. Orphan removal (section 8, last paragraph). A derivation from a removed item that removes its orphaned child
   takes the accept of the removal: one line of `cascade`.
3. Rewording (section 9). A revision that keeps the structure of the current one takes force with its review.
4. Parking (section 10, form C). An item may state why it is not realized yet. The reason stands in for its
   realization, its plan entry and its tests, and for those of every item whose parents are all parked.

The checks found three defects in the rule of 1 as first written, all in `sources`. SOURCES repairs them, and drops
two conditions on a new item that I8 `admissible` implies:

- A mere rewording above counted as the change. So a draft lost its accept when the item above it was reworded, and
  an agent's rewrite took force under the accept of a rewording. The accept that counts is the one that gave the
  item above its present meaning (`meant`).
- What a rewrite newly related to counted as upstream. An agent could change any item a human owns by relating it to
  whatever was accepted last. In a tier the human owns only what stood above the replaced revision counts. In the
  other tiers a new relation counts too, as it does for a new item.

The other pairs of 1 to 4 are those of `2026-12-25-d57-trials.py`, which apply to the canon of D59 unchanged. One pair
is new. Under D59 a change reaches the items one step away, and a reason reaches further: stated on a requirement, it
parks everything that hangs from that requirement alone. On the canon of D59 with the parking pairs alone those items
kept the status they had (`2026-12-25-d57-rewording-and-parking-probe.py`: 6 items not `ok` where 2 are owed
something). `walk` now adds every item that is parked in one projection of the pass and not in another.

The checks found one more gap in 4, and GAP closes it: a review of a parked item may name a missing part, and that part
was asked for all the same. It is owed once the item is freed.
"""
import importlib.util
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

SOURCES = [(
    """def sources(x):
    u,i = generation_of(x),revision_view(x)
    if x.origin not in ("downward","agent"):
        return []
    if x.base is None:
        s = state(u.roots[0]) if u.roots else None
        return [s] if s and x.origin == "downward" and s.id in i.derives_from else []
""",
    """def meant(x):
    while editorial(x):
        x = state(item_rev(x.id,x.base))
    return x

def sources(x):
    u,i = generation_of(x),revision_view(x)
    if x.base is None:
        return [state(u.roots[0])] if x.origin == "downward" else []
    if x.origin not in ("downward","agent"):
        return []
""",
), (
    """    ups = [current(k) for k in set(relatives(i) + relatives(revision_view(old)))
           | binders(tier(x.id),g,i) | exposed(i,g)]
    return sorted((s for s in ups if s and at[ref(s)] > at[old]
""",
    """    views = [revision_view(old)] + ([] if human_owned(tier(x.id)) else [i])
    ups = [current(k) for k in {k for v in views for k in set(relatives(v)) | binders(tier(x.id),g,v) | exposed(v,g)}]
    return sorted((meant(s) for s in ups if s and at[ref(meant(s))] > at[old]
""",
)]

WALK = [(
    """def walk(ids):
    out = set(ids)
    for g in projections():
        out.update(i.id for i in g.values() if rests(i,g) & ids)
        out.update(k for i in g.values() if ids.intersection(i.derives_from) for k in i.derives_from)
    return out
""",
    """def walk(ids):
    out,quiet = set(ids),[unrealized(g) for g in projections()]
    for g in projections():
        out.update(i.id for i in g.values() if rests(i,g) & ids)
        out.update(k for i in g.values() if ids.intersection(i.derives_from) for k in i.derives_from)
    return out | (set().union(*quiet) - set.intersection(*quiet))
""",
)]

GAP = [(
    """    if k == "dispute" and replacing(state(r.target)): return False
""",
    """    if k == "dispute" and replacing(state(r.target)): return False
    if k == "gap" and r.target.id in unrealized(live_graph()): return False
""",
)]

# I3: what the new field means
PROSE = [(
    "A supplied `untestable_reason` is nonblank and specific to EARS |",
    "A supplied `untestable_reason` is nonblank and specific to EARS. A nonblank `unrealized_reason` parks its item "
    "(`unrealized`) |",
)]

METHODOLOGY = [(
    # M3: a term binds a stated reason
    "its title, its text or its stated reason why it is untestable contains one of the term's words",
    "its title, its text or a reason it states, for being untestable or for not being realized yet, contains one of "
    "the term's words",
), (
    # M4: parking
    "Story coverage is `incomplete` unless the single valid accepted plan cites the story, its epic or its flow. |",
    "Story coverage is `incomplete` unless the single valid accepted plan cites the story, its epic or its flow. "
    "An item that states why it is not realized yet is parked, and so is every item whose parents are all parked. "
    "A parked item owes no realization, plan entry or test, and a gap named for it waits while it is parked. |",
), (
    "every untestable reason holds, and the reviewer's pack sufficed to judge them. |",
    "every reason an item states, for being untestable or for not being realized yet, holds, and the reviewer's pack "
    "sufficed to judge them. |",
), (
    # M5: a rewording takes force with its review
    "**Change classes.** Editorial classification requires unchanged structure and independent confirmation of "
    "unchanged meaning before promotion.",
    "**Change classes.** Editorial classification requires unchanged structure and independent confirmation of "
    "unchanged meaning before promotion. A revision that keeps the structure of the current one takes force with its "
    "review: as editorial where the review confirms the meaning, as a change of meaning otherwise.",
), (
    "wording with unchanged meaning. A term's words count as wording |",
    "wording with unchanged meaning. A term's words count as wording, and so does the reason why an item is not "
    "realized yet |",
), (
    "| meaning | Any change of behaviour, kind or attributes, and every change whose class is unsettled |",
    "| meaning | Any change of behaviour, kind or attributes, and every rewording whose review does not confirm the "
    "meaning |",
), (
    "and the other parents of their children, whose realization is judged again.",
    "and the other parents of their children, whose realization is judged again. A reason that is stated or "
    "withdrawn also affects every item it parks or frees.",
), (
    # M6: who decides what an agent writes
    "**Approval paths**\n\n| Origin | Becomes current through |",
    "**Approval paths.** A human decides each new item in the tiers they own. What follows from a change a human "
    "accepted takes force once an independent review agrees. Everything else an agent writes is a proposal.\n\n"
    "| Origin | Becomes current through |",
), (
    "| Downward derivation in the first generation of a tier human-owned at promotion | A direct accept. First "
    "generation includes all revisions created before the tier’s first promotion. |\n"
    "| Any other downward derivation | A direct accept, or its upstream accept. |\n"
    "| Upward proposal | A direct accept. Model agreement only proposes. |\n"
    "| Agent-initiated proposal | A direct accept. |\n",
    "| Downward derivation of a new item in a tier that is not human-owned at promotion | A direct accept, or the "
    "accept of the parent it was derived from. |\n"
    "| Any other new item an agent writes | A direct accept. |\n"
    "| A rewrite or a removal, by downward derivation or agent-initiated proposal | A direct accept, or the accept of "
    "a change of meaning directly upstream of the item that no agreeing review of the replaced revision has met. |\n"
    "| Upward proposal | A direct accept. Model agreement only proposes. |\n",
), (
    "An upstream accept applies only to a sole pending revision that keeps the accepted source as a parent or removes "
    "its item, with an agreeing current independent review and consistent executable evidence. It holds while",
    "An upstream accept applies only to a sole pending revision with an agreeing current independent review and "
    "consistent executable evidence. Directly upstream of an item is what the replaced revision related to, what "
    "bound it and what its dependencies covered. In a tier that is not human-owned, what the rewrite newly relates to "
    "counts as well. No upstream accept covers a revision that states, changes or withdraws the reason why an item is "
    "not realized yet. It holds while",
), (
    # M5, a sentence that D59 left behind: a review two steps below stands since D59
    "Children are re-derived. Evidence below becomes unverified.",
    "Children are re-derived. Evidence that rests on the item becomes unverified (M2).",
)]


def main(repo, out):
    spec = importlib.util.spec_from_file_location("trials", HERE / "2026-12-25-d57-trials.py")
    trials = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(trials)
    repo, out = pathlib.Path(repo), pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    text = (repo / "v04/vibeloom-implementation.md").read_text(encoding="utf-8")
    for pairs in (trials.ORPHAN, trials.AUTHORITY, SOURCES, trials.REWORDING, trials.PARKING, WALK, GAP, PROSE):
        text = trials.apply(text, pairs)
    (out / "implementation.md").write_text(text, encoding="utf-8")
    method = (repo / "v04/vibeloom-methodology.md").read_text(encoding="utf-8")
    (out / "methodology.md").write_text(trials.apply(method, METHODOLOGY), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
