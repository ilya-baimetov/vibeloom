"""The canon's `query attention` (I1 "Projection") as JSON, computed with the specification's own functions, and the same
view as a page for the human who decides.

I1 names what the projection holds and no field names. The names here are those of the I3 records. A finding that the
specification turns into a reason with `str` is written `check: detail`. An entry carries its
targets and the items it cites whole, with status, findings, reviews, runs, near items and impact, so that a reader needs
no second query."""
import json

import crate

SCHEMA = "0.4.0"


def project(pj, since=None):
    with pj.still():
        return _project(pj, since)


def _project(pj, since):
    ns, e = pj.ns, pj.e
    g, a = ns["live_graph"](), ns["accepted"]()
    open_ = [q for q in ns["entries"]() if ns["entry_open"](q)]
    decisions = ns["history"]("decisions")
    reviews = {id(r): f"{c.id}/reviews/{n}" for c in ns["lines"]() for n, r in enumerate(c.reviews)}
    order = list(ns["TIERS"].values())

    def full(x):
        i, fs = pj.item_of(ns["ref"](x)), ns["findings_about"](x)
        last = [d for d in decisions if ns["ref"](x) in d.targets]
        base = pj.item_of(ns["item_rev"](x.id, x.base)) if x.base is not None else None
        named = {t.id for t in a.tests if x.id in ns["tags"](t, "ears")}
        out = {"id": x.id, "revision": x.revision, "tier": ns["tier"](x.id), "kind": i.kind, "title": i.title, "text": i.text,
               "derives_from": list(i.derives_from), "depends_on": list(i.depends_on or []), "lifecycle": x.lifecycle, "origin": x.origin, "removed": bool(i.removed),
               "status": ns["status"](x, fs),
               "base": {"revision": x.base, "title": base.title, "text": base.text} if base else None,
               "decision": decision(last[-1]) if last else None,
               "findings": [{"check": f.check, "disposition": f.disposition, "detail": pj.plain(f.detail)} for f in fs],
               "reviews": [{"key": reviews[id(r)], "model": r.model, "family": r.family, "agrees": r.agrees, "same_meaning": r.same_meaning,
                            "gap": r.gap, "note": r.note, "latest": r is ns["latest_review"](x)}
                           for r in ns["history"]("reviews") if r.target == ns["ref"](x)],
               "runs": [{"test": o.test_id, "outcome": o.outcome} for w in runs_of(ns) for o in w.runs or [] if o.test_id in named]}
        out |= {k: getattr(i, k) for k in ("untestable_reason", "unrealized_reason") if getattr(i, k, None)}
        if base:                                # what else the revision changes, so that no change waits for a decision unseen
            was, now = pj.as_dict(base), pj.as_dict(i)
            other = {k: {"before": was.get(k), "after": now.get(k)} for k in sorted((was.keys() | now.keys()) - {"id", "title", "text"})
                     if was.get(k) != now.get(k)}
            out |= {"changes": other} if other else {}
        return out | ({"imported": {"confidence": x.imported.confidence, "uncertainty": list(x.imported.uncertainty)}} if x.imported else {})

    def decision(d):
        return {"id": d.id, "by": d.by, "action": d.action, "entry_id": d.entry_id, "redirect": list(d.redirect or []), "reason": d.reason}

    def small(k):
        x = ns["current"](k)
        return {"id": k, "revision": x.revision, "kind": g[k].kind, "title": g[k].title, "text": g[k].text}

    def states(q):
        return [ns["state"](t) for t in q.targets] + [ns["current"](k) for k in q.refs if ns["current"](k)]

    def reached(q):
        return sorted(ns["walk"]({x.id for x in states(q)})) if states(q) else []
    rows = []
    for q in open_:
        xs = states(q)
        around = set().union(*(ns["near"]({x.id}, ns["tier"](x.id), g | {x.id: ns["revision_view"](x)}) for x in xs)) - {x.id for x in xs}
        said = {str(f): f"{f.check}: {pj.plain(f.detail)}" for x in xs for f in ns["findings_about"](x)}
        rows.append({"id": q.id, "type": q.type, "options": list(q.options), "reasons": [said.get(r, r) for r in q.reasons],
                     "targets": [full(ns["state"](t)) for t in q.targets], "refs": [full(x) for x in xs[len(q.targets):]],
                     "near": [small(k) for k in sorted(around & g.keys())], "impact": reached(q)})

    def rank(r):
        first = (r["targets"] + r["refs"] or [None])[0]
        return (-len(r["impact"]), order.index(first["tier"]) if first else len(order), first["id"] if first else "", r["id"])
    active = ns["active"]()
    return {"schema": SCHEMA, "change": ns["lines"]()[-1].id, "entries": sorted(rows, key=rank),
            "pending": [pj.name(x) for x in active if x.lifecycle == "pending"],
            "held": [pj.name(x) for x in active if x.lifecycle == "pending" and ns["eligibility"](x)[1] == "held"],
            "unsubmitted": unsubmitted(pj, g, a),
            "record_findings": [pj.plain(f.detail) + " " + " ".join(s.ref for s in f.subjects) for f in ns["structural"](g, a) if f.detail == "record"],
            "digest": [pj.name(k) for k in ns["digest"](since)]}


def runs_of(ns):
    "The accepted submissions whose tests still stand, newest last."
    done = [w for w in ns["work"]().values() if w.verdict == "accept"]
    return done[-1:]


def unsubmitted(pj, g, a):
    "Owned paths whose bytes or presence in the project folder differ from the accepted code, by component."
    have, now = {v.ref: v.rev for v in a.artifacts}, crate.scan(pj.root)["files"]
    out = {}
    for p in sorted(have.keys() | now.keys()):
        if have.get(p) != now.get(p):
            for c in pj.ns["owners"](p, g):
                out.setdefault(c.id, []).append(p)
    return out


def dump(view):
    return json.dumps(view, indent=1, ensure_ascii=False, sort_keys=False) + "\n"


def page(view):
    "The view in Markdown, one section per entry, for the human's accepts."
    out = [f"# Open entries after {view['change']}: {len(view['entries'])}\n"]
    disputed = {(x["id"], x["revision"]): q["id"] for q in view["entries"] if q["type"] == "dispute" for x in q["targets"]}
    for q in view["entries"]:
        other = {disputed.get((x["id"], x["revision"]), q["id"]) for x in q["targets"]} - {q["id"]}
        if other:
            out.append(f"## {q['id']}: {q['type']}, decided through {other.pop()}\n")
            continue
        out.append(f"## {q['id']}: {q['type']} (options: {', '.join(q['options'])})\n")
        for x in q["targets"] + q["refs"]:
            out.append(f"**{x['id']}@{x['revision']}{' \u2014 ' + x['title'] if x['title'] else ''}** ({x['kind'].replace('_', ' ')}, "
                       f"from {', '.join(x['derives_from']) or 'the seed'}{', relies on ' + ', '.join(x['depends_on']) if x['depends_on'] else ''}{', REMOVAL' if x['removed'] else ''})\n\n> {x['text']}\n")
            for k, says in (("untestable_reason", "Not testable"), ("unrealized_reason", "Not realized yet")):
                out += [f"{says}: {x[k]}\n"] if x.get(k) else []
            if x["base"]:
                out.append(f"Before (revision {x['base']['revision']}): {x['base']['text']}\n")
            for k, v in x.get("changes", {}).items():
                before, after = (json.dumps(v[t], ensure_ascii=False) if v[t] else "nothing" for t in ("before", "after"))
                out.append(f"Changes `{k}`: from {before} to {after}\n")
            for f in x["findings"]:
                out.append(f"- finding: {f['check']}, {f['disposition']}, {f['detail']}")
            for r in x["reviews"]:
                if r["latest"]:
                    out.append(f"- review by {r['model']}: {'agrees' if r['agrees'] else 'DISSENTS'}. {r['note'] or ''}" + (f" Gap: {r['gap']}" if r["gap"] else ""))
        why = [r for r in q["reasons"] if "/reviews/" not in r]
        out.append((f"\nWhy it waits: {'; '.join(why)}\n" if why else "") + f"\nReaches {len(q['impact'])} item(s).\n")
    return "\n".join(out)
