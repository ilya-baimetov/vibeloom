"""Record sheets: what one event of the run did and cost, counted from the log and the replayed trace alone."""
import collections, json, pathlib

from engine import Project

RUNGS = {"graph": "decidable", "ears-form": "decidable", "coverage": "decidable", "run": "mechanical", "signatures": "mechanical", "review": "heuristic"}
TIERS = ("intent", "prd", "domain", "usm", "ux", "system")


class Watched(Project):
    "A replay that looks at the statuses before and after every event of a range."
    def __init__(self, root, first, last):
        self.first, self.last, self.seen = first, last, []
        super().__init__(root)

    def replay(self):
        kept, self.events = self.events, self.events[:self.last]
        super().replay()
        self.events = kept

    def step(self, ev, n):
        if n == self.first:
            self.seen.append(self.statuses())
        out = super().step(ev, n)
        if self.first <= n < self.last:
            self.seen.append(self.statuses())
        return out

    def statuses(self):
        with self.still():
            return {x.id: self.ns["status"](x, self.ns["findings_about"](x)) for x in self.ns["active"]()
                    if x.lifecycle == "current" and not self.item_of(self.ns["ref"](x)).removed}


def range_of(root, label):
    "The events a label covers: from the first one that carries it to the next one with another label."
    events = [json.loads(l) for l in (pathlib.Path(root) / ".run" / "events.jsonl").read_text(encoding="utf-8").splitlines()]
    marks = [(n, ev["label"]) for n, ev in enumerate(events) if ev.get("label")]
    if label == "baseline":
        return 0, next((n for n, _ in marks), len(events))
    first = next((n for n, l in marks if l == label), None)
    if first is None:
        raise SystemExit(f"no event carries the label {label}")
    return first, next((n for n, l in marks if n > first and l != label), len(events))


def sheet(root, label):
    first, last = range_of(root, label)
    pj = Watched(root, first, last)
    ns, tier, count = pj.ns, pj.ns["tier"], collections.Counter
    lines = [c for n in range(first, last) for c in pj.e.log[slice(*pj.spans[n + 1])]]
    before, reopened, new = pj.seen[0] if pj.seen else {}, set(), set()
    for s in pj.seen[1:]:
        reopened |= {k for k, v in before.items() if v == "ok" and s.get(k) not in ("ok", None)}
    after = pj.seen[-1] if pj.seen else {}
    gone = set(before) - set(after)
    old = {repr(f) for c in pj.e.log[:pj.spans[first][1]] for v in c.checks for f in v.findings}
    fired = None
    for c in lines:
        rows = [("review", f"dissent on {pj.name(r.target)}: {r.note}", "drift") for r in c.reviews if not r.agrees]
        rows += [(f.check, f"{pj.plain(f.detail)} at {', '.join(s.ref for s in f.subjects)}", f.disposition) for v in c.checks for f in v.findings
                 if repr(f) not in old and f.disposition == "block"]
        if rows:
            fired = {"check": rows[0][0], "rung": RUNGS.get(rows[0][0]), "disposition": rows[0][2], "what": rows[0][1], "line": c.id}
            break
    promoted = [t for c in lines for t in c.promoted]
    direct = [t for t in promoted if ns["direct"](ns["state"](t))]
    events = pj.events[first:last]
    from models import find_calls
    used = set(find_calls(events))
    log = pathlib.Path(root) / ".run" / "calls.jsonl"
    calls = [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines()] if log.exists() else []
    decisions = [d for c in lines for d in c.decisions]
    subs = [w for w in pj.e.work if w._name == "submission" and w.change_id in {c.id for c in lines}]
    entry_type = {q.id: q.type for c in pj.e.log for q in c.attention}
    return {"label": label, "events": [first, last], "lines": [c.id for c in lines],
            "entry_tier": lines[0].entry_tier if lines else None,
            "reopened": {"total": len(reopened), "by_tier": tally(count(map(tier, reopened))), "of": sum(v == "ok" for v in before.values()),
                         "ids": sorted(reopened)},
            "first_check": fired,
            "passes": len(lines),
            "review_requests": sum(q.kind == "review" for c in lines for q in c.requests),
            "reviews": sum(len(c.reviews) for c in lines),
            "dissents": sum(not r.agrees for c in lines for r in c.reviews),
            "gaps": sum(bool(r.gap) for c in lines for r in c.reviews),
            "exchanges": sum(len(ev.get("rounds", [])) for ev in events),
            "generations": tally(count(f"{u.task} {u.outcome}" for c in lines for u in c.generations)),
            "decisions": {"total": len(decisions), "by_action": tally(count(d.action for d in decisions)),
                          "by_entry": tally(count(entry_type.get(d.entry_id, "own edit") for d in decisions))},
            "promoted": {"total": len(promoted), "direct": len(direct), "under_a_parents_accept": len(promoted) - len(direct)},
            "submissions": [{"work": w.work_id, "hotfix": w.hotfix, "verdict": w.verdict or "waits"} for w in subs],
            "removed": sorted(gone), "added": sorted(set(after) - set(before)),
            "end": {"items": len(after), "status": tally(count(after.values())),
                    "by_tier": {t: tally(count(v for k, v in after.items() if tier(k) == t)) for t in TIERS},
                    "open_entries": len(pj.open_entries()), "open_requests": tally(count(q.kind for q in ns["outstanding"]()))},
            "cost": cost([c for c in calls if c["n"] in used])}


def tally(c):
    return dict(sorted(c.items()))


def cost(calls):
    "Calls, time and tokens per role. Tokens are what the tools report, under one name where their names differ."
    out = {}
    for c in calls:
        r = out.setdefault(c["role"], {"calls": 0, "seconds": 0, "prompt_chars": 0, "answer_chars": 0, "tokens_in": 0, "tokens_out": 0, "usd": 0})
        u = (c["usage"] or {}).get("usage") or {}
        r["calls"] += 1
        r["seconds"] = round(r["seconds"] + c["seconds"], 1)
        r["prompt_chars"] += c["prompt_chars"]
        r["answer_chars"] += c["answer_chars"]
        r["tokens_in"] += sum(v for k, v in u.items() if isinstance(v, (int, float)) and "input" in k)
        r["tokens_out"] += sum(v for k, v in u.items() if isinstance(v, (int, float)) and ("output" in k or "thinking" in k or "reasoning" in k))
        r["usd"] = round(r["usd"] + ((c["usage"] or {}).get("total_cost_usd") or 0), 4)
    return out


def words(s):
    "A record sheet as Markdown."
    f, e = s["first_check"], s["end"]
    per = lambda d: ", ".join(f"{k} {v}" for k, v in d.items()) or "none"
    rows = [("Events, trace lines", f"{s['events'][0] + 1} to {s['events'][1]}, {s['lines'][0]} to {s['lines'][-1]}" if s["lines"] else "none"),
            ("Items reopened", f"{s['reopened']['total']} of {s['reopened']['of']} that were ok ({per(s['reopened']['by_tier'])})"),
            ("First check that fired", f"{f['check']} ({f['rung']}, {f['disposition']}): {f['what'][:200]}" if f else "none"),
            ("Passes", s["passes"]), ("Review requests", s["review_requests"]),
            ("Reviews, dissents, gaps", f"{s['reviews']}, {s['dissents']}, {s['gaps']}"), ("Exchanges in rounds", s["exchanges"]),
            ("Generations", per(s["generations"])),
            ("Human decisions", f"{s['decisions']['total']} ({per(s['decisions']['by_action'])}; on {per(s['decisions']['by_entry'])})"),
            ("Items made current", f"{s['promoted']['total']}, of them {s['promoted']['under_a_parents_accept']} under the accept of a parent"),
            ("Submissions", ", ".join(f"{w['work']} {w['verdict']}{' (hot-fix)' if w['hotfix'] else ''}" for w in s["submissions"]) or "none"),
            ("Items added, removed", f"{len(s['added'])}, {len(s['removed'])}"),
            ("End state", f"{e['items']} items ({per(e['status'])}); open entries {e['open_entries']}; open requests: {per(e['open_requests'])}")]
    rows += [(f"Cost, {k}", f"{c['calls']} calls, {c['seconds'] / 60:.0f} min, {c['tokens_in']:,} tokens in, {c['tokens_out']:,} out, ${c['usd']}") for k, c in s["cost"].items()]
    return f"## {s['label']}\n\n| Field | Value |\n|---|---|\n" + "\n".join(f"| {a} | {str(b).replace('|', '/')} |" for a, b in rows) + "\n"
