#!/usr/bin/env python3
"""Runnable cases for the v04 engine pseudo-code (D48).

Usage: python3 v04/archive/2026-12-17-d48-fixtures.py v04/vibeloom-implementation.md

The script executes every ```pseudo block of the implementation file as it is
written, on a small in-memory store. It builds the record constructors from
the ```text shapes of I3 and supplies only the I5 primitives that the cases
reach, so a case that strays outside them fails loudly. `reconcile_pass` is
replaced by a stub: a case promotes a revision itself.

This is a harness, not the engine. It covers admission, packs, recorded
inputs and inherited approval (I6 `slice` and `pack_for`, I8 `generate` and
`admissible`, I9 `lineage`, `import_ready` and `cascade`). A `case_` asserts
what the canon should do. A `known_` asserts a defect that is listed for the
build, so that closing it shows up here.
"""
import re
import sys

# ---------------------------------------------------------------- records

class Rec:
    _name = "rec"
    _spec = ()

    def __init__(self, *args, **kw):
        spec = self._spec
        if len(args) > len(spec):
            raise TypeError(f"{self._name}: {len(args)} arguments for {len(spec)} fields")
        for (field, default), value in zip(spec, args):
            setattr(self, field, value)
        for field, default in spec[len(args):]:
            if field in kw:
                setattr(self, field, kw.pop(field))
            else:
                setattr(self, field, default() if callable(default) else default)
        if kw:
            raise TypeError(f"{self._name}: unknown fields {sorted(kw)}")

    def _key(self):
        return tuple(_freeze(getattr(self, f)) for f, _ in self._spec)

    def __eq__(self, other):
        return type(self) is type(other) and self._key() == other._key()

    def __hash__(self):
        return hash((self._name, self._key()))

    def __lt__(self, other):
        return self._key() < other._key()

    def __repr__(self):
        body = ",".join(f"{f}={getattr(self, f)!r}" for f, _ in self._spec[:3])
        return f"{self._name}({body})"


def _freeze(v):
    if isinstance(v, (list, tuple)):
        return tuple(_freeze(x) for x in v)
    if isinstance(v, (set, frozenset)):
        return tuple(sorted(_freeze(x) for x in v))
    if isinstance(v, dict):
        return tuple(sorted((k, _freeze(x)) for k, x in v.items()))
    if isinstance(v, Rec):
        return (v._name,) + v._key()
    if v is None:
        return ("", )
    return v


def _split(body):
    parts, depth, cur = [], 0, ""
    for ch in body:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        parts.append(cur)
    return [p.strip() for p in parts]


def _shapes(text, out):
    """Parse `name(field, field[]?, field?: type(...), field=default)` shapes."""
    i = 0
    while True:
        m = re.compile(r"(\w+)\(").search(text, i)
        if not m:
            return
        depth, j = 1, m.end()
        while depth:
            depth += {"(": 1, ")": -1}.get(text[j], 0)
            j += 1
        name, body = m.group(1), text[m.end():j - 1]
        spec = []
        for arg in _split(body):
            fm = re.match(r"(\w+)(\[\])?(\?)?", arg)
            field, is_list, optional = fm.group(1), fm.group(2), fm.group(3)
            rest = arg[fm.end():].strip()
            default = (lambda: []) if is_list else None
            eq = re.search(r"=\s*([^()]+)$", rest)
            if eq:
                value = eval(eq.group(1))
                default = (lambda v=value: list(v)) if isinstance(value, list) else value
            if rest.startswith(":"):
                _shapes(rest[1:], out)
            spec.append((field, default))
        out.setdefault(name, type(name, (Rec,), {"_name": name, "_spec": tuple(spec)}))
        i = j


class View:
    """An item joined with its state."""

    def __init__(self, item, state):
        object.__setattr__(self, "_item", item)
        object.__setattr__(self, "_state", state)

    def __getattr__(self, name):
        item = object.__getattribute__(self, "_item")
        if any(name == f for f, _ in item._spec):
            return getattr(item, name)
        return getattr(object.__getattribute__(self, "_state"), name)

    def __eq__(self, other):
        return (self.id, self.revision) == (other.id, other.revision)

    def __hash__(self):
        return hash((self.id, self.revision))


# ----------------------------------------------------------------- engine

class Engine:
    def __init__(self, path):
        source = open(path, encoding="utf-8").read()
        ns = self.ns = {}
        for block in re.findall(r"```text\n(.*?)```", source, re.S):
            _shapes(re.sub(r"\s+", " ", block), ns)
        self.store = {}       # (id, revision) -> (item, state)
        self.log = []         # change lines
        self.code = ns["code_snapshot"]()
        self.drafts = []      # scripted draft results, first in first out
        self.packs = []       # packs handed to `draft`
        self.promotions = {}  # tier -> count
        self.counter = 0
        ns.update(self.primitives())
        ns["config"] = ns["config"]("0.4.0")
        for block in re.findall(r"```pseudo\n(.*?)```", source, re.S):
            exec(compile(block, path, "exec"), ns)
        ns["reconcile_pass"] = lambda c, ids, allow_promotion: None  # out of scope here

    # -- I5 primitives the cases reach
    def primitives(self):
        ns, e = self.ns, self

        def closure(ids, edges):
            seen, todo = set(), list(ids)
            while todo:
                k = todo.pop()
                if k not in seen:
                    seen.add(k)
                    todo.extend(edges(k) or [])
            return seen

        def ref(x):
            return ns["item_rev"](x.id, x.revision)

        def state(x):
            return e.store[(x.id, x.revision)][1]

        def revision_view(x):
            return View(*e.store[(x.id, x.revision)])

        def lookup(t):
            pair = e.store.get((t.id, t.revision))
            return pair[1] if pair else None

        def states():
            return [s for _, s in e.store.values()]

        def active():
            return [s for s in states() if s.lifecycle in ("current", "pending")]

        def current(id):
            return next((s for s in states() if s.id == id and s.lifecycle == "current"), None)

        def pending(id):
            return [s for s in states() if s.id == id and s.lifecycle == "pending"]

        def live_graph(x=None):
            g = {s.id: revision_view(s) for s in states() if s.lifecycle == "current"}
            if x is not None:
                g[x.id] = revision_view(x)
            return {k: v for k, v in g.items() if not v.removed}

        def create(i, origin, author, sources, imported):
            revision = 1 + max([r for (k, r) in e.store if k == i.id], default=0)
            base = current(i.id).revision if current(i.id) else None
            first = e.promotions.get(ns["tier"](i.id), 0) == 0
            s = ns["item_state"](i.id, revision, "digest", "pending", base, origin, sources,
                                 first, "unverified", 0, None, author, None, imported)
            e.store[(i.id, revision)] = (i, s)
            return s

        def open_change(**kw):
            e.counter += 1
            c = ns["change"](f"CHG-{e.counter:03d}", "0.4.0", "2026-12-17T00:00:00Z", **kw)
            e.log.append(c)
            return c

        def draft(task, tier, roots, p, seed, paths):
            e.packs.append(p)
            return e.drafts.pop(0)

        def container_layer(i, g):
            if i.kind == "container":
                return i.container_layer
            parents = [g[k] for k in i.derives_from if k in g and g[k].kind == "container"]
            return parents[0].container_layer if i.kind == "component" and len(parents) == 1 else None

        def key(r):
            for c in e.log:
                for n, v in enumerate(c.reviews):
                    if v is r:
                        return f"{c.id}/reviews/{n}"

        def paths_for(a, ids, g):
            owned = [p for k in ids if k in g for p in (g[k].owns or [])]
            return ({d.artifact for d in a.declared if set(d.realizes) & set(ids)}
                    | {v.ref for v in a.artifacts if inside(v.ref, owned)})

        def inside(p, paths):
            return any(p == q or p.startswith(q.rstrip("/") + "/") for q in paths)

        def fields(i):
            return {f: getattr(i, f) for f, _ in ns["item"]._spec if f not in ("title", "text", "aliases")}

        def generation_of(x):
            found = [u for c in e.log for u in c.generations if ref(x) in u.outputs]
            return found[0] if len(found) == 1 else None

        def require(p):
            if not p:
                raise AssertionError("require failed")

        def history(field):
            return [v for c in e.log for v in getattr(c, field)]

        return dict(
            closure=closure, ref=ref, state=state, revision_view=revision_view, lookup=lookup,
            active=active, current=current, pending=pending, live_graph=live_graph,
            create=create, open_change=open_change, draft=draft, container_layer=container_layer, key=key,
            paths_for=paths_for, inside=inside, fields=fields, generation_of=generation_of,
            require=require, history=history,
            lines=lambda: e.log,
            accepted=lambda: e.code,
            records=lambda: [],
            record_ids=lambda ids: [],
            links=lambda a: [],
            fingerprints=lambda a, paths: sorted(paths),
            prefix=lambda id: id.split("-")[0],
            unique=lambda xs: len(xs) == len({_freeze(x) for x in xs}),
            nonblank=lambda v: isinstance(v, str) and bool(v.strip()),
            known=lambda a: a is not None and bool(a.model) and bool(a.family),
            system_subject=lambda i: i.text.lower().startswith("the system shall"),
            decision_for=lambda x: next((d for d in history("decisions") if d.id == x.approved_by), None),
            fresh_work_id=lambda: "W-1",
            append_work=lambda w: None,
            work=lambda: {},
        )

    # -- helpers for building a project
    def add(self, id, kind, parents=(), text="", approved_by="DEC-001", **kw):
        """Make an item current: revision 1, or a new revision with changed meaning."""
        ns = self.ns
        old = ns["current"](id)
        item = ns["item"](id, [], kind, None, text or f"{kind} {id}", list(parents), **kw)
        revision = old.revision + 1 if old else 1
        if old:
            old.lifecycle = "superseded"
        s = ns["item_state"](id, revision, "digest", "current", old.revision if old else None,
                             "human", [], False, "ok", 0, None, None, approved_by, None)
        self.store[(id, revision)] = (item, s)
        tier = ns["tier"](id)
        self.promotions[tier] = self.promotions.get(tier, 0) + 1
        return ns["item_rev"](id, revision)

    def change(self, id, text, editorial=False, **kw):
        """Promote a new revision of a live item. `editorial` records the confirming review."""
        ns = self.ns
        old = View(*self.store[(id, ns["current"](id).revision)])
        merged = {f: getattr(old, f) for f, _ in ns["item"]._spec
                  if f not in ("id", "aliases", "kind", "title", "text", "derives_from")}
        merged.update(kw)
        parents = merged.pop("parents", old.derives_from)
        t = self.add(id, old.kind, parents, text, old.approved_by, **merged)
        if editorial:
            c = ns["open_change"](entry_tier=ns["tier"](id))
            c.reviews.append(ns["review"](t, ns["snapshot"](), "m", "f", True, True))
            c.promoted.append(t)
        return t

    def item(self, id, kind, parents=(), text="", **kw):
        return self.ns["item"](id, [], kind, None, text or f"{kind} {id}", list(parents), **kw)

    def result(self, items, reason=None, evidence=None, summary=None):
        return self.ns["draft_result"](True, "astra", "gpt", items, evidence or {}, reason, summary)

    def promote(self, t):
        """Make a pending revision current, as a pass does once it is approved."""
        ns = self.ns
        old = ns["current"](t.id)
        if old:
            old.lifecycle = "superseded"
        ns["state"](t).lifecycle = "current"
        ns["open_change"]().promoted.append(t)

    def generate(self, task, tier, roots, items, **kw):
        self.drafts.append(self.result(items, **kw))
        u = self.ns["generate"](task, tier, roots, paths=["src"] if task == "import" else [])
        return u, self.packs[-1]


# ------------------------------------------------------------------ cases

def project(path):
    """A small product: two capabilities, one requirement chain, a two-component design."""
    e = Engine(path)
    e.ns["open_change"](seed=e.ns["seed"]("a CRM", []))
    e.add("INT-001", "capability")
    e.add("INT-002", "capability")
    e.add("INT-003", "constraint", constraint_type="limit")
    e.add("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts.")
    e.add("PRD-002", "functional_requirement", ["INT-002"], "The system shall export contacts.")
    e.add("USM-001", "epic", ["PRD-001"])
    e.add("USM-002", "story", ["USM-001"])
    e.add("DOM-001", "term", ["USM-002"])
    e.add("UX-001", "screen", ["USM-002"])
    e.add("SYS-001", "container", ["PRD-001"], container_layer="application")
    e.add("SYS-002", "component", ["SYS-001", "PRD-001"], owns=["src/a"], depends_on=["SYS-004"])
    e.add("SYS-003", "interface", ["SYS-002"])
    e.add("SYS-004", "component", ["SYS-001", "UX-001"], owns=["src/b"], depends_on=[])
    return e


def ids(refs):
    return sorted(t.id for t in refs)


def case_pack_signature_of_common_item(e):
    "Closed 1: a declaration that realizes an item held in `common` stays in the pack."
    sig = e.ns["sig"]("a::api", "src/a/api.rs", "pub fn api()", ["SYS-003"])
    e.code.declared.append(sig)
    u, p = e.generate("agent", "system", [e.ns["item_rev"]("SYS-002", 1)], [], reason="none")
    assert "SYS-003" in ids(p.common) and "SYS-003" not in ids(p.near)
    assert sig in p.signatures


def case_pack_intent_parent_in_common(e):
    "Closed 2: at the intent tier a parent is in `common`, and `near` is empty."
    e.add("INT-004", "scenario", ["INT-001"])
    u, p = e.generate("agent", "intent", [e.ns["item_rev"]("INT-004", 1)], [], reason="none")
    assert "INT-001" in ids(p.common) and p.near == []


def case_pack_handoff_targets(e):
    "Closed 3: a handoff's targets are its roots and their system-design descendants."
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    e.ns["generate"]("handoff", "system", [e.ns["item_rev"]("SYS-002", 1)])
    assert ids(e.packs[-1].targets) == ["SYS-002", "SYS-003"]


def case_pack_handoff_touched_signature(e):
    "Closed 4: a handoff reads the items that touched declarations of a dependency realize."
    sig = e.ns["sig"]("b::screen", "src/b/screen.rs", "pub fn screen()", ["UX-001"])
    e.code.declared.append(sig)
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    e.ns["generate"]("handoff", "system", [e.ns["item_rev"]("SYS-002", 1)])
    p = e.packs[-1]
    assert "UX-001" in ids(p.near) and sig in p.signatures


def derived_scenario(e, parents):
    a = e.ns["item_rev"]("INT-001", 1)
    u, p = e.generate("derive", "intent", [a], [e.item("INT-005", "scenario", parents)])
    assert u.outcome == "ok" and len(u.outputs) == 1, "the derivation is admitted"
    return u, e.ns["state"](u.outputs[0])


def case_pack_only_parent_is_recorded(e):
    "Regression 1: a parent read only from the pack is among the recorded sources."
    u, x = derived_scenario(e, ["INT-001", "INT-002"])
    assert "INT-002" in ids(x.sources)
    assert e.ns["lineage"](x) and e.ns["cascade"](x)


def case_pack_only_parent_change_ends_inherited_approval(e):
    "Regression 1: when that parent changes meaning, the upstream accept stops covering the draft."
    u, x = derived_scenario(e, ["INT-001", "INT-002"])
    e.change("INT-002", "a different capability")
    assert not e.ns["cascade"](x)


def case_pack_only_parent_editorial_change_keeps_approval(e):
    "Regression 1: an editorial revision of that parent keeps the upstream accept."
    u, x = derived_scenario(e, ["INT-001", "INT-002"])
    e.change("INT-002", "capability INT-002.", editorial=True)
    assert e.ns["cascade"](x)


def case_related_item_basis_change_ends_inherited_approval(e):
    "Regression 1: the basis of a pack-only relative counts too."
    f = e.ns["item_rev"]("PRD-002", 1)
    new = e.item("SYS-005", "component", ["SYS-001", "PRD-002"], owns=["src/c"], depends_on=["SYS-004"])
    u, p = e.generate("derive", "system", [f], [new])
    assert u.outcome == "ok", "a new component may join an existing container and depend on a component"
    x = e.ns["state"](u.outputs[0])
    assert e.ns["cascade"](x)
    e.change("UX-001", "a different screen")          # a parent of the dependency SYS-004
    assert not e.ns["cascade"](x)


def case_reparented_draft_needs_direct_accept(e):
    "Regression 2: a rewrite that drops the trigger as a parent does not inherit its approval."
    e.add("INT-005", "scenario", ["INT-001"])
    a = e.ns["item_rev"]("INT-001", 1)
    u, p = e.generate("derive", "intent", [a], [e.item("INT-005", "scenario", ["INT-002"])])
    assert u.outcome == "ok", "the rewrite of an existing child is admitted"
    assert not e.ns["cascade"](e.ns["state"](u.outputs[0]))


def case_every_task_relates_within_its_read_set(e):
    "Regression 3: no task may relate a revision to an item it did not read."
    root = e.ns["item_rev"]("PRD-001", 1)
    stray = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts.",
                   depends_on=["PRD-002"])
    u, p = e.generate("agent", "prd", [root], [stray], reason="tidy")
    assert "PRD-002" not in ids(p.common + p.near + p.targets + u.inputs.items)
    assert u.outcome == "failed"
    ghost = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts.",
                   depends_on=["SYS-999"])
    u, p = e.generate("agent", "prd", [root], [ghost], reason="tidy")
    assert u.outcome == "failed"


def scan(e, n):
    return e.ns["scan"](["src/a.rs"], ["rust"], [], n)


def case_import_may_use_a_parent_it_reads(e):
    "Regression 4: an import may derive a candidate from a live item in its pack."
    cand = e.item("DOM-002", "bounded_context", ["PRD-001"])
    ev = {"DOM-002": e.ns["import_evidence"](0.8, ["src/a.rs"], [])}
    u, p = e.generate("import", None, [e.ns["item_rev"]("PRD-001", 1)], [cand],
                      reason="scan", evidence=ev, summary=scan(e, 1))
    assert u.outcome == "ok"
    term = e.item("DOM-003", "aggregate", ["DOM-001"])
    ev = {"DOM-003": e.ns["import_evidence"](0.8, ["src/a.rs"], [])}
    u, p = e.generate("import", None, [], [term], reason="scan", evidence=ev, summary=scan(e, 1))
    assert "DOM-001" in ids(p.common)
    assert u.outcome == "ok", "a parent held in `common` is eligible"
    assert "DOM-001" in ids(e.ns["state"](u.outputs[0]).sources)


def case_import_orders_parents_first(e):
    "Regression 4: an import's earlier candidates are eligible parents, later ones are not."
    cap = e.item("INT-006", "capability")
    req = e.item("PRD-003", "functional_requirement", ["INT-006"], "The system shall import contacts.")
    ev = {k: e.ns["import_evidence"](0.8, ["src/a.rs"], []) for k in ("INT-006", "PRD-003")}
    u, p = e.generate("import", None, [], [cap, req], reason="scan", evidence=ev, summary=scan(e, 2))
    assert u.outcome == "ok"
    assert e.ns["lineage"](e.ns["state"](u.outputs[1]))
    cap = e.item("INT-007", "capability")
    req = e.item("PRD-004", "functional_requirement", ["INT-007"], "The system shall merge contacts.")
    ev = {k: e.ns["import_evidence"](0.8, ["src/a.rs"], []) for k in ("INT-007", "PRD-004")}
    u, p = e.generate("import", None, [], [req, cap], reason="scan", evidence=ev, summary=scan(e, 2))
    assert u.outcome == "failed"


def case_import_relates_within_its_read_set(e):
    "Regression 4: an import may not relate a candidate to a live item outside its pack."
    cap = e.item("INT-006", "capability")
    comp = e.item("PRD-003", "functional_requirement", ["INT-006"], "The system shall import contacts.",
                  depends_on=["SYS-004"])
    ev = {k: e.ns["import_evidence"](0.8, ["src/a.rs"], []) for k in ("INT-006", "PRD-003")}
    u, p = e.generate("import", None, [], [cap, comp], reason="scan", evidence=ev, summary=scan(e, 2))
    assert "SYS-004" not in ids(p.common + p.near + p.targets)
    assert u.outcome == "failed"


def case_derive_keeps_its_old_limits(e):
    "A derived revision still names the trigger and stays at the task's tier."
    a = e.ns["item_rev"]("INT-001", 1)
    u, p = e.generate("derive", "intent", [a], [e.item("INT-005", "scenario", ["INT-002"])])
    assert u.outcome == "failed", "a new child that omits the trigger"
    u, p = e.generate("derive", "intent", [a],
                      [e.item("PRD-009", "functional_requirement", ["INT-001"], "The system shall x.")])
    assert u.outcome == "failed", "a child at another tier"


def case_slice_only_draft_is_unchanged(e):
    "A draft that relates only to its slice behaves as before."
    u, x = derived_scenario(e, ["INT-001"])
    assert ids(x.sources) == ids(u.inputs.items) and e.ns["cascade"](x)
    e.change("INT-002", "a different capability")     # unrelated
    assert e.ns["cascade"](x)
    e.change("INT-001", "a different capability")     # the trigger
    assert not e.ns["cascade"](x)


def case_siblings_written_together_keep_approval(e):
    "Edge: revisions of one generation that relate to one another keep the upstream accept."
    e.add("USM-003", "flow", ["USM-001"])
    epic = e.ns["item_rev"]("USM-001", 1)
    flow = e.item("USM-003", "flow", ["USM-001"], "a reworked flow")
    story = e.item("USM-004", "story", ["USM-001", "USM-003"])
    u, p = e.generate("derive", "usm", [epic], [flow, story])
    assert u.outcome == "ok"
    f, s = (e.ns["state"](k) for k in u.outputs)
    assert e.ns["cascade"](f) and e.ns["cascade"](s)
    e.promote(u.outputs[0])
    assert e.ns["cascade"](s), "the flow written with the story is not a changed input"


def case_unwritten_sibling_is_an_input(e):
    "Edge: a sibling the generation left alone is an input like any other relative."
    e.add("USM-003", "flow", ["USM-001"])
    epic = e.ns["item_rev"]("USM-001", 1)
    u, p = e.generate("derive", "usm", [epic], [e.item("USM-004", "story", ["USM-001", "USM-003"])])
    s = e.ns["state"](u.outputs[0])
    assert "USM-003" in ids(s.sources) and e.ns["cascade"](s)
    e.change("USM-003", "a different flow")
    assert not e.ns["cascade"](s)


def case_removed_relative_ends_inherited_approval(e):
    "Edge: removing an item a pending revision relates to ends the upstream accept."
    u, x = derived_scenario(e, ["INT-001", "INT-002"])
    e.change("INT-002", "gone", removed=True)
    assert not e.ns["cascade"](x)


def case_drafted_removal_inherits(e):
    "Edge: a derivation may retire an existing child, and the upstream accept covers the removal."
    e.add("INT-005", "scenario", ["INT-001"])
    a = e.ns["item_rev"]("INT-001", 1)
    gone = e.item("INT-005", "scenario", [], removed=True)
    u, p = e.generate("derive", "intent", [a], [gone])
    assert u.outcome == "ok" and e.ns["cascade"](e.ns["state"](u.outputs[0]))


def case_failed_generation_records_its_slice(e):
    "Edge: a refused draft leaves a generation with the slice as inputs and no revisions."
    a = e.ns["item_rev"]("INT-001", 1)
    u, p = e.generate("derive", "intent", [a], [e.item("INT-005", "scenario", ["INT-009"])])
    assert u.outcome == "failed" and u.outputs == []
    assert u.inputs == e.ns["generation_basis"]("derive", "intent", [a], e.ns["live_graph"](), e.code)


def case_revision_of_a_pending_root(e):
    "Edge: an agent task may revise a pending item, relating it to what the pack shows."
    draft, _ = derived_scenario(e, ["INT-001"])
    root = draft.outputs[0]
    again = e.item("INT-005", "scenario", ["INT-001", "INT-002"], "a sharper scenario")
    u, p = e.generate("agent", "intent", [root], [again], reason="sharper")
    assert u.outcome == "ok"
    x = e.ns["state"](u.outputs[0])
    assert e.ns["lineage"](x) and "INT-002" in ids(x.sources)
    assert not e.ns["cascade"](x), "a proposal takes a direct accept"


def case_import_parent_change_needs_a_fresh_candidate(e):
    "Edge: an import candidate is ready only while the parent it read is unchanged."
    cand = e.item("DOM-003", "aggregate", ["DOM-001"])
    ev = {"DOM-003": e.ns["import_evidence"](0.8, ["src/a.rs"], [])}
    u, p = e.generate("import", None, [], [cand], reason="scan", evidence=ev, summary=scan(e, 1))
    assert u.outcome == "ok"
    x = e.ns["state"](u.outputs[0])
    assert e.ns["lineage"](x) and e.ns["import_ready"](x)
    e.change("DOM-001", "term DOM-001.", editorial=True)
    assert e.ns["import_ready"](x)
    e.change("DOM-001", "a different term")
    assert not e.ns["import_ready"](x)


def case_import_candidate_takes_a_new_id(e):
    "Edge: an import candidate may not take the ID of an item its task read."
    cand = e.item("DOM-001", "term", ["USM-002"])
    ev = {"DOM-001": e.ns["import_evidence"](0.8, ["src/a.rs"], [])}
    u, p = e.generate("import", None, [], [cand], reason="scan", evidence=ev, summary=scan(e, 1))
    assert u.outcome == "failed"


def case_draft_shape(e):
    "Edge: a draft gives distinct IDs and, unless it derives, a reason for its items."
    root = e.ns["item_rev"]("INT-001", 1)
    twice = [e.item("INT-005", "scenario", ["INT-001"]), e.item("INT-005", "scenario", ["INT-001"])]
    u, p = e.generate("derive", "intent", [root], twice)
    assert u.outcome == "failed"
    u, p = e.generate("agent", "intent", [root], [e.item("INT-005", "scenario", ["INT-001"])])
    assert u.outcome == "failed"


def case_scoped_constraint_binds_its_layer(e):
    "Edge: a product constraint scoped to a container layer is an input of design in that layer."
    e.add("PRD-005", "product_constraint", ["INT-003"], "The system shall run on one region.",
          container_layer="application")
    assert "PRD-005" in e.ns["basis"]({"SYS-002"}, e.ns["live_graph"]())
    e.add("PRD-006", "product_constraint", ["INT-003"], "The system shall render offline.",
          container_layer="presentation")
    assert "PRD-006" not in e.ns["basis"]({"SYS-002"}, e.ns["live_graph"]())


def case_pack_names_its_task(e):
    "Format: a pack carries its task's roots in their order, trigger first."
    roots = [e.ns["item_rev"]("PRD-002", 1), e.ns["item_rev"]("PRD-001", 1)]
    u, p = e.generate("agent", "prd", roots, [], reason="none")
    assert (p.task, p.tiers, p.roots, p.review) == ("agent", ["prd"], roots, None)


def case_round_pack_names_the_review(e):
    "Format: the pack of a round names the review that its author answers."
    u, x = derived_scenario(e, ["INT-001"])
    c = e.ns["open_change"](entry_tier="intent")
    dissent = e.ns["review"](u.outputs[0], e.ns["context"](x), "neon", "gemini", False, None, "too broad")
    c.reviews.append(dissent)
    again = e.item("INT-005", "scenario", ["INT-001"], "a narrower scenario")
    v, p = e.generate("round", "intent", [u.outputs[0]], [again], reason="narrowed")
    assert v.outcome == "ok" and p.review == f"{c.id}/reviews/0"


def known_system_siblings_end_each_other(e):
    "Known, listed for the build: at the system tier a promoted sibling changes the slice."
    f = e.ns["item_rev"]("PRD-002", 1)
    one = e.item("SYS-005", "system_requirement", ["PRD-002"], "The system shall export nightly.")
    two = e.item("SYS-006", "system_requirement", ["PRD-002"], "The system shall export as CSV.")
    u, p = e.generate("derive", "system", [f], [one, two])
    a, b = (e.ns["state"](k) for k in u.outputs)
    assert e.ns["cascade"](a) and e.ns["cascade"](b)
    e.promote(u.outputs[0])
    assert not e.ns["cascade"](b), "the defect is closed: move this case to the passing ones"


def main(path):
    cases = [v for k, v in globals().items() if k.startswith("case_")]
    known = [v for k, v in globals().items() if k.startswith("known_")]
    failed = 0
    for case in cases + known:
        label = "known" if case in known else "pass "
        try:
            case(project(path))
            print(f"{label} {case.__doc__}")
        except Exception as err:  # an assertion, or a case that strays outside the harness
            failed += 1
            print(f"FAIL  {case.__doc__}  [{type(err).__name__}: {err}]")
    print(f"{len(cases) + len(known) - failed} of {len(cases) + len(known)} cases behave as stated")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
