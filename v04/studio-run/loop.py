"""The loop: it answers every request the specification has open by calling the model the role table names.

It decides nothing about the contract. What is owed comes from the specification (`outstanding`), and what no request
asks for in a top-down build (a first bounded context, a first screen, a first container) comes from the build order in
the project's configuration. It stops where a human decides, where nothing is owed, or where a tool gives no answer.

Order within one turn: reviews of pending revisions; then, once no entry waits for a human, derivations and repairs, the
earliest tier first; then the build order; then code; then reviews of current revisions whose basis has moved."""
import json, pathlib, shutil

import crate, forms
from engine import Malformed, Project, Refused
from models import CallFailed, Caller

TRIES = 3


class Loop:
    def __init__(self, root, budget=None, say=print):
        self.root = pathlib.Path(root)
        self.pj = Project(root, oracle=self)
        cfg = self.cfg = self.pj.cfg
        self.caller = Caller(self.root / ".run", cfg["roles"], self.pj.events, cfg.get("parallel", 4), cfg.get("timeout", 1500),
                             cfg.get("waits", (30, 120, 600)))
        self.caller.budget = budget
        self.say = say
        rows = self.pj.canon.tables(self.pj.canon.section(self.pj.canon.methodology, "M3"))
        names = {v: k for k, v in __import__("canon").TIER_NAME.items()}
        self.kind_tier = {r[1].replace(" ", "_").replace("-", "_").lower(): names[r[0]] for cells, _, rs in rows
                          if cells[:2] == ["Tier", "Kind"] for r, _ in rs}

    # ------------------------------------------------------------ the two questions the specification asks a model
    def who(self, role):
        r = self.cfg["roles"][role]
        return {"model": r["model"], "family": r["family"]}

    def draft(self, pj, task, tier, roots, p, seed, paths, requests):
        what = f"{task} {tier} {' '.join(pj.name(t) for t in roots)}"
        prompt, read = self.draft_question(task, tier, roots, p, seed, paths, requests, pj.event.get("brief"))
        try:
            got, calls = self.caller.ask_until("author", prompt, what, read)
        except Malformed as ex:
            return {"ok": False, "reason": str(ex), "calls": ex.calls} | self.who("author")
        return {"ok": True, "calls": calls} | self.who("author") | got

    def draft_question(self, task, tier, roots, p, seed, paths, requests, brief):
        pj = self.pj
        if task == "handoff":
            keep = ("goal", "reasons", "invariants")
            return forms.handoff_prompt(pj, p, brief), lambda t: {k: v for k, v in forms.read_handoff(t).items() if k in keep}

        def read(text):
            items, reason = forms.read_items(pj, text, task, tier, roots, p)
            return {"items": items, "reason": reason}
        return forms.item_prompt(pj, task, tier, p, seed, paths, requests, brief), read

    def round(self, pj, x, b):
        "One exchange (I5 `round_reply`): the author answers the dissent, and unless they concede, the reviewer judges again."
        t = pj.name(x)
        said, calls = self.caller.ask_until("author", forms.round_prompt(pj, x), f"round {t}", forms.read_round)
        if said["stance"] == "alternative":
            return {"kind": "alternative", "argument": said["argument"], "calls": calls}
        tier = pj.ns["tier"](x.id)
        r, more = self.caller.ask_until("reviewer", forms.review_prompt(pj, x, said["argument"]), f"round review {t}",
                                        lambda text: forms.read_review(text, x, tier))
        return {"kind": "review", "argument": said["argument"], "calls": calls + more} | self.who("reviewer") | r

    # ------------------------------------------------------------ one turn after another
    def advance(self, turns=None):
        "Go on until a human decides, nothing is owed or a tool fails. Returns why it stopped."
        n = 0
        while turns is None or n < turns:
            n += 1
            try:
                did = (self.review(pending=True) or self.waiting() or self.derive() or self.build_order() or self.deliver()
                       or self.review(pending=False))
            except CallFailed as ex:
                return f"stopped: {ex}"
            except Malformed as ex:              # the calls count as used, so the next turn asks afresh
                self.pj.do({"t": "note", "for": "undecoded", "text": str(ex), "calls": getattr(ex, "calls", [])})
                if len([e for e in self.pj.events[-TRIES:] if e.get("for") == "undecoded"]) == TRIES:
                    return f"stopped: {TRIES} answers in a row could not be decoded: {ex}"
                did = f"an answer could not be decoded: {ex}"
            if not did:
                return "nothing is owed"
            if did.startswith("waits"):
                return did
            self.say(f"[{len(self.pj.events)}] {did}")
        return "the turns asked for are done"

    def waiting(self):
        "The entries a human has not yet answered. A deferred entry waits without holding the loop up."
        ns = self.pj.ns
        open_ = [q for q in self.pj.open_entries() if not any(
            d.entry_id == q["id"] and d.action == "defer" for d in ns["history"]("decisions"))]
        return f"waits for a human: {len(open_)} open entries ({', '.join(q['type'] + ' ' + ' '.join(q['targets'] or q['refs']) for q in open_)})" if open_ else None

    def item_requests(self):
        ns = self.pj.ns
        return [(q, ns["state"](ns["item_rev"](q.subjects[0].ref, q.subjects[0].revision)))
                for q in ns["outstanding"]() if q.subjects[0].type == "item"]

    # -- reviews
    def review(self, pending):
        pj = self.pj
        asked = [(q, x) for q, x in self.item_requests() if q.kind == "review" and (x.lifecycle == "pending") == pending]
        if not asked:
            return None
        asks = [("reviewer", forms.review_prompt(pj, x), f"review {pj.name(x)}") for _, x in asked]
        self.caller.ahead(asks)
        reviews = []
        for (q, x), (role, prompt, what) in zip(asked, asks):
            tier = pj.ns["tier"](x.id)
            r, calls = self.caller.ask_until(role, prompt, what, lambda text: forms.read_review(text, x, tier))
            reviews.append({"target": pj.name(x), "answers": [q.id], "calls": calls} | self.who("reviewer") | r)
        out = pj.do({"t": "pass", "reviews": reviews})
        no = [r["target"] for r in reviews if not r["agrees"]]
        gaps = [r["target"] for r in reviews if r["gap"]]
        return (f"{len(reviews)} review(s) of {'pending' if pending else 'current'} revisions: {len(no)} dissent {' '.join(no)}, "
                f"{len(gaps)} gap {' '.join(gaps)}; promoted {len(out['promoted'])}")

    # -- derivations and repairs the specification asks for
    def rank(self, tier):
        return self.cfg["order"].index(tier)

    def due(self):
        "The generations the open requests call for: (key, task, tier, roots, request IDs)."
        pj, ns = self.pj, self.pj.ns
        g, out, together = ns["live_graph"](), [], {}
        for q, x in self.item_requests():
            t, kids = pj.name(x), ns["children"](x, ns["live_graph"]())
            if q.kind == "derive":
                out.append((f"derive {t} {q.detail}", "derive", q.detail, [t], [q.id]))
            elif q.kind == "realization" and isinstance(q.detail, str):
                tiers = sorted({ns["tier"](k.id) for k in kids}, key=self.rank)
                if tiers:
                    out.append((f"gap {t} {q.detail}", "derive", tiers[0], [t], [q.id]))
            elif q.kind == "realization":
                kinds = q.detail.detail[1]
                if any(s.lifecycle == "pending" and x.id in ns["revision_view"](s).derives_from and ns["revision_view"](s).kind in kinds
                       for s in ns["active"]()):
                    continue                     # a child waits for its review or its accept
                tier = self.kind_tier[sorted(kinds)[0]]
                if set(self.cfg.get("together", [])) & kinds:
                    together.setdefault((tier, tuple(sorted(kinds))), []).append((t, q.id))
                    continue
                roots = [t] + self.companions(x.id, kinds, g)
                if self.possible(roots, kinds, g):
                    out.append((f"realize {t} {' '.join(sorted(kinds))}", "derive", tier, roots, [q.id]))
            elif q.kind == "repair":
                task = "round" if q.detail == "reviewed alternative" else "repair"
                out.append((f"repair {t} {pj.detail(q.detail)}", task, ns["tier"](x.id), [t], [q.id]))
        for (tier, kinds), rows in together.items():
            out.append((f"realize together {' '.join(kinds)} {' '.join(t for t, _ in rows)}", "derive", tier,
                        [t for t, _ in rows], [i for _, i in rows]))
        out.sort(key=lambda w: (self.rank(w[2]), w[3], w[0]))
        # One child can meet the requests of two parents that both appear in its task: the second waits for what the first writes.
        kept = []
        for w in out:
            if not (w[0].startswith("realize ") and any(k[0].startswith("realize ") and k[2] == w[2] and k[3][0] in w[3] and w[3][0] in k[3]
                                                        and k[0].split(" ", 2)[2] == w[0].split(" ", 2)[2] for k in kept)):
                kept.append(w)
        return kept

    def companions(self, id, kinds, g):
        """Items the kinds asked for may or must also name as parents: those within two derivation steps of the root and, for a
        parent the kind cannot do without, else every live item that could be it. A task that needs one more item than its
        pack shows takes it among its governing items (M2 Generation)."""
        ns = self.pj.ns
        allowed, needed = set(), []
        for k in kinds:
            groups, more = self.pj.fx.PARENTS[k]
            allowed |= set(more).union(*(s for _, _, s in groups))
            needed += [s for lo, _, s in groups if lo]
        near, edge = {id}, {id}
        for _ in range(2):
            edge = {j for k in edge for j in set(g[k].derives_from) & g.keys() | {c.id for c in ns["children"](g[k], g)}} - near
            near |= edge
        out = {k for k in near if g[k].kind in allowed - {g[id].kind}}
        for group in needed:
            if not any(g[k].kind in group for k in out | {id}):
                out |= {k for k in g if g[k].kind in group}
        return [f"{k}@{ns['current'](k).revision}" for k in sorted(out - {id})]

    def possible(self, roots, kinds, g):
        "Whether an item of one of the kinds can have all its parents among the roots. Else it waits for the build order."
        have = {g[r.split("@")[0]].kind for r in roots}
        return any(all(have & s for lo, _, s in self.pj.fx.PARENTS[k][0] if lo) for k in kinds)

    def tried(self, key):
        return [ev for ev in self.pj.events if ev.get("for") == key]

    def generate(self, key, task, tier, roots, answers, brief=None):
        "One generation, with what earlier attempts and rejections said. After three attempts the matter goes to a human."
        pj, before = self.pj, self.tried(key)
        if len(before) >= TRIES:
            return self.report(key, f"{TRIES} attempts did not settle: {key}", [r.split("@")[0] for r in roots])
        notes = [brief] if brief else []
        notes += [f"An earlier attempt was not admitted: {ev['drafts'][0].get('reason')}" for ev in before[-1:]
                  if ev.get("drafts") and not ev["drafts"][0]["ok"]]
        notes += self.rejections(roots)
        out = pj.do({"t": "generate", "for": key, "task": task, "tier": tier, "roots": roots, "answers": answers,
                     "brief": " ".join(notes) or None})
        return pj.notes[-1].split(": ", 1)[1] if out["ok"] else f"{task} {tier} from {roots[0] if roots else 'the seed'} failed: {(out['reason'] or 'not admitted')[:300]}"

    def report(self, key, reason, refs):
        "A problem report for a human, once per matter."
        if any(ev["t"] == "pass" and ev.get("for") == key for ev in self.pj.events):
            return None
        self.pj.do({"t": "pass", "for": key, "reports": [{"reason": reason, "refs": refs}]})
        return f"reported to a human: {reason}"

    def rejections(self, roots):
        "What a human said when they rejected a child of these roots and named one of them to revisit."
        ns, ids = self.pj.ns, {r.split("@")[0] for r in roots}
        return [f"A human rejected {self.pj.name(t)} (\"{ns['revision_view'](t).text}\"): {d.reason}" for d in ns["history"]("decisions")
                if d.action == "reject" and ids & set(d.redirect or []) for t in d.targets
                if ids & set(ns["revision_view"](t).derives_from) and not ns["current"](t.id)]

    def ahead(self, rows):
        "Put the questions of several generations in parallel. Their packs hold live items alone, so one does not wait for another."
        pj, ns, asks = self.pj, self.pj.ns, []
        for key, task, tier, roots, answers, brief in rows:
            if len(rows) < 2 or self.tried(key) or task != "derive":
                continue
            g, a, refs = ns["live_graph"](), ns["accepted"](), [ns["ref"](pj.state(t)) for t in roots]
            p = ns["pack_for"](task, tier, refs, ns["generation_basis"](task, tier, refs, g, a), g, a)
            qs = [q for q in ns["outstanding"]() if q.id in answers]
            seed = ns["lines"]()[0].seed if tier == "intent" else None
            full = " ".join(([brief] if brief else []) + self.rejections(roots)) or None
            prompt, _ = self.draft_question(task, tier, refs, p, seed, [], qs, full)
            asks.append(("author", prompt, f"{task} {tier} {' '.join(roots)}"))
        self.caller.ahead(asks)

    def derive(self):
        rows = [w for w in self.due() if len(self.tried(w[0])) <= TRIES]
        if not rows:
            return None
        first = [w + (None,) for w in rows if w[2] == rows[0][2]]
        self.ahead(first)
        return self.all_of(first)

    def all_of(self, rows):
        """Several generations, one after another. Their outputs are pending until all are written, so the first generation of a
        tier holds everything its parents call for, and none of it takes force under the accept of a sibling."""
        return "; ".join(filter(None, [self.generate(*w) for w in rows])) or None

    # -- what a top-down build derives although no request asks for it
    def build_order(self):
        ns, pj = self.pj.ns, self.pj
        live = ns["live_graph"]()
        if any(s.lifecycle == "pending" for s in ns["active"]()):
            return None
        if not live and not self.tried("seed"):
            return self.generate("seed", "agent", "intent", [], [], self.cfg.get("intent_brief"))
        for n, step in enumerate(self.cfg.get("build", [])):
            kinds = set(step["kinds"])
            of = lambda ks: [f"{k}@{ns['current'](k).revision}" for k in sorted(live) if live[k].kind in ks]
            if "all" in step:
                roots = of(step["all"])
                made = any(c.kind in kinds for r in roots for c in ns["children"](live[r.split("@")[0]], live))
                rows = [(f"step {n}", roots)] if roots and not made else []
            else:
                rows = [(f"step {n} {t.split('@')[0]}", [t] + self.companions(t.split("@")[0], kinds, live)) for t in of([step["each"]])
                        if not any(c.kind in kinds for c in ns["children"](live[t.split("@")[0]], live))]
            brief = f"Derive the items of the kinds {', '.join(step['kinds'])} that the targets call for. {step.get('brief', '')}".strip()
            rows = [(key, "derive", step["tier"], roots, [], brief) for key, roots in rows
                    if not any(ev["drafts"][0]["ok"] and self.took(ev) for ev in self.tried(key) if ev.get("drafts"))]
            self.ahead(rows)
            did = self.all_of(rows)
            if did:
                return did
        return None

    def took(self, ev):
        "A step is done once its answer was admitted, also where a human then rejected what it wrote: the request that follows asks again."
        return True

    # -- code
    def owed_code(self):
        return [(q, x) for q, x in self.item_requests() if x.lifecycle == "current" and q.kind in ("evidence", "code")]

    def deliver(self):
        "One delivery for all evidence and code that is owed: a handoff, declarations, tests, code, runs and a submission."
        if not self.cfg.get("deliver", True):
            return None
        pj, ns = self.pj, self.pj.ns
        owed = self.owed_code()
        if not owed or any(q.kind == "realization" for q, _ in self.item_requests()):
            return None
        g = ns["live_graph"]()
        lost = [n for n in ("Cargo.toml", "src/lib.rs") if len(ns["owners"](n, g)) != 1]
        if lost:
            return self.report("root files", f"no single component owns {' and '.join(lost)}, so no code can be delivered", [])
        ids = sorted({x.id for _, x in owed})
        key = "deliver " + " ".join(f"{k}@{ns['current'](k).revision}" for k in ids) + " on " + str(len([w for w in pj.e.work if w._name == "submission" and w.verdict == "accept"]))
        fails = [ev for ev in pj.events if ev["t"] in ("submit", "note") and ev.get("for") == key]
        if len(fails) >= TRIES:
            return self.report(key, f"{TRIES} deliveries failed for {' '.join(ids)}", ids)
        from delivery import Delivery
        return Delivery(self, key, self.governing(ids, g), ids, fails).run()

    def governing(self, ids, g):
        """The governing items: the stories first, then what is owed, the contexts of the domain components and the owners of the
        crate's root files, so that the write scope reaches every file the work touches."""
        ns = self.pj.ns
        up = ns["closure"](set(ids), lambda k: set(g[k].derives_from) & g.keys())
        stories = [k for k in sorted(up) if g[k].kind == "story"]
        contexts = [k for k in sorted(g) if g[k].kind == "bounded_context" and any(ns["hosts"](c, k, g) for c in g.values())]
        roots = [c.id for n in ("Cargo.toml", "src/lib.rs", "src/main.rs") for c in ns["owners"](n, g)]
        out = list(dict.fromkeys(stories + ids + contexts + roots))
        return [f"{k}@{ns['current'](k).revision}" for k in out]


def scratch(root, work):
    d = pathlib.Path(root) / ".run" / "work" / work
    shutil.rmtree(d, ignore_errors=True)
    return d
