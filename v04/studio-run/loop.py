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
ROOT_FILES = ("Cargo.toml", "src/lib.rs")     # a run whose application is a command adds `src/main.rs` in its configuration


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

        if task == "derive" and (said := self.cfg.get("briefs", {}).get(tier)):     # what the project's layout asks of a tier
            brief = f"{brief or ''} {said}".strip()
        cap = self.cfg.get("caps", {}).get(tier)
        if cap and task == "derive":
            held = sum(ns_tier == tier for ns_tier in map(pj.ns["tier"], pj.ns["live_graph"]()))
            brief = f"{brief or ''} This tier may hold at most {cap} items in this run and holds {held}. Add no more than the task needs.".strip()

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
                                        lambda text: forms.read_review(text, x, tier, forms.lower_tiers(pj, x)))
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
            r, calls = self.caller.ask_until(role, prompt, what, lambda text: forms.read_review(text, x, tier, forms.lower_tiers(pj, x)))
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
        g, out, together, parked = ns["live_graph"](), [], {}, self.parked()
        for q, x in self.item_requests():
            if x.id in parked:
                continue
            t, kids = pj.name(x), ns["children"](x, ns["live_graph"]())
            if q.kind == "derive":
                out.append((f"derive {t} {q.detail}", "derive", q.detail, [t], [q.id]))
            elif q.kind == "realization" and isinstance(q.detail, str):
                tier = self.gap_tier(t, ns["review_at"](q.detail).gap) or min((ns["tier"](k.id) for k in kids), key=self.rank, default=None)
                if tier:
                    out.append((f"gap {t} {q.detail}", "derive", tier, [t], [q.id]))
            elif q.kind == "realization":
                kinds = q.detail.detail[1]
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
        return self.apart(kept, g)

    def apart(self, rows, g):
        """The generations that can go together. One that would write an item which an earlier one writes waits for the next turn,
        so an item never has two pending revisions of the same batch. A derivation goes before a repair of the same item,
        because it may put the fault right. Nothing is derived from an item that another generation is about to write: what it
        gave would rest on a superseded source, and each such item would need an accept of its own."""
        ns = self.pj.ns
        def writes(w):
            x = self.pj.state(w[3][0])
            if w[0].startswith("derive "):
                return {c.id for c in ns["children"](x, g) if ns["tier"](c.id) == w[2]}
            return {x.id} if w[1] != "derive" else set()
        rows = [(w, writes(w)) for w in sorted(rows, key=lambda w: (self.rank(w[2]), w[1] != "derive"))]
        taken, out = set(), []
        for w, mine in rows:
            above = {r.split("@")[0] for r in w[3]}
            theirs = set().union(*(t for other, t in rows if other is not w))
            if not mine & taken and not above & theirs:
                out.append(w)
            taken |= mine
        return out

    def parked(self):
        """The items outside the slice: nothing is derived from them in this run. The human states the reason in the item, and the
        canon owes them nothing (`unrealized`). On a text without that rule the operator's `note` events name them, and their
        coverage findings stay open."""
        ns, out = self.pj.ns, set()
        if "unrealized" in ns:
            return ns["unrealized"](ns["live_graph"]())
        for ev in self.pj.events:
            out = (out | set(ev.get("park", []))) - set(ev.get("unpark", []))
        return out

    def gap_tier(self, target, gap):
        "The tier the reviewer named with a gap. The canon's review has no field for it, so it stands in the event alone."
        for ev in reversed(self.pj.events):
            for r in ev.get("reviews", []) + ev.get("rounds", []):
                if r.get("gap") == gap and r.get("target", target) == target:
                    return r.get("gap_tier")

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
        return [f"{k}@{ns['current'](k).revision}" for k in sorted(out - {id} - self.parked())]

    def possible(self, roots, kinds, g):
        "Whether an item of one of the kinds can have all its parents among the roots. Else it waits for the build order."
        have = {g[r.split("@")[0]].kind for r in roots}
        return any(all(have & s for lo, _, s in self.pj.fx.PARENTS[k][0] if lo) for k in kinds)

    def tried(self, key):
        return [ev for ev in self.pj.events if ev.get("for") == key]

    def stands(self, n):
        "Whether event `n` is a generation of which something is left: a human or a later revision may have retired all it wrote."
        made = [t for c in self.pj.e.log[slice(*self.pj.spans[n + 1])] for u in c.generations if u.outcome == "ok" for t in u.outputs]
        return any(self.pj.ns["state"](t).lifecycle != "retired" for t in made)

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
        step = self.next_step()                 # a tier is built whole before the next one, which may depend on it
        if step and self.rank(step[0]) < self.rank(rows[0][2]):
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
        step = self.next_step()
        if not step:
            return None
        tier, rows = step
        self.ahead(rows)
        return self.all_of(rows)

    def next_step(self):
        "The tier and the generations of the first step of the build order that has something to do, if any."
        ns, pj = self.pj.ns, self.pj
        live, parked = ns["live_graph"](), self.parked()
        if any(s.lifecycle == "pending" for s in ns["active"]()):
            return None
        if not live and not self.tried("seed"):
            return "intent", [("seed", "agent", "intent", [], [], self.cfg.get("intent_brief"))]
        for step in self.cfg.get("build", []):
            kinds, name, new = set(step["kinds"]), f"step {step['tier']} {' '.join(step['kinds'])}", []
            of = lambda ks: [f"{k}@{ns['current'](k).revision}" for k in sorted(live) if live[k].kind in ks and k not in parked]
            if "all" in step:                   # once for all roots, and again when roots arrive that no earlier attempt had
                name += " from all " + " ".join(step["all"])
                had = {r.split("@")[0] for n, ev in enumerate(pj.events) if (ev.get("for") or "").startswith(name) and self.stands(n) for r in ev["roots"]}
                roots = of(step["all"])
                new = [r for r in roots if r.split("@")[0] not in had]
                rows = [(f"{name}: {' '.join(new)}", new + [r for r in roots if r not in new])] if new else []
                new = new if had else []
            else:
                rows = [(f"{name} from {t.split('@')[0]}", [t] + self.companions(t.split("@")[0], kinds, live)) for t in of([step["each"]])
                        if not any(c.kind in kinds for c in ns["children"](live[t.split("@")[0]], live))]
            brief = f"Derive the items of the kinds {', '.join(step['kinds'])} that the targets call for. {step.get('brief', '')}".strip()
            if new:
                brief += (f" {' '.join(new)} came after the others. Return an existing item with it among the parents where that item now serves it "
                          "too, and add an item only where none does.")
            rows = [(key, "derive", step["tier"], roots, [], brief) for key, roots in rows
                    if not any(ev.get("for") == key and self.stands(n) for n, ev in enumerate(pj.events))]
            rows = [w for w in rows if len(self.tried(w[0])) <= TRIES]
            if rows:
                return step["tier"], rows
        return None

    # -- code
    def owed_code(self):
        return [(q, x) for q, x in self.item_requests() if x.lifecycle == "current" and q.kind in ("evidence", "code")]

    def deliver(self):
        """One delivery: a handoff, declarations, tests, code, runs and a submission. It serves all evidence and code that is owed,
        or with `"deliver": "story"` one story after another and then the rest."""
        if not self.cfg.get("deliver", True):
            return None
        pj, ns = self.pj, self.pj.ns
        owed = self.owed_code()
        if not owed:
            return None
        g = ns["live_graph"]()
        lost = [n for n in self.cfg.get("root_files", ROOT_FILES) if len(ns["owners"](n, g)) != 1]
        if lost:
            return self.report("root files", f"no single component owns {' and '.join(lost)}, so no code can be delivered", [])
        ids, roots = sorted({x.id for _, x in owed}), None
        reworded = self.reworded(g)
        if self.cfg.get("renew") and not reworded and (said := self.renew(ids)):
            return said
        if self.cfg.get("deliver") == "story":
            below = lambda s: {s, *ns["closure"]({s}, lambda k: {c.id for c in ns["children"](g[k], g) if ns["tier"](c.id) != "system"})} & set(ids)
            own = {s: below(s) for s in sorted(g) if g[s].kind == "story" and below(s)}
            first = [s for s in own if own[s] & reworded] or [s for s in own if not reworded]
            if first:
                ids, roots = sorted(own[first[0]]), first[:1]
            elif reworded & set(ids):
                ids = sorted(reworded & set(ids))
        key = "deliver " + " ".join(f"{k}@{ns['current'](k).revision}" for k in ids) + " on " + str(len([w for w in pj.e.work if w._name == "submission" and w.verdict == "accept"]))
        fails = [ev for ev in pj.events if ev["t"] in ("submit", "note") and ev.get("for") == key]
        if len(fails) >= TRIES:
            return self.report(key, f"{TRIES} deliveries failed for {' '.join(ids)}", ids)
        governing = self.governing(ids, g, roots)
        if unseen := self.unseen(governing, g):
            return self.report(f"provenance {' '.join(unseen)}", f"no item in the handoff's pack names {' and '.join(unseen)} in its provenance, so nobody "
                               "who writes the code or the tests would read it", [r.split("@")[0] for r in governing[:1]])
        from delivery import Delivery
        return Delivery(self, key, governing, ids, fails).run()

    def unseen(self, governing, g):
        """The files given with the seed that a handoff over these items would not show. An agent reads provenance in place from the
        items of its pack alone (canon, I1 "Context boundary"), so a note that no item carries is lost on the way down."""
        pj, ns = self.pj, self.pj.ns
        if not self.cfg.get("seed_paths"):
            return []
        a, refs = ns["accepted"](), [ns["ref"](pj.state(t)) for t in governing]
        p = ns["pack_for"]("handoff", "system", refs, ns["generation_basis"]("handoff", "system", refs, g, a), g, a)
        shown = {q for t in forms.refs_of(p) for q in pj.item_of(t).provenance or []}
        return [q for q in self.cfg["seed_paths"] if q not in shown]

    def reworded(self, g):
        """The statements with a new revision since a submission last answered for them. Their tests were written for the old wording.
        The canon takes such a test as evidence for the new wording when it passes, so the driver has to see to it that
        the statement is delivered before its test runs again."""
        ns = self.pj.ns
        answered = lambda w: w.criteria if "kept" in ns else {k for x in w.tests for k in ns["tags"](x, "ears")}
        had = {(t.id, t.revision) for w in self.pj.e.work if w._name == "submission" and w.verdict == "accept" and w.basis
               for t in w.basis.items if t.id in answered(w)}
        return {k for t in ns["accepted"]().tests for k in ns["tags"](t, "ears") if k in g and (k, ns["current"](k).revision) not in had}

    def renew(self, ids):
        """Evidence that ended although the statements it stood for kept their wording: the accepted tests run again in one direct
        submission, without a model."""
        import crate
        pj, ns = self.pj, self.pj.ns
        tested = {k for t in ns["accepted"]().tests for k in ns["tags"](t, "ears")}
        again = [k for k in ids if k in tested]
        if not again:
            return None
        work = pj.dir / "work" / "renew"
        crate.copy_tree(pj.root, work)
        who, scan = (lambda k: [self.cfg["roles"][k]["model"], self.cfg["roles"][k]["family"]]), crate.report(work, pj.dir / "target")
        ev = {"t": "submit", "under": None, "by": who("developer"), "tester": who("tester"), "planner": who("author"), "declared": None,
              "for": "renew " + " ".join(again), "log": [], "calls": [], "scan": {k: scan[k] for k in ("files", "tests", "extracted", "plans", "results", "ci_evidence")}}
        if pj.judge(ev)[0].verdict != "accept":
            return None
        out = pj.do(ev | {"answers": pj.answers_for(ev)})
        return f"submission {out['work']}: {out['verdict']}, the evidence of {len(again)} statement(s) renewed without a model"

    def governing(self, ids, g, story=None):
        """The governing items: the stories first, then what is owed, the contexts of the domain components and the owners of the
        crate's root files, so that the write scope reaches every file the work touches. The items that the accepted tests of
        those files name join them: a submission that changes such a file answers for them too (canon, I8 `impact`), and the
        handoff would not hold them otherwise. A trial text whose submissions run the tests of other items again without
        governing them (`kept`) needs none of that: there the story governs alone, with the owners of the root files."""
        ns = self.pj.ns
        up = ns["closure"](set(ids), lambda k: set(g[k].derives_from) & g.keys())
        stories = [k for k in sorted(up) if g[k].kind == "story"]
        contexts = [k for k in sorted(g) if g[k].kind == "bounded_context" and any(ns["hosts"](c, k, g) for c in g.values())]
        roots = [c.id for n in (*ROOT_FILES, "src/main.rs") for c in ns["owners"](n, g)]
        a, out = ns["accepted"](), list(dict.fromkeys(stories + ids + contexts + roots))
        if "kept" in ns:
            out = story or ids
            scope = ns["scope_paths"](ns["generation_basis"]("handoff", None, [ns["ref"](ns["current"](k)) for k in out], g, a))
            out = out + [k for k in dict.fromkeys(roots) if k not in out and any(k in [c.id for c in ns["owners"](n, g)] and not ns["inside"](n, scope) for n in ROOT_FILES)]
            return [f"{k}@{ns['current'](k).revision}" for k in out]
        while True:
            scope = ns["scope_paths"](ns["generation_basis"]("handoff", None, [ns["ref"](ns["current"](k)) for k in out], g, a))
            more = sorted({k for t in a.tests if any(ns["inside"](p, scope) for p in [t.artifact, *t.exercises]) for k in ns["tags"](t, "ears")
                           if k in g} - set(out))
            if not more:
                return [f"{k}@{ns['current'](k).revision}" for k in out]
            out += more


def scratch(root, work):
    d = pathlib.Path(root) / ".run" / "work" / work
    shutil.rmtree(d, ignore_errors=True)
    return d
