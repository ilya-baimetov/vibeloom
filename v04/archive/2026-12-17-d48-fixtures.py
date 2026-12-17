#!/usr/bin/env python3
"""Runnable cases for the v04 engine pseudo-code (D48, hardened in D49).

Usage: python3 v04/archive/2026-12-17-d48-fixtures.py v04/vibeloom-implementation.md [--mutate]

The script executes every ```pseudo block of the implementation file as it is
written, on a small in-memory store. It builds the record constructors from
the ```text shapes of I3 and supplies only the I5 primitives that the cases
reach, so a case that strays outside them fails loudly. `reconcile_pass` is
replaced by a stub: a case promotes a revision itself.

This is a harness, not the engine. It covers admission, packs, recorded
inputs and inherited approval (I6 `slice` and `pack_for`, I8 `generate` and
`admissible`, I9 `lineage`, `import_ready` and `cascade`, and the I9
`unresolved` that a round is admitted by). A `case_` asserts what the canon
should do. A `known_` asserts a defect that is listed for the build, so that
closing it shows up here.

With `--mutate` the script changes the pseudo-code one edit at a time and
reports every edit that leaves all cases passing. It makes four kinds of edit:

- NAMED holds the edits a reviewer proposed, each as a text replacement.
- The token sweep swaps one operator or constant on one line of each function
  in SWEPT, or replaces a one-line statement or condition.
- The node sweep edits one syntax node of the same functions: it drops an
  operand of a condition, a union or a difference, drops a filter, cuts an
  iteration to its first element or to the rest, fixes a conditional value to
  one branch, replaces a string, and removes a statement or fixes a condition
  that spans lines. It reports apart the edits whose first failing case
  fails an assertion and those whose first failing case raises an error.
- HARNESS holds edits to this file's own primitives, so that a case notices a
  harness that has drifted from the I5 definitions.

A surviving edit is either equivalent or a boundary that no case pins:
EXCUSED and EXCUSED_NODES list the first kind, each with its reason, and
UNPINNED the edits that a case could tell apart and none here does. A reason
is an argument, not a run: one of the first eleven was false.

What this does not show. Each edit changes one place: an edit that needs two
places changed together is not tried. The sweeps swap and remove. They do not
add a condition, weaken a comparison, put a near-equal expression in place of
the right one, or swap arguments, fields or the order of statements: a
reviewer wrote 44 such edits that pass every case
(`2026-12-17-d49-codex-diff-check-2.md`). Functions outside SWEPT are not
swept, and the reconcile pass, `approved`, `holds`, decisions, evidence and
submissions are not executed at all. Nor are the checks that would refuse a
fixture: the I6 graph check, I7, and I9 `decide` and `promote`. Several
fixtures hold states those checks forbid (the same file, rows E11 to E17).
"""
import ast
import copy
import re
import signal
import sys

if not __debug__:
    sys.exit("The cases are assertions: run without -O.")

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


def _shapes(text, out, absent=frozenset()):
    """Parse `name(field, field[]?, field?: type(...), field=default)` shapes.

    I3: an optional array defaults to empty unless the engine tests it against None.
    `absent` holds the fields it tests so."""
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
            default = (lambda: []) if is_list and not (optional and field in absent) else None
            eq = re.search(r"=\s*([^()]+)$", rest)
            if eq:
                value = eval(eq.group(1))
                default = (lambda v=value: list(v)) if isinstance(value, list) else value
            if rest.startswith(":"):
                _shapes(rest[1:], out, absent)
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

    def __repr__(self):
        return f"view({self.id!r},{self.revision!r})"


def _part(xs, part):
    """The first element of a collection or the rest of it: by position, and by text for a set.

    Only the node sweep's edits call this. A set has no order of its own, so an edit that cut it
    by iteration order would differ from run to run."""
    xs = sorted(xs, key=repr) if isinstance(xs, (set, frozenset)) else list(xs)
    return xs[:1] if part == "first" else xs[1:]


# ----------------------------------------------------------------- engine

_COMPILED = {}


def _compiled(source):
    if source not in _COMPILED:
        _COMPILED.clear()
        _COMPILED[source] = [compile(block, "implementation", "exec")
                             for block in re.findall(r"```pseudo\n(.*?)```", source, re.S)]
    return _COMPILED[source]


def _ears(text):
    """The I4 grammar: (subject, unwanted) of a whole statement, or None."""
    def field(v, bad):
        spaced = any(c.isspace() and c != " " for c in v)
        v = v.strip()
        return v if v and not spaced and not re.search(r"(?i)\bshall\b", v) and not re.search(bad, v) else None

    phrase_bad = r",|\.$|[.!?] "
    if not text.endswith("."):
        return None
    rest, unwanted = text[:-1], False
    for word in ("Where", "While", "When", "If"):
        m = re.match(rf"(?i){word} +([^,]*), +", rest)
        if not m:
            continue
        if field(m.group(1), phrase_bad) is None:
            return None
        rest = rest[m.end():]
        if word == "If":
            m = re.match(r"(?i)then +", rest)
            if not m:
                return None
            rest, unwanted = rest[m.end():], True
    m = re.match(r"(?i)(.*?) +shall +(.*)$", rest, re.S)
    if not m:
        return None
    subject, response = m.group(1), field(m.group(2), r"\.$|[.!?] ")
    article = re.match(r"(?i)the +", subject)
    entity = field(subject[article.end():] if article else subject,
                   r"[,.;!?]|^(?i:where|while|when|if|then|the)\b")
    if entity is None or response is None:
        return None
    return ("the " + entity if article else entity), unwanted


class Engine:
    def __init__(self, source):
        ns = self.ns = {}
        absent = frozenset(re.findall(r"\.(\w+) is (?:not )?None", "".join(
            re.findall(r"```pseudo\n(.*?)```", source, re.S))))
        for block in re.findall(r"```text\n(.*?)```", source, re.S):
            _shapes(re.sub(r"\s+", " ", block), ns, absent)
        self.store = {}       # (id, revision) -> (item, state)
        self.log = []         # change lines
        self.code = ns["code_snapshot"]()
        self.records = []     # decision records, in file order
        self.work = []        # handoffs, as appended
        self.seeds = []       # the seed handed to each `draft`
        self.drafts = []      # scripted draft results, first in first out
        self.edits = []       # human edits a pass would find: (open human state or None, item or None)
        self.packs = []       # packs handed to `draft`
        self.promotions = {}  # tier -> count
        self.counter = 0
        ns.update(self.primitives())
        ns["config"] = ns["config"]("0.4.0")
        for block in _compiled(source):
            exec(block, ns)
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
            e.seeds.append(seed)
            return e.drafts.pop(0)

        def container_layer(i, g):
            if i.kind == "container":
                return i.container_layer
            parents = [g[k] for k in i.derives_from if k in g and g[k].kind == "container"]
            return parents[0].container_layer if i.kind == "component" and len(parents) == 1 else None

        def key(r):
            for c in e.log:
                for field in ("reviews", "generations"):
                    for n, v in enumerate(getattr(c, field)):
                        if v is r:
                            return f"{c.id}/{field}/{n}"
            raise LookupError("no logged record to key")

        def paths_for(a, ids, g):
            ids = set(ids)
            owned = [p for k in ids if k in g for p in g[k].owns]
            paths = ({v.ref for v in a.artifacts if v.role != "plan" and inside(v.ref, owned)}
                     | {d.artifact for d in a.declared if set(d.realizes) & ids}
                     | {z.path for z in a.links if z.target in ids}
                     | {t.artifact for t in a.tests if {k.split(":", 1)[-1] for k in t.tags} & ids})
            tests = [t for t in a.tests if set(t.exercises) & paths]
            return paths | {t.artifact for t in tests} | {p for t in tests for p in t.exercises}

        def fingerprints(a, paths):
            return [(p,
                     sorted((v.rev, v.role, v.model, v.family) for v in a.artifacts if v.ref == p),
                     sorted((t.id, tuple(t.exercises), tuple(t.tags)) for t in a.tests if t.artifact == p),
                     sorted((d.path, d.sig, tuple(d.realizes)) for d in a.declared if d.artifact == p),
                     sorted((z.source, z.position, z.target) for z in a.links if z.path == p))
                    for p in sorted(paths)]

        def record_ids(ids):
            superseded = {k for p in e.records for k in p.supersedes}
            return [p.id for p in e.records if p.id not in superseded and set(p.about) & set(ids)]

        def system_subject(i):
            parse = _ears(i.text)
            return parse is not None and parse[0].casefold() == "the system"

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

        def entry(id):
            return next((q for c in reversed(e.log) for q in reversed(c.attention) if q.id == id), None)

        return dict(
            closure=closure, ref=ref, state=state, revision_view=revision_view, lookup=lookup,
            active=active, current=current, pending=pending, live_graph=live_graph,
            create=create, open_change=open_change, draft=draft, container_layer=container_layer, key=key,
            paths_for=paths_for, inside=inside, fields=fields, generation_of=generation_of,
            require=require, history=history, entry=entry,
            lines=lambda: e.log,
            edits=lambda: list(e.edits),
            _part=_part,
            accepted=lambda: e.code,
            records=lambda: list(e.records),
            record_ids=record_ids,
            links=lambda a: a.links,
            fingerprints=fingerprints,
            prefix=lambda id: id.split("-")[0],
            unique=lambda xs: len(xs) == len({_freeze(x) for x in xs}),
            nonblank=lambda v: isinstance(v, str) and bool(v.strip()),
            known=lambda a: a is not None and all(
                isinstance(v, str) and bool(v.strip()) for v in (a.model, a.family)),
            system_subject=system_subject,
            decision_for=lambda x: next((d for d in history("decisions") if d.id == x.approved_by), None),
            fresh_work_id=lambda: "W-1",
            append_work=e.work.append,
            work=lambda: {},
        )

    # -- helpers for building a project
    def add(self, id, kind, parents=(), text="", approved_by="DEC-001", **kw):
        """Make an item current: revision 1, or a new revision with changed meaning."""
        ns = self.ns
        old = ns["current"](id)
        item = ns["item"](id, [], kind, None, text or f"{kind} {id}", list(parents), **kw)
        revision = 1 + max([r for (k, r) in self.store if k == id], default=0)
        if old:
            old.lifecycle = "superseded"
        s = ns["item_state"](id, revision, "digest", "current", old.revision if old else None,
                             "human", None, False, "ok", 0, None, None, approved_by, None)
        self.store[(id, revision)] = (item, s)
        self.promoted(id)
        return ns["item_rev"](id, revision)

    def promoted(self, id):
        """What I9 `promote` does beside the new current revision: the item's pending revisions retire.
        The tier counts one more promotion, which I5 `create` reads for `first_generation`."""
        for x in self.ns["pending"](id):
            x.lifecycle = "retired"
        tier = self.ns["tier"](id)
        self.promotions[tier] = self.promotions.get(tier, 0) + 1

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
        """Make a pending revision current, as a pass does once it is approved.
        I9 `promote` itself is not run: it also appends an ADR for a design revision, which no case reads."""
        ns = self.ns
        old = ns["current"](t.id)
        if old:
            old.lifecycle = "superseded"
        ns["state"](t).lifecycle = "current"
        ns["open_change"]().promoted.append(t)
        self.promoted(t.id)

    def generate(self, task, tier, roots, items, **kw):
        self.drafts.append(self.result(items, **kw))
        u = self.ns["generate"](task, tier, roots, paths=["src"] if task == "import" else [])
        return u, self.packs[-1]


# ------------------------------------------------------------------ cases

def project(source):
    """A small product: two capabilities, one requirement chain, a two-component design."""
    e = Engine(source)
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


def rev(e, id, revision=1):
    return e.ns["item_rev"](id, revision)


def evidence(e, *candidates):
    return {k: e.ns["import_evidence"](0.8, ["src/a.rs"], []) for k in candidates}


def unread(e, u, p, id):
    "The item is in neither the pack nor the slice the generation started from."
    return id not in ids(p.common + p.near + p.targets + u.inputs.items)


def case_pack_signature_of_common_item(e):
    "Closed 1: a declaration that realizes an item held in `common` stays in the pack."
    sig = e.ns["sig"]("a::api", "src/a/api.rs", "pub fn api()", ["SYS-003"])
    own = e.ns["sig"]("a::run", "src/a/run.rs", "pub fn run()", ["SYS-002"])
    e.code.declared += [sig, e.ns["sig"]("b::screen", "src/b/screen.rs", "pub fn screen()", ["UX-001"]), own]
    u, p = e.generate("agent", "system", [e.ns["item_rev"]("SYS-002", 1)], [], reason="none")
    assert "SYS-003" in ids(p.common) and "SYS-003" not in ids(p.near)
    assert p.signatures == [sig, own], "and a declaration that realizes nothing the pack shows stays out"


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
    far = e.ns["sig"]("z::far", "src/z/far.rs", "pub fn far()", ["PRD-002"])
    two = e.ns["sig"]("b::list", "src/b/list.rs", "pub fn list()", ["SYS-777", "USM-002"])
    bare = e.ns["sig"]("b::util", "src/b/util.rs", "fn util()", [])
    e.code.declared += [sig, far, two, bare]
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    e.ns["generate"]("handoff", "system", [e.ns["item_rev"]("SYS-002", 1)])
    p = e.packs[-1]
    assert {"UX-001", "USM-002"} <= set(ids(p.near)), "each live item that a touched declaration realizes"
    assert p.signatures == [sig, two, bare], "every touched declaration, whatever it realizes, and no other"
    assert e.work[-1].signatures == [sig, two, bare], "the handoff keeps the touched declarations"


def derived_scenario(e, parents):
    a = e.ns["item_rev"]("INT-001", 1)
    u, p = e.generate("derive", "intent", [a], [e.item("INT-005", "scenario", parents)])
    assert u.outcome == "ok" and len(u.outputs) == 1, "the derivation is admitted"
    return u, e.ns["state"](u.outputs[0])


def case_pack_only_parent_is_recorded(e):
    "Regression 1: a parent read only from the pack is among the recorded sources."
    u, x = derived_scenario(e, ["INT-001", "INT-002"])
    assert "INT-002" in ids(x.sources.items) and "INT-002" not in ids(u.inputs.items)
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
    assert "SYS-004" in ids(x.sources.items)
    assert not {"SYS-002", "SYS-003"} & set(ids(x.sources.items)), "a relative adds its basis, not its design"
    e.change("SYS-002", "a different component")      # a sibling in the container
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
    unit = e.item("SYS-005", "container", ["DOM-001"], container_layer="application")
    u, p = e.generate("import", None, [], [unit], reason="scan", evidence=evidence(e, "SYS-005"),
                      summary=scan(e, 1))
    assert "DOM-001" in ids(p.common) and p.tiers == sorted(set(e.ns["TIERS"].values()))
    assert u.outcome == "ok", "a parent held in `common` is eligible"
    assert "DOM-001" in ids(e.ns["state"](u.outputs[0]).sources.items)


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
    assert ids(x.sources.items) == ids(u.inputs.items) and e.ns["cascade"](x)
    e.change("INT-002", "a different capability")     # unrelated
    assert e.ns["cascade"](x)
    e.change("INT-001", "a different capability")     # the trigger
    assert not e.ns["cascade"](x)


def written_together(e):
    "A derivation that rewrites a flow and adds a story inside it."
    e.add("USM-003", "flow", ["USM-001"])
    flow = e.item("USM-003", "flow", ["USM-001"], "a reworked flow")
    story = e.item("USM-004", "story", ["USM-001", "USM-003"])
    u, p = e.generate("derive", "usm", [rev(e, "USM-001")], [flow, story])
    assert u.outcome == "ok"
    return u, e.ns["state"](u.outputs[0]), e.ns["state"](u.outputs[1])


def case_revision_inherits_once_its_cowritten_relative_is_in_force(e):
    "Defect 1: a revision that relates to one written with it inherits approval once that one is in force."
    u, f, s = written_together(e)
    assert "USM-003" not in ids(s.sources.items), "the flow it was written with is not a recorded input"
    assert e.ns["cascade"](f) and not e.ns["cascade"](s), "the flow goes first"
    e.promote(u.outputs[0])
    assert e.ns["cascade"](s)
    e.change("USM-003", "A reworked flow.", editorial=True)
    assert e.ns["cascade"](s), "an editorial revision of the flow keeps it in force"
    e.change("USM-003", "a flow that nobody reviewed with the story")
    assert not e.ns["cascade"](s), "a rewrite of the flow ends the inherited approval"


def case_unwritten_sibling_is_an_input(e):
    "Edge: a sibling the generation left alone is an input like any other relative."
    e.add("USM-003", "flow", ["USM-001"])
    epic = e.ns["item_rev"]("USM-001", 1)
    u, p = e.generate("derive", "usm", [epic], [e.item("USM-004", "story", ["USM-001", "USM-003"])])
    s = e.ns["state"](u.outputs[0])
    assert "USM-003" in ids(s.sources.items) and e.ns["cascade"](s)
    e.change("USM-003", "a different flow")
    assert not e.ns["cascade"](s)


def case_removed_relative_ends_inherited_approval(e):
    "Edge: removing an item a pending revision relates to ends the upstream accept."
    u, x = derived_scenario(e, ["INT-001", "INT-002"])
    e.change("INT-002", "gone", removed=True)
    assert not e.ns["cascade"](x)


def case_removed_trigger_ends_inherited_approval(e):
    "Edge: once the accepted source is removed, nothing written from it inherits."
    u, x = derived_scenario(e, ["INT-001"])
    e.change("INT-001", "gone", removed=True)
    assert not e.ns["cascade"](x)


def case_drafted_removal_inherits(e):
    "Edge: a derivation may retire an existing child, and the upstream accept covers the removal."
    e.add("INT-005", "scenario", ["INT-001"])
    a = e.ns["item_rev"]("INT-001", 1)
    gone = e.item("INT-005", "scenario", [], removed=True)
    u, p = e.generate("derive", "intent", [a], [gone])
    x = e.ns["state"](u.outputs[0])
    assert u.outcome == "ok" and e.ns["cascade"](x)
    e.change("INT-001", "a different capability")
    assert not e.ns["cascade"](x), "a removal inherits only while its trigger is unchanged"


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
    assert e.ns["lineage"](x) and "INT-002" in ids(x.sources.items)
    assert not e.ns["cascade"](x), "a proposal takes a direct accept"


def case_import_parent_change_needs_a_fresh_candidate(e):
    "Edge: an import candidate is ready only while the parent it read is unchanged."
    cand = e.item("SYS-005", "container", ["DOM-001"], container_layer="application")
    u, p = e.generate("import", None, [], [cand], reason="scan", evidence=evidence(e, "SYS-005"),
                      summary=scan(e, 1))
    assert u.outcome == "ok"
    x = e.ns["state"](u.outputs[0])
    assert e.ns["lineage"](x) and e.ns["import_ready"](x)
    assert "USM-002" in ids(x.sources.items), "the parent's own parent is a recorded source"
    e.change("USM-002", "a different story")
    assert e.ns["import_ready"](x), "only a changed parent calls for a fresh candidate"
    e.change("DOM-001", "term DOM-001.", editorial=True)
    assert e.ns["import_ready"](x)
    e.change("DOM-001", "a different term")
    assert not e.ns["import_ready"](x)


def case_import_candidate_takes_a_new_id(e):
    "Edge: an import candidate may not take the ID of an item its task read, in the slice or the pack."
    root = rev(e, "PRD-002")
    taken = e.item("DOM-001", "term", ["PRD-002"])
    u, p = e.generate("import", None, [root], [taken], reason="scan", evidence=evidence(e, "DOM-001"),
                      summary=scan(e, 1))
    assert "DOM-001" in ids(p.common) and "DOM-001" not in ids(u.inputs.items)
    assert "PRD-002" in ids(p.targets), "the candidate's only relation is readable"
    assert u.outcome == "failed"
    fresh = e.item("DOM-002", "term", ["PRD-002"])
    u, p = e.generate("import", None, [root], [fresh], reason="scan", evidence=evidence(e, "DOM-002"),
                      summary=scan(e, 1))
    assert u.outcome == "ok"


def case_draft_shape(e):
    "Edge: a draft gives distinct IDs and, unless it derives, a reason for its items."
    root = e.ns["item_rev"]("INT-001", 1)
    twice = [e.item("INT-005", "scenario", ["INT-001"]), e.item("INT-005", "scenario", ["INT-001"])]
    u, p = e.generate("derive", "intent", [root], twice)
    assert u.outcome == "failed"
    u, p = e.generate("agent", "intent", [root], [e.item("INT-005", "scenario", ["INT-001"])])
    assert u.outcome == "failed"
    req = e.item("PRD-009", "functional_requirement", ["INT-001"], "The system shall archive contacts.")
    u, p = e.generate("agent", "intent", [root], [req], reason="a requirement")
    assert u.outcome == "failed", "an agent task stays at its tier, as a derivation does"
    cand = e.item("DOM-002", "term", ["INT-001"])
    u, p = e.generate("import", None, [root], [cand], evidence=evidence(e, "DOM-002"), summary=scan(e, 1))
    assert u.outcome == "failed", "an import gives a reason too"
    u, p = e.generate("import", None, [root], [cand], reason="scan", evidence=evidence(e, "DOM-002"),
                      summary=scan(e, 1))
    assert u.outcome == "ok"
    u, p = e.generate("import", None, [root], [e.item("DOM-003", "term", ["INT-001"])], reason="scan",
                      evidence=evidence(e, "DOM-003"))
    assert u.outcome == "failed", "an import gives its scan"
    u, p = e.generate("agent", "intent", [root], [])
    assert u.outcome == "ok", "a draft without items owes no reason"
    e.drafts.append(e.ns["draft_result"](False, "astra", "gpt", [e.item("INT-005", "scenario", ["INT-001"])],
                                         {}, "a scenario", None))
    u = e.ns["generate"]("agent", "intent", [root])
    assert u.outcome == "failed" and u.outputs == [] and not e.ns["pending"]("INT-005"), "a draft that reports failure"
    u, p = e.generate("agent", "intent", [root], [e.item("INT-005", "scenario", ["INT-001"])], reason="a scenario")
    assert u.outcome == "ok"


def case_scoped_constraint_binds_its_layer(e):
    "Edge: a product constraint scoped to a container layer is an input of design in that layer."
    e.add("PRD-005", "product_constraint", ["INT-003"], "The system shall run on one region.",
          container_layer="application")
    assert "PRD-005" in e.ns["basis"]({"SYS-002"}, e.ns["live_graph"]())
    e.add("PRD-006", "product_constraint", ["INT-003"], "The system shall render offline.",
          container_layer="presentation")
    assert "PRD-006" not in e.ns["basis"]({"SYS-002"}, e.ns["live_graph"]())
    assert "PRD-005" in e.ns["basis"]({"SYS-001"}, e.ns["live_graph"]()), "the container itself is bound"
    e.add("SYS-010", "container", ["PRD-002"], container_layer="application")
    assert "SYS-010" not in e.ns["basis"]({"SYS-002"}, e.ns["live_graph"]()), "only a product constraint binds by layer"
    e.add("PRD-008", "product_constraint", ["INT-003"], "The system shall ship weekly.")
    e.add("SYS-011", "component", ["PRD-002"], owns=["src/x"], depends_on=[])
    assert "PRD-008" not in e.ns["basis"]({"SYS-011"}, e.ns["live_graph"]()), "no layer binds no layer"
    e.add("SYS-012", "component", ["SYS-001", "SYS-010"], owns=["src/y"], depends_on=[])
    g = e.ns["live_graph"]()
    assert e.ns["container_layer"](g["SYS-012"], g) is None, "of this harness: two containers give no layer"
    assert e.ns["container_layer"](g["SYS-002"], g) == "application"
    assert "INT-003" in e.ns["basis"]({"PRD-001"}, e.ns["live_graph"]()), "an intent constraint binds below intent"
    assert e.ns["basis"]({"INT-001"}, e.ns["live_graph"]()) == {"INT-001"}


def case_pack_names_its_task(e):
    "Format: a pack carries its task's roots in their order, trigger first."
    roots = [e.ns["item_rev"]("PRD-002", 1), e.ns["item_rev"]("PRD-001", 1)]
    u, p = e.generate("agent", "prd", list(roots), [], reason="none")
    assert (p.task, p.tiers, p.roots, p.review) == ("agent", ["prd"], roots, None)
    assert u.roots == roots


def case_round_pack_names_the_review(e):
    "Format: the pack of a round names the review that its author answers."
    u, x = derived_scenario(e, ["INT-001"])
    c = e.ns["open_change"](entry_tier="intent")
    dissent = e.ns["review"](u.outputs[0], e.ns["context"](x), "neon", "gemini", False, None, "too broad")
    c.reviews.append(dissent)
    again = e.item("INT-005", "scenario", ["INT-001"], "a narrower scenario")
    v, p = e.generate("round", "intent", [u.outputs[0]], [again], reason="narrowed")
    assert v.outcome == "ok" and p.review == f"{c.id}/reviews/0"


def case_each_revision_records_what_it_relates_to(e):
    "Regression 1: every revision of a generation counts, not only the first."
    e.add("INT-004", "capability")
    one = e.item("INT-005", "scenario", ["INT-001", "INT-002"])
    two = e.item("INT-006", "scenario", ["INT-001", "INT-004"])
    u, p = e.generate("derive", "intent", [rev(e, "INT-001")], [one, two])
    assert u.outcome == "ok"
    y = e.ns["state"](u.outputs[1])
    assert "INT-004" in ids(y.sources.items) and e.ns["cascade"](y)
    e.change("INT-004", "a different capability")
    assert not e.ns["cascade"](y)


def case_separated_container_is_an_input(e):
    "Regression 1: a container that a drafted trust boundary separates counts as a relative."
    e.add("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    root = rev(e, "PRD-007")
    line = e.item("SYS-007", "trust_boundary", ["PRD-007"], separates=["SYS-001"])
    u, p = e.generate("derive", "system", [root], [line])
    assert u.outcome == "ok"
    start = e.ns["generation_basis"]("derive", "system", [root], e.ns["live_graph"](), e.code)
    assert "SYS-001" not in ids(start.items), "the container enters through the relation alone"
    x = e.ns["state"](u.outputs[0])
    assert "SYS-001" in ids(x.sources.items) and e.ns["cascade"](x)
    e.change("SYS-001", "a different container")
    assert not e.ns["cascade"](x)


def case_decision_record_about_a_relative_is_an_input(e):
    "Regression 1: an accepted decision record about a pack-only relative is a recorded input."
    record = e.ns["decision_record"]
    e.records.append(record("PDR-001", ["INT-002"], [], None, None, "why INT-002"))
    u, x = derived_scenario(e, ["INT-001", "INT-002"])
    assert x.sources.records == ["PDR-001"] and e.ns["cascade"](x)
    e.records.append(record("PDR-002", ["PRD-002"], [], None, None, "about an item outside the slice"))
    assert e.ns["cascade"](x)
    e.records.append(record("PDR-003", ["INT-002"], [], None, None, "a second thought"))
    assert not e.ns["cascade"](x)


def case_code_of_a_relative_is_an_input(e):
    "Regression 1: the accepted code of a pack-only relative is a recorded input, by content."
    artifact = e.ns["artifact"]
    e.code.artifacts.append(artifact("src/b/lib.rs", "h1", "code", "astra", "gpt"))
    e.code.artifacts.append(artifact("src/z/lib.rs", "h1", "code", "astra", "gpt"))
    e.code.artifacts.append(artifact("src/b/plan.md", "h1", "plan", "astra", "gpt"))
    e.code.artifacts.append(artifact("src/a/lib.rs", "h1", "code", "astra", "gpt"))
    new = e.item("SYS-005", "component", ["SYS-001", "PRD-002"], owns=["src/c"], depends_on=["SYS-004"])
    u, p = e.generate("derive", "system", [rev(e, "PRD-002")], [new])
    x = e.ns["state"](u.outputs[0])
    assert [f[0] for f in x.sources.code] == ["src/b/lib.rs"] and e.ns["cascade"](x)
    e.code.artifacts[2] = artifact("src/b/plan.md", "h2", "plan", "astra", "gpt")  # M2: plan edits preserve slices
    assert e.ns["cascade"](x)
    e.code.artifacts[1] = artifact("src/z/lib.rs", "h2", "code", "astra", "gpt")   # nobody's path
    assert e.ns["cascade"](x)
    e.code.artifacts[3] = artifact("src/a/lib.rs", "h2", "code", "astra", "gpt")   # SYS-002's, no relative (Codex V23)
    assert e.ns["cascade"](x)
    e.code.artifacts[0] = artifact("src/b/lib.rs", "h2", "code", "astra", "gpt")   # the dependency's code
    assert not e.ns["cascade"](x)


def case_handoff_of_a_container(e):
    "Closed 3: a handoff reaches every system-design descendant, and its slice keeps it current."
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    root = rev(e, "SYS-001")
    u = e.ns["generate"]("handoff", "system", [root])
    h = e.work[-1]
    assert u.outcome == "ok" and h.governing == h.pack.roots == [root]
    assert ids(h.pack.targets) == ["SYS-001", "SYS-002", "SYS-003", "SYS-004"]
    assert set(ids(h.pack.targets)) <= set(ids(h.slice.items))
    assert h.write_scope == ["src/a", "src/b"] and h.criteria == ["PRD-001"]
    assert e.ns["slice_current"](h, e.ns["live_graph"](), e.code)
    e.change("SYS-003", "a different interface")      # two steps below the root
    assert not e.ns["slice_current"](h, e.ns["live_graph"](), e.code)
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    roots = [rev(e, "SYS-004"), rev(e, "SYS-002")]
    e.ns["generate"]("handoff", "system", list(roots))
    assert e.work[-1].governing == e.work[-1].pack.roots == roots, "the governing items keep the task's order"


def case_roots_keep_their_order(e):
    "Format: the engine keeps the caller's order of roots, so the first stays the trigger."
    e.add("INT-002", "capability", approved_by="DEC-002")
    roots = [rev(e, "INT-002", 2), rev(e, "INT-001")]
    u, p = e.generate("derive", "intent", list(roots), [e.item("INT-005", "scenario", ["INT-002"])])
    assert u.outcome == "ok" and p.roots == roots and u.roots == roots
    x = e.ns["state"](u.outputs[0])
    assert x.approved_by == "DEC-002" and e.ns["cascade"](x), "it inherits the first root's approval"


def case_trigger_is_the_first_root(e):
    "Regression 2: among several roots only the first is the trigger."
    e.add("INT-006", "scenario", ["INT-002"])
    roots = [rev(e, "INT-002"), rev(e, "INT-001")]
    u, p = e.generate("derive", "intent", list(roots), [e.item("INT-005", "scenario", ["INT-001"])])
    assert u.outcome == "failed", "a new child that names only the second root"
    u, p = e.generate("derive", "intent", list(roots), [e.item("INT-006", "scenario", ["INT-001"])])
    assert u.outcome == "ok", "an existing child of the trigger may be reparented"
    assert not e.ns["cascade"](e.ns["state"](u.outputs[0])), "and then takes a direct accept"


def case_parent_shown_only_as_a_near_item(e):
    "Regression 3: a revision may take a parent that the pack shows only as a near item."
    e.add("USM-003", "flow", ["USM-001"])
    root = rev(e, "USM-002")
    again = e.item("USM-002", "story", ["USM-001", "USM-003"], "a story inside the flow")
    u, p = e.generate("agent", "usm", [root], [again], reason="placed in its flow")
    start = e.ns["generation_basis"]("agent", "usm", [root], e.ns["live_graph"](), e.code)
    assert "USM-003" in ids(p.near) and "USM-003" not in ids(start.items)
    assert u.outcome == "ok" and "USM-003" in ids(e.ns["state"](u.outputs[0]).sources.items)


def case_unread_parent_is_refused(e):
    "Regression 3: a live parent that the task did not read is refused, for a derivation and an import."
    root = rev(e, "INT-001")
    req = e.item("PRD-003", "functional_requirement", ["INT-001", "INT-002"], "The system shall merge contacts.")
    u, p = e.generate("derive", "prd", [root], [req])
    assert unread(e, u, p, "INT-002") and u.outcome == "failed" and u.outputs == []
    u, p = e.generate("import", None, [root], [req], reason="scan", evidence=evidence(e, "PRD-003"),
                      summary=scan(e, 1))
    assert unread(e, u, p, "INT-002") and u.outcome == "failed" and u.outputs == []
    alone = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall merge contacts.")
    u, p = e.generate("derive", "prd", [root], [alone])
    assert u.outcome == "ok", "the same draft without the unread parent"


def case_repair_round_and_proposal_relate_within_their_read_set(e):
    "Regression 3: a repair, a round and an upward proposal are held to the same relation test."
    def attempt(task, tier, root, id, kind, parents, text, **kw):
        good = e.item(id, kind, parents, text)
        bad = e.item(id, kind, parents, text, departs_from=["INT-099"])
        u, p = e.generate(task, tier, [root], [bad], reason="tidy", **kw)
        assert u.outcome == "failed" and u.outputs == [], task
        u, p = e.generate(task, tier, [root], [good], reason="tidy", **kw)
        assert u.outcome == "ok", task
    text = "The system shall store contacts."
    attempt("repair", "prd", rev(e, "PRD-001"), "PRD-001", "functional_requirement", ["INT-001"], text)
    attempt("upward", "prd", rev(e, "PRD-001"), "PRD-001", "functional_requirement", ["INT-001"], text)
    u, x = derived_scenario(e, ["INT-001"])
    c = e.ns["open_change"](entry_tier="intent")
    c.reviews.append(e.ns["review"](u.outputs[0], e.ns["context"](x), "neon", "gemini", False, None, "too broad"))
    attempt("round", "intent", u.outputs[0], "INT-005", "scenario", ["INT-001"], "a narrower scenario")


def case_import_candidates_relate_to_one_another(e):
    "Regression 4: an import candidate may depend on a later candidate. A derived revision may not."
    part = e.item("SYS-005", "component", ["SYS-001", "PRD-001"], owns=["src/c"], depends_on=["SYS-006"])
    peer = e.item("SYS-006", "external_system", ["PRD-001"])
    root = rev(e, "PRD-001")
    u, p = e.generate("derive", "system", [root], [part, peer])
    assert u.outcome == "failed", "a derivation relates only to what it read"
    u, p = e.generate("import", None, [root], [part, peer], reason="scan",
                      evidence=evidence(e, "SYS-005", "SYS-006"), summary=scan(e, 2))
    assert u.outcome == "ok"


def case_import_candidate_waits_for_its_earlier_parent(e):
    "Regression 4: a candidate records what it relates to and is ready once its earlier parent is current."
    unit = e.item("SYS-005", "container", ["DOM-001"], container_layer="application")
    part = e.item("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/c"], depends_on=[])
    u, p = e.generate("import", None, [], [unit, part], reason="scan",
                      evidence=evidence(e, "SYS-005", "SYS-006"), summary=scan(e, 2))
    assert u.outcome == "ok" and "DOM-001" not in ids(u.inputs.items)
    a, b = (e.ns["state"](k) for k in u.outputs)
    assert "DOM-001" in ids(a.sources.items) and a.sources == b.sources, "the candidate parent is no live input"
    assert e.ns["lineage"](a) and e.ns["lineage"](b)
    assert e.ns["import_ready"](a) and not e.ns["import_ready"](b), "the container goes first"
    e.promote(u.outputs[0])
    assert e.ns["import_ready"](b)


def case_import_evidence_for_every_candidate(e):
    "Edge: an import gives evidence for each candidate, and a refused batch leaves no revision."
    unit = e.item("SYS-005", "container", ["DOM-001"], container_layer="application")
    part = e.item("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/c"], depends_on=[])
    u, p = e.generate("import", None, [], [unit, part], reason="scan",
                      evidence=evidence(e, "SYS-005"), summary=scan(e, 2))
    assert u.outcome == "failed" and u.outputs == []
    assert not e.ns["pending"]("SYS-005") and not e.ns["pending"]("SYS-006")
    u, p = e.generate("import", None, [], [unit, part], reason="scan",
                      evidence=evidence(e, "SYS-005", "SYS-006"), summary=scan(e, 3))
    assert u.outcome == "failed", "the scan counts another number of candidates"
    listed = dict(evidence(e, "SYS-005"), **{"SYS-006": None})
    u, p = e.generate("import", None, [], [unit, part], reason="scan", evidence=listed, summary=scan(e, 2))
    assert u.outcome == "failed", "a candidate listed without evidence"
    u, p = e.generate("import", None, [], [unit, part], reason="scan",
                      evidence=evidence(e, "SYS-005", "SYS-006"), summary=scan(e, 2))
    assert u.outcome == "ok"


def case_refused_batch_leaves_no_revision(e):
    "Edge: one inadmissible revision refuses the batch, with the starting slice as its inputs."
    root = rev(e, "INT-001")
    good = e.item("INT-005", "scenario", ["INT-001", "INT-002"])
    bad = e.item("INT-006", "scenario", ["INT-002"])
    u, p = e.generate("derive", "intent", [root], [good, bad])
    assert u.outcome == "failed" and u.outputs == [] and u.inputs.items == [root]
    assert not e.ns["pending"]("INT-005") and not e.ns["pending"]("INT-006")
    assert e.log[-1].generations == [u], "the refusal leaves its trace"


def case_pending_root_with_a_live_base(e):
    "Edge: a task that revises a pending revision reads it as the target and its live base as the base."
    e.add("INT-004", "scenario", ["INT-001"])
    first = e.item("INT-004", "scenario", ["INT-001"], "a second take")
    u, p = e.generate("agent", "intent", [rev(e, "INT-004")], [first], reason="sharper")
    root = u.outputs[0]
    assert root == rev(e, "INT-004", 2)
    again = e.item("INT-004", "scenario", ["INT-001", "INT-002"], "a third take")
    v, p = e.generate("agent", "intent", [root], [again], reason="sharper still")
    assert v.outcome == "ok" and p.roots == p.targets == [root] and p.bases == [rev(e, "INT-004")]
    assert rev(e, "INT-004") in p.common, "the live revision stays among the common items"
    assert [t for t in v.inputs.items if t.id == "INT-004"] == [root]


def case_round_answers_the_latest_review_of_its_root(e):
    "Format: among several reviews the round's pack names the latest one of its root."
    u, x = derived_scenario(e, ["INT-001"])
    c = e.ns["open_change"](entry_tier="intent")
    review, basis = e.ns["review"], e.ns["context"](x)
    c.reviews.append(review(u.outputs[0], basis, "neon", "gemini", False, None, "too broad"))
    c.reviews.append(review(u.outputs[0], basis, "neon", "gemini", False, None, "still too broad"))
    other = rev(e, "INT-002")
    c.reviews.append(review(other, e.ns["context"](e.ns["state"](other)), "neon", "gemini", True, None, "fine"))
    again = e.item("INT-005", "scenario", ["INT-001"], "a narrower scenario")
    v, p = e.generate("round", "intent", [u.outputs[0]], [again], reason="narrowed")
    assert v.outcome == "ok" and p.review == f"{c.id}/reviews/1"


def case_system_wide_requirement_binds_design(e):
    "Edge: a system requirement about the system binds every component, whatever EARS clauses open it."
    e.add("PRD-003", "functional_requirement", ["INT-002"], "The system shall export contacts as CSV.")
    e.add("SYS-008", "system_requirement", ["PRD-002"], "When a contact is stored, the system shall log it.")
    e.add("SYS-009", "system_requirement", ["PRD-003"], "The exporter shall write CSV.")
    basis = e.ns["basis"]({"SYS-002"}, e.ns["live_graph"]())
    assert "SYS-008" in basis and "SYS-009" not in basis, "it is no relative of SYS-002: it binds"


def case_import_candidate_under_a_pending_root(e):
    "Edge: a candidate may derive from a pending root, records that revision and waits for it."
    draft, _ = derived_scenario(e, ["INT-001"])
    root = draft.outputs[0]
    req = e.item("PRD-003", "functional_requirement", ["INT-005"], "The system shall import contacts.")
    u, p = e.generate("import", None, [root], [req], reason="scan", evidence=evidence(e, "PRD-003"),
                      summary=scan(e, 1))
    x = e.ns["state"](u.outputs[0])
    assert u.outcome == "ok" and root in x.sources.items and not e.ns["import_ready"](x)
    e.promote(root)
    assert e.ns["import_ready"](x)


def case_import_resolves_earlier_tiers_first(e):
    "Edge: an import candidate waits for the same import's candidates at earlier tiers."
    cap = e.item("INT-006", "capability")
    more = e.item("INT-007", "capability")
    req = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall import contacts.")
    u, p = e.generate("import", None, [rev(e, "INT-001")], [cap, more, req], reason="scan",
                      evidence=evidence(e, "INT-006", "INT-007", "PRD-003"), summary=scan(e, 3))
    a, b, c = (e.ns["state"](k) for k in u.outputs)
    assert u.outcome == "ok" and e.ns["import_ready"](a) and e.ns["import_ready"](b) and not e.ns["import_ready"](c)
    e.promote(u.outputs[0])
    assert not e.ns["import_ready"](c), "another candidate of an earlier tier is still pending"
    e.promote(u.outputs[1])
    assert e.ns["import_ready"](c)
    cap, more = e.item("INT-008", "capability"), e.item("INT-009", "capability")
    req = e.item("PRD-004", "functional_requirement", ["INT-001"], "The system shall merge contacts.")
    u, p = e.generate("import", None, [rev(e, "INT-001")], [cap, more, req], reason="scan",
                      evidence=evidence(e, "INT-008", "INT-009", "PRD-004"), summary=scan(e, 3))
    c = e.ns["state"](u.outputs[2])
    e.promote(u.outputs[1])
    assert u.outcome == "ok" and not e.ns["import_ready"](c), "whichever of them it is"
    e.promote(u.outputs[0])
    assert e.ns["import_ready"](c)


def case_editorial_revision(e):
    "Edge: a revision is editorial when its fields are unchanged and the review before its promotion says so."
    editorial, state, review, snapshot = (e.ns[k] for k in ("editorial", "state", "review", "snapshot"))
    assert not editorial(state(rev(e, "INT-002"))), "a first revision"
    t = e.change("INT-002", "Capability INT-002.", editorial=True)
    assert editorial(state(t)) and e.ns["equivalent"](t, t) and e.ns["equivalent"](rev(e, "INT-002"), t)
    c = e.ns["open_change"](entry_tier="intent")
    c.reviews.append(review(t, snapshot(), "m", "f", True, False))
    assert editorial(state(t)), "promotion froze the comparison"
    assert not editorial(state(e.change("INT-001", "another wording"))), "no review confirmed it"
    for agrees, same_meaning in ((True, False), (False, True)):
        t = e.add("INT-001", "capability", text=f"wording {agrees}")
        c = e.ns["open_change"](entry_tier="intent")
        c.reviews.append(review(t, snapshot(), "m", "f", agrees, same_meaning))
        c.promoted.append(t)
        assert not editorial(state(t))
    t = e.change("PRD-001", "The system shall store contacts.", editorial=True, parents=["INT-001", "INT-002"])
    assert not editorial(state(t)), "a changed field is a change of meaning"
    t = e.add("DOM-001", "term", ["USM-002"], "Term DOM-001.")
    c = e.ns["open_change"](entry_tier="domain")
    c.reviews += [review(rev(e, "INT-002"), snapshot(), "m", "f", True, None),
                  review(t, snapshot(), "m", "f", True, True)]
    c.promoted.append(t)
    assert editorial(state(t)), "the confirming review may share its line with others"


def case_pack_targets(e):
    "Closed 3: a derivation's targets add the root's children at its tier. Other tasks keep to their roots."
    e.add("INT-004", "scenario", ["INT-001"])
    root = rev(e, "INT-001")
    u, p = e.generate("derive", "intent", [root], [])
    assert ids(p.targets) == ["INT-001", "INT-004"]
    u, p = e.generate("agent", "intent", [root], [], reason="none")
    assert ids(p.targets) == ["INT-001"]
    u, p = e.generate("derive", "system", [rev(e, "PRD-001")], [])
    assert ids(p.targets) == ["PRD-001", "SYS-001", "SYS-002"], "children at the tier, not their descendants"
    u, p = e.generate("derive", "usm", [rev(e, "PRD-001")], [])
    assert ids(p.targets) == ["PRD-001", "USM-001"]
    e.add("INT-006", "scenario", ["INT-002"])
    u, p = e.generate("derive", "intent", [rev(e, "INT-002"), root], [])
    assert ids(p.targets) == ["INT-001", "INT-002", "INT-004", "INT-006"], "the children of every root"
    u, p = e.generate("agent", "usm", [rev(e, "USM-002")], [], reason="none")
    assert "USM-002" in e.ns["near"]({"USM-002"}, "usm", e.ns["live_graph"]()), "a target is its own sibling"
    assert not set(ids(p.near)) & set(ids(p.targets + p.common)), "and still no near item of the pack"


def case_review_pack(e):
    "Closed 4: a review reads the basis of the revision, and its base once it has one."
    review_pack, state = e.ns["review_pack"], e.ns["state"]
    p = review_pack(state(rev(e, "SYS-002")))
    assert (p.task, ids(p.targets), p.bases) == ("review", ["SYS-002"], [])
    assert "INT-001" in ids(p.near), "a basis item two steps up"
    assert "PRD-002" not in ids(p.near + p.common)
    own = e.ns["sig"]("a::run", "src/a/run.rs", "pub fn run()", ["SYS-002"])
    e.code.declared += [e.ns["sig"]("a::host", "src/a/host.rs", "pub fn host()", ["SYS-001"]), own]
    assert review_pack(state(rev(e, "SYS-002"))).signatures == [own], "a review reads its target's declarations"
    u, p = e.generate("agent", "system", [rev(e, "SYS-002")], [], reason="none")
    assert len(p.signatures) == 2, "a generation reads those of what its pack shows as well"
    t = e.change("SYS-002", "a different component")
    assert review_pack(state(t)).bases == [rev(e, "SYS-002")]
    u, p = e.generate("agent", "system", [t], [], reason="none")
    assert p.bases == [], "a generation names a base only for a pending root"


def case_pack_decision_records(e):
    "Closed 1: a pack holds the accepted decision records about its targets, common items and near items."
    record = e.ns["decision_record"]
    e.records += [record("PDR-001", ["PRD-001"], [], None, None, "first"),
                  record("PDR-002", ["INT-003"], [], None, None, "about a common item"),
                  record("PDR-003", ["INT-001"], [], None, None, "about a near item"),
                  record("PDR-004", ["PRD-002"], [], None, None, "about an item the pack does not show"),
                  record("PDR-005", ["PRD-001"], ["PDR-001"], None, None, "second, replacing the first")]
    u, p = e.generate("agent", "prd", [rev(e, "PRD-001")], [], reason="none")
    assert p.records == ["PDR-002", "PDR-003", "PDR-005"]


def start(e, task, tier, root):
    "The IDs of the slice a generation would start from."
    return ids(e.ns["generation_basis"](task, tier, [rev(e, root)], e.ns["live_graph"](), e.code).items)


def case_generation_slice_adds_what_binds(e):
    "Closed 2: below intent a generation's slice adds the intent constraints, and design work adds what binds design."
    e.add("PRD-005", "product_constraint", ["INT-003"], "The system shall run in one region.",
          container_layer="application")
    e.add("PRD-006", "product_constraint", ["INT-003"], "The system shall keep one schema.",
          container_layer="domain")
    e.add("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    e.add("SYS-008", "system_requirement", ["PRD-001"], "When a contact is stored, the system shall log it.")
    e.add("SYS-009", "system_requirement", ["PRD-002"], "The exporter shall write CSV.")
    assert start(e, "derive", "intent", "INT-001") == ["INT-001"]
    assert start(e, "derive", "prd", "INT-001") == ["INT-001", "INT-003"]
    design = start(e, "derive", "system", "PRD-007")
    assert {"INT-003", "PRD-005", "SYS-008"} <= set(design) and "SYS-009" not in design
    e.add("PRD-008", "product_constraint", ["INT-003"], "The system shall keep an audit trail.")
    work = start(e, "handoff", "system", "SYS-003")
    assert "PRD-005" in work and "PRD-006" not in work, "a handoff's slice holds what binds its roots, and no more"
    assert "PRD-008" not in work, "a product constraint scoped to no layer binds none"


def case_component_without_its_container_stays_bound(e):
    "Codex E26: what binds a component binds it directly, so it stays bound once its container is removed."
    e.add("SYS-005", "system_requirement", ["PRD-002"], "The system shall log each stored contact.")
    e.add("PRD-005", "product_constraint", ["INT-003"], "The system shall run in one region.",
          container_layer="application")
    basis = e.ns["basis"]
    assert {"SYS-005", "PRD-005", "SYS-001"} <= basis({"SYS-002"}, e.ns["live_graph"]())
    e.change("SYS-001", "gone", removed=True)
    left = basis({"SYS-002"}, e.ns["live_graph"]())
    assert "SYS-001" not in left and {"SYS-005", "PRD-002"} <= left, "a system-wide requirement still binds it"
    assert "PRD-005" not in left, "its container layer went with the container"


def known_unscoped_constraint_joins_a_design_slice(e):
    "Known, listed for the build (40): a design generation's slice adds a product constraint that binds no layer."
    e.add("PRD-005", "product_constraint", ["INT-003"], "The system shall run in one region.")
    e.add("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    assert "PRD-005" in start(e, "derive", "system", "PRD-007"), \
        "the defect is closed: move this case to the passing ones"


def case_generate_refuses_unusable_roots(e):
    "Edge: an operation refuses repeated, stale or missing roots before it drafts."
    one, old = rev(e, "INT-001"), rev(e, "INT-002")
    assert refused(e, "agent", "intent", [one, one]), "a root named twice"
    e.change("INT-002", "a different capability")
    assert refused(e, "agent", "intent", [old]), "a superseded revision"
    assert refused(e, "agent", "intent", [one, old]), "in any position"
    assert refused(e, "derive", "intent", []), "a derivation without a root"
    u, x = derived_scenario(e, ["INT-001"])
    assert refused(e, "derive", "prd", [one, u.outputs[0]]), "a derivation from a pending revision"
    assert not refused(e, "agent", "intent", [u.outputs[0]]), "an agent task may start from one"
    gone = e.change("SYS-003", "gone", removed=True)
    brief = e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"])
    assert refused(e, "handoff", "system", [gone], brief), "a handoff of a removed item"
    again = e.item("SYS-002", "component", ["SYS-001", "PRD-001"], "a reworked component", owns=["src/a"],
                   depends_on=["SYS-004"])
    w, p = e.generate("agent", "system", [rev(e, "SYS-002")], [again], reason="reworked")
    assert w.outcome == "ok" and refused(e, "handoff", "system", [w.outputs[0]], brief), "or of a pending revision"
    assert not refused(e, "handoff", "system", [rev(e, "SYS-002")], brief)


def case_seed_reaches_intent_work_and_imports(e):
    "Format: the project's seed goes to intent-tier work and to an import, and to no other task."
    e.generate("agent", "intent", [rev(e, "INT-001")], [], reason="none")
    e.generate("import", None, [], [], reason="scan", summary=scan(e, 0))
    e.generate("agent", "prd", [rev(e, "PRD-001")], [], reason="none")
    e.generate("derive", "intent", [rev(e, "INT-001")], [])
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    e.ns["generate"]("handoff", "system", [rev(e, "SYS-002")])
    assert [s.text if s else None for s in e.seeds] == ["a CRM", "a CRM", None, "a CRM", None]
    assert [c.entry_tier for c in e.log[1:]] == ["intent", None, "prd", "intent", None], "a line names its tier"


def case_generation_answers_the_request_it_names(e):
    "Edge: a derivation that rewrites every child due answers the request it names."
    x = e.ns["state"](rev(e, "INT-001"))
    c = e.ns["open_change"](entry_tier="intent")
    c.requests.append(e.ns["request"]("REQ-001", "derive", [e.ns["subject"]("item", "INT-001", 1)],
                                      e.ns["context"](x), "prd"))
    child = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts and notes.")
    e.drafts.append(e.result([child]))
    u = e.ns["generate"]("derive", "prd", [rev(e, "INT-001")], answer_ids=["REQ-001"])
    line = e.log[-1]
    assert u.outcome == "ok" and [(a.id, a.result) for a in line.answers] == [("REQ-001", f"{line.id}/generations/0")]


def case_lineage(e):
    "Edge: lineage needs the revision's generation, its recorded inputs and the generation's author."
    lineage = e.ns["lineage"]
    u, x = derived_scenario(e, ["INT-001"])
    assert lineage(x)
    author = x.author
    for model, family in (("neon", "gemini"), ("astra", "gemini"), ("neon", "gpt")):  # Codex E18: each alone
        x.author = e.ns["model_ref"](model, family)
        assert not lineage(x) and not e.ns["cascade"](x), (model, family)
    x.author = author
    sources, x.sources = x.sources, None
    assert not lineage(x)
    x.sources = sources
    assert lineage(x) and not lineage(e.ns["state"](rev(e, "INT-001"))), "a human revision has no generation"


def case_inherited_approval_needs_a_sole_pending_revision(e):
    "Edge: two pending revisions of one item both take a direct accept."
    u, x = derived_scenario(e, ["INT-001"])
    assert e.ns["cascade"](x)
    v, p = e.generate("derive", "intent", [rev(e, "INT-001")], [e.item("INT-005", "scenario", ["INT-001"], "again")])
    assert v.outcome == "ok" and not e.ns["cascade"](x) and not e.ns["cascade"](e.ns["state"](v.outputs[0]))


def case_only_a_downward_revision_inherits(e):
    "Edge: a proposal never inherits, and neither does the first generation of a tier the human owns."
    state, cascade = e.ns["state"], e.ns["cascade"]
    e.add("INT-004", "scenario", ["INT-001"])
    gone = e.item("INT-004", "scenario", [], removed=True)
    u, p = e.generate("agent", "intent", [rev(e, "INT-004")], [gone], reason="unused")
    x = state(u.outputs[0])
    x.approved_by = "DEC-001"                         # as if one decision had named the root and the proposal
    assert u.outcome == "ok" and not cascade(x)
    e.promotions["domain"] = 0
    u, p = e.generate("derive", "domain", [rev(e, "USM-002")], [e.item("DOM-002", "term", ["USM-002"])])
    y = state(u.outputs[0])
    assert y.first_generation and not cascade(y)
    e.promotions["domain"] = 1
    u, p = e.generate("derive", "domain", [rev(e, "USM-002")], [e.item("DOM-003", "term", ["USM-002"])])
    assert cascade(state(u.outputs[0]))
    e.promotions["system"] = 0
    rule = e.item("SYS-005", "system_requirement", ["PRD-002"], "The system shall export nightly.")
    u, p = e.generate("derive", "system", [rev(e, "PRD-002")], [rule])
    z = state(u.outputs[0])
    assert z.first_generation and cascade(z), "the first generation of a tier no human owns inherits"


def case_near_items(e):
    "Closed 4: near a target are its relatives, its children, its siblings and its dependencies' interfaces."
    e.add("SYS-010", "interface", ["SYS-004"])
    e.add("SYS-011", "system_requirement", ["SYS-004"], "The exporter shall write CSV.")
    e.add("SYS-012", "interface", ["SYS-004"])
    e.add("SYS-013", "component", ["SYS-001"], owns=["src/d"], depends_on=[])
    e.add("SYS-014", "interface", ["SYS-013"])
    e.add("SYS-015", "system_requirement", ["PRD-001"], "The exporter shall write CSV.")
    e.add("SYS-016", "interface", ["SYS-098"])           # its parent is not live
    e.add("USM-003", "flow", ["USM-001"])
    e.change("SYS-002", "component SYS-002", depends_on=["SYS-004", "SYS-013", "SYS-099"])
    near, g = e.ns["near"], e.ns["live_graph"]()
    design = near({"SYS-002"}, "system", g)
    assert {"SYS-001", "PRD-001", "SYS-003", "SYS-004"} <= design and "SYS-011" not in design
    assert {"SYS-010", "SYS-012", "SYS-014"} <= design, "every interface of every live dependency"
    assert "SYS-015" in design, "a sibling under its second parent"
    story = near({"USM-002"}, "usm", g)
    assert {"USM-001", "USM-003", "DOM-001", "UX-001"} <= story and "PRD-001" not in story
    assert "USM-002" in near({"USM-001"}, "usm", g), "a child that is no input of its parent"
    assert "USM-002" in near({"USM-003"}, "usm", g), "a sibling that stands first under their parent"
    assert {"SYS-003", "DOM-001"} <= near({"SYS-002", "USM-002"}, "system", g), "each target counts"
    assert near({"SYS-016"}, "system", g) == {"INT-003"} and near({"SYS-777"}, "system", g) == set()


def case_review_context(e):
    "Edge: a review's inputs are the revision with its children and boundaries, their basis, records and code."
    context, state, artifact = e.ns["context"], e.ns["state"], e.ns["artifact"]
    e.add("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    e.add("SYS-007", "trust_boundary", ["PRD-007"], separates=["SYS-001"])
    e.add("SYS-012", "component", ["SYS-001"], owns=["src/e"], depends_on=[])  # a child nothing else leads to
    assert {"SYS-007", "PRD-007", "SYS-002", "SYS-012"} <= set(ids(context(state(rev(e, "SYS-001"))).items))
    e.code.artifacts += [artifact("src/a/lib.rs", "h1", "code", "astra", "gpt"),
                         artifact("src/a/plan.md", "h1", "plan", "astra", "gpt"),
                         artifact("src/b/lib.rs", "h1", "code", "astra", "gpt"),
                         artifact("src/a/util.rs", "h1", "code", "astra", "gpt")]
    e.code.links += [e.ns["link"]("test", "tests/a.rs", 1, "SYS-002", []),
                     e.ns["link"]("test", "tests/b.rs", 1, "SYS-004", []),
                     e.ns["link"]("test", "tests/a2.rs", 1, "SYS-002", [])]
    record = e.ns["decision_record"]
    e.records += [record("ADR-001", ["SYS-002"], [], None, rev(e, "SYS-002"), "why this revision"),
                  record("ADR-002", ["SYS-002"], [], None, None, "a later thought"),
                  record("ADR-003", ["SYS-002"], [], None, rev(e, "SYS-002"), "why, in other words"),
                  record("ADR-004", ["SYS-004"], [], None, None, "about its dependency")]
    b = context(state(rev(e, "SYS-002")))
    assert [f[0] for f in b.code] == ["src/a/lib.rs", "src/a/util.rs", "tests/a.rs", "tests/a2.rs"], \
        "its code, without the plan"
    assert b.records == ["ADR-002", "ADR-004"], "without the records that justify this very revision"
    assert context(state(rev(e, "SYS-004"))).records == ["ADR-004"]
    gone = e.item("SYS-003", "interface", [], removed=True)
    u, p = e.generate("agent", "system", [rev(e, "SYS-003")], [gone], reason="unused")
    assert u.outputs[0] in context(state(u.outputs[0])).items, "a pending removal is among its own inputs"


def known_slice_only_parent_is_admitted(e):
    "Known, listed for the build (22): a revision may take a parent from the slice that its pack never showed."
    root = rev(e, "USM-002")
    again = e.item("USM-002", "story", ["USM-001", "PRD-001"], "a story tied to its requirement")
    u, p = e.generate("agent", "usm", [root], [again], reason="tied to the requirement")
    assert "PRD-001" not in ids(p.common + p.near + p.targets) and "PRD-001" in ids(u.inputs.items)
    assert u.outcome == "ok", "the defect is closed: move this case to the passing ones"


def case_each_revision_has_its_own_inputs(e):
    "Defect 2: a parent that one revision names is no input of the revisions written with it."
    e.add("INT-004", "capability")
    one = e.item("INT-005", "scenario", ["INT-001", "INT-002"])
    two = e.item("INT-006", "scenario", ["INT-001", "INT-004"])
    u, p = e.generate("derive", "intent", [rev(e, "INT-001")], [one, two])
    x, y = (e.ns["state"](k) for k in u.outputs)
    assert x.sources.items == [rev(e, "INT-001"), rev(e, "INT-002")], "refs in ID order (Codex V11)"
    assert y.sources.items == [rev(e, "INT-001"), rev(e, "INT-004")]
    assert u.inputs.items == [rev(e, "INT-001")], "the generation records the slice it started from"
    e.change("INT-004", "a different capability")
    assert e.ns["cascade"](x) and not e.ns["cascade"](y)


def refused(e, task, tier, roots, result=None):
    "The operation aborts before it drafts."
    e.drafts.append(result or e.result([], reason="none"))
    try:
        e.ns["generate"](task, tier, roots)
    except AssertionError as err:
        assert str(err) == "require failed", err
        e.drafts.pop()
        return True
    return False


def case_round_answers_one_dissent(e):
    "Defects 3 and 4: a round has one root, and that root has a current dissenting review."
    a = e.item("INT-005", "scenario", ["INT-001"])
    b = e.item("INT-006", "scenario", ["INT-001"])
    u, p = e.generate("derive", "intent", [rev(e, "INT-001")], [a, b])
    assert refused(e, "round", "intent", [u.outputs[0]]), "nothing to answer"
    c = e.ns["open_change"](entry_tier="intent")
    review = e.ns["review"]
    c.reviews.append(review(u.outputs[0], e.ns["context"](e.ns["state"](u.outputs[0])), "neon", "gemini",
                            False, None, "A is too broad"))
    c.reviews.append(review(u.outputs[1], e.ns["context"](e.ns["state"](u.outputs[1])), "neon", "gemini",
                            True, None, "B is fine"))
    assert refused(e, "round", "intent", [u.outputs[0], u.outputs[1]]), "two roots"
    assert refused(e, "round", "intent", [u.outputs[1]]), "an agreeing review asks for no answer"
    assert refused(e, "round", "intent", []), "no root"
    again = e.item("INT-005", "scenario", ["INT-001"], "a narrower A")
    v, p = e.generate("round", "intent", [u.outputs[0]], [again], reason="narrowed A")
    assert v.outcome == "ok" and p.review == f"{c.id}/reviews/0"
    e.change("INT-001", "a different capability")     # the dissent no longer stands on current inputs
    assert refused(e, "round", "intent", [u.outputs[0]])


def case_round_stops_once_a_human_has_ruled(e):
    "Check 1: a dissent asks for no further round once a human has accepted the revision through its dispute."
    u, x = derived_scenario(e, ["INT-001"])
    t, other = u.outputs[0], rev(e, "INT-002")
    aside, _ = e.generate("agent", "intent", [rev(e, "INT-003")],
                          [e.item("INT-003", "constraint", [], "a tighter limit", constraint_type="limit")],
                          reason="tightened")
    c = e.ns["open_change"](entry_tier="intent")
    review, entry, decision = (e.ns[k] for k in ("review", "attention_entry", "decision"))
    c.reviews += [review(t, e.ns["context"](x), "neon", "gemini", False, None, "too broad", "no scenario for export"),
                  review(other, e.ns["context"](e.ns["state"](other)), "neon", "gemini", False, None, "too vague")]
    key, far = f"{c.id}/reviews/0", f"{c.id}/reviews/1"
    options = ["accept", "reject", "defer"]
    c.attention += [entry("ATT-001", "dispute", [t], [], [key], options),
                    entry("ATT-002", "gap", [t], [], [key], options),
                    entry("ATT-003", "dispute", [other], [], [far], options)]
    unresolved, latest = e.ns["unresolved"], e.ns["latest_review"]

    def rule(*fields):
        d = decision(*fields)
        assert e.ns["valid"](d), "a ruling that I9 `valid` refuses proves nothing"
        c.decisions.append(d)
    assert unresolved(latest(x), "dispute") and unresolved(latest(e.ns["state"](other)), "dispute")
    rule("DEC-002", "a human", "accept", [other], "ATT-003", [], "vague is fine", far)
    assert unresolved(latest(x), "dispute"), "a ruling on another review"
    assert not unresolved(latest(e.ns["state"](other)), "dispute")
    rule("DEC-003", "a human", "accept", [aside.outputs[0]], None, [], "a ruling on no review")
    rule("DEC-004", "a human", "defer", [t], "ATT-001", [], "not now", key)
    assert unresolved(latest(x), "dispute"), "a deferral leaves the dissent open"
    rule("DEC-005", "a human", "accept", [t], "ATT-002", [], "the gap can wait", key)
    assert unresolved(latest(x), "dispute"), "a ruling on the gap entry is no ruling on the dissent"
    assert not unresolved(latest(x), "gap"), "and it closes the gap"
    rule("DEC-006", "a human", "accept", [t], "ATT-001", [], "the scope is right", key)
    assert not unresolved(latest(x), "dispute") and refused(e, "round", "intent", [t]), "the dissent is resolved"


def case_ears_exclusions(e):
    "Check 4, of this harness's parser: one statement per requirement, by the I4 lexical exclusions."
    assert _ears("When a contact is stored, the system shall log it.") == ("the system", False)
    assert _ears("If the export fails, then the exporter shall retry once.") == ("the exporter", True)
    for two in ("Who? The system shall stop.", "Go! The system shall stop.",
                "The system shall stop.\nStart again.", "The system shall stop.\rStart again.",
                "The system shall stop.\tRestart.", "The\nsystem shall stop.",
                "When a contact\nis stored, the system shall log it.", "The system shall stop.\u2028Start again.",
                "The system shall stop\t.", "The system shall stop\n.", "When ready\t, the system shall stop."):
        assert _ears(two) is None, two


def case_optional_arrays(e):
    "Harness: I3 reads an omitted optional array as empty unless the engine tests it against None."
    s = e.ns["submission"]("0.4.0", "W-1", False)
    assert s.runner_outcomes == [] and s.valid_runs == [] and s.runs is None and s.declared is None
    assert e.item("INT-009", "capability").depends_on == []


def case_handoff_draft_is_complete(e):
    "Defect 11: a handoff draft gives a goal, reasons and invariants, and no items."
    draft = e.ns["draft_result"]
    stray = e.item("SYS-002", "component", ["SYS-001", "PRD-001"], owns=["src/a"], depends_on=["SYS-004"])
    for bad in (draft(True, "astra", "gpt", [], {}, None, None),
                draft(True, "astra", "gpt", [], {}, None, None, " ", ["why"], ["inv"]),
                draft(True, "astra", "gpt", [], {}, None, None, "goal", [], ["inv"]),
                draft(True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv", " "]),
                draft(True, "astra", "gpt", [], {}, None, None, "goal", ["why", ""], ["inv"]),
                draft(True, "astra", "gpt", [], {}, None, None, "goal", ["", "why"], ["inv"]),
                draft(True, "astra", "gpt", [], {}, None, None, "goal", ["why"], [" ", "inv"]),
                draft(True, "astra", "gpt", [], {}, None, None, "goal", ["why"], None),
                draft(True, "astra", "gpt", [], {}, None, None, "goal", ["why"], []),      # Codex V18
                draft(False, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]),  # Codex E21, V19
                draft(True, "astra", " ", [], {}, None, None, "goal", ["why"], ["inv"]),
                draft(True, "astra", "gpt", [stray], {}, None, None, "goal", ["why"], ["inv"])):
        e.drafts.append(bad)
        u = e.ns["generate"]("handoff", "system", [rev(e, "SYS-002")])
        assert u.outcome == "failed" and u.work_id is None and e.work == []
    e.drafts.append(draft(True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    u = e.ns["generate"]("agent", "system", [rev(e, "SYS-002")])
    assert u.outcome == "ok" and u.work_id is None and e.work == [], "only a handoff task publishes a handoff"
    e.drafts.append(draft(True, "astra", "gpt", [], {}, None, None, "goal", ["why", "and why"], ["inv", "inv 2"]))
    u = e.ns["generate"]("handoff", "system", [rev(e, "SYS-002")])
    h = e.work[-1]
    assert u.outcome == "ok" and u.work_id == h.work_id
    assert (h.goal, h.reasons, h.invariants) == ("goal", ["why", "and why"], ["inv", "inv 2"]), "stored as given"


def known_system_siblings_end_each_other(e):
    "Known, listed for the build (21): at the system tier a promoted sibling changes the slice and the sources."
    f = e.ns["item_rev"]("PRD-002", 1)
    one = e.item("SYS-005", "system_requirement", ["PRD-002"], "The system shall export nightly.")
    two = e.item("SYS-006", "system_requirement", ["PRD-002"], "The system shall export as CSV.")
    u, p = e.generate("derive", "system", [f], [one, two])
    a, b = (e.ns["state"](k) for k in u.outputs)
    assert e.ns["cascade"](a) and e.ns["cascade"](b)
    e.promote(u.outputs[0])
    assert not e.ns["cascade"](b), "the defect is closed: move this case to the passing ones"


def case_cowritten_dependency_is_waited_for(e):
    "Codex V1: inherited approval waits for every relative written with the revision, not only a parent."
    e.add("SYS-005", "external_system", ["PRD-002"])
    peer = e.item("SYS-005", "external_system", ["PRD-002"], "a reworked external system")
    part = e.item("SYS-006", "component", ["SYS-001", "PRD-002"], owns=["src/c"], depends_on=["SYS-005"])
    free = e.item("SYS-007", "component", ["SYS-001", "PRD-002"], owns=["src/d"], depends_on=[])
    u, p = e.generate("derive", "system", [rev(e, "PRD-002")], [peer, part, free])
    assert u.outcome == "ok"
    x, y, z = (e.ns["state"](k) for k in u.outputs)
    assert "SYS-005" not in ids(y.sources.items), "what it was written with is no recorded input"
    assert e.ns["cascade"](x) and e.ns["cascade"](z), "revisions that relate to nothing written with them"
    assert not e.ns["cascade"](y), "it depends on a revision that is not in force yet"


def case_cowritten_relatives_in_any_order(e):
    "Codex E12 and V2: a revision waits for each relative written with it, before or after it in the draft."
    e.add("USM-003", "flow", ["USM-001"])
    e.add("USM-005", "flow", ["USM-001"])
    one = e.item("USM-003", "flow", ["USM-001"], "a reworked first flow")
    story = e.item("USM-004", "story", ["USM-001", "USM-003", "USM-005"])
    two = e.item("USM-005", "flow", ["USM-001"], "a reworked second flow")
    u, p = e.generate("derive", "usm", [rev(e, "USM-001")], [one, story, two])
    assert u.outcome == "ok"
    s = e.ns["state"](u.outputs[1])
    assert not {"USM-003", "USM-005"} & set(ids(s.sources.items)), "neither flow is a recorded input"
    assert not e.ns["cascade"](s)
    e.promote(u.outputs[0])
    assert not e.ns["cascade"](s), "the flow drafted after the story is still pending"
    e.promote(u.outputs[2])
    assert e.ns["cascade"](s)


def case_cowritten_relative_drafted_later(e):
    "Codex E12: the story is drafted before the flow it sits in, and still waits for it."
    e.add("USM-003", "flow", ["USM-001"])
    story = e.item("USM-004", "story", ["USM-001", "USM-003"])
    flow = e.item("USM-003", "flow", ["USM-001"], "a reworked flow")
    u, p = e.generate("derive", "usm", [rev(e, "USM-001")], [story, flow])
    s = e.ns["state"](u.outputs[0])
    assert u.outcome == "ok" and "USM-003" not in ids(s.sources.items)
    assert not e.ns["cascade"](s)
    e.promote(u.outputs[1])
    assert e.ns["cascade"](s)


def case_in_force_through_a_run_of_editorial_revisions(e):
    "Codex V3: any number of editorial revisions keep a revision in force, and a rewrite ends it for good."
    u, f, s = written_together(e)
    e.promote(u.outputs[0])
    seen = []
    for text, editorial in (("A reworked flow.", True), ("A reworked flow, reworded.", True),
                            ("a flow nobody reviewed with the story", False), ("A flow nobody reviewed.", True)):
        e.change("USM-003", text, editorial=editorial)
        seen.append(e.ns["cascade"](s))
    assert seen == [True, True, False, False], seen


def case_import_candidate_needs_every_parent_in_force(e):
    "Codex E15 and V4: a candidate is ready while each parent, live or imported with it, is in force as read."
    e.add("DOM-002", "term", ["USM-002"])
    unit = e.item("SYS-005", "container", ["DOM-001"], container_layer="application")
    part = e.item("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/c"], depends_on=[])
    peer = e.item("SYS-007", "component", ["SYS-005", "DOM-002"], owns=["src/d"], depends_on=[])
    u, p = e.generate("import", None, [], [unit, part, peer], reason="scan",
                      evidence=evidence(e, "SYS-005", "SYS-006", "SYS-007"), summary=scan(e, 3))
    assert u.outcome == "ok"
    a, b, c = (e.ns["state"](k) for k in u.outputs)
    e.promote(u.outputs[0])
    assert e.ns["import_ready"](b) and e.ns["import_ready"](c)
    e.change("DOM-001", "a different term")           # the second parent of SYS-006, a live one
    assert not e.ns["import_ready"](b) and e.ns["import_ready"](c)
    e.change("SYS-005", "Container SYS-005.", editorial=True)
    assert e.ns["import_ready"](c), "an editorial revision of the imported parent keeps it in force"
    e.change("SYS-005", "a container nobody imported")  # the parent imported with SYS-007
    assert not e.ns["import_ready"](c)


def case_secondary_root_is_in_the_slice_alone(e):
    "Codex E13 and V5: every root is in the generation's slice, and a revision's sources hold only its relatives."
    e.add("INT-002", "capability", approved_by="DEC-002")
    roots = [rev(e, "INT-002", 2), rev(e, "INT-001")]
    u, p = e.generate("derive", "intent", list(roots), [e.item("INT-005", "scenario", ["INT-002"])])
    x = e.ns["state"](u.outputs[0])
    assert u.inputs.items == [rev(e, "INT-001"), rev(e, "INT-002", 2)]
    assert x.sources.items == [rev(e, "INT-002", 2)] and e.ns["cascade"](x)
    e.change("INT-001", "a different capability")     # the second root, no relative of the draft
    assert not e.ns["cascade"](x)


def case_inherited_approval_is_the_generating_triggers(e):
    "Codex V6: a draft inherits the decision that approved the trigger it was written from."
    u, x = derived_scenario(e, ["INT-001"])
    t = e.change("INT-001", "Capability INT-001.", editorial=True)
    e.ns["state"](t).approved_by = "DEC-002"          # the editorial revision took its own accept
    assert x.approved_by == "DEC-001" and e.ns["cascade"](x)
    x.approved_by = "DEC-009"                         # as if a decision on another matter had named the draft
    assert not e.ns["cascade"](x), "an approval that is not the trigger's is not inherited"


def case_slice_outside_a_revisions_sources(e):
    "Codex E13 and V7: a derivation's slice holds design descendants, and their items, records and code all count."
    artifact, record = e.ns["artifact"], e.ns["decision_record"]
    e.code.artifacts.append(artifact("src/b/lib.rs", "h1", "code", "astra", "gpt"))
    u, p = e.generate("derive", "usm", [rev(e, "PRD-001")], [e.item("USM-005", "epic", ["PRD-001"])])
    x = e.ns["state"](u.outputs[0])
    assert u.outcome == "ok" and "SYS-004" in ids(u.inputs.items) and "SYS-004" not in ids(x.sources.items)
    assert [f[0] for f in u.inputs.code] == ["src/b/lib.rs"] and x.sources.code == []
    assert e.ns["cascade"](x)
    e.code.artifacts[0] = artifact("src/b/lib.rs", "h2", "code", "astra", "gpt")
    assert not e.ns["cascade"](x), "the code of a design descendant"
    e.code.artifacts[0] = artifact("src/b/lib.rs", "h1", "code", "astra", "gpt")
    assert e.ns["cascade"](x)
    e.records.append(record("ADR-001", ["SYS-004"], [], None, None, "why SYS-004"))
    assert not e.ns["cascade"](x), "a decision record about a design descendant"
    e.records.pop()
    assert e.ns["cascade"](x)
    e.change("SYS-004", "a different component")
    assert not e.ns["cascade"](x), "the design descendant itself"


def case_pending_root_is_the_recorded_source(e):
    "Codex E14 and V8: a revision under a pending root records that revision, not the live one beneath it."
    first = e.item("INT-001", "capability", [], "a sharper capability")
    u, p = e.generate("agent", "intent", [rev(e, "INT-001")], [first], reason="sharper")
    root = u.outputs[0]
    assert root == rev(e, "INT-001", 2) and e.ns["current"]("INT-001").revision == 1
    child = e.item("INT-005", "scenario", ["INT-001"])
    v, p = e.generate("agent", "intent", [root], [child], reason="a scenario for it")
    assert v.outcome == "ok" and e.ns["state"](v.outputs[0]).sources.items == [root]
    req = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall import contacts.")
    w, p = e.generate("import", None, [root], [req], reason="scan", evidence=evidence(e, "PRD-003"),
                      summary=scan(e, 1))
    y = e.ns["state"](w.outputs[0])
    assert w.outcome == "ok" and y.sources.items == [root] and not e.ns["import_ready"](y)
    e.promote(root)
    assert e.ns["import_ready"](y)


def dissent(e, t, note="too broad", agrees=False, gap=None):
    "Append a review of the revision on its current inputs and return its key."
    c = e.ns["open_change"](entry_tier=e.ns["tier"](t.id))
    c.reviews.append(e.ns["review"](t, e.ns["context"](e.ns["state"](t)), "neon", "gemini", agrees, None, note, gap))
    return f"{c.id}/reviews/0"


def case_rewrite_records_its_own_relatives(e):
    "Codex V9: a repair, an upward proposal and a round record what the rewrite relates to, not the task's slice."
    text = "The system shall store contacts."
    for task in ("repair", "upward"):
        again = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store every contact.")
        u, p = e.generate(task, "prd", [rev(e, "PRD-001")], [again], reason="tidy")
        assert u.outcome == "ok" and len(u.inputs.items) > 2, task
        assert e.ns["state"](u.outputs[0]).sources.items == [rev(e, "INT-001")], task
    req = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall merge contacts.")
    u, p = e.generate("derive", "prd", [rev(e, "INT-001")], [req])
    dissent(e, u.outputs[0])
    again = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall merge two contacts.")
    v, p = e.generate("round", "prd", [u.outputs[0]], [again], reason="narrowed")
    assert v.outcome == "ok" and len(v.inputs.items) > 1
    assert e.ns["state"](v.outputs[0]).sources.items == [rev(e, "INT-001")]


def case_departure_is_a_recorded_source(e):
    "Codex E17 and V10: the default a revision departs from is among its sources."
    e.add("INT-004", "constraint", constraint_type="default")
    req = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall merge contacts.",
                 departs_from=["INT-004"])
    u, p = e.generate("derive", "prd", [rev(e, "INT-001")], [req])
    x = e.ns["state"](u.outputs[0])
    assert u.outcome == "ok" and x.sources.items == [rev(e, "INT-001"), rev(e, "INT-004")]
    assert e.ns["cascade"](x)


def case_human_edit_has_no_sources(e):
    "Codex V12: a human edit enters as a pending revision with no author and no recorded sources."
    e.edits.append((None, e.item("INT-009", "capability")))
    e.ns["reconcile"](set(), "intent", None, [], [], [])
    (x,) = e.ns["pending"]("INT-009")
    assert (x.origin, x.author, x.sources, x.imported) == ("human", None, None, None)
    assert not e.ns["lineage"](x) and not e.ns["cascade"](x)


def case_import_boundary_separates_only_what_it_read(e):
    "Codex V13: an import's trust boundary may separate only a container the import read."
    nfr = e.item("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    line = e.item("SYS-007", "trust_boundary", ["PRD-007"], separates=["SYS-001"])
    ev = evidence(e, "PRD-007", "SYS-007")
    u, p = e.generate("import", None, [], [nfr, line], reason="scan", evidence=ev, summary=scan(e, 2))
    assert unread(e, u, p, "SYS-001") and u.outcome == "failed" and u.outputs == []
    u, p = e.generate("import", None, [rev(e, "SYS-001")], [nfr, line], reason="scan", evidence=ev,
                      summary=scan(e, 2))
    assert u.outcome == "ok", "the same draft once the container is a root"


def case_rewrite_takes_no_unread_live_parent(e):
    "Codex V14: a repair, an upward proposal and a round may not add a live parent the task did not read."
    def attempt(task, root, id, text):
        wide = e.item(id, "functional_requirement", ["INT-001", "INT-002"], text)
        u, p = e.generate(task, "prd", [root], [wide], reason="tidy")
        assert unread(e, u, p, "INT-002") and u.outcome == "failed" and u.outputs == [], task
        u, p = e.generate(task, "prd", [root], [e.item(id, "functional_requirement", ["INT-001"], text)],
                          reason="tidy")
        assert u.outcome == "ok", task
    attempt("repair", rev(e, "PRD-001"), "PRD-001", "The system shall store contacts.")
    attempt("upward", rev(e, "PRD-001"), "PRD-001", "The system shall store contacts.")
    req = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall merge contacts.")
    u, p = e.generate("derive", "prd", [rev(e, "INT-001")], [req])
    dissent(e, u.outputs[0])
    attempt("round", u.outputs[0], "PRD-003", "The system shall merge two contacts.")


def case_round_has_one_root_even_when_two_dissent(e):
    "Codex V15: two revisions with open dissent take two rounds, never one."
    a = e.item("INT-005", "scenario", ["INT-001"])
    b = e.item("INT-006", "scenario", ["INT-001"])
    u, p = e.generate("derive", "intent", [rev(e, "INT-001")], [a, b])
    dissent(e, u.outputs[0], "A is too broad")
    dissent(e, u.outputs[1], "B is too broad")
    assert refused(e, "round", "intent", [u.outputs[0], u.outputs[1]])
    assert not refused(e, "round", "intent", [u.outputs[1]])


def case_round_answers_only_the_latest_review(e):
    "Codex E20 and V16: once a later review on the same inputs agrees, the earlier dissent asks for no round."
    u, x = derived_scenario(e, ["INT-001"])
    dissent(e, u.outputs[0])
    assert not refused(e, "round", "intent", [u.outputs[0]])
    dissent(e, u.outputs[0], "fine now", agrees=True)
    assert refused(e, "round", "intent", [u.outputs[0]])


def case_round_answers_dissent_not_a_gap(e):
    "Codex E19 and V17: a round answers dissent, on a current revision too, whether or not the review names a gap."
    t = rev(e, "INT-002")
    dissent(e, t, "fine, but", agrees=True, gap="the export format is not stated")
    assert e.ns["unresolved"](e.ns["latest_review"](e.ns["state"](t)), "gap")
    assert refused(e, "round", "intent", [t]), "a gap beside agreement is not dissent"
    key = dissent(e, t, "too broad", gap="the export format is not stated")
    again = e.item("INT-002", "capability", [], "a narrower capability")
    v, p = e.generate("round", "intent", [t], [again], reason="narrowed")
    assert v.outcome == "ok" and p.review == key


def case_import_stores_each_candidates_evidence(e):
    "Codex E16: each imported revision keeps the evidence given for it."
    unit = e.item("SYS-005", "container", ["DOM-001"], container_layer="application")
    part = e.item("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/c"], depends_on=[])
    ev = {"SYS-005": e.ns["import_evidence"](0.8, ["src/a.rs"], []),
          "SYS-006": e.ns["import_evidence"](0.4, ["src/c.rs"], ["one caller only"])}
    u, p = e.generate("import", None, [], [unit, part], reason="scan", evidence=ev, summary=scan(e, 2))
    assert u.outcome == "ok" and ev["SYS-005"] != ev["SYS-006"]
    assert [e.ns["state"](k).imported for k in u.outputs] == [ev["SYS-005"], ev["SYS-006"]]


def case_rootless_import_takes_new_ids(e):
    "Codex V30: an import without roots may not take the ID of an item it read either."
    taken = e.item("INT-003", "constraint", [], "another limit", constraint_type="limit")
    u, p = e.generate("import", None, [], [taken], reason="scan", evidence=evidence(e, "INT-003"),
                      summary=scan(e, 1))
    assert u.outcome == "failed" and u.outputs == [] and not e.ns["pending"]("INT-003")
    fresh = e.item("INT-004", "constraint", [], "another limit", constraint_type="limit")
    u, p = e.generate("import", None, [], [fresh], reason="scan", evidence=evidence(e, "INT-004"),
                      summary=scan(e, 1))
    assert u.outcome == "ok"


def case_generation_records_its_task(e):
    "A generation keeps the draft's reason and scan, and its revisions take their origin from the task."
    def origin(task, tier, root, item, **kw):
        u, p = e.generate(task, tier, [root], [item], **kw)
        assert u.outcome == "ok" and u.reason == kw.get("reason") and u.summary == kw.get("summary"), task
        return u.outputs[0], e.ns["state"](u.outputs[0]).origin
    root = rev(e, "PRD-001")
    again = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store every contact.")
    assert origin("repair", "prd", root, again, reason="tidy")[1] == "agent"
    assert origin("upward", "prd", root, again, reason="a wider need")[1] == "upward"
    assert origin("agent", "prd", root, again, reason="sharper")[1] == "agent"
    new = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall merge contacts.")
    t, made = origin("derive", "prd", rev(e, "INT-001"), new)
    assert made == "downward"
    dissent(e, t)
    narrow = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall merge two contacts.")
    assert origin("round", "prd", t, narrow, reason="narrowed")[1] == "agent"
    cand = e.item("DOM-002", "term", ["PRD-001"])
    assert origin("import", None, root, cand, reason="scan", evidence=evidence(e, "DOM-002"),
                  summary=scan(e, 1))[1] == "import"


def case_derivation_adopts_an_existing_item(e):
    "A derivation may rewrite an existing item into a child of its trigger, and the rewrite inherits."
    e.add("INT-006", "scenario", ["INT-002"])
    adopted = e.item("INT-006", "scenario", ["INT-001", "INT-002"], "a scenario for both capabilities")
    u, p = e.generate("derive", "intent", [rev(e, "INT-001")], [adopted])
    assert u.outcome == "ok" and e.ns["cascade"](e.ns["state"](u.outputs[0]))


def case_every_relation_to_a_cowritten_revision_is_waited_for(e):
    "A revision waits for what it departs from or separates as it does for a parent written with it."
    e.add("INT-004", "constraint", ["INT-001"], constraint_type="default")
    default = e.item("INT-004", "constraint", ["INT-001"], "a reworked default", constraint_type="default")
    scenario = e.item("INT-005", "scenario", ["INT-001"], departs_from=["INT-004"])
    u, p = e.generate("derive", "intent", [rev(e, "INT-001")], [default, scenario])
    x = e.ns["state"](u.outputs[1])
    assert u.outcome == "ok" and not e.ns["cascade"](x)
    e.promote(u.outputs[0])
    assert e.ns["cascade"](x)
    unit = e.item("SYS-001", "container", ["PRD-001"], "a reworked container", container_layer="application")
    line = e.item("SYS-008", "trust_boundary", ["PRD-001"], separates=["SYS-001"])
    rule = e.item("SYS-009", "system_requirement", ["PRD-001"], "The system shall log each stored contact.")
    u, p = e.generate("derive", "system", [rev(e, "PRD-001")], [unit, line, rule])
    assert u.outcome == "ok"
    assert not e.ns["cascade"](e.ns["state"](u.outputs[1])), "the container it separates is still pending"
    assert e.ns["cascade"](e.ns["state"](u.outputs[2])), "a revision written beside them that relates to neither"


def case_draft_names_its_model_and_family(e):
    "Codex V32: a draft whose model or family is missing or blank is refused whole."
    for model, family in ((" ", "gpt"), ("astra", " "), (None, "gpt"), ("astra", None), ("astra", "gpt")):
        e.drafts.append(e.ns["draft_result"](True, model, family, [e.item("INT-005", "scenario", ["INT-001"])],
                                             {}, None, None))
        u = e.ns["generate"]("derive", "intent", [rev(e, "INT-001")])
        if (model, family) == ("astra", "gpt"):
            assert u.outcome == "ok" and len(u.outputs) == 1
        else:
            assert u.outcome == "failed" and u.outputs == [] and not e.ns["pending"]("INT-005"), (model, family)


def dependent_component(e):
    "A new component beside SYS-002 that depends on SYS-004: its sources hold SYS-004 and no part of SYS-002."
    new = e.item("SYS-005", "component", ["SYS-001", "PRD-002"], owns=["src/c"], depends_on=["SYS-004"])
    u, p = e.generate("derive", "system", [rev(e, "PRD-002")], [new])
    assert u.outcome == "ok"
    return e.ns["state"](u.outputs[0])


def each_change_ends_approval(e, x, field, changes):
    "Every listed replacement in the accepted code ends the inherited approval, and undoing it restores it."
    assert e.ns["cascade"](x)
    rows = getattr(e.code, field)
    for n, new in changes:
        old, rows[n] = rows[n], new
        assert not e.ns["cascade"](x), (field, n)
        rows[n] = old
        assert e.ns["cascade"](x), (field, n)


def case_code_paths_of_a_relative(e):
    "Codex V24, of this harness's `paths_for`: owned and linked paths, their tests and what those tests exercise."
    artifact, link, test, sig = (e.ns[k] for k in ("artifact", "link", "test", "sig"))
    paths = ["src/a/api.rs", "src/a/guard.rs", "src/a/lib.rs", "src/b/lib.rs", "src/bb/lib.rs", "src/q/util.rs",
             "tests/b.rs", "tests/tagged.rs"]
    e.code.artifacts += [artifact(p, "h1", "test" if p.startswith("tests") else "code", "astra", "gpt")
                         for p in paths]
    e.code.links.append(link("assertion", "src/a/guard.rs", 7, "PRD-001", []))
    e.code.tests += [test("t1", "tests/b.rs", ["src/b/lib.rs", "src/q/util.rs"], []),
                     test("t2", "tests/tagged.rs", [], ["ears:PRD-002"])]
    e.code.declared.append(sig("a::export", "src/a/api.rs", "pub fn export()", ["PRD-002"]))
    x = dependent_component(e)
    reached = [p for p in paths if p not in ("src/a/lib.rs", "src/bb/lib.rs")]
    assert [f[0] for f in x.sources.code] == reached, "all but an unrelated component's file and a namesake folder"
    each_change_ends_approval(e, x, "artifacts", [(n, artifact(p, "h2", e.code.artifacts[n].role, "astra", "gpt"))
                                                  for n, p in enumerate(paths) if p in reached])
    e.code.artifacts[2] = artifact("src/a/lib.rs", "h2", "code", "astra", "gpt")
    assert e.ns["cascade"](x)


def case_code_fingerprint_of_a_relative(e):
    "Codex V25, of this harness's `fingerprints`: hash, role, authorship, tests, declarations and links all count."
    artifact, link, test, sig = (e.ns[k] for k in ("artifact", "link", "test", "sig"))
    e.code.artifacts.append(artifact("src/b/lib.rs", "h1", "code", "astra", "gpt"))
    e.code.declared.append(sig("b::screen", "src/b/lib.rs", "pub fn screen()", ["UX-001"]))
    e.code.tests.append(test("t1", "src/b/lib.rs", ["src/b/lib.rs"], ["ears:PRD-001"]))
    e.code.links.append(link("assertion", "src/b/lib.rs", 7, "PRD-001", []))
    x = dependent_component(e)
    assert [f[0] for f in x.sources.code] == ["src/b/lib.rs"]
    each_change_ends_approval(e, x, "artifacts", [(0, artifact("src/b/lib.rs", "h2", "code", "astra", "gpt")),
                                                  (0, artifact("src/b/lib.rs", "h1", "test", "astra", "gpt")),
                                                  (0, artifact("src/b/lib.rs", "h1", "code", "neon", "gpt")),
                                                  (0, artifact("src/b/lib.rs", "h1", "code", "astra", "gemini"))])
    each_change_ends_approval(e, x, "declared", [
        (0, sig("b::screen", "src/b/lib.rs", "pub fn screen()", ["SYS-003"])),
        (0, sig("b::screen", "src/b/lib.rs", "pub fn screen(n: u8)", ["UX-001"])),
        (0, sig("b::view", "src/b/lib.rs", "pub fn screen()", ["UX-001"]))])
    each_change_ends_approval(e, x, "tests", [(0, test("t1", "src/b/lib.rs", ["src/b/lib.rs"], ["ears:PRD-002"])),
                                              (0, test("t9", "src/b/lib.rs", ["src/b/lib.rs"], ["ears:PRD-001"]))])
    each_change_ends_approval(e, x, "links", [(0, link("assertion", "src/b/lib.rs", 8, "PRD-001", [])),
                                              (0, link("assertion", "src/b/lib.rs", 7, "PRD-002", []))])


def case_human_change_beside_a_pending_revision(e):
    "Codex V31, of this harness's `add`: a human change beside a pending revision takes the next unused number."
    u, f, s = written_together(e)
    t = e.change("USM-003", "a flow the human rewrote")
    assert t == rev(e, "USM-003", 3) and u.outputs[0] == rev(e, "USM-003", 2)
    assert f.lifecycle == "retired", "I9 `promote`: the revision that becomes current retires the pending one"
    assert e.ns["revision_view"](u.outputs[0]).text == "a reworked flow"
    assert not e.ns["cascade"](s), "the flow written with the story is not the one in force"


def first(e, id):
    "Put an item's revisions first in the store, so that every scan of the graph meets it first."
    e.store = dict(sorted(e.store.items(), key=lambda kv: kv[0][0] != id))


def case_graph_scans_read_every_item(e):
    "A rule that scans the live graph gives the same answer wherever an item stands in it."
    e.add("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    e.add("SYS-007", "trust_boundary", ["PRD-007"], separates=["SYS-001"])
    first(e, "SYS-007")
    assert next(iter(e.ns["live_graph"]())) == "SYS-007"
    assert "SYS-007" in ids(e.ns["context"](e.ns["state"](rev(e, "SYS-001"))).items), "a boundary that separates it"
    first(e, "INT-003")
    assert "INT-003" in e.ns["basis"]({"PRD-001"}, e.ns["live_graph"]()), "a constraint that binds it"
    assert start(e, "derive", "prd", "INT-001") == ["INT-001", "INT-003"], "a constraint in a slice below intent"
    first(e, "USM-001")
    g = e.ns["live_graph"]()
    assert sorted(j.id for j in e.ns["children"](g["PRD-001"], g)) == ["SYS-001", "SYS-002", "USM-001"]


def case_basis_holds_interfaces_and_requirements(e):
    "An item's basis holds its interface and system-requirement children, and skips a relative that is not live."
    e.add("SYS-010", "interface", ["SYS-004"])
    e.add("SYS-011", "system_requirement", ["SYS-004"], "The exporter shall write CSV.")
    e.add("SYS-012", "interface", ["SYS-004"])
    basis, live = e.ns["basis"], e.ns["live_graph"]
    assert {"SYS-010", "SYS-011", "SYS-012"} <= basis({"SYS-004"}, live())
    assert "SYS-002" not in basis({"SYS-001"}, live()), "a component is no input of its container"
    e.change("INT-002", "gone", removed=True)
    assert basis({"PRD-002"}, live()) == {"PRD-002", "INT-003"}


def case_handoff_of_an_interface(e):
    "A handoff reads the criteria of its slice, and is stale once its governing item is removed."
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    e.ns["generate"]("handoff", "system", [rev(e, "SYS-003")])
    h, p = e.work[-1], e.packs[-1]
    assert h.criteria == ["PRD-001"] and "PRD-001" in ids(p.near), "a requirement two steps above the root"
    assert e.ns["slice_current"](h, e.ns["live_graph"](), e.code)
    e.change("SYS-003", "gone", removed=True)
    assert not e.ns["slice_current"](h, e.ns["live_graph"](), e.code)


def case_later_roots_are_read_as_named(e):
    "A task's later roots count as its first does: a pending one shows its own revision and its base."
    e.add("INT-004", "scenario", ["INT-001"])
    e.add("INT-006", "scenario", ["INT-002"])
    u, p = e.generate("agent", "intent", [rev(e, "INT-004")],
                      [e.item("INT-004", "scenario", ["INT-001"], "a second take")], reason="sharper")
    v, p = e.generate("agent", "intent", [rev(e, "INT-006")],
                      [e.item("INT-006", "scenario", ["INT-002"], "another second take")], reason="sharper")
    a, b = u.outputs[0], v.outputs[0]
    joined = e.item("INT-007", "scenario", ["INT-004", "INT-006"])
    w, p = e.generate("agent", "intent", [a, b], [joined], reason="joined")
    assert w.outcome == "ok" and p.targets == [a, b] and p.bases == [rev(e, "INT-004"), rev(e, "INT-006")]
    assert [t for t in w.inputs.items if t.id in ("INT-004", "INT-006")] == [a, b]
    sources = e.ns["state"](w.outputs[0]).sources.items
    assert sources == [rev(e, "INT-001"), rev(e, "INT-002"), a, b]


def case_common_items(e):
    "Closed 1: common are the intent tier for intent work, constraints and terms below it, and the design for design."
    e.add("PRD-005", "product_constraint", ["INT-003"], "The system shall run in one region.",
          container_layer="application")
    e.add("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    e.add("DOM-002", "bounded_context", ["USM-002"])
    u, p = e.generate("agent", "intent", [rev(e, "INT-001")], [], reason="none")
    assert ids(p.common) == ["INT-001", "INT-002", "INT-003"]
    u, p = e.generate("agent", "prd", [rev(e, "PRD-001")], [], reason="none")
    assert ids(p.common) == ["DOM-001", "INT-003"]
    u, p = e.generate("agent", "system", [rev(e, "SYS-002")], [], reason="none")
    assert ids(p.common) == ["DOM-001", "DOM-002", "INT-003", "PRD-005", "PRD-007",
                             "SYS-001", "SYS-002", "SYS-003", "SYS-004"]


def case_latest_review_is_of_the_revision(e):
    "A review of another revision is not this one's, even where the two are judged on the same inputs."
    e.add("INT-004", "capability")
    e.add("INT-005", "scenario", ["INT-004"])
    parent, child = (e.ns["state"](rev(e, k)) for k in ("INT-004", "INT-005"))
    assert e.ns["same"](e.ns["context"](parent), e.ns["context"](child)), "a parent and its only child"
    dissent(e, rev(e, "INT-005"))
    assert e.ns["latest_review"](child) is not None and e.ns["latest_review"](parent) is None
    assert refused(e, "round", "intent", [rev(e, "INT-004")])


def known_round_after_a_reject_through_the_dispute(e):
    "Known, listed for the build (43): a round is admitted after a human has rejected the revision through its dispute."
    t = rev(e, "INT-002")
    key = dissent(e, t)
    c = e.log[-1]
    c.attention.append(e.ns["attention_entry"]("ATT-001", "dispute", [t], [], [key], ["accept", "reject", "defer"]))
    c.decisions.append(e.ns["decision"]("DEC-002", "a human", "reject", [t], "ATT-001", ["INT-002"],
                                        "too broad indeed", key))
    assert e.ns["replacing"](e.ns["state"](t)), "the pass asks for a repair of this revision"
    assert not refused(e, "round", "intent", [t]), "the defect is closed: move this case to the passing ones"


def run(source, stop=False):
    """Run every case on the implementation text: [(name, error or None)]."""
    out = []
    for name, case in list(globals().items()):
        if name.startswith(("case_", "known_")):
            try:
                case(project(source))
                out.append((name, None))
            except Exception as err:  # an assertion, or a case that strays outside the harness
                out.append((name, f"{type(err).__name__}: {err}"))
                if stop:
                    break
    return out


# ------------------------------------------------------------- mutations

# label -> (text in the implementation file, replacement)
NAMED = {
    "import ID check removed": (
        "                               or drafted & read):",
        "                               or False):"),
    "every revision records the first one's relatives": (
        "revision_basis(i,own,roots,g.copy(),a),",
        "revision_basis(z.items[0],own,roots,g.copy(),a),"),
    "separates dropped from relatives": (
        "    return i.derives_from + i.depends_on + i.departs_from + i.separates",
        "    return i.derives_from + i.depends_on + i.departs_from"),
    "design closure over a revision's relatives": (
        "    return capture(basis(set(relatives(i)) - own,g),g,a)",
        "    return capture(basis(design(set(relatives(i)) - own,g),g),g,a)"),
    "design limited to one hop": (
        "    return closure(set(ids) & g.keys(),\n"
        "                   lambda k: [p.id for p in children(g[k],g) if tier(p.id) == \"system\"])",
        "    return (set(ids) & g.keys()) | {p.id for k in set(ids) & g.keys()"
        " for p in children(g[k],g) if tier(p.id) == \"system\"}"),
    "roots sorted in place": (
        "    r = latest_review(state(roots[0])) if task == \"round\" else None",
        "    roots.sort()\n    r = latest_review(state(roots[0])) if task == \"round\" else None"),
    "pack near dropped from read set": (
        "    read = ids_of(u.inputs.items + p.common + p.near + p.targets)",
        "    read = ids_of(u.inputs.items + p.common + p.targets)"),
    "slice dropped from read set": (
        "    read = ids_of(u.inputs.items + p.common + p.near + p.targets)",
        "    read = ids_of(p.common + p.near + p.targets)"),
    "any existing parent allowed": (
        "        if not (set(relatives(i)) <= read | drafted and set(i.derives_from) <= read | earlier):",
        "        if not (set(relatives(i)) - set(i.derives_from) <= read | drafted"
        " and set(i.derives_from) <= g.keys() | read | earlier):"),
    "repair, round, upward exempt": (
        "        if not (set(relatives(i)) <= read | drafted and",
        "        if u.task not in (\"repair\",\"round\",\"upward\") and not (set(relatives(i)) <= read | drafted and"),
    "drafted for every task": (
        "    drafted = {i.id for i in z.items} if u.task == \"import\" else set()",
        "    drafted = {i.id for i in z.items}"),
    "earlier instead of drafted": (
        "        if not (set(relatives(i)) <= read | drafted and",
        "        if not (set(relatives(i)) <= read | earlier and"),
    "evidence map merely nonempty": (
        "            if not z.evidence.get(i.id):",
        "            if not z.evidence:"),
    "any root as trigger in admissible": (
        "            if u.roots[0].id not in parents:",
        "            if not ids_of(u.roots) & set(parents):"),
    "any root as trigger in cascade": (
        "    if not (i.removed or u.roots[0].id in i.derives_from):",
        "    if not (i.removed or ids_of(u.roots) & set(i.derives_from)):"),
    "removal returns early in cascade": (
        "    if not (i.removed or u.roots[0].id in i.derives_from):\n        return False",
        "    if i.removed:\n        return True\n    if u.roots[0].id not in i.derives_from:\n        return False"),
    "trigger-parent check removed from cascade": (
        "    if not (i.removed or u.roots[0].id in i.derives_from):\n        return False\n",
        ""),
    "a revision's own inputs not compared in cascade": (
        "\n            and same(x.sources,revision_basis(i,ids_of(u.outputs),roots,g,a)))",
        ")"),
    "the generation's slice not compared in cascade": (
        "            and same(u.inputs,generation_basis(u.task,u.tier,roots,g,a))\n",
        ""),
    "revisions written together are inputs of one another": (
        "    return capture(basis(set(relatives(i)) - own,g),g,a)",
        "    return capture(basis(set(relatives(i)),g),g,a)"),
    "a co-written relative need not be in force": (
        "    if not all(in_force(k) for k in u.outputs if k.id in relatives(i)):\n        return False\n",
        ""),
    "every co-written revision must be in force": (
        "    if not all(in_force(k) for k in u.outputs if k.id in relatives(i)):",
        "    if not all(in_force(k) for k in u.outputs if k.id != i.id):"),
    "a round may have several roots": (
        "        require(len(roots) == 1 and unresolved(",
        "        require(len(roots) >= 1 and unresolved("),
    "a round needs no dissent": (
        "        require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),\"dispute\"))",
        "        require(len(roots) == 1 and latest_review(state(roots[0])) is not None)"),
    "a round ignores a human ruling": (
        "        require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),\"dispute\"))",
        "        r = latest_review(state(roots[0])) if len(roots) == 1 else None\n"
        "        require(r is not None and not r.agrees)"),
    "a handoff draft is taken unchecked": (
        "    if z.ok and task == \"handoff\" and briefed(z):",
        "    if z.ok and task == \"handoff\" and known(z):"),
    "roots not projected into a revision's inputs": (
        "    for k in roots:\n        g[k.id] = revision_view(k)\n"
        "    return capture(basis(set(relatives(i)) - own,g),g,a)",
        "    return capture(basis(set(relatives(i)) - own,g),g,a)"),
    # the edits Codex proposed in its diff check of 535dbf5 (rows E12-E22, V1-V19, V30)
    'inherited approval waits only for the parents written with it': (
        '    if not all(in_force(k) for k in u.outputs if k.id in relatives(i)):',
        '    if not all(in_force(k) for k in u.outputs if k.id in i.derives_from):'),
    "only the generation's first revision is waited for": (
        '    if not all(in_force(k) for k in u.outputs if k.id in relatives(i)):',
        '    if not all(in_force(k) for k in u.outputs[:1] if k.id in relatives(i)):'),
    'sources leave out only the items written earlier': (
        ('        own = {i.id for i in z.items}\n'
         '        for i in z.items:\n'),
        ('        own = set()\n'
         '        for i in z.items:\n'
         '            own.add(i.id)\n')),
    'one editorial revision at most': (
        '    while a.id == b.id and b.revision > a.revision and editorial(state(b)):',
        '    if a.id == b.id and b.revision > a.revision and editorial(state(b)):'),
    "in force by the latest revision's editorial flag": (
        '    return bool(h and equivalent(t,ref(h)))',
        '    return bool(h and (t == ref(h) or (h.revision > t.revision and editorial(h))))'),
    'import_ready checks the first parent only': (
        '    return all(p in intended and in_force(intended[p]) for p in revision_view(x).derives_from)',
        ('    return all(p in intended and in_force(intended[p]) for p in'
         ' revision_view(x).derives_from[:1])')),
    'any current revision of a co-imported parent will do': (
        '    return all(p in intended and in_force(intended[p]) for p in revision_view(x).derives_from)',
        ('    return all(p in intended and (in_force(intended[p]) or (intended[p] in u.outputs and'
         ' current(p) is not None)) for p in revision_view(x).derives_from)')),
    "secondary roots left out of the generation's slice": (
        ('    ids = ids_of(roots)\n'
         '    if task != "handoff" and t != "intent":'),
        ('    ids = ids_of(roots[:1])\n'
         '    if task != "handoff" and t != "intent":')),
    "every root added to a revision's sources": (
        '    return capture(basis(set(relatives(i)) - own,g),g,a)',
        '    return capture(basis((set(relatives(i)) | ids_of(roots)) - own,g),g,a)'),
    "the current trigger's decision, not the generating one's": (
        '    return (state(u.roots[0]).approved_by == x.approved_by',
        '    return (current(u.roots[0].id).approved_by == x.approved_by'),
    'the slice compared only for a removal': (
        ('            and same(u.inputs,generation_basis(u.task,u.tier,roots,g,a))\n'),
        ('            and (not i.removed or same(u.inputs,generation_basis(u.task,u.tier,roots,g,a)))\n')),
    'the slice compared by its items alone': (
        ('            and same(u.inputs,generation_basis(u.task,u.tier,roots,g,a))\n'),
        ('            and same(snapshot(u.inputs.items,[],[]),'
         'snapshot(generation_basis(u.task,u.tier,roots,g,a).items,[],[]))\n')),
    "design descendants left out of a derivation's slice": (
        ('                    or (p.kind == "system_requirement" and system_subject(p))))}\n'
         '    return slice(ids,g,a)'),
        ('                    or (p.kind == "system_requirement" and system_subject(p))))}\n'
         '    return slice(ids,g,a) if task == "handoff" else capture(basis(ids,g),g,a)')),
    'a pending root projected only where no revision is live': (
        ('    for k in roots:\n'
         '        g[k.id] = revision_view(k)\n'
         '    return capture(basis(set(relatives(i)) - own,g),g,a)'),
        ('    for k in roots:\n'
         '        g.setdefault(k.id,revision_view(k))\n'
         '    return capture(basis(set(relatives(i)) - own,g),g,a)')),
    'repair, upward and round revisions record the whole slice': (
        ('            x ='
         ' create(i,origin,model_ref(z.model,z.family),revision_basis(i,own,roots,g.copy(),a),'),
        ('            x = create(i,origin,model_ref(z.model,z.family),b if task in'
         ' ("repair","upward","round") else revision_basis(i,own,roots,g.copy(),a),')),
    "departures left out of a revision's sources": (
        '    return capture(basis(set(relatives(i)) - own,g),g,a)',
        '    return capture(basis(set(relatives(i)) - set(i.departs_from) - own,g),g,a)'),
    "a revision's sources recorded in reverse": (
        '    return capture(basis(set(relatives(i)) - own,g),g,a)',
        ('    b = capture(basis(set(relatives(i)) - own,g),g,a)\n'
         '    return snapshot(b.items[::-1],b.records,b.code)')),
    'a human edit recorded with empty sources': (
        '            create(i,"human",None,None,None)',
        '            create(i,"human",None,[],None)'),
    'separates not checked at admission': (
        '        if not (set(relatives(i)) <= read | drafted and',
        '        if not (set(relatives(i)) - set(i.separates) <= read | drafted and'),
    'repair, round and upward may relate to any live item': (
        '    drafted = {i.id for i in z.items} if u.task == "import" else set()',
        ('    drafted = {i.id for i in z.items} if u.task == "import" else set()\n'
         '    if u.task in ("repair","round","upward"):\n'
         '        read |= g.keys()')),
    'a round whose roots all dissent': (
        '        require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))',
        ('        require(bool(roots) and all(unresolved(latest_review(state(k)),"dispute") for k'
         ' in roots))')),
    'a round answers any dissent on current inputs': (
        '        require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))',
        ('        require(len(roots) == 1 and any(unresolved(v,"dispute") for v in history("reviews")\n'
         '                if v.target == roots[0] and same(v.basis,context(state(roots[0])))))')),
    'a gap alone admits a round': (
        '        require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))',
        ('        require(len(roots) == 1 and (unresolved(latest_review(state(roots[0])),"dispute")\n'
         '                or unresolved(latest_review(state(roots[0])),"gap")))')),
    'a dissent that names a gap is refused': (
        '        require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))',
        ('        require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute")\n'
         '                and not latest_review(state(roots[0])).gap)')),
    'a round only on a pending revision': (
        '        require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))',
        ('        require(len(roots) == 1 and state(roots[0]).lifecycle == "pending"\n'
         '                and unresolved(latest_review(state(roots[0])),"dispute"))')),
    'a handoff stores reasons and invariants swapped': (
        ('z.goal,z.reasons,\n'
         '                    sorted(criteria(b)),sorted(scope_paths(b)),z.invariants)'),
        ('z.goal,z.invariants,\n'
         '                    sorted(criteria(b)),sorted(scope_paths(b)),z.reasons)')),
    'a handoff draft may leave its invariants empty': (
        '            and all(v and all(nonblank(s) for s in v) for v in (z.reasons,z.invariants)))',
        ('            and all(v and all(nonblank(s) for s in v) for v in (z.reasons,))\n'
         '            and z.invariants is not None and all(nonblank(s) for s in z.invariants))')),
    'a failed handoff draft is published': (
        '    if z.ok and task == "handoff" and briefed(z):',
        '    if task == "handoff" and briefed(z):'),
    'import evidence dropped at creation': (
        '                       z.evidence.get(i.id))',
        '                       None)'),
    "lineage compares the author's model alone": (
        '            and x.author == model_ref(u.model,u.family))',
        '            and x.author.model == u.model)'),
    "lineage compares the author's family alone": (
        '            and x.author == model_ref(u.model,u.family))',
        '            and x.author.family == u.family)'),
    'a rootless import may reuse an ID': (
        '                               or drafted & read):',
        '                               or (bool(u.roots) and drafted & read)):'),
    # further edits of the same kind
    "inherited approval never compares the trigger's decision": (
        '    return (state(u.roots[0]).approved_by == x.approved_by',
        '    return (True'),
    'a handoff stores no signatures': (
        'h = handoff(c.schema,w,roots,b,p,touched_signatures(a,b),',
        'h = handoff(c.schema,w,roots,b,p,[],'),
    "a repair's revision is an upward proposal": (
        '"repair":"agent"',
        '"repair":"upward"'),
    "a generation drops the draft's reason": (
        'z.model,z.family,"failed",z.reason,None,z.summary)',
        'z.model,z.family,"failed",None,None,z.summary)'),
    'a generation drops the scan': (
        'z.model,z.family,"failed",z.reason,None,z.summary)',
        'z.model,z.family,"failed",z.reason,None,None)'),
    'an import needs no reason': (
        '(z.items and u.task != "derive" and not nonblank(z.reason))',
        '(z.items and u.task not in ("derive","import") and not nonblank(z.reason))'),
    'only a derivation is held to its tier': (
        '        elif tier(i.id) != u.tier:',
        '        elif u.task == "derive" and tier(i.id) != u.tier:'),
    'a rewritten child counts by its old parents alone': (
        '            parents = i.derives_from + (g[i.id].derives_from if i.id in g else [])',
        '            parents = g[i.id].derives_from if i.id in g else i.derives_from'),
    'a handoff sorts its governing items': (
        'h = handoff(c.schema,w,roots,b,p,',
        'h = handoff(c.schema,w,sorted(roots),b,p,'),
    'evidence may be listed and empty': (
        '            if not z.evidence.get(i.id):',
        '            if i.id not in z.evidence:'),
    'a draft need not name its model': (
        '    if not known(z) or (z.items',
        '    if (z.items'),
    'a handoff of a pending revision': (
        '    if task in ("derive","handoff"):',
        '    if task in ("derive",):'),
}
# (line, changed line) -> why no case here can tell them apart
EXCUSED = {
    ('t = None if task == "import" else t', "pass"):
        "I1 starts an import without a tier, so the line never changes `t`",
    ('r = latest_review(state(roots[0])) if task == "round" else None',
     'r = latest_review(state(roots[-1])) if task == "round" else None'):
        "a round has one root",
    ('require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))',
     'require(len(roots) == 1 and unresolved(latest_review(state(roots[-1])),"dispute"))'):
        "a round has one root",
    ("reconcile_pass(c,ids_of(u.outputs),False)", "pass"):
        "the pass is a stub here",
    ('if i.kind == "component":', "if True:"):
        "only a component owns paths",
}

# (function, node edit) -> why no case here can tell them apart
# (function, start of the edited line, label) -> why no case can tell the edit from the original
EXCUSED_NODES = {
    ("editorial", "for c in lines():", "only the rest of `lines()`"):
        "the first line of a log is its init line, which holds no review",
    ("equivalent", "while a.id == b.id", "without `a.id == b.id`"):
        "refs of different items are never equal, so the walk ends in the same answer",
    ("binds", "return tier(i.id)", "without `p.id not in i.departs_from`"):
        "a default that an item departs from is among its relatives, so it stays in the basis",
    ("pack_for", "t = None if", "always `t`"):
        "I1 starts an import without a tier, so the line never changes `t`",
    ("pack_for", "t = None if", "another string for `import`"):
        "I1 starts an import without a tier, so the line never changes `t`",
    ("pack_for", "ids = ids_of(roots)", "`ids_of(roots) & g.keys()` without its right side"):
        "every root has just been projected into the graph",
    ("pack_for", "read |= ids_of(b.items)", "`ids_of(b.items) & g.keys()` without its right side"):
        "a review's basis is drawn from the graph its pack reads",
    ("generate", "c = open_change(", "another string for `import`"):
        "I1 starts an import without a tier, so its line names none either way",
    ("lineage", "return (u is not None", "without `u.outcome == 'ok'`"):
        "a failed generation has no outputs, so no revision finds it",
    ("import_ready", "return all(", "without `p in intended`"):
        "admission puts every parent among the sources or the outputs",
}

# (line, changed line) -> what a case would need to tell them apart, and none here has
UNPINNED = {
    ("match_answers(c,answer_ids,h)", "pass"):
        "a replacement handoff that answers a request about a rejected submission",
}

# label -> (text of this harness above the mutations section, replacement): each must make a case fail
HARNESS = {
    "paths_for takes every owned path": (
        "owned = [p for k in ids if k in g for p in g[k].owns]", "owned = [p for k in g for p in g[k].owns]"),
    "paths_for counts plan artifacts": (
        'if v.role != "plan" and inside(v.ref, owned)}', "if inside(v.ref, owned)}"),
    "paths_for skips declarations": (
        "                     | {d.artifact for d in a.declared if set(d.realizes) & ids}\n", ""),
    "paths_for skips links": (
        "                     | {z.path for z in a.links if z.target in ids}\n", ""),
    "paths_for skips tagged tests": (
        '\n                     | {t.artifact for t in a.tests if {k.split(":", 1)[-1] for k in t.tags} & ids})', ")"),
    "paths_for skips the tests of a path": (
        "return paths | {t.artifact for t in tests} | {p for t in tests for p in t.exercises}",
        "return paths | {p for t in tests for p in t.exercises}"),
    "paths_for skips what a test exercises": (
        "return paths | {t.artifact for t in tests} | {p for t in tests for p in t.exercises}",
        "return paths | {t.artifact for t in tests}"),
    "inside takes any prefix": (
        'return any(p == q or p.startswith(q.rstrip("/") + "/") for q in paths)',
        "return any(p.startswith(q) for q in paths)"),
    "fingerprints leave out the hash": (
        "sorted((v.rev, v.role, v.model, v.family) for v", "sorted((v.role, v.model, v.family) for v"),
    "fingerprints leave out the role": (
        "sorted((v.rev, v.role, v.model, v.family) for v", "sorted((v.rev, v.model, v.family) for v"),
    "fingerprints leave out authorship": (
        "sorted((v.rev, v.role, v.model, v.family) for v", "sorted((v.rev, v.role) for v"),
    "fingerprints leave out tests": (
        "sorted((t.id, tuple(t.exercises), tuple(t.tags)) for t in a.tests if t.artifact == p),", "[],"),
    "fingerprints leave out declarations": (
        "sorted((d.path, d.sig, tuple(d.realizes)) for d in a.declared if d.artifact == p),", "[],"),
    "fingerprints leave out links": (
        "sorted((z.source, z.position, z.target) for z in a.links if z.path == p))", "[])"),
    "a human change reuses a pending revision's number": (
        "revision = 1 + max([r for (k, r) in self.store if k == id], default=0)",
        "revision = old.revision + 1 if old else 1"),
    "a generated revision has no base": (
        "base = current(i.id).revision if current(i.id) else None", "base = None"),
    "no generation is a tier's first": (
        'first = e.promotions.get(ns["tier"](i.id), 0) == 0', "first = False"),
    "known takes a blank model": (
        "for v in (a.model, a.family)),", "for v in (a.family,)),"),
    "known takes a blank family": (
        "for v in (a.model, a.family)),", "for v in (a.model,)),"),
    "an omitted optional array is None": (
        "default = (lambda: []) if is_list and not (optional and field in absent) else None",
        "default = (lambda: []) if is_list and not optional else None"),
    "EARS takes any whitespace": (
        'spaced = any(c.isspace() and c != " " for c in v)', "spaced = False"),
    "every EARS statement is about the system": (
        'return parse is not None and parse[0].casefold() == "the system"', "return parse is not None"),
    "record_ids keeps superseded records": (
        "if p.id not in superseded and set(p.about) & set(ids)]", "if set(p.about) & set(ids)]"),
    "the live graph keeps removed items": (
        "return {k: v for k, v in g.items() if not v.removed}", "return g"),
    "a component takes the layer of any container": (
        'return parents[0].container_layer if i.kind == "component" and len(parents) == 1 else None',
        'return parents[0].container_layer if i.kind == "component" and parents else None'),
}

SWEPT = ("editorial", "equivalent", "same", "children", "binds", "relatives", "basis_inputs", "basis",
         "capture", "design", "slice", "context", "surface", "near", "pack_for", "review_pack",
         "latest_review", "generation_basis", "revision_basis", "briefed", "generate", "admissible",
         "lineage", "in_force", "import_ready", "cascade", "rulings", "unresolved")

OPERATORS = [
    (r"\band\b", "or"), (r"\bor\b", "and"), (r"==", "!="), (r"!=", "=="), (r"<=", ">="),
    (r"\bnot in\b", "in"), (r"\bnot ", ""), (r" \| ", " & "), (r" & ", " | "), (r" - ", " | "),
    (r"\|=", "&="), (r"\[0\]", "[-1]"), (r"\breturn False\b", "return True"),
    (r"\breturn True\b", "return False"), (r"\bany\(", "all("), (r"\ball\(", "any("),
    (r"\bis None\b", "is not None"), (r"\bis not None\b", "is None"), (r"\b1\b", "0"),
    (r' > ', " >= "), (r' < ', " <= "),
]


def sweep(source):
    """One-edit variants of the swept functions: (function, line number, line, changed line)."""
    lines, block, name, depth = source.split("\n"), False, None, 0
    for n, line in enumerate(lines):
        if line.startswith("```"):
            block, name, depth = line.startswith("```pseudo"), None, 0
            continue
        if not block or not line.strip():
            continue
        m = re.match(r"def (\w+)\(", line)
        if m or not line.startswith(" "):
            name = m.group(1) if m else None
            continue
        continued, depth = depth > 0, depth + sum(line.count(c) for c in "([{") - sum(line.count(c) for c in ")]}")
        if name not in SWEPT:
            continue
        code = line.split("  #")[0]
        made = set()
        for pattern, new in OPERATORS:
            for m in re.finditer(pattern, code):
                changed = code[:m.start()] + new + code[m.end():]
                if changed not in made:  # two operators can make the same line
                    made.add(changed)
                    yield name, n + 1, line, changed
        indent, body = code[:len(code) - len(code.lstrip())], code.strip()
        if continued or depth > 0:
            continue
        if re.match(r"(if|elif|while) .*:$", body):
            word = body.split()[0]
            yield name, n + 1, line, f"{indent}{word} True:"
            yield name, n + 1, line, f"{indent}{word} False:"
        elif not body.endswith(":"):
            yield name, n + 1, line, f"{indent}pass"


def _narrow(node, part):
    """`_part(node, part)`: the iteration cut to its first element or to the rest."""
    return ast.Call(ast.Name("_part", ast.Load()), [node, ast.Constant(part)], [])


def _sites(fn):
    """Edits of one node of a function: (index of the node in walk order, label, edit).

    An edit takes the node's copy and returns what stands in its place. These are the edits a
    token swap cannot make: an operand dropped from a condition, a union or a difference, a
    filter dropped, an iteration cut to its first element or to the rest, a conditional value
    fixed to one branch, a string replaced, and a statement or condition that spans lines."""
    def without(k):
        def edit(c):
            rest = c.values[:k] + c.values[k + 1:]
            return rest[0] if len(rest) == 1 else ast.BoolOp(c.op, rest)
        return edit

    def unfiltered(k):
        def edit(c):
            del c.ifs[k]
            return c
        return edit

    def narrowed(part):
        def edit(c):
            c.iter = _narrow(c.iter, part)
            return c
        return edit

    def tested(value):
        def edit(c):
            c.test = ast.Constant(value)
            return c
        return edit

    for n, node in enumerate(ast.walk(fn)):
        if isinstance(node, ast.BoolOp):
            for k, v in enumerate(node.values):
                yield n, f"without `{ast.unparse(v)}`", without(k)
        elif isinstance(node, ast.IfExp):
            yield n, f"always `{ast.unparse(node.body)}`", lambda c: c.body
            yield n, f"always `{ast.unparse(node.orelse)}`", lambda c: c.orelse
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.BitOr, ast.BitAnd, ast.Sub)):
            yield n, f"`{ast.unparse(node)}` without its right side", lambda c: c.left
            if not isinstance(node.op, ast.Sub):
                yield n, f"`{ast.unparse(node)}` without its left side", lambda c: c.right
        elif isinstance(node, (ast.comprehension, ast.For)):
            for k, v in enumerate(getattr(node, "ifs", [])):
                yield n, f"without the filter `{ast.unparse(v)}`", unfiltered(k)
            for part in ("first", "rest"):
                yield n, f"only the {part} of `{ast.unparse(node.iter)}`", narrowed(part)
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            yield n, f"another string for `{node.value}`", lambda c: ast.Constant("~")
        elif isinstance(node, (ast.Expr, ast.Assign, ast.AugAssign)) and node.end_lineno > node.lineno:
            yield n, f"without `{ast.unparse(node)[:60]}`", lambda c: ast.Pass()
        elif isinstance(node, ast.If) and node.test.end_lineno > node.lineno:
            yield n, f"`{ast.unparse(node.test)[:60]}` taken as true", tested(True)
            yield n, f"`{ast.unparse(node.test)[:60]}` taken as false", tested(False)


def _replace(root, old, new):
    for parent in ast.walk(root):
        for field, value in ast.iter_fields(parent):
            if value is old:
                setattr(parent, field, new)
                return
            if isinstance(value, list) and any(v is old for v in value):
                value[[v is old for v in value].index(True)] = new
                return


def structural(source):
    """One-node variants of the swept functions: (function, line number, label, the changed source)."""
    for m in re.finditer(r"```pseudo\n(.*?)```", source, re.S):
        block, first = m.group(1), source[:m.start(1)].count("\n")
        for fn in ast.parse(block).body:
            if not isinstance(fn, ast.FunctionDef) or fn.name not in SWEPT:
                continue
            text = ast.get_source_segment(block, fn)
            for n, label, edit in _sites(fn):
                variant = copy.deepcopy(fn)
                node = list(ast.walk(variant))[n]
                line = first + getattr(node, "lineno", getattr(getattr(node, "iter", None), "lineno", fn.lineno))
                new = edit(node)
                if new is not node:
                    _replace(variant, node, new)
                body = block.replace(text, ast.unparse(ast.fix_missing_locations(variant)), 1)
                yield fn.name, line, label, source[:m.start(1)] + body + source[m.end(1):]


def outcome(source):
    """How the cases meet an edited text: `invalid`, `survives`, `assertion` or `crash`.

    `assertion` means the first failing case failed one of its assertions or an engine `require`.
    `crash` means the first failing case raised anything else. A later case may still fail an assertion,
    so `crash` counts the edits not shown to be pinned, and may overstate them."""
    try:
        _compiled(source)
    except SyntaxError:
        return "invalid"
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("an edit that never ends")))
    signal.alarm(20)
    try:
        errors = [err for _, err in run(source, stop=True) if err]
    finally:
        signal.alarm(0)
    return "survives" if not errors else "assertion" if errors[0].startswith("AssertionError") else "crash"


def survives(source):
    """True when every case still passes, None when the text does not compile."""
    return {"invalid": None, "survives": True}.get(outcome(source), False)


MARK = "# ------------------------------------------------------------- mutations"


def harness_report(source):
    """Edit this harness's own primitives one at a time: a case must notice each."""
    head, mark, tail = open(__file__, encoding="utf-8").read().partition(MARK)
    missed = 0
    for label, (old, new) in HARNESS.items():
        if head.count(old) != 1:
            print(f"STALE    harness, {label}: its text occurs {head.count(old)} times")
            missed += 1
            continue
        ns = {"__name__": "harness_under_edit", "__file__": __file__}
        try:
            exec(compile(head.replace(old, new) + mark + tail, "harness", "exec"), ns)
            alive = all(err is None for _, err in ns["run"](source, stop=True))
        except SyntaxError:
            print(f"INVALID  harness, {label}: the edited harness does not compile")
            missed += 1
            continue
        if alive:
            print(f"SURVIVED harness, {label}")
            missed += 1
    print(f"{len(HARNESS) - missed} of {len(HARNESS)} edits to the harness fail a case")
    return missed


def mutation_report(source):
    survivors = 0
    for label, (old, new) in NAMED.items():
        if source.count(old) != 1:
            print(f"STALE    {label}: its text occurs {source.count(old)} times")
            survivors += 1
            continue
        verdict = survives(source.replace(old, new))
        if verdict is None:
            print(f"INVALID  {label}: the edited text does not compile")
        elif verdict:
            print(f"SURVIVED {label}")
        if verdict is not False:
            survivors += 1
    print(f"{len(NAMED) - survivors} of {len(NAMED)} named edits fail a case")
    lines, total, alive, excused, unpinned = source.split("\n"), 0, [], 0, 0
    for name, n, line, changed in sweep(source):
        verdict = survives("\n".join(lines[:n - 1] + [changed] + lines[n:]))
        if verdict is None:
            continue
        total += 1
        if verdict and (line.strip(), changed.strip()) in EXCUSED:
            excused += 1
        elif verdict and (line.strip(), changed.strip()) in UNPINNED:
            unpinned += 1
        elif verdict:
            alive.append((name, n, line.strip(), changed.strip()))
    for name, n, line, changed in alive:
        print(f"SURVIVED {name} line {n}: {line}  =>  {changed}")
    print(f"token sweep: {total - len(alive) - excused - unpinned} of {total} distinct edits fail a case, "
          f"{excused} are excused, {unpinned} listed as unpinned, {len(alive)} survive")
    tally, left = {"assertion": 0, "crash": 0, "excused": 0}, []
    for name, n, label, changed in structural(source):
        verdict = outcome(changed)
        if verdict == "survives" and any((name, label) == (f, text) and lines[n - 1].strip().startswith(start)
                                         for f, start, text in EXCUSED_NODES):
            tally["excused"] += 1
        elif verdict == "survives":
            left.append((name, n, label))
        elif verdict != "invalid":
            tally[verdict] += 1
    for name, n, label in left:
        print(f"SURVIVED {name} line {n}: {label}")
    print(f"node sweep: {sum(tally.values()) + len(left)} edits, {tally['assertion']} fail a case's assertion, "
          f"{tally['crash']} raise an error in their first failing case, {tally['excused']} are excused, "
          f"{len(left)} survive")
    missed = harness_report(source)
    return 1 if survivors or alive or left or missed else 0


def main(path, mutate=False):
    source = open(path, encoding="utf-8").read()
    results = run(source)
    for name, err in results:
        label = "FAIL " if err else ("known" if name.startswith("known_") else "pass ")
        print(f"{label} {globals()[name].__doc__}" + (f"  [{err}]" if err else ""))
    failed = sum(1 for _, err in results if err)
    print(f"{len(results) - failed} of {len(results)} cases behave as stated")
    if failed or not mutate:
        return 1 if failed else 0
    return mutation_report(source)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], "--mutate" in sys.argv[2:]))
