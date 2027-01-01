#!/usr/bin/env python3
"""Runnable cases for the v04 engine pseudo-code: the implementation canon after D60.

Usage: python3 v04/archive/2026-12-25-d54-fixtures.py v04/vibeloom-implementation.md [--mutate]

This file is the harness of D53 (`2026-12-20-d53-fixtures.py`), changed for two decisions of 2026-12-25. D54
(`2026-12-25-d54-language-and-model.md`): a term is a root of the intent tier that lists its words and binds
every other item that uses one, and the model of the domain tier derives from the product tier alone. D55
(`2026-12-25-d55-order-and-dependencies.md`): the domain stands above the story map and UX, whose items depend
on the domain items they rely on. The file keeps its D54 name and follows the canon since: it runs the text of the
commit it stands in. D60 changed the rules that most fixtures lean on. A human's rewording waits for its review, so
`write` and `promote` file one, and an agent's new item in a human-decided tier waits for a direct accept, so
the draft that most cases of inherited approval start from is a rewrite after an accepted change
(`derived_scenario`). The D53 harness runs the canon only as it stood before D54.

The D53 harness was the harness of D51 (`2026-12-18-d51-fixtures.py`), changed with each concept cut that D53 put
into the canon text (`2026-12-20-d53-cuts.md`). The D51 harness runs the canon only as it stood before D53.

The D51 harness was the harness of the merged text of D50 (`2026-12-17-d50-merged-fixtures.py`) with the rulings
of 2026-12-18 applied (`2026-12-18-d51-rulings.md`): the record a promotion writes is provenance and no
snapshot holds it (R1), a decision record carries an `automatic` mark and an evaluation a kind, a target
and a scope (R7), and accepted tests that a submission removes count as its impact (R8). It runs the
canon file as it stands after those rulings. The earlier harnesses run the earlier texts.

The harness of the merged text was the harness of D48 and D49 (`2026-12-17-d48-fixtures.py`) as Codex
adapted it to its rewrite of I5 to I9 (`2026-12-17-d50-codex-fixtures.py`), with
the cases of the synthesis added: the guards of the fourth diff check, the
sequence for build item 50, both sides of item 49, the swept edits, the
harness rows of the fourth diff check and the cases of Codex's final review
(`2026-12-17-d50-codex-final-review.md`: its ten proposed cases, one case
for each fix taken from it and one for each finding not taken).
The script executes every ```pseudo block of the implementation file as it is
written, on a small in-memory store. It builds the record constructors from
the ```text shapes of I3 and supplies only the I5 primitives that the cases
reach, so a case that strays outside them fails loudly.

This is a harness, not the engine. Its cases are about admission, packs,
recorded inputs and inherited approval (I6 `slice` and `pack_for`, I8
`generate` and `admissible`, I9 `lineage`, `import_ready` and `cascade`, and
the I9 `unresolved` that a round is admitted by). A `case_` asserts what the
canon should do. A `known_` asserts a defect that is listed for the build, so
that closing it shows up here.

A case changes its project only through the canon's own functions, run as
written. The helpers of `Engine` play the people and the tools around them:

- `write`, `add`, `change`: a human edits the item files and accepts the edit.
  I9 `reconcile` takes the files in (I5 `sections`, `create`) and the decision
  (I9 `decide`); I9 `approved`, so the I7 `guards`, then I9 `promote`. An edit
  that only rewords an item is reviewed first, as I9 `approved` asks.
- `review`, `reply`, `decide`, `record`: a reviewer's reply, a human's batch of
  decisions and a human's decision record, each taken in by `reconcile`.
- `promote`: a pass that reviews a generated revision if none has, accepts it
  directly where the case says so, and promotes it once `approved` holds.
- `attend`: I9 `continue_work` on one revision, with scripted round replies.
- `generate`: I8 `generate` on a scripted draft.
- `submit`: a developer's hot-fix, judged by I8 `check_submission` and the I7
  submission checks. Accepted code is the fold of the accepted submissions,
  each read on the graph it was evaluated on. The harness keeps the fold and
  folds again on every read: a difference with no submission between is a
  fault (build item 50 was one).

`hand_set` reads this file and fails if a case writes a state, a log row or
accepted code itself. HAND_SET names the four places that do, each of them to
show that a helper or the closing check refuses such a write.

The time limit of a sweep holds for each case by itself. Until D55 it was 20 seconds for all cases together, and
once the cases together took longer than that, an edit that every case passes was counted as a failure. So
the sweeps recorded for D54 show nothing about survivors. `mutation_report` now first checks that the text
as written survives its own sweep.

Every case ends with `lawful`: each revision that is or was current was
promoted on a change line, each pending revision at the end has a shape that I5
`valid_shape` takes, and I7 `structural` on the live graph and the accepted
code finds only what a removal leaves behind.

What the helpers leave out. Inside the helpers `reconcile_pass` is a stub that
records the states the line changed: a case names the revision to promote or
to attend to, where the pass would find it. Some cases call `full_pass`, which runs the text's own pass once, or
`use_pass`, which puts it in place of the stub for the rest of the case. At D50 the
cases called each of the 96 functions of the pseudo-code; the two that D53
added, `first_generation` (gone since D60) and `eligibility`, are called and swept. `shape_fault`
transcribes I5 `valid_shape` and
leaves out the rules on files (one section for an ID, the file of a tier). The
content of a code file is a function of its path and hash, so no case holds
two contents under one hash. A helper that asserts ("fixture: ...") refuses a
step the canon refuses; it does not show that the canon refuses every such
step.

With `--mutate` the script changes the pseudo-code one edit at a time and
reports every edit that leaves all cases passing. It makes four kinds of edit:

- NAMED holds the edits a reviewer proposed, each as a text replacement.
- The token sweep swaps one operator or constant on one line of each function
  in SWEPT, or replaces a one-line statement or condition.
- The node sweep edits one syntax node of the same functions: it drops an
  operand of a condition, a union or a difference, drops a filter, cuts an
  iteration to its first element or to the rest, fixes a conditional value to
  one branch, replaces a string, and removes a statement, fixes a condition or
  empties a return that spans lines. It reports apart the edits whose first
  failing case fails an assertion and those whose first failing case raises
  an error.
- HARNESS holds edits to this file's own primitives and helpers, so that a
  case notices a harness that has drifted from the I5 definitions.

A surviving edit is either equivalent or a boundary that no case pins:
EXCUSED and EXCUSED_NODES list the first kind, each with its reason, and
UNPINNED the edits that a case could tell apart and none here does (none is
listed now). A reason is an argument, not a run: two of mine were false.

The D50 swept cases exercise the survivors of the archived mutation run.
Edits follow the behaviour they test. Where the implementation now provides
a former harness primitive, its edits moved to NAMED. The D50 final review
maps the old labels and lists the remaining survivors and attempts. Neither
table of excuses was extended: the edits that still pass every case are
reported by each run and listed in `2026-12-17-d50-merged-notes.md`.

What this does not show. Each edit changes one place: an edit that needs two
places changed together is not tried. The sweeps swap and remove. They do not
add a condition, weaken a comparison, put a near-equal expression in place of
the right one, or swap arguments, fields or the order of statements. Three
reviews wrote such edits by hand, and NAMED holds them. Each review found
edits that passed every case of the day: 17 of the 20 that were run against
65 cases (`2026-12-17-d49-codex-diff-check.md`), then 43 against 102 cases
(`2026-12-17-d49-codex-diff-check-2.md`), then 44 to the engine against 143
cases (`2026-12-17-d49-codex-diff-check-3.md`). A sweep that reports no
survivor says little about edits of those kinds, and a NAMED table in which
every edit fails a case says that these edits fail, not that the next will.
Functions outside SWEPT are executed and not swept: I7 `structural`, `guards`
and the submission checks, I8 `check_submission`, and I9 `reconcile`, `decide`,
`holds`, `affected` and `settle`. The cases show
that they pass what the fixtures do and refuse what `case_fixture_check`
tries. They do not show that each of their lines matters. The line of
`structural` that D55 changed has named edits. Its older lines were swept once
at D55, and the survivors, most of them in the rules on decision records, are
listed in `2026-12-25-d55-mutation.txt`.
"""
import unicodedata
import ast
import copy
import hashlib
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
        "A finding prints whole: I9 turns one into a reason with `str`. Other records show three fields."
        shown = self._spec if self._name in ("finding", "subject") else self._spec[:3]
        body = ",".join(f"{f}={getattr(self, f)!r}" for f, _ in shown)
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
    """Parse `name(field, field[]?, field{}?, field?: type(...), field=default)` shapes.

    I3: an optional array or map defaults to empty unless the engine tests it against None.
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
            fm = re.match(r"(\w+)(\[\]|\{\})?(\?)?", arg)
            field, is_list, optional = fm.group(1), fm.group(2), fm.group(3)
            rest = arg[fm.end():].strip()
            default = (dict if is_list == "{}" else list) if is_list and not (optional and field in absent) else None
            eq = re.search(r"=\s*([^()]+)$", rest)
            if eq:
                value = eval(eq.group(1))
                default = (lambda v=value: list(v)) if isinstance(value, list) else value
            if rest.startswith(":"):
                _shapes(rest[1:], out, absent)
            spec.append((field, default))
        out.setdefault(name, type(name, (Rec,), {"_name": name, "_spec": tuple(spec),
                                                 "_fields": frozenset(f for f, _ in spec)}))
        i = j


class View:
    """An item joined with its state."""

    def __init__(self, item, state):
        object.__setattr__(self, "_item", item)
        object.__setattr__(self, "_state", state)

    def __getattr__(self, name):
        item = object.__getattribute__(self, "_item")
        if name in item._fields:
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
_REQUIREMENT = {"functional_requirement", "non_functional_requirement", "product_constraint"}
_PRODUCT = _REQUIREMENT | {"objective", "key_result", "metric"}
_DOMAIN = {"bounded_context", "aggregate", "entity", "value_object", "invariant"}
_UX = {"screen", "interaction", "ux_constraint"}
_BELOW = _PRODUCT | _DOMAIN | _UX

# The Parents column of the M3 kinds table, transcribed: kind -> (required parts, kinds it may add).
# A part is (least, most or None, kinds). I5 `valid_shape`: the parents fall exactly into these sets.
PARENTS = {
    "term": ([], set()), "capability": ([], set()), "trait": ([], set()), "constraint": ([], set()),
    "scenario": ([(1, None, {"capability", "trait"})], set()),
    "objective": ([(1, None, {"capability", "trait"})], set()),
    "key_result": ([(1, 1, {"objective"})], set()),
    "metric": ([(1, None, {"key_result", "functional_requirement", "non_functional_requirement"})], set()),
    "functional_requirement": ([(1, None, {"capability", "trait", "scenario"})], {"objective"}),
    "non_functional_requirement": ([(1, None, {"constraint", "trait", "objective"})], set()),
    "product_constraint": ([(1, None, {"constraint"})], set()),
    "epic": ([(1, None, {"functional_requirement"})], {"objective"}),
    "flow": ([(1, 1, {"epic"})], set()),
    "story": ([(1, None, {"epic", "flow"})], _PRODUCT),
    "acceptance_criterion": ([(1, 1, {"story"})], set()),
    "bounded_context": ([(1, None, _REQUIREMENT)], set()),
    "aggregate": ([(1, 1, {"bounded_context"})], set()),
    "entity": ([(1, 1, {"aggregate"})], set()),
    "value_object": ([(1, 1, {"aggregate"})], set()),
    "invariant": ([(1, 1, {"aggregate"})], _REQUIREMENT),
    "screen": ([(1, None, {"story"})], set()),
    "interaction": ([(1, 1, {"screen"}), (1, None, {"story", "acceptance_criterion"})], set()),
    "ux_constraint": ([(1, None, {"product_constraint", "non_functional_requirement", "story"})], set()),
    "external_system": ([(1, None, _REQUIREMENT)], set()),
    "trust_boundary": ([(1, None, {"non_functional_requirement", "product_constraint"})], set()),
    "container": ([(1, None, _BELOW)], set()),
    "component": ([(1, 1, {"container"}), (1, None, _BELOW)], set()),
    "interface": ([(1, 1, {"component"})], set()),
    "system_requirement": ([(1, None, _REQUIREMENT | {"container", "component"})], _DOMAIN | _UX),
}

# The Tier column of the same table, by I2 tier identifier: a kind's tier matches the prefix of its ID.
KIND_TIER = {kind: tier for tier, kinds in {
    "intent": "term capability trait constraint scenario",
    "prd": "objective key_result metric functional_requirement non_functional_requirement product_constraint",
    "usm": "epic flow story acceptance_criterion",
    "domain": "bounded_context aggregate entity value_object invariant",
    "ux": "screen interaction ux_constraint",
    "system": "external_system trust_boundary container component interface system_requirement",
}.items() for kind in kinds.split()}
LAYERS = ("presentation", "application", "domain", "infrastructure")     # M3 container layers
RELATIONS = ("derives_from", "depends_on", "departs_from", "separates")  # I3: distinct item IDs, as a list or as the keys of a map
_ITEM_ID = re.compile(r"([A-Z]+)-[0-9]{3,}")


def _fold(s):
    """I5 `fold`: decomposed, case-folded and composed, each run of whitespace one space, none at the ends.
    This is the canonical caseless key of the Unicode Standard (section 3.13, definition D145), composed."""
    return " ".join(unicodedata.normalize("NFC", unicodedata.normalize("NFD", s).casefold()).split())


def _wordly(c):
    "A letter, a combining mark, a digit or an underscore: what a word is made of."
    return c == "_" or unicodedata.category(c)[:1] in ("L", "M", "N") if c else False


def _whole(w, s):
    "I5 `whole`: `fold(w)` occurs in `fold(s)` with no letter, combining mark, digit or underscore adjoining it."
    w, s = _fold(w), _fold(s)
    at = s.find(w)
    while w and at >= 0:
        before, after = s[at - 1:at], s[at + len(w):at + len(w) + 1]
        if not _wordly(before) and not _wordly(after):
            return True
        at = s.find(w, at + 1)
    return False


def shape_fault(i, g, tiers, ears):
    """Why I5 `valid_shape` refuses item `i` in graph `g`, or None. `tiers` is I2 TIERS, `ears` EARS_KINDS.

    I2: an ID is an item prefix, a hyphen and three or more digits, and a kind's tier is that of the prefix.
    The kind is one of the M3 table. I3: a relation names item IDs, each once; a supplied `untestable_reason`
    is nonblank and sits on an EARS kind; an intent constraint is typed; a container names its layer, which
    only it and a product constraint carry; a trust boundary separates something. M3 Relations runs `owns`
    from components, `separates` from trust boundaries and `depends_on` from components, infrastructure
    containers and (D55) story-map and UX items, so no other kind fills them. The parents fall into the sets of PARENTS with its counts.

    Not modelled: the file a section sits in, one section per ID, and a required list that is written out
    though empty (a record here cannot tell an omitted list from an empty one).
    A parent that is not live has no kind to check. The live parents are still held to the permitted kinds
    and the upper counts, and the lower counts wait for it (question 46 for the build)."""
    def well_formed(k):
        m = _ITEM_ID.fullmatch(k) if isinstance(k, str) else None
        return bool(m) and m.group(1) in tiers
    if not well_formed(i.id):
        return f"{i.id!r} is no item ID"
    if i.kind not in PARENTS:
        return f"{i.id} has a kind outside the M3 table, {i.kind!r}"
    if tiers[i.id.split("-")[0]] != KIND_TIER[i.kind]:
        return f"{i.id} is a {i.kind}, a kind of the {KIND_TIER[i.kind]} tier"
    for field in RELATIONS:
        ks = getattr(i, field)
        if not all(well_formed(k) for k in ks) or len(set(ks)) != len(ks):
            return f"{i.id}: `{field}` does not hold distinct item IDs"
    if i.untestable_reason is not None and not (i.kind in ears and i.untestable_reason.strip()):
        return f"{i.id}: an untestable reason is nonblank and specific to EARS"
    folded = [_fold(w) for w in i.words] if all(isinstance(w, str) for w in i.words) else None
    if ((i.kind == "term") != bool(i.words) or folded is None or len(set(folded)) != len(folded)
            or not all(any(c.isalnum() for c in w) for w in folded)):
        return f"{i.id}: a term, and only a term, lists its words, each with a letter or digit, and distinct"
    if i.kind == "constraint" and i.constraint_type not in ("limit", "default", "mandate"):
        return f"{i.id}: an intent constraint is a limit, a default or a mandate"
    if i.container_layer is None:
        if i.kind == "container":
            return f"{i.id}: a container names its container layer"
    elif i.container_layer not in LAYERS or i.kind not in ("container", "product_constraint"):
        return f"{i.id}: `container_layer` is an M3 layer, on a container or a product constraint"
    if i.kind == "trust_boundary" and not i.separates:
        return f"{i.id}: a trust boundary separates one or more containers"
    hosted = i.kind == "container" and i.container_layer == "infrastructure"
    below = KIND_TIER[i.kind] in ("usm", "ux")
    if (i.owns and i.kind != "component" or i.separates and i.kind != "trust_boundary"
            or i.depends_on and not (i.kind == "component" or hosted or below)):
        return f"{i.id}, a {i.kind}, carries a relation that M3 gives to another kind"
    parts, more = PARENTS[i.kind]
    kinds = [g[k].kind for k in i.derives_from if k in g]
    whole = len(kinds) == len(i.derives_from)
    for least, most, among in parts:
        n = sum(k in among for k in kinds)
        if (whole and n < least) or (most is not None and n > most):
            return f"{i.id}, a {i.kind}, has {n} of {sorted(among)} among its parents"
    allowed = set().union(more, *[among for _, _, among in parts])
    odd = [k for k in kinds if k not in allowed]
    return f"{i.id}, a {i.kind}, may not derive from a {odd[0]}" if odd else None


STANDING = ("missing", "hosting", "target")     # what a removal may leave behind in the graph check


def lawful(e):
    """What every case ends with: the fixture is a state the engine's own operations lead to.

    The helpers of `Engine` change a project only through the canon's functions, run as written. A revision
    becomes current through I9 `approved` and `promote`, so through I7 `guards`. A decision enters through
    I9 `decide`, a review through I6 `valid_review`, accepted code through I8 `check_submission`, an
    attention entry through I9 `settle` and `continue_work`. This check looks for what went round them.

    - A revision that is or was current was promoted on a change line.
    - Every revision stands in the items of a change line, last as it now is (I4 `verify_store`).
    - The graph check on the live graph and the accepted code finds only what a removal leaves behind: a
      relative gone missing, a component without its container, a code reference without its target. Any
      other finding would have stopped the promotion or the submission that caused it.
    - Of this harness, and stricter than the canon: a pending revision, projected alone as I7 `guards`
      projects it, has a shape I5 `valid_shape` takes. The canon holds such a revision and never promotes
      it. A case can correct a malformed edit before this check.
    `hand_set` lists the places where a case writes a state or a log row itself."""
    ns = e.ns
    promoted = ns["history"]("promoted")
    for (id, n), (_, s) in sorted(e.store.items()):
        t = ns["requirement_rev"](id, n)
        assert s.lifecycle not in ("current", "superseded") or t in promoted, \
            f"fixture: {id} revision {n} is {s.lifecycle} and no change line promoted it"
        rows = [y for y in ns["history"]("requirements") if ns["ref"](y) == t]
        assert rows and rows[-1] == s, f"fixture: no change line holds {id} revision {n} as it now stands"
        if s.lifecycle == "pending":
            g = ns["live_graph"](s)
            fault = id in g and shape_fault(g[id], g, ns["TIERS"], ns["EARS_KINDS"])
            assert not fault, f"fixture: a pending revision the graph check would hold. {fault}"
    for f in ns["structural"](ns["live_graph"](), ns["accepted"]()):
        what = f.detail[0] if isinstance(f.detail, tuple) else f.detail
        assert what in STANDING, f"fixture: the graph check finds {what} ({f.check}) on {f.subjects}"
    for other in e.others:
        lawful(other)


_RECORDS = {}


def _records(source):
    "The I3 record constructors of a text, built once: a copied project keeps the classes it was built with."
    if _RECORDS.get("text") != source:
        absent = frozenset(re.findall(r"\.(\w+) is (?:not )?None", "".join(
            re.findall(r"```pseudo\n(.*?)```", source, re.S))))
        made = {}
        for block in re.findall(r"```text\n(.*?)```", source, re.S):
            _shapes(re.sub(r"\s+", " ", block), made, absent)
        _RECORDS.update(text=source, made=made)
    return _RECORDS["made"]


class Abort(AssertionError):
    "I5 `require`: a false condition aborts the entire operation."


class Entry(Rec):
    "One entry of a plan file: I3, an item of a Markdown ordered list."
    _name, _spec = "plan_entry", (("path", None), ("position", None), ("text", None))


class Engine:
    def __init__(self, source):
        ns = self.ns = dict(_records(source))
        self.source = source
        self.others = []      # further projects a case built on the same text
        self.store = {}       # (id, revision) -> (item, state)
        self.log = []         # change lines
        self.records = []     # decision records, in file order
        self.work = []        # handoffs and submissions, as appended
        self.content = {}     # (path, hash) -> what those bytes hold: signatures, assertions, plan entries
        self.files = {}       # item ID -> what the human's file now says of it: an item, or None for no section
        self.horizon = {}     # id(submission) -> the live graph it was evaluated on
        self.issued = {}      # ID prefix -> the highest number handed out
        self.refusals = []    # the decision batches I9 `decide` refused
        self.seeds = []       # the seed handed to each `draft`
        self.scopes = []      # the paths handed to each `draft`
        self.drafts = []      # scripted draft results, first in first out
        self.packs = []       # packs handed to `draft`
        self.replies = []     # scripted `round_reply` results, first in first out. None left is a timeout
        self.sent = []        # requests handed to `send`
        self.solutions = {}   # the `declarations` of a translation -> what the solver finds in it, as ([IDs], situation)
        self.counter = 0
        self.stack = []       # open evaluations, the innermost last
        self.evaluating = None
        self.folded = (None, None, None)
        ns.update(self.primitives())
        ns["config"] = ns["config"]("0.4.0", runners=[ns["runner"]("unit", "tests", "workspace")])
        for block in _compiled(source):
            exec(block, ns)
        ns["reconcile_pass"] = lambda c, ids, allow_promotion: self.seal(c)  # the pass itself is out of scope here
        for name in ("structural", "realization", "submission_findings"):
            ns[name] = self.evaluation(ns[name])
        for name in ("generate", "check_submission", "check_supplement"):
            ns[name] = self.operation(ns[name])

    def evaluation(self, fn):
        "I7: `structural`, `realization` and `submission_findings` each open a private finding set."
        def evaluate(*args):
            depth, held = len(self.stack), self.evaluating
            self.stack.append([])
            if fn.__name__ == "submission_findings":
                self.evaluating = args[0]
            try:
                return fn(*args)
            finally:
                del self.stack[depth:]
                self.evaluating = held
        return evaluate

    def operation(self, fn):
        "I5 `require`: an aborted operation leaves the project as it found it."
        def operate(*args, **kw):
            saved = (len(self.log), self.counter, dict(self.issued), len(self.records), len(self.work),
                     {k: copy.copy(s) for k, (_, s) in self.store.items()})
            try:
                return fn(*args, **kw)
            except Abort:
                lines, self.counter, self.issued, records, work, states = saved
                del self.log[lines:], self.records[records:], self.work[work:]
                for k in [k for k in self.store if k not in states]:
                    del self.store[k]
                for k, s in states.items():
                    self.store[k][1].__dict__.update(s.__dict__)
                raise
        return operate

    @property
    def code(self):
        "The accepted code: I5 `accepted`, the fold of the accepted submissions."
        return self.ns["accepted"]()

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
            return ns["requirement_rev"](x.id, x.revision)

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

        def history(field):
            return [v for c in e.log for v in getattr(c, field)]

        def prefix(id):
            return id.split("-")[0]

        def hash_json(v):
            return hashlib.sha256(repr(_freeze(v)).encode()).hexdigest()   # a stand-in for RFC 8785

        def new_id(p):
            used = ([k for k, _ in e.store] + [p.id for p in e.records] + [c.id for c in e.log]
                    + [v.id for f in ("decisions", "attention", "requests") for v in history(f) if v.id])
            n = 1 + max([e.issued.get(p, 0)] + [int(k.split("-")[1]) for k in used if prefix(k) == p])
            e.issued[p] = n
            return f"{p}-{n:03d}"

        def create(i, origin, author, sources, imported):
            revision = 1 + max([r for (k, r) in e.store if k == i.id], default=0)
            base = current(i.id).revision if current(i.id) else None
            s = ns["requirement_state"](i.id, revision, hash_json(i), "pending", base, origin, sources,
                                 "unverified", 0, None, author, None, imported)
            e.store[(i.id, revision)] = (i, s)
            return s

        def set_lifecycle(x, lifecycle):
            """The files follow: a promotion writes the section, and retiring a human edit restores the
            current content if the file still reflects that edit."""
            mine = e.store[(x.id, x.revision)][0]
            if lifecycle == "current" or (lifecycle == "retired" and x.origin == "human"
                                          and e.files.get(x.id, mine) == (None if mine.removed else mine)):
                e.files.pop(x.id, None)
            x.lifecycle = lifecycle

        def changed_states():
            return [x for k, (_, x) in e.store.items() if vars(x) != e.entry_states.get(k)]

        def projections():
            start = [(View(e.store[k][0], ns["requirement_state"](**row)), row["lifecycle"])
                     for k, row in e.entry_states.items()]
            for pairs in (start, [(revision_view(x), x.lifecycle) for x in active()]):
                g = {i.id: i for i, life in pairs if life == "current" and not i.removed}
                yield g
                for i, life in pairs:
                    if life == "pending":
                        variant = dict(g)
                        if i.removed:
                            variant.pop(i.id, None)
                        else:
                            variant[i.id] = i
                        yield variant

        def commit(c):
            c.requirements = copy.deepcopy(c.requirements)
            c.cost = ns["cost"](0, 0, 0)

        def sections():
            return dict(sorted(e.files.items()))

        def open_change(**kw):
            e.entry_states = {k: dict(vars(x)) for k, (_, x) in e.store.items()}
            e.counter += 1
            c = ns["change"](f"CHG-{e.counter:03d}", "0.4.0", "2026-12-17T00:00:00Z", **kw)
            e.log.append(c)
            return c

        def draft(task, tier, roots, p, seed, paths, requests):
            e.goals = requests
            e.packs.append(p)
            e.seeds.append(seed)
            e.scopes.append(list(paths))
            return e.drafts.pop(0)

        def container_layer(i, g):
            if i.kind == "container":
                return i.container_layer
            parents = [g[k] for k in i.derives_from if k in g and g[k].kind == "container"]
            return parents[0].container_layer if i.kind == "component" and len(parents) == 1 else None

        def key(r):
            if r._name == "submission":
                return f"submissions/{r.change_id}"
            if r._name == "handoff":
                return f"handoffs/{r.work_id}"
            for c in e.log:
                for field in ("reviews", "readings", "generations"):
                    for n, v in enumerate(getattr(c, field)):
                        if v is r:
                            return f"{c.id}/{field}/{n}"
            raise LookupError("no logged record to key")

        def review_at(k):
            line, field, n = k.split("/")
            return next(getattr(c, field)[int(n)] for c in e.log if c.id == line)

        def inside(p, paths):
            return any(p == q or p.startswith(q.rstrip("/") + "/") for q in paths)

        def tags(t, k):
            "The IDs of the complete I4 tokens of kind `k`: a tag that only attempts one gives none."
            found = (re.fullmatch(rf"{k}:([A-Z]+-[0-9]{{3,}})", v) for v in t.tags)
            return {m.group(1) for m in found if m}

        def links(a):
            """Test tags, signature targets and assertions. Only the assertions are stored."""
            link = ns["link"]
            found = [link("test", t.artifact, n, k, sorted(ns["EARS_KINDS"]))
                     for n, t in enumerate(a.tests) for k in sorted(tags(t, "ears"))]
            found += [link("signature", d.artifact, n, k, sorted(ns["REALIZABLE"]))
                      for n, d in enumerate(a.declared) for k in d.realizes]
            return found + [z for z in a.links if z.source == "assertion"]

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

        def fields(i, whole=False):
            return {f: getattr(i, f) for f, _ in ns["requirement"]._spec
                    if whole or f not in ("title", "text", "aliases", "words", "unrealized_reason")}

        def generation_of(x):
            found = [u for c in e.log for u in c.generations if ref(x) in u.outputs]
            return found[0] if len(found) == 1 else None

        def require(p):
            if not p:
                raise Abort("require failed")

        def rows():
            "The latest row of every attention entry, by ATT ID."
            latest = {}
            for q in history("attention"):
                latest[q.id] = q
            return latest

        def put(c, q):
            c.attention[:] = [v for v in c.attention if v.id != q.id] + [q]

        def append_adr(x, text):
            e.records.append(ns["decision_record"](new_id("ADR"), [x.id], [], x.approved_by, ref(x), True, text))

        def round_reply(x, b):
            return e.replies.pop(0) if e.replies else "timeout"

        # -- findings
        def subject_of(x):
            "The I3 subject conversions."
            subject, kind = ns["subject"], getattr(x, "_name", None)
            if isinstance(x, View) or kind in ("requirement_state", "requirement_rev"):
                return subject("requirement", x.id, x.revision)
            s = e.evaluating
            return {"artifact": lambda: subject("artifact", f"{x.ref}#{x.rev or ''}"),
                    "sig": lambda: subject("signature", x.path),
                    "extracted_sig": lambda: subject("signature", x.path),
                    "test": lambda: subject("test", x.id),
                    "runner": lambda: subject("runner", x.id),
                    "decision_record": lambda: subject("record", x.id),
                    "plan_entry": lambda: subject("plan_entry", f"{x.path}#{x.position}"),
                    "link": lambda: subject("relation", f"{x.path}#{x.position}#{x.source}#{x.target or ''}"),
                    "submission": lambda: subject("submission", x.work_id, x.change_id),
                    "run_outcome": lambda: subject("submission", f"{s.work_id}#{x.test_id}", s.change_id),
                    "runner_outcome": lambda: subject("submission", f"{s.work_id}#{x.runner}", s.change_id),
                    }[kind]()

        def emit(check, disposition, detail, *xs):
            e.stack[-1].append(ns["finding"](check, [subject_of(x) for x in xs], disposition, detail))

        def result():
            found = []
            for f in e.stack.pop():
                if f not in found:
                    found.append(f)
            return found

        def names(f, x):
            return ns["subject"]("requirement", x.id, x.revision) in f.subjects

        # -- work
        def submissions():
            return [s for s in e.work if s._name == "submission"]

        def append_work(w):
            if w._name == "submission":
                e.horizon[id(w)] = live_graph()
            e.work.append(w)

        def renamed(i, names):
            j = copy.deepcopy(i)
            j.id = names.get(i.id, i.id)
            for f in ("derives_from", "depends_on", "separates"):
                setattr(j, f, [names.get(k, k) for k in getattr(i, f)])
            j.departs_from = {names.get(k, k): v for k, v in i.departs_from.items()}
            return j

        def fresh_work_id():
            used = {w.work_id for w in e.work}
            return next(f"W-{n}" for n in range(1, len(used) + 2) if f"W-{n}" not in used)

        def bound_path(p, g):
            "The Rust binding: a `.rs` file under a component's `owns` on graph `g`."
            return p.endswith(".rs") and bool(ns["owners"](p, g))

        def held(v):
            return e.content.get((v.ref, v.rev), {})

        def realizations(i):
            if i.kind == "container" and i.container_layer == "infrastructure":
                return []
            return {"capability": [{"functional_requirement"}], "scenario": [{"functional_requirement"}],
                    "trait": [_PRODUCT], "constraint": [{"product_constraint", "non_functional_requirement"}],
                    "objective": [{"key_result"}], "key_result": [{"metric"}], "functional_requirement": [{"epic"}],
                    "epic": [{"flow", "story"}], "flow": [{"story"}], "story": [{"acceptance_criterion"}],
                    "bounded_context": [{"aggregate"}, {"component"}], "aggregate": [{"entity"}],
                    "screen": [{"interaction"}], "container": [{"component"}]}.get(i.kind, [])

        def read_code(s, vs):
            links = [ns["link"]("assertion", v.ref, n, k, sorted(ns["EARS_KINDS"]))
                     for v in vs if v.role == "code" for n, k in held(v).get("assertions", [])]
            return e.horizon.get(id(s), live_graph()), links

        def accepted():
            done = [s for s in submissions() if s.verdict == "accept"]
            mark = tuple(id(s) for s in done)
            def fold():
                a = ns["code_snapshot"]([], [], [], [])
                for s in done:
                    a = ns["overlay"](a, s)
                return a
            if e.folded[0] != mark:
                a = fold()
                e.folded = (mark, a, _freeze(a))
            assert _freeze(e.folded[1]) == e.folded[2], "fixture: accepted code changes only by a submission"
            assert _freeze(fold()) == e.folded[2], (
                "fixture: accepted code, folded again, differs with no submission between")
            return e.folded[1]

        def extract(a):
            "Every signature the bound code files hold, or None where one of them cannot be extracted."
            found = []
            for v in a.artifacts:
                if v.role == "code" and bound_path(v.ref, live_graph()):
                    if held(v).get("signatures") is None:
                        return None
                    found += [ns["extracted_sig"](path, v.ref, sig) for path, sig in held(v)["signatures"]]
            return found

        def plan(a):
            plans = [v for v in a.artifacts if v.role == "plan"]
            texts = held(plans[0]).get("plan") if len(plans) == 1 else None
            return [Entry(plans[0].ref, n, text) for n, text in enumerate(texts or [], 1)]

        def citations(entry):
            ids = "|".join(ns["TIERS"])
            return re.findall(rf"(?<![A-Za-z0-9_-])(?:{ids})-[0-9]{{3,}}(?![A-Za-z0-9_-])", entry.text)

        return dict(
            closure=closure, ref=ref, state=state, revision_view=revision_view, lookup=lookup,
            active=active, current=current, pending=pending, live_graph=live_graph,
            create=create, set_lifecycle=set_lifecycle, sections=sections, open_change=open_change, draft=draft,
            container_layer=container_layer, key=key, review_at=review_at,
            inside=inside, fields=fields, generation_of=generation_of,
            require=require, history=history, prefix=prefix, hash_json=hash_json, new_id=new_id,
            lines=lambda: e.log, changed_states=changed_states, projections=projections, commit=commit,
            unsubmitted=lambda: getattr(e, "differences", []),
            entries=lambda: [copy.deepcopy(q) for q in rows().values()],
            entry=lambda id: copy.deepcopy(rows().get(id)),
            put=put, refuse=e.refusals.append, append_adr=append_adr,
            round_reply=round_reply, send=e.sent.append,
            solve=lambda t: None if t.declarations not in e.solutions else
            [ns["contradiction"](list(ids), said) for ids, said in e.solutions[t.declarations]],
            tags=tags, links=links, emit=emit, result=result, names=names,
            ears=lambda i: _ears(i.text), fold=_fold, whole=_whole,
            known_ids=lambda: {k for k, _ in e.store},
            renamed=renamed,
            valid_shape=lambda i: shape_fault(i, {}, ns["TIERS"], ns["EARS_KINDS"]) is None,
            parts=lambda i, parents=False: PARENTS[i.kind] if parents else realizations(i),
            _part=_part,
            accepted=accepted, read_code=read_code, extract=extract, plan=plan, citations=citations,
            bound_path=bound_path,
            normalized=lambda xs: {x.path: (x.artifact, " ".join(x.sig.split())) for x in xs},
            work=lambda: {s.change_id: s for s in submissions()},
            attempts=lambda w: [s for s in submissions() if s.work_id == w],
            handoff_for=lambda w: next((h for h in e.work if h._name == "handoff" and h.work_id == w), None),
            fresh_work_id=fresh_work_id, append_work=append_work,
            records=lambda: list(e.records),
            record_ids=record_ids,
            fingerprints=fingerprints,
            unique=lambda xs: len(xs) == len({_freeze(x) for x in xs}),
            nonblank=lambda v: isinstance(v, str) and bool(v.strip()),
            known=lambda a: a is not None and all(
                isinstance(v, str) and bool(v.strip()) for v in (a.model, a.family)),
            decision_for=lambda x: next((d for d in history("decisions") if d.id == x.approved_by), None),
        )

    # -- what a human, a reviewer, a developer and a pass do, each through the canon's own function
    def dump(self):
        return {k: getattr(self, k) for k in ("store", "log", "records", "work", "content", "files",
                                              "issued", "counter")}

    def start(self):
        "The project is initialized: its first change line holds the settings, the mode and the seed."
        ns = self.ns
        return ns["open_change"](settings=ns["config"], mode=ns["config"].mode, seed=ns["seed"]("a CRM", []))

    def line(self, tier=None):
        return self.ns["open_change"](entry_tier=tier)

    def item(self, id, kind, parents=(), text="", title=None, **kw):
        return self.ns["requirement"](id, [], kind, title, text or f"{kind} {id}", list(parents), **kw)

    def result(self, items, reason=None, evidence=None, summary=None):
        return self.ns["draft_result"](True, "astra", "gpt", items, evidence or {}, reason, summary)

    def generate(self, task, tier, roots, items, **kw):
        self.drafts.append(self.result(items, **kw))
        if task == "import" and tier is None:      # the caller scans for the tier of the candidates it expects
            tier = self.ns["tier"](items[0].id) if items else "intent"
        u = self.ns["generate"](task, tier, roots, paths=["src"] if task == "import" else [])
        return u, self.packs[-1]

    def reply(self, t, agrees=True, same_meaning=..., note="reviewed", gap=None, by=("neon", "gemini")):
        """What an independent reviewer answers about a revision on the context it has now, not yet logged.
        `same_meaning` defaults to the verdict where the revision has a base."""
        ns = self.ns
        x = ns["state"](t)
        if same_meaning is ...:
            same_meaning = None if x.base is None else agrees
        return ns["review"](ns["ref"](x), ns["context"](x), *by, agrees, same_meaning, note, gap)

    def seal(self, c):
        "The line holds the states it changed, as I9 `reconcile_pass` leaves them in `items`."
        c.requirements = copy.deepcopy(self.ns["changed_states"]())

    def reconcile(self, tier=None, mode=None, reviews=(), decisions=()):
        """One pass, as far as this harness runs one: I9 `reconcile` as written. It takes in what the
        human's files now say, then the reviews, then the decisions as one batch. `reconcile_pass` is a
        stub, and `promote` and `attend` below do the two things of it that the cases need.
        Returns the pass's change line. A review that `valid_review` refuses and a batch that `decide`
        refuses are faults of the fixture."""
        ns = self.ns
        refused = len(self.refusals)
        ns["reconcile"](set(), tier, mode, [(r, []) for r in reviews], [], list(decisions))
        c = self.log[-1]
        assert all(any(r is v for v in c.reviews) for r in reviews), "fixture: I6 `valid_review` refuses a review"
        assert len(self.refusals) == refused, "fixture: I9 `decide` refuses the batch"
        return c

    def review(self, t, agrees=True, same_meaning=..., note="reviewed", gap=None, by=("neon", "gemini")):
        "An independent review of a revision, taken in by a pass of its own. Returns the logged review."
        r = self.reply(t, agrees, same_meaning, note, gap, by)
        self.reconcile(self.ns["tier"](t.id), reviews=[r])
        return r

    def decision(self, action, targets=(), entry=None, redirect=(), reason="as written", by="ilya"):
        "A human decision: on revisions, on the items whose open edit it means, or on an attention entry."
        return self.ns["decision"](None, by, action, list(targets), entry, list(redirect), reason)

    def decide(self, *ds):
        "Human decisions in one batch, taken in by a pass of their own."
        self.reconcile(decisions=ds)
        return ds[0] if len(ds) == 1 else ds

    def edit(self, id):
        "The human's open edit of the item, as a pass took it in."
        (x,) = [s for s in self.ns["pending"](id) if s.origin == "human"]
        return self.ns["ref"](x)

    def record(self, id, about, text, supersedes=(), justifies=None, decision_id=None, automatic=None):
        "The human appends a decision record to the decisions file, where the graph check reads it."
        self.records.append(self.ns["decision_record"](id, list(about), list(supersedes), decision_id, justifies,
                                                       automatic, text))
        return self.records[-1]

    def promote(self, t, accept=False):
        """A pass promotes a pending revision: I9 `approved`, which holds it to I7 `guards`, then `promote`.
        The pass first takes in an agreeing review of a generated revision that has none, or of a human's
        rewording that has none and changes the meaning, and, with `accept`, the human's direct accept."""
        ns = self.ns
        x = ns["state"](t)
        rs = [] if ns["latest_review"](x) else [self.reply(t)] if x.origin != "human" else [
            self.reply(t, True, False)] if ns["rewording"](x) else []
        ds = [self.decision("accept", [ns["ref"](x)])] if accept else []
        c = self.reconcile(ns["tier"](t.id), reviews=rs, decisions=ds)
        assert ns["approved"](x), (f"fixture: I9 `approved` refuses {x.id} revision {x.revision}: "
                                   f"{ns['holds'](x) or 'no accept covers it'}")
        ns["promote"](x, c)
        self.seal(c)
        return ns["ref"](x)

    def attend(self, t, *replies):
        """A pass comes to a revision: I9 `continue_work` as written, so `settle` and the entries and
        requests it raises. The reviewer answers the rounds with `replies` and then no more. The findings
        are I7 `guards` for a pending revision and, for a current one, what `structural` finds about it
        (`realization` reads the M3 Realized-by column, which this harness does not hold).
        Returns the pass's line and its attention entries by type."""
        ns = self.ns
        x = ns["state"](t)
        c = self.reconcile(ns["tier"](t.id))
        self.replies[:] = replies
        fs = ns["guards"](x) if x.lifecycle == "pending" else [
            f for f in ns["structural"](ns["live_graph"](), ns["accepted"]()) if ns["names"](f, x)]
        ns["continue_work"](c, x, fs)
        self.seal(c)
        assert not self.replies, "fixture: the pass asked for fewer rounds than the case scripts"
        return c, {q.type: q.id for q in c.attention}

    def write(self, *items, review=None):
        """A human writes items into the files and accepts them in one decision, and a pass promotes them
        in the order I9 gives: `reconcile`, so I5 `create` and I9 `decide`, then `approved` and `promote`.
        `review` is (agrees, same_meaning) of an independent review of the first item: one pass takes the
        edits in, the reviewer reads the edit, and the next pass takes in the review and the decision.
        An item that keeps the structure of its current revision waits for a review in any case, and the
        reviewer agrees and finds the meaning changed. Returns the refs, or the ref of a single item."""
        ns = self.ns
        tier = ns["tier"](items[0].id) if len(items) == 1 else None
        for i in items:
            self.files[i.id] = None if i.removed else i
        reworded = [i.id for i in items if ns["current"](i.id)
                    and ns["fields"](ns["revision_view"](ns["current"](i.id))) == ns["fields"](i)
                    and ns["fields"](ns["revision_view"](ns["current"](i.id)),True) != ns["fields"](i,True)]
        given = {k: (True, False) for k in reworded} | ({items[0].id: review} if review else {})
        rs = []
        if given:
            self.reconcile(tier)
            rs = [self.reply(self.edit(k), *r) for k, r in given.items()]
        c = self.reconcile(tier, reviews=rs, decisions=[self.decision("accept", [i.id for i in items])])
        pool = [ns["state"](d) for d in c.decisions[-1].targets]
        refs = [ns["ref"](x) for x in pool]
        while pool:
            order = sorted(pool, key=lambda x: (x.id, -int(x.approved_by[4:])))
            x = next((x for x in order if ns["approved"](x)), None)
            assert x is not None, (f"fixture: I9 `approved` refuses {order[0].id} revision "
                                   f"{order[0].revision}: {ns['holds'](order[0])}")
            ns["promote"](x, c)
            pool.remove(x)
        self.seal(c)
        return refs[0] if len(refs) == 1 else refs

    def add(self, id, kind, parents=(), text="", **kw):
        "A human adds an item, or rewrites one with a changed meaning, and it becomes current."
        return self.write(self.item(id, kind, parents, text, **kw))

    def change(self, id, text, editorial=False, **kw):
        """A human's new revision of a live item becomes current. `editorial`: an independent review
        confirms before the promotion that the meaning is the same."""
        ns = self.ns
        old = View(*self.store[(id, ns["current"](id).revision)])
        merged = {f: getattr(old, f) for f, _ in ns["requirement"]._spec
                  if f not in ("id", "aliases", "kind", "title", "text", "derives_from")}
        merged.update(kw)
        parents = merged.pop("parents", old.derives_from)
        return self.write(self.item(id, old.kind, parents, text, **merged), review=(True, True) if editorial else None)

    def submit(self, files, tests=None, declared=None, asserts=None, plan=None, expect="accept",
               by=("astra", "gpt"), tester=("opus", "claude"), failing=(), work=None, under=None,
               rerun=None, **over):
        """A developer's submission, a hot-fix or the work `under` a handoff, judged by I8 `check_submission`.

        `files` maps a path to its content hash, or to None to delete it. A path under `tests/` is a test
        file, a `.md` file a plan, anything else code. `tests` maps a test file to its tests, each (ID,
        exercised paths, tags). `declared` lists the signatures of the changed components, `asserts` maps
        a code file to its assertions as (position, item ID) and `plan` a plan file to its entries.
        The harness plays the developer's tools. One file's bytes hold one content: the signatures and
        assertions that extraction finds there, kept from the file's accepted content unless the call
        gives them. It reports that extraction, runs the accepted tests again beside the new ones under
        the configured runners (`rerun` names those it runs where it leaves some out, `failing` the tests
        that fail) and names the revisions I7 `scope`
        expects. `work` is the work ID where the developer chose one. `over` sets fields of the submission
        afterwards, for a case about a faulty one."""
        ns = self.ns
        a, g = ns["accepted"](), ns["live_graph"]()
        tests, asserts, plan = tests or {}, asserts or {}, plan or {}
        files = dict(files)
        for p, ts in tests.items():                   # a test file's bytes follow from its tests
            files.setdefault(p, "t" + ns["hash_json"](ts)[:7])

        def role(p):
            return "test" if "/tests/" in p else "plan" if p.endswith(".md") else "code"
        suite = [ns["test"](id, p, list(code), list(tags)) for p, ts in tests.items() for id, code, tags in ts]
        suite += [t for t in a.tests if t.artifact not in files and (rerun is None or t.id in rerun)]
        relied = {p for t in suite for p in [t.artifact] + t.exercises} - set(files)
        rows = [ns["artifact"](p, h, role(p), *(tester if role(p) == "test" else by)) for p, h in files.items()]
        rows += [v for v in a.artifacts if v.ref in relied]
        if declared is None and not any(s.declared is not None for s in ns["work"]().values()
                                        if s.verdict == "accept"):
            declared = []
        for v in rows:
            given = (v.ref in asserts or v.ref in plan or any(d.artifact == v.ref for d in declared or []))
            before = next((self.content[(u.ref, u.rev)] for u in a.artifacts if u.ref == v.ref), None)
            mine = before if before and not given else {
                "signatures": sorted((d.path, d.sig) for d in declared or [] if d.artifact == v.ref),
                "assertions": list(asserts.get(v.ref, [])), "plan": plan.get(v.ref)}
            if v.rev is not None:
                held = self.content.setdefault((v.ref, v.rev), mine)
                assert held == mine or not given, f"fixture: {v.ref} at {v.rev} cannot hold two contents"
        s = ns["submission"]("0.4.0", under.work_id if under else work or ns["fresh_work_id"](), under is None,
                             None, [], [], rows, declared, suite)
        b = ns["overlay"](a, s)
        cited = {k for entry in ns["plan"](b) for k in ns["citations"](entry)} if ns["plan_changed"](s, a) else set()
        s.input_revisions = under.slice.requirements if under else ns["slice"](ns["impact"](s, a, b, g) | cited, g, a).requirements
        digest, scoped = ns["inputs_digest"](s), ns["runners"](s)
        unit = next((r.id for r in scoped if r.family == "tests"), None)
        s.runs = [ns["run_outcome"](t.id, "fail" if t.id in failing else "pass", unit, digest) for t in suite]
        s.runner_outcomes = [ns["runner_outcome"](
            r.id, "fail" if r.family == "tests" and any(t.id in failing for t in suite) else "pass", digest)
            for r in scoped]
        if any(v.role == "code" and ns["bound_path"](v.ref, g) and v.rev for v in rows):
            s.ci_evidence = True
        for k, v in over.items():
            setattr(s, k, v)
        verdict = ns["check_submission"](s)
        assert verdict == expect, (f"fixture: I8 `check_submission` gives {verdict}, not {expect}: "
                                   f"{[(f.check, f.detail) for f in self.log[-1].checks[-1].findings]}")
        return s


    def supply(self, work, expect="accept", answers=None, **observed):
        """A developer's supplement to the waiting attempt under the work ID, judged by I8 `check_supplement`.
        Unless the case gives `answers`, it names the evidence request of that attempt."""
        ns = self.ns
        if answers is None:
            answers = [q.id for q in ns["outstanding"]() if q.kind == "evidence" and q.subjects[0].ref == work]
        verdict = ns["check_supplement"](ns["supplement"](work, answers, **observed))
        assert verdict == expect, (f"fixture: I8 `check_supplement` gives {verdict}, not {expect}: "
                                   f"{[(f.check, f.detail) for f in self.log[-1].checks[-1].findings]}")
        return self.work[-1]


# ------------------------------------------------------------------ cases

_BASE = {}      # the base project of the text last run: (text, its state)


def project(source):
    """A small product: two capabilities, one requirement chain, a two-component design.

    The project is initialized, the human writes thirteen items and accepts them in one decision, and a
    pass promotes them in the order I9 gives. Built once for a text and copied for each case."""
    e = Engine(source)
    if _BASE.get("text") == source:
        e.__dict__.update(copy.deepcopy(_BASE["state"]))
        return e
    e.start()
    e.write(
        e.item("INT-001", "capability"),
        e.item("INT-002", "capability"),
        e.item("INT-003", "constraint", constraint_type="limit"),
        e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts."),
        e.item("PRD-002", "functional_requirement", ["INT-002"], "The system shall export contacts."),
        e.item("USM-001", "epic", ["PRD-001"]),
        e.item("USM-002", "story", ["USM-001"]),
        e.item("DOM-001", "bounded_context", ["PRD-001"]),
        e.item("UX-001", "screen", ["USM-002"]),
        e.item("SYS-001", "container", ["PRD-001"], container_layer="application"),
        e.item("SYS-002", "component", ["SYS-001", "PRD-001"], owns=["src/a"], depends_on=["SYS-004"]),
        e.item("SYS-003", "interface", ["SYS-002"]),
        e.item("SYS-004", "component", ["SYS-001", "UX-001"], owns=["src/b"], depends_on=[]))
    _BASE.update(text=source, state=copy.deepcopy(e.dump()))
    return e
def ids(refs):
    return sorted(t.id for t in refs)


def verifies(path, *items, id="t1", negative=()):
    "`tests` for `Engine.submit`: one test, in a test file beside the code at `path`, that verifies the items."
    folder, _, name = path.rpartition("/")
    tags = [f"ears:{k}" for k in items] + [f"negative:{k}" for k in negative]
    return {f"{folder}/tests/{name}": [(id, [path], tags)]}


def bare(e, *items):
    """Another project on the same text, initialized and holding only the items given. It is checked
    with `e` when the case ends."""
    other = Engine(e.source)
    other.start()
    if items:
        other.write(*items)
    e.others.append(other)
    return other


def rev(e, id, revision=1):
    return e.ns["requirement_rev"](id, revision)


def evidence(e, *candidates):
    return {k: e.ns["import_evidence"](0.8, ["src/a.rs"], []) for k in candidates}


def unread(e, u, p, id):
    "The item is in neither the pack nor the slice the generation started from."
    return id not in ids(p.common + p.near + p.targets + u.inputs.requirements)


def case_pack_signature_of_common_item(e):
    "Closed 1: a declaration that realizes an item the pack read and then held in `common` stays in the pack."
    sig = e.ns["sig"]("a::api", "src/a/api.rs", "pub fn api()", ["SYS-003"])
    e.submit({"src/a/api.rs": "h1", "src/b/screen.rs": "h1"}, tests=verifies("src/a/api.rs", "PRD-001"),
             declared=[sig, e.ns["sig"]("b::screen", "src/b/screen.rs", "pub fn screen()", ["UX-001"])])
    u, p = e.generate("agent", "system", [e.ns["requirement_rev"]("SYS-002", 1)], [], reason="none")
    assert "SYS-003" in ids(p.common) and "SYS-003" not in ids(p.near)
    assert p.signatures == [sig], "and a declaration that realizes nothing the pack shows stays out"
    u, p = e.generate("agent", "system", [e.ns["requirement_rev"]("SYS-003", 1)], [], reason="none")
    assert p.signatures == [sig], "a declaration that realizes the target"


def case_pack_intent_parent_in_common(e):
    "Closed 2: at the intent tier a parent is in `common`, and `near` is empty."
    e.add("INT-004", "scenario", ["INT-001"])
    u, p = e.generate("agent", "intent", [e.ns["requirement_rev"]("INT-004", 1)], [], reason="none")
    assert "INT-001" in ids(p.common) and p.near == []


def case_pack_handoff_targets(e):
    "Closed 3: a handoff's targets are its roots and their system-design descendants."
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    e.ns["generate"]("handoff", "system", [e.ns["requirement_rev"]("SYS-002", 1)])
    assert ids(e.packs[-1].targets) == ["SYS-002", "SYS-003"]


def case_pack_handoff_touched_signature(e):
    "Closed 4: a handoff reads the items that the declarations in its write scope realize."
    for screen in ("UX-002", "UX-003", "UX-004"):
        e.add(screen, "screen", ["USM-002"])
    e.add("SYS-005", "component", ["SYS-001", "PRD-002"], owns=["src/c"], depends_on=[])
    sig = e.ns["sig"]("b::screen", "src/b/screen.rs", "pub fn screen()", ["UX-001"])
    far = e.ns["sig"]("c::far", "src/c/far.rs", "pub fn far()", ["UX-003"])
    two = e.ns["sig"]("b::list", "src/b/list.rs", "pub fn list()", ["UX-004", "UX-002"])
    old = e.ns["sig"]("b::old", "src/b/old.rs", "pub fn old()", ["UX-004"])
    e.submit({d.artifact: "h1" for d in (sig, far, two, old)}, declared=[sig, far, two, old],
             tests={**verifies("src/b/screen.rs", "PRD-001"), **verifies("src/c/far.rs", "PRD-002", id="t2")})
    e.change("UX-004", "gone", removed=True)          # removed after its declarations were accepted
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    e.ns["generate"]("handoff", "system", [e.ns["requirement_rev"]("SYS-002", 1)])
    p = e.packs[-1]
    assert {"UX-001", "UX-002"} <= set(ids(p.near)), "each live item that a declaration in the write scope realizes"
    assert not {"UX-003", "UX-004"} & set(ids(p.near + p.common))
    assert p.signatures == [sig, two, old], "every declaration in the write scope, whatever it realizes, and no other"
    assert e.work[-1].signatures == [sig, two, old], "the handoff keeps them"


def derived_scenario(e, parents):
    """A scenario that is derived again after its parent changed its meaning. The human accept of that change covers
    the rewrite (D60)."""
    e.add("INT-005", "scenario", ["INT-001"])
    a = e.change("INT-001", "a capability with another meaning")
    u, p = e.generate("derive", "intent", [a], [e.item("INT-005", "scenario", parents, "a rewritten scenario")])
    assert u.outcome == "ok" and len(u.outputs) == 1, "the derivation is admitted"
    return u, e.ns["state"](u.outputs[0])


def _parent_of_two(e):
    "Two scenarios below INT-001, which then changed its meaning. Returns its current revision."
    for k in ("INT-005", "INT-006"):
        e.add(k, "scenario", ["INT-001"])
    return e.change("INT-001", "a capability with another meaning")


def case_pack_only_parent_is_recorded(e):
    "Regression 1: a parent read only from the pack is among the recorded sources."
    u, x = derived_scenario(e, ["INT-001", "INT-002"])
    assert "INT-002" in ids(x.sources.requirements) and "INT-002" not in ids(u.inputs.requirements)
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
    f = e.ns["requirement_rev"]("PRD-002", 1)
    new = e.item("SYS-005", "component", ["SYS-001", "PRD-002"], owns=["src/c"], depends_on=["SYS-004"])
    u, p = e.generate("derive", "system", [f], [new])
    assert u.outcome == "ok", "a new component may join an existing container and depend on a component"
    x = e.ns["state"](u.outputs[0])
    assert e.ns["cascade"](x)
    assert "SYS-004" in ids(x.sources.requirements)
    assert not {"SYS-002", "SYS-003"} & set(ids(x.sources.requirements)), "a relative adds its basis, not its design"
    e.change("SYS-002", "a different component")      # a sibling in the container
    assert e.ns["cascade"](x)
    e.change("UX-001", "a different screen")          # a parent of the dependency SYS-004
    assert not e.ns["cascade"](x)


def case_reparented_draft_needs_direct_accept(e):
    "Regression 2: a rewrite that drops the trigger as a parent does not inherit its approval."
    e.add("INT-005", "scenario", ["INT-001"])
    a = e.ns["requirement_rev"]("INT-001", 1)
    u, p = e.generate("derive", "intent", [a], [e.item("INT-005", "scenario", ["INT-002"])])
    assert u.outcome == "ok", "the rewrite of an existing child is admitted"
    assert not e.ns["cascade"](e.ns["state"](u.outputs[0]))


def case_every_task_relates_within_its_read_set(e):
    "Regression 3: no task may relate a revision to an item it did not read."
    root = e.ns["requirement_rev"]("PRD-001", 1)
    stray = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts.",
                   depends_on=["PRD-002"])
    u, p = e.generate("agent", "prd", [root], [stray], reason="tidy")
    assert "PRD-002" not in ids(p.common + p.near + p.targets + u.inputs.requirements)
    assert u.outcome == "failed"
    ghost = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts.",
                   depends_on=["SYS-999"])
    u, p = e.generate("agent", "prd", [root], [ghost], reason="tidy")
    assert u.outcome == "failed"


def scan(e, n):
    return e.ns["scan"](["src/a.rs"], ["rust"], [], n)


def imported(e, roots, items, evidence=None):
    """A caller imports tier by tier, top-down: one draft for each tier among `items`, each with the candidates
    of the drafts before it among its roots and with their permanent IDs in place of the labels. Returns the
    generations and, in the order of `items`, the refs of the candidates."""
    ns = e.ns
    order = ["intent", "prd", "domain", "usm", "ux", "system"]
    names, made, runs = {}, {}, []
    for t in order:
        group = [ns["renamed"](i, names) for i in items if ns["tier"](i.id) == t]
        if not group:
            continue
        ev = {i.id: (evidence or {}).get(i.id) or ns["import_evidence"](0.8, ["src/a.rs"], []) for i in group}
        u, _ = e.generate("import", t, list(roots) + [made[k] for k in made], group, reason="scan", evidence=ev,
                          summary=scan(e, len(group)))
        runs.append(u)
        for i, k in zip(group, u.outputs):
            names[i.id] = k.id
            made[i.id] = k
        if u.outcome != "ok":
            break
    return runs, [made[i.id] for i in items if i.id in made]


def case_import_may_use_a_parent_it_reads(e):
    "Regression 4 and D53, cut 7: an import may derive a candidate from a live item in the pack of its tier."
    cand = e.item("DOM-002", "bounded_context", ["PRD-001"])
    ev = {"DOM-002": e.ns["import_evidence"](0.8, ["src/a.rs"], [])}
    u, p = e.generate("import", "domain", [e.ns["requirement_rev"]("PRD-001", 1)], [cand],
                      reason="scan", evidence=ev, summary=scan(e, 1))
    assert u.outcome == "ok" and p.tier == "domain" and not any(k.startswith("SYS") for k in ids(p.common))
    unit = e.item("SYS-005", "container", ["DOM-001"], container_layer="application")
    u, p = e.generate("import", "system", [], [unit], reason="scan", evidence=evidence(e, "SYS-005"),
                      summary=scan(e, 1))
    assert "DOM-001" in ids(p.common) and p.tier == "system", "an import reads the pack of one tier"
    assert "SYS-001" in ids(p.common), "item 18: a system-tier import reads the system design"
    assert u.outcome == "ok", "a parent held in `common` is eligible"
    assert "DOM-001" in ids(e.ns["state"](u.outputs[0]).sources.requirements)
    wrong = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall import contacts.")
    u, p = e.generate("import", "system", [rev(e, "INT-001")], [wrong], reason="scan", evidence=evidence(e, "PRD-003"),
                      summary=scan(e, 1))
    assert u.outcome == "failed", "a candidate of another tier takes another draft"


def case_import_orders_parents_first(e):
    "Regression 4 and D53, cut 7: the earlier candidates of an import draft are eligible parents, later ones are not."
    cap = e.item("INT-cap", "capability")
    use = e.item("INT-use", "scenario", ["INT-cap"])
    ev = {k: e.ns["import_evidence"](0.8, ["src/a.rs"], []) for k in ("INT-cap", "INT-use")}
    u, p = e.generate("import", "intent", [], [cap, use], reason="scan", evidence=ev, summary=scan(e, 2))
    assert u.outcome == "ok"
    assert e.ns["lineage"](e.ns["state"](u.outputs[1]))
    u, p = e.generate("import", "intent", [], [use, cap], reason="scan", evidence=ev, summary=scan(e, 2))
    assert u.outcome == "failed"
    runs, (a, b) = imported(e, [], [e.item("INT-more", "capability"),
                                    e.item("PRD-more", "functional_requirement", ["INT-more"], "The system shall merge contacts.")])
    assert [v.outcome for v in runs] == ["ok", "ok"] and e.ns["revision_view"](b).derives_from == [a.id], \
        "a candidate of a later draft takes the earlier draft's candidate as a root"
    assert e.ns["lineage"](e.ns["state"](b)) and a in e.ns["state"](b).sources.requirements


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
    a = e.ns["requirement_rev"]("INT-001", 1)
    u, p = e.generate("derive", "intent", [a], [e.item("INT-005", "scenario", ["INT-002"])])
    assert u.outcome == "failed", "a new child that omits the trigger"
    u, p = e.generate("derive", "intent", [a],
                      [e.item("PRD-009", "functional_requirement", ["INT-001"], "The system shall x.")])
    assert u.outcome == "failed", "a child at another tier"


def case_slice_only_draft_is_unchanged(e):
    "A draft that relates only to its slice behaves as before."
    u, x = derived_scenario(e, ["INT-001"])
    assert ids(x.sources.requirements) == ids(u.inputs.requirements) and e.ns["cascade"](x)
    e.change("INT-002", "a different capability")     # unrelated
    assert e.ns["cascade"](x)
    e.change("INT-001", "a different capability")     # the trigger
    assert not e.ns["cascade"](x)


def written_together(e):
    "The epic changed its meaning, and one derivation rewrites a flow of it and moves a story into that flow."
    e.add("USM-003", "flow", ["USM-001"])
    e.add("USM-004", "story", ["USM-001"])
    epic = e.change("USM-001", "an epic with another meaning")
    flow = e.item("USM-003", "flow", ["USM-001"], "a reworked flow")
    story = e.item("USM-004", "story", ["USM-001", "USM-003"])
    u, p = e.generate("derive", "usm", [epic], [flow, story])
    assert u.outcome == "ok"
    return u, e.ns["state"](u.outputs[0]), e.ns["state"](u.outputs[1])


def case_revision_inherits_once_its_cowritten_relative_is_in_force(e):
    "Defect 1: a revision that relates to one written with it inherits approval once that one is in force."
    u, f, s = written_together(e)
    assert "USM-003" not in ids(s.sources.requirements), "the flow it was written with is not a recorded input"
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
    e.add("USM-004", "story", ["USM-001"])
    epic = e.change("USM-001", "an epic with another meaning")
    u, p = e.generate("derive", "usm", [epic], [e.item("USM-004", "story", ["USM-001", "USM-003"])])
    s = e.ns["state"](u.outputs[0])
    assert "USM-003" in ids(s.sources.requirements) and e.ns["cascade"](s)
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
    """Edge: a derivation may retire a child of an item that changed, and the accept of the change covers the removal. It
    does so while nothing the removal was written on changes its meaning."""
    e.add("INT-005", "scenario", ["INT-001"])
    a = e.change("INT-001", "a second capability")
    gone = e.item("INT-005", "scenario", [], removed=True)
    u, p = e.generate("derive", "intent", [a], [gone])
    x = e.ns["state"](u.outputs[0])
    assert u.outcome == "ok" and e.ns["cascade"](x)
    e.change("INT-001", "a different capability")
    assert not e.ns["cascade"](x), "a removal inherits only while its trigger is unchanged"
    e.add("USM-005", "epic", ["PRD-001"])
    a = e.change("PRD-001", "The system shall store contacts and notes.")
    u, p = e.generate("derive", "usm", [a], [e.item("USM-005", "epic", [], removed=True)])
    x = e.ns["state"](u.outputs[0])
    assert u.outcome == "ok" and e.ns["cascade"](x)
    e.change("INT-003", "Everything stays on the device.")
    assert x.approved_by in [s.approved_by for s in e.ns["sources"](x)]
    assert not e.ns["cascade"](x), "and while what binds it is"


def case_failed_generation_records_its_slice(e):
    "Edge: a refused draft leaves a generation with the slice as inputs and no revisions."
    a = e.ns["requirement_rev"]("INT-001", 1)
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
    assert e.ns["lineage"](x) and "INT-002" in ids(x.sources.requirements)
    assert not e.ns["cascade"](x), "a proposal takes a direct accept"


def case_import_parent_change_needs_a_fresh_candidate(e):
    "Edge: an import candidate is ready only while the parent it read is unchanged."
    cand = e.item("SYS-005", "container", ["DOM-001"], container_layer="application")
    u, p = e.generate("import", None, [], [cand], reason="scan", evidence=evidence(e, "SYS-005"),
                      summary=scan(e, 1))
    assert u.outcome == "ok"
    x = e.ns["state"](u.outputs[0])
    assert e.ns["lineage"](x) and e.ns["import_ready"](x)
    assert "PRD-001" in ids(x.sources.requirements), "the parent's own parent is a recorded source"
    e.change("PRD-001", "The system shall keep contacts.")
    assert e.ns["import_ready"](x), "only a changed parent calls for a fresh candidate"
    e.change("DOM-001", "Bounded context DOM-001.", editorial=True)
    assert e.ns["import_ready"](x)
    e.change("DOM-001", "a different context")
    assert not e.ns["import_ready"](x)


def case_import_candidate_takes_a_new_id(e):
    "Edge: an import candidate may not take the ID of an item its task read, in the slice or the pack."
    taken = e.item("INT-001", "capability")
    u, p = e.generate("import", "intent", [], [taken], reason="scan", evidence=evidence(e, "INT-001"),
                      summary=scan(e, 1))
    assert "INT-001" in ids(p.common) and "INT-001" not in ids(u.inputs.requirements), "read in the pack alone"
    assert u.outcome == "failed"
    fresh = e.item("INT-004", "capability")
    u, p = e.generate("import", "intent", [], [fresh], reason="scan", evidence=evidence(e, "INT-004"),
                      summary=scan(e, 1))
    assert u.outcome == "ok"


def case_draft_shape(e):
    "Edge: a draft gives distinct IDs and, unless it derives, a reason for its items."
    root = e.ns["requirement_rev"]("INT-001", 1)
    twice = [e.item("INT-005", "scenario", ["INT-001"]), e.item("INT-005", "scenario", ["INT-001"])]
    u, p = e.generate("derive", "intent", [root], twice)
    assert u.outcome == "failed"
    u, p = e.generate("agent", "intent", [root], [e.item("INT-005", "scenario", ["INT-001"])])
    assert u.outcome == "failed"
    req = e.item("PRD-009", "functional_requirement", ["INT-001"], "The system shall archive contacts.")
    u, p = e.generate("agent", "intent", [root], [req], reason="a requirement")
    assert u.outcome == "failed", "an agent task stays at its tier, as a derivation does"
    cand = e.item("DOM-002", "bounded_context", ["PRD-001"])
    u, p = e.generate("import", None, [root], [cand], evidence=evidence(e, "DOM-002"), summary=scan(e, 1))
    assert u.outcome == "failed", "an import gives a reason too"
    u, p = e.generate("import", None, [root], [cand], reason="scan", evidence=evidence(e, "DOM-002"),
                      summary=scan(e, 1))
    assert u.outcome == "ok"
    u, p = e.generate("import", None, [root], [e.item("DOM-003", "bounded_context", ["PRD-001"])], reason="scan",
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
    e.add("SYS-011", "component", ["SYS-010", "PRD-002"], owns=["src/x"], depends_on=[])
    g = e.ns["live_graph"]()
    two = e.item("SYS-012", "component", ["SYS-001", "SYS-010", "PRD-002"], owns=["src/y"], depends_on=[])
    assert e.ns["container_layer"](two, g) is None, "of this harness: a draft under two containers has no layer"
    assert e.ns["container_layer"](g["SYS-002"], g) == "application"
    e.change("SYS-010", "gone", removed=True)
    assert "PRD-008" not in e.ns["basis"]({"SYS-011"}, e.ns["live_graph"]()), \
        "a component left without a layer is not bound by a constraint scoped to none"
    assert "INT-003" in e.ns["basis"]({"PRD-001"}, e.ns["live_graph"]()), "an intent constraint binds below intent"
    assert e.ns["basis"]({"INT-001"}, e.ns["live_graph"]()) == {"INT-001"}


def case_pack_names_its_task(e):
    "Format: a pack carries its task's roots in their order, trigger first."
    roots = [e.ns["requirement_rev"]("PRD-002", 1), e.ns["requirement_rev"]("PRD-001", 1)]
    u, p = e.generate("agent", "prd", list(roots), [], reason="none")
    assert (p.task, p.tier, p.roots, p.review) == ("agent", "prd", roots, None)
    assert u.roots == roots


def case_round_pack_names_the_review(e):
    "Format: the pack of a round names the review that its author answers."
    u, x = derived_scenario(e, ["INT-001"])
    key = dissent(e, u.outputs[0])
    again = e.item("INT-005", "scenario", ["INT-001"], "a narrower scenario")
    v, p = e.generate("round", "intent", [u.outputs[0]], [again], reason="narrowed")
    assert v.outcome == "ok" and p.review == key and key.endswith("/reviews/0")


def case_each_revision_records_what_it_relates_to(e):
    "Regression 1: every revision of a generation counts, not only the first."
    e.add("INT-004", "capability")
    root = _parent_of_two(e)
    one = e.item("INT-005", "scenario", ["INT-001", "INT-002"])
    two = e.item("INT-006", "scenario", ["INT-001", "INT-004"])
    u, p = e.generate("derive", "intent", [root], [one, two])
    assert u.outcome == "ok"
    y = e.ns["state"](u.outputs[1])
    assert "INT-004" in ids(y.sources.requirements) and e.ns["cascade"](y)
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
    assert "SYS-001" not in ids(start.requirements), "the container enters through the relation alone"
    x = e.ns["state"](u.outputs[0])
    assert "SYS-001" in ids(x.sources.requirements) and e.ns["cascade"](x)
    e.change("SYS-001", "a different container")
    assert not e.ns["cascade"](x)


def case_decision_record_about_a_relative_is_an_input(e):
    "Regression 1: an accepted decision record about a pack-only relative is a recorded input."
    e.record("PDR-001", ["INT-002"], "why INT-002")
    u, x = derived_scenario(e, ["INT-001", "INT-002"])
    assert x.sources.records == ["PDR-001"] and e.ns["cascade"](x)
    e.record("PDR-002", ["PRD-002"], "about an item outside the slice")
    assert e.ns["cascade"](x)
    e.record("PDR-003", ["INT-002"], "a second thought")
    assert not e.ns["cascade"](x)


def case_code_of_a_relative_is_an_input(e):
    "Regression 1: the accepted code of a pack-only relative is a recorded input, by content."
    e.submit({"src/b/lib.rs": "h1", "src/a/lib.rs": "h1", "src/b/plan.md": "p1"},
             tests=verifies("src/a/lib.rs", "PRD-001"), plan={"src/b/plan.md": ["Store contacts for USM-002."]})
    new = e.item("SYS-005", "component", ["SYS-001", "PRD-002"], owns=["src/c"], depends_on=["SYS-004"])
    u, p = e.generate("derive", "system", [rev(e, "PRD-002")], [new])
    x = e.ns["state"](u.outputs[0])
    assert [f[0] for f in x.sources.code] == ["src/a/tests/lib.rs", "src/b/lib.rs"], \
        "the dependency's code, and the test of a requirement in its basis"
    assert e.ns["cascade"](x)
    e.submit({"src/b/plan.md": "p2"}, plan={"src/b/plan.md": ["Store and list contacts for USM-002."]})
    assert e.ns["cascade"](x), "M2: plan edits preserve slices"
    e.submit({"src/a/lib.rs": "h2"})                  # SYS-002's code, no relative (Codex V23)
    assert e.ns["cascade"](x)
    e.submit({"src/b/lib.rs": "h2"})                  # the dependency's code
    assert not e.ns["cascade"](x)


def case_handoff_of_a_container(e):
    """Closed 3, for the story delivery: a handoff reaches every system-design descendant, its slice keeps it current,
    and it asks for none of the requirements above."""
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    root = rev(e, "SYS-001")
    u = e.ns["generate"]("handoff", "system", [root])
    h = e.work[-1]
    assert u.outcome == "ok" and h.governing == h.pack.roots == [root]
    assert ids(h.pack.targets) == ["SYS-001", "SYS-002", "SYS-003", "SYS-004"]
    assert set(ids(h.pack.targets)) <= set(ids(h.slice.requirements))
    assert h.write_scope == ["src/a", "src/b"]
    assert h.criteria == [] and "PRD-001" in ids(h.slice.requirements), "the requirement above is read"
    assert e.ns["slice_current"](h, e.ns["live_graph"](), e.code)
    e.change("SYS-003", "a different interface")      # two steps below the root
    assert not e.ns["slice_current"](h, e.ns["live_graph"](), e.code)
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    roots = [rev(e, "SYS-004"), rev(e, "SYS-002")]
    e.ns["generate"]("handoff", "system", list(roots))
    assert e.work[-1].governing == e.work[-1].pack.roots == roots, "the governing items keep the task's order"


def case_roots_keep_their_order(e):
    "Format: the engine keeps the caller's order of roots, so the first stays the trigger."
    first = e.change("PRD-002", "The system shall export all contacts.")    # under a decision of its own
    roots = [first, rev(e, "PRD-001")]
    u, p = e.generate("derive", "system", list(roots), [
        e.item("SYS-005", "system_requirement", ["PRD-002", "PRD-001"], "The service shall export nightly.")])
    assert u.outcome == "ok" and p.roots == roots and u.roots == roots
    x, state = e.ns["state"](u.outputs[0]), e.ns["state"]
    assert state(first).approved_by != state(roots[1]).approved_by
    assert x.approved_by == state(first).approved_by and e.ns["cascade"](x), "it inherits the first root's approval"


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
    assert "USM-003" in ids(p.near) and "USM-003" not in ids(start.requirements)
    assert u.outcome == "ok" and "USM-003" in ids(e.ns["state"](u.outputs[0]).sources.requirements)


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
        bad = e.item(id, kind, parents, text, departs_from={"INT-099": "PDR-001"})
        u, p = e.generate(task, tier, [root], [bad], reason="tidy", **kw)
        assert u.outcome == "failed" and u.outputs == [], task
        u, p = e.generate(task, tier, [root], [good], reason="tidy", **kw)
        assert u.outcome == "ok", task
    text = "The system shall store contacts."
    attempt("repair", "prd", rev(e, "PRD-001"), "PRD-001", "functional_requirement", ["INT-001"], text)
    attempt("upward", "prd", rev(e, "PRD-001"), "PRD-001", "functional_requirement", ["INT-001"], text)
    u, x = derived_scenario(e, ["INT-001"])
    e.review(u.outputs[0], False, note="too broad")
    attempt("round", "intent", u.outputs[0], "INT-005", "scenario", ["INT-001"], "a narrower scenario")


def case_import_candidates_relate_to_one_another(e):
    """Regression 4: an import candidate may depend on a candidate of its draft, also a later one. A derived
    revision may not."""
    part = e.item("SYS-005", "component", ["SYS-001", "PRD-001"], owns=["src/c"], depends_on=["SYS-006"])
    peer = e.item("SYS-006", "external_system", ["PRD-001"])
    root = rev(e, "PRD-001")
    u, p = e.generate("derive", "system", [root], [part, peer])
    assert u.outcome == "failed", "a derivation relates only to what it read"
    u, p = e.generate("import", "system", [root], [part, peer], reason="scan",
                      evidence=evidence(e, "SYS-005", "SYS-006"), summary=scan(e, 2))
    assert u.outcome == "ok" and e.ns["revision_view"](u.outputs[0]).depends_on == [u.outputs[1].id]


def case_import_candidate_waits_for_its_earlier_parent(e):
    "Regression 4: a candidate records what it relates to and is ready once its earlier parent is current."
    unit = e.item("SYS-005", "container", ["DOM-001"], container_layer="application")
    part = e.item("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/c"], depends_on=[])
    u, p = e.generate("import", None, [], [unit, part], reason="scan",
                      evidence=evidence(e, "SYS-005", "SYS-006"), summary=scan(e, 2))
    assert u.outcome == "ok" and "DOM-001" not in ids(u.inputs.requirements)
    a, b = (e.ns["state"](k) for k in u.outputs)
    assert "DOM-001" in ids(a.sources.requirements) and a.sources == b.sources, "the candidate parent is no live input"
    assert e.ns["lineage"](a) and e.ns["lineage"](b)
    assert e.ns["import_ready"](a) and not e.ns["import_ready"](b), "the container goes first"
    e.promote(u.outputs[0], accept=True)
    assert e.ns["import_ready"](b)
    why = e.records[-1]
    assert (why.id, why.about, why.justifies, why.text) == ("ADR-001", ["SYS-005"], u.outputs[0], "scan")
    assert why.decision_id == a.approved_by == "DEC-002", "I9 `promote`: generated design is promoted with its record"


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
    assert u.outcome == "failed" and u.outputs == [] and u.inputs.requirements == [root]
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
    assert [t for t in v.inputs.requirements if t.id == "INT-004"] == [root]


def case_round_answers_the_latest_review_of_its_root(e):
    "Format: among several reviews the round's pack names the latest one of its root."
    u, x = derived_scenario(e, ["INT-001"])
    c = e.reconcile("intent", reviews=[e.reply(u.outputs[0], False, note="too broad"),
                                       e.reply(u.outputs[0], False, note="still too broad"),
                                       e.reply(rev(e, "INT-002"), note="fine")])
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
    req = e.item("PRD-003", "functional_requirement", [root.id], "The system shall import contacts.")
    u, p = e.generate("import", None, [root], [req], reason="scan", evidence=evidence(e, "PRD-003"),
                      summary=scan(e, 1))
    x = e.ns["state"](u.outputs[0])
    assert u.outcome == "ok" and root in x.sources.requirements and not e.ns["import_ready"](x)
    e.promote(root)
    assert e.ns["import_ready"](x)


def case_import_resolves_earlier_tiers_first(e):
    "Edge and D53, cut 7: an import candidate waits for the import candidates at earlier tiers."
    cap = e.item("INT-006", "capability")
    more = e.item("INT-007", "capability")
    req = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall import contacts.")
    runs, outs = imported(e, [rev(e, "INT-001")], [cap, more, req])
    a, b, c = (e.ns["state"](k) for k in outs)
    assert len(runs) == 2 and e.ns["import_ready"](a) and e.ns["import_ready"](b) and not e.ns["import_ready"](c)
    e.promote(outs[0], accept=True)
    assert not e.ns["import_ready"](c), "another candidate of an earlier tier is still pending"
    e.promote(outs[1], accept=True)
    assert e.ns["import_ready"](c)
    cap, more = e.item("INT-008", "capability"), e.item("INT-009", "capability")
    req = e.item("PRD-004", "functional_requirement", ["INT-001"], "The system shall merge contacts.")
    u, _ = e.generate("import", "prd", [rev(e, "INT-001")], [req], reason="scan", evidence=evidence(e, "PRD-004"),
                      summary=scan(e, 1))
    c = e.ns["state"](u.outputs[0])
    assert e.ns["import_ready"](c)
    v, _ = e.generate("import", "intent", [], [cap, more], reason="scan", evidence=evidence(e, "INT-008", "INT-009"),
                      summary=scan(e, 2))
    assert not e.ns["import_ready"](c), "whichever draft came first"
    e.promote(v.outputs[1], accept=True)
    assert not e.ns["import_ready"](c), "whichever of them it is"
    e.promote(v.outputs[0], accept=True)
    assert e.ns["import_ready"](c)


def case_editorial_revision(e):
    "Edge: a revision is editorial when its fields are unchanged and the review before its promotion says so."
    editorial, state = e.ns["editorial"], e.ns["state"]
    assert not editorial(state(rev(e, "INT-002"))), "a first revision"
    t = e.change("INT-002", "Capability INT-002.", editorial=True)
    assert editorial(state(t)) and e.ns["equivalent"](t, t) and e.ns["equivalent"](rev(e, "INT-002"), t)
    e.review(t, True, False)                          # on a later line than the promotion
    assert editorial(state(t)), "promotion froze the comparison"
    assert not editorial(state(e.change("INT-001", "another wording"))), "no review confirmed it"
    for agrees, same_meaning in ((True, False), (False, True)):
        t = e.write(e.item("INT-001", "capability", text=f"wording {agrees}"), review=(agrees, same_meaning))
        assert not editorial(state(t))
    t = e.change("PRD-001", "The system shall store contacts.", editorial=True, parents=["INT-001", "INT-002"])
    assert not editorial(state(t)), "a changed field is a change of meaning"
    e.files["DOM-001"] = e.item("DOM-001", "bounded_context", ["PRD-001"], "Bounded context DOM-001.")
    e.reconcile("domain")
    t = e.edit("DOM-001")
    c = e.reconcile("domain", reviews=[e.reply(t, True, True), e.reply(rev(e, "INT-003"))],
                    decisions=[e.decision("accept", [t])])
    e.promote(t)
    assert c.reviews[0].target == t and len(c.reviews) == 2 and editorial(state(t)), \
        "the confirming review may share its line with others"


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
    assert not set(ids(p.near)) & set(ids(p.targets + p.common)), "a target or a common item is no near item"


def case_review_pack(e):
    """Closed 4, for the direct review: a review reads what it rests on, nothing two steps up, and its base once it
    has one."""
    review_pack, state = e.ns["review_pack"], e.ns["state"]
    p = review_pack(state(rev(e, "SYS-002")))
    assert (p.task, ids(p.targets), p.bases) == ("review", ["SYS-002"], [])
    assert {"PRD-001", "SYS-001", "SYS-003", "SYS-004"} <= set(ids(p.near)) | set(ids(p.common))
    assert not {"INT-001", "PRD-002"} & set(ids(p.near + p.common)), "neither a grandparent nor a stranger"
    e.add("SYS-005", "interface", ["SYS-002"])
    own = e.ns["sig"]("a::run", "src/a/run.rs", "pub fn run()", ["SYS-003"])
    e.submit({"src/a/list.rs": "h1", "src/a/run.rs": "h1"}, tests=verifies("src/a/run.rs", "PRD-001"),
             declared=[e.ns["sig"]("a::list", "src/a/list.rs", "pub fn list()", ["SYS-005"]), own])
    assert review_pack(state(rev(e, "SYS-003"))).signatures == [own], "a review reads its target's declarations"
    u, p = e.generate("agent", "system", [rev(e, "SYS-003")], [], reason="none")
    assert len(p.signatures) == 2, "a generation reads those of what its pack shows as well"
    t = e.change("SYS-002", "a different component")
    assert review_pack(state(t)).bases == [rev(e, "SYS-002")]
    u, p = e.generate("agent", "system", [t], [], reason="none")
    assert p.bases == [], "a generation names a base only for a pending root"


def case_pack_decision_records(e):
    "Closed 1: a pack holds the accepted decision records about its targets, common items and near items."
    e.record("PDR-001", ["PRD-001"], "first")
    e.record("PDR-002", ["INT-003"], "about a common item")
    e.record("PDR-003", ["INT-001"], "about a near item")
    e.record("PDR-004", ["PRD-002"], "about an item the pack does not show")
    e.record("PDR-005", ["PRD-001"], "second, replacing the first", supersedes=["PDR-001"])
    u, p = e.generate("agent", "prd", [rev(e, "PRD-001")], [], reason="none")
    assert p.records == ["PDR-002", "PDR-003", "PDR-005"]


def start(e, task, tier, root):
    "The IDs of the slice a generation would start from."
    return ids(e.ns["generation_basis"](task, tier, [rev(e, root)], e.ns["live_graph"](), e.code).requirements)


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


def case_second_justification_counts(e):
    "30. Only the first justification is set aside."
    e.record("ADR-001", ["SYS-002"], "why this revision", justifies=rev(e, "SYS-002"))
    e.record("ADR-002", ["SYS-002"], "why, in other words", justifies=rev(e, "SYS-002"))
    assert e.ns["context"](e.ns["state"](rev(e, "SYS-002"))).records == ["ADR-002"]


def case_unscoped_constraint_binds_nothing(e):
    "40. An unscoped constraint is absent from design inputs."
    e.add("PRD-005", "product_constraint", ["INT-003"], "The system shall run in one region.")
    e.add("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    assert "PRD-005" not in start(e, "derive", "system", "PRD-007")


def case_generate_refuses_unusable_roots(e):
    "Edge: an operation refuses repeated, stale or missing roots before it drafts."
    one, old = rev(e, "INT-001"), rev(e, "INT-002")
    assert refused(e, "agent", "intent", [one, one]), "a root named twice"
    e.change("INT-002", "a different capability")
    assert refused(e, "agent", "intent", [old]), "a superseded revision"
    assert refused(e, "agent", "intent", [one, old]), "in any position"
    assert refused(e, "derive", "intent", []), "a derivation without a root"
    u, x = derived_scenario(e, ["INT-001"])
    assert refused(e, "derive", "prd", [_now(e, "INT-001"), u.outputs[0]]), "a derivation from a pending revision"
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
    "Format: the project's seed goes to intent-tier work and to an import of any tier, and to no other task."
    e.generate("agent", "intent", [rev(e, "INT-001")], [], reason="none")
    e.generate("import", "prd", [], [], reason="scan", summary=scan(e, 0))
    e.generate("agent", "prd", [rev(e, "PRD-001")], [], reason="none")
    e.generate("derive", "intent", [rev(e, "INT-001")], [])
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    e.ns["generate"]("handoff", "system", [rev(e, "SYS-002")])
    assert [s.text if s else None for s in e.seeds] == ["a CRM", "a CRM", None, "a CRM", None]
    assert [c.entry_tier for c in e.log[2:]] == ["intent", "prd", "prd", "intent", None], "a line names its tier"


def case_generation_answers_the_request_it_names(e):
    "Edge: a derivation that rewrites every child due answers the request it names."
    x = e.ns["state"](rev(e, "INT-001"))
    e.ns["need"](e.line("intent"), x, "derive", "prd")  # as a pass asks once a revision is promoted
    assert [q.id for q in e.ns["outstanding"]()] == ["REQ-001"]
    owes, other = e.ns["owes"], e.ns["state"](rev(e, "INT-002"))
    assert ("derive", "prd") in owes(x, []) and ("derive", "prd") not in owes(other, []), (
        "D53, cut 9: a request is the receipt of its own subject's obligation, whatever another revision was asked")
    child = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts and notes.")
    e.drafts.append(e.result([child]))
    u = e.ns["generate"]("derive", "prd", [rev(e, "INT-001")], answer_ids=["REQ-001"])
    line = e.log[-1]
    assert u.outcome == "ok" and [(a.id, a.result) for a in line.answers] == [("REQ-001", f"{line.id}/generations/0")]
    assert ("derive", "prd") not in owes(x, []) and not e.ns["outstanding"](), "answered, it is owed no more"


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
    v, p = e.generate("agent", "intent", [u.outputs[0]], [e.item(x.id, "scenario", ["INT-001"], "again")], reason="again")
    assert v.outcome == "ok" and not e.ns["cascade"](x) and not e.ns["cascade"](e.ns["state"](v.outputs[0]))
    return x.id


def case_only_an_agents_rewrite_or_a_new_design_item_inherits(e):
    """Edge, D60: an upward proposal never takes an upstream accept, although the item above the one it rewrites has
    changed its meaning. A rewrite of the same item by a derivation, a repair or an agent of its own accord takes the
    accept of that change. A removal that nothing upstream calls for takes none."""
    draft = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts and notes.")
    for task, inherits in (("upward", False), ("derive", True), ("repair", True), ("agent", True)):
        o = project(e.source)
        e.others.append(o)
        root = o.change("INT-001", "a capability with another meaning")
        u, _ = o.generate(task, "prd", [root if task == "derive" else rev(o, "PRD-001")], [draft],
                          reason="the capability changed")
        x = o.ns["state"](u.outputs[0])
        assert u.outcome == "ok" and o.ns["cascade"](x) is inherits, task
        assert x.approved_by == (o.ns["state"](root).approved_by if inherits else None), task
    e.add("INT-005", "scenario", ["INT-002"])
    gone = e.item("INT-005", "scenario", [], removed=True)
    u, _ = e.generate("agent", "intent", [rev(e, "INT-005")], [gone], reason="unused")
    x = e.ns["state"](u.outputs[0])
    assert u.outcome == "ok" and x.approved_by is None and not e.ns["cascade"](x)


def case_near_items(e):
    "Closed 4: near a target are its relatives, its children, its siblings and its dependencies' interfaces."
    e.add("SYS-010", "interface", ["SYS-004"])
    e.add("SYS-011", "system_requirement", ["SYS-004"], "The exporter shall write CSV.")
    e.add("SYS-012", "interface", ["SYS-004"])
    e.add("SYS-013", "component", ["SYS-001", "PRD-002"], owns=["src/d"], depends_on=[])
    e.add("SYS-014", "interface", ["SYS-013"])
    e.add("SYS-015", "system_requirement", ["PRD-001"], "The exporter shall write CSV.")
    e.add("SYS-017", "component", ["SYS-001", "PRD-002"], owns=["src/e"], depends_on=[])
    e.add("SYS-016", "interface", ["SYS-017"])
    e.add("USM-003", "flow", ["USM-001"])
    e.change("SYS-002", "component SYS-002", depends_on=["SYS-004", "SYS-013", "SYS-017"])
    e.change("SYS-017", "gone", removed=True)            # a dependency, and an interface's parent, no longer live
    near, g = e.ns["near"], e.ns["live_graph"]()
    design = near({"SYS-002"}, "system", g)
    assert {"SYS-001", "PRD-001", "SYS-003", "SYS-004"} <= design and "SYS-011" not in design
    assert {"SYS-010", "SYS-012", "SYS-014"} <= design, "every interface of every live dependency"
    assert "SYS-015" in design, "a sibling under its second parent"
    story = near({"USM-002"}, "usm", g)
    assert {"USM-001", "USM-003", "UX-001"} <= story and not {"PRD-001", "DOM-001"} & story, \
        "the model is no child of a story (D54)"
    assert {"USM-001", "DOM-001"} <= near({"PRD-001"}, "prd", g), "both branches hang from the requirement"
    assert "USM-002" in near({"USM-001"}, "usm", g), "a child that is no input of its parent"
    assert "USM-002" in near({"USM-003"}, "usm", g), "a sibling that stands first under their parent"
    assert {"SYS-003", "UX-001"} <= near({"SYS-002", "USM-002"}, "system", g), "each target counts"
    assert near({"SYS-016"}, "system", g) == {"INT-003"} and near({"SYS-777"}, "system", g) == set()


def case_review_context(e):
    """Edge, for the direct review: a review's inputs are the revision, its parents, its children and boundaries as
    written, and the records and code of these. What a boundary or a child rests on is no input."""
    context, state = e.ns["context"], e.ns["state"]
    e.add("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    e.add("SYS-007", "trust_boundary", ["PRD-007"], separates=["SYS-001"])
    e.add("SYS-012", "component", ["SYS-001", "PRD-002"], owns=["src/e"], depends_on=[])  # no relative leads to it
    assert set(ids(context(state(rev(e, "SYS-001"))).requirements)) == {
        "SYS-001", "PRD-001", "INT-003", "SYS-002", "SYS-004", "SYS-007", "SYS-012"}
    e.submit({"src/a/lib.rs": "h1", "src/a/plan.md": "p1", "src/b/lib.rs": "h1", "src/a/util.rs": "h1"},
             tests={"src/a/tests/store.rs": [("t1", ["src/a/lib.rs"], ["ears:PRD-001"])],
                    "src/b/tests/export.rs": [("t2", ["src/b/lib.rs"], ["ears:PRD-002"])]},
             asserts={"src/b/lib.rs": [(3, "PRD-001")]}, plan={"src/a/plan.md": ["Store contacts for USM-002."]})
    e.record("ADR-001", ["SYS-002"], "why this revision", justifies=rev(e, "SYS-002"))
    e.record("ADR-002", ["SYS-002"], "a later thought")
    e.record("ADR-004", ["SYS-004"], "about its dependency")
    e.record("PDR-001", ["INT-001"], "about its grandparent")
    b = context(state(rev(e, "SYS-002")))
    assert [f[0] for f in b.code] == ["src/a/lib.rs", "src/a/tests/store.rs", "src/a/util.rs"], \
        "a component's own paths, without the plan"
    assert [f[0] for f in context(state(rev(e, "PRD-001"))).code] == ["src/a/tests/store.rs", "src/b/lib.rs"], \
        "a requirement's tests and assertions, and not the code they exercise"
    assert b.records == ["ADR-002", "ADR-004"], "neither the record of this very revision nor one two steps up"
    assert context(state(rev(e, "SYS-004"))).records == ["ADR-004"]
    gone = e.item("SYS-003", "interface", [], removed=True)
    u, p = e.generate("agent", "system", [rev(e, "SYS-003")], [gone], reason="unused")
    assert u.outputs[0] in context(state(u.outputs[0])).requirements, "a pending removal is among its own inputs"


def case_a_relation_names_an_item_of_the_pack(e):
    """22 and D53, cut 3. A revision relates only to items its pack shows. A parent that stands in the slice
    alone is refused, and admitted once the task takes it among its governing items."""
    root = rev(e, "USM-002")
    again = e.item("USM-002", "story", ["USM-001", "PRD-001"], "a story tied to its requirement")
    u, p = e.generate("agent", "usm", [root], [again], reason="tied to the requirement")
    assert "PRD-001" not in ids(p.common + p.near + p.targets) and "PRD-001" in ids(u.inputs.requirements)
    assert u.outcome == "failed" and not u.outputs, "the author never read the requirement"
    u, p = e.generate("agent", "usm", [root, rev(e, "PRD-001")], [again], reason="tied to the requirement")
    assert "PRD-001" in ids(p.targets) and u.outcome == "ok" and ids(u.outputs) == ["USM-002"]


def case_each_revision_has_its_own_inputs(e):
    "Defect 2: a parent that one revision names is no input of the revisions written with it."
    e.add("INT-004", "capability")
    root = _parent_of_two(e)
    one = e.item("INT-005", "scenario", ["INT-001", "INT-002"])
    two = e.item("INT-006", "scenario", ["INT-001", "INT-004"])
    u, p = e.generate("derive", "intent", [root], [one, two])
    x, y = (e.ns["state"](k) for k in u.outputs)
    assert x.sources.requirements == [root, rev(e, "INT-002")], "refs in ID order (Codex V11)"
    assert y.sources.requirements == [root, rev(e, "INT-004")]
    assert u.inputs.requirements == [root], "the generation records the slice it started from"
    e.change("INT-004", "a different capability")
    assert e.ns["cascade"](x) and not e.ns["cascade"](y)


def case_a_draft_names_new_items_by_labels(e):
    """2 and D53, cut 4. An ID that is not known is the label of a new item. The engine gives the new items
    of an admitted draft the next unused numbers in the draft's order and writes them into the relations.
    A known ID is an exact reference: it stands in the pack or the draft is refused."""
    ns = e.ns
    cap = e.item("INT-new", "capability")
    use = e.item("INT-use", "scenario", ["INT-new", "INT-001"])
    two = e.item("INT-b", "scenario", ["INT-new"])
    ev = {k: ns["import_evidence"](c, ["src/a.rs"], []) for k, c in (("INT-new", 0.9), ("INT-use", 0.8), ("INT-b", 0.7))}
    u, p = e.generate("import", "intent", [], [cap, use, two], reason="scan", evidence=ev, summary=scan(e, 3))
    assert u.outcome == "ok" and [k.id for k in u.outputs] == ["INT-004", "INT-005", "INT-006"], "in the draft's order"
    views = {k.id: ns["revision_view"](k) for k in u.outputs}
    assert views["INT-005"].derives_from == ["INT-004", "INT-001"] and views["INT-006"].derives_from == ["INT-004"]
    assert [ns["state"](k).imported.confidence for k in u.outputs] == [0.9, 0.8, 0.7], "each candidate keeps its evidence"
    assert not {"INT-new", "INT-use", "INT-b"} & ns["known_ids"](), "a label is no ID"
    v, _ = e.generate("import", "intent", [], [e.item("INT-new", "capability")], reason="scan",
                      evidence=evidence(e, "INT-new"), summary=scan(e, 1))
    assert ids(v.outputs) == ["INT-007"], "the same label in another draft names another item"
    e.decide(e.decision("reject", [v.outputs[0]], redirect=["INT-001"], reason="not ours"))
    gone = e.item("INT-007", "scenario", ["INT-001"])
    w, p = e.generate("derive", "intent", [rev(e, "INT-001")], [gone])
    assert w.outcome == "failed" and "INT-007" not in ids(p.targets + p.common + p.near), "a known ID the pack does not show"
    n = len(ns["known_ids"]())
    w, _ = e.generate("derive", "intent", [rev(e, "INT-001")], [e.item("INT-x", "scenario", ["INT-missing"])])
    assert w.outcome == "failed" and len(ns["known_ids"]()) == n, "a refused draft is given no ID"
    w, _ = e.generate("derive", "intent", [rev(e, "INT-001")], [e.item("INT-x", "scenario", ["INT-001"])])
    assert ids(w.outputs) == ["INT-008"]
    i = e.item("SYS-a", "component", ["SYS-b", "PRD-001"], depends_on=["SYS-c"], separates=["SYS-b"], departs_from={"INT-d": "PDR-001"})
    j = ns["renamed"](i, {"SYS-a": "SYS-010", "SYS-b": "SYS-011", "SYS-c": "SYS-012", "INT-d": "INT-009"})
    assert (j.id, j.derives_from, j.depends_on, j.separates, j.departs_from) == (
        "SYS-010", ["SYS-011", "PRD-001"], ["SYS-012"], ["SYS-011"], {"INT-009": "PDR-001"}), "of this harness's `renamed`"
    assert (i.id, i.derives_from, i.departs_from) == ("SYS-a", ["SYS-b", "PRD-001"], {"INT-d": "PDR-001"}) and j.text == i.text


def refused(e, task, tier, roots, result=None):
    "The operation aborts before it drafts, and leaves the project as it found it."
    e.drafts.append(result or e.result([], reason="none"))
    before = (len(e.log), e.counter, len(e.store), len(e.work))
    try:
        e.ns["generate"](task, tier, roots)
    except Abort:
        e.drafts.pop()
        assert (len(e.log), e.counter, len(e.store), len(e.work)) == before, "I5: an aborted operation leaves nothing"
        return True
    return False


def case_round_answers_one_dissent(e):
    "Defects 3 and 4: a round has one root, and that root has a current dissenting review."
    a = e.item("INT-005", "scenario", ["INT-001"])
    b = e.item("INT-006", "scenario", ["INT-001"])
    u, p = e.generate("derive", "intent", [rev(e, "INT-001")], [a, b])
    assert refused(e, "round", "intent", [u.outputs[0]]), "nothing to answer"
    c = e.reconcile("intent", reviews=[e.reply(u.outputs[0], False, note="A is too broad"),
                                       e.reply(u.outputs[1], note="B is fine")])
    assert refused(e, "round", "intent", [u.outputs[0], u.outputs[1]]), "two roots"
    assert refused(e, "round", "intent", [u.outputs[1]]), "an agreeing review asks for no answer"
    assert refused(e, "round", "intent", []), "no root"
    again = e.item(u.outputs[0].id, "scenario", ["INT-001"], "a narrower A")
    v, p = e.generate("round", "intent", [u.outputs[0]], [again], reason="narrowed A")
    assert v.outcome == "ok" and p.review == f"{c.id}/reviews/0"
    e.change("INT-001", "a different capability")     # the dissent no longer stands on current inputs
    assert refused(e, "round", "intent", [u.outputs[0]])


def case_a_gap_comes_to_a_human_at_the_round_limit(e):
    """D53, cut 9: below the round limit an unresolved gap is owed a realization and raises no entry. At the
    limit it comes to a human, once. A dissent that names no gap raises a dispute alone."""
    ns, gap = e.ns, "no scenario for export"
    t = rev(e, "INT-002")
    x = ns["state"](t)
    r = e.review(t, True, gap=gap)
    c, q = e.attend(t)
    assert q == {} and x.rounds == 0 and ns["unresolved"](r, "gap")
    assert [(k.kind, k.detail) for k in c.requests] == [("realization", ns["key"](r))]
    u, _ = derived_scenario(e, ["INT-001"])
    e.review(u.outputs[0], True, gap=gap)
    c, q = e.attend(u.outputs[0])
    assert not c.requests, "a pending revision owes no realization: it waits for its approval"
    t = _now(e, "INT-001")
    e.review(t, False, note="too broad")
    c, q = e.attend(t, *(e.reply(t, False, note="still too broad") for _ in range(3)))
    assert sorted(q) == ["dispute"] and ns["state"](t).rounds == 3, "three rounds, and no gap was named"
    assert not c.requests, "no reviewer offered an alternative, so none is owed"
    t = rev(e, "PRD-001")
    e.review(t, False, note="too broad", gap=gap)
    c, q = e.attend(t, *(e.reply(t, False, note="still too broad", gap=gap) for _ in range(3)))
    assert sorted(q) == ["dispute", "gap"] and not [k for k in c.requests if k.kind == "realization"]
    c, q = e.attend(t)
    assert q == {} and not c.requests, "an open entry is raised once"


def case_what_a_revision_owes_for_findings(e):
    """D53, cut 9: I9 `owes` on findings as a check gives them. A current revision owes a repair for each blocking
    finding, evidence for a test or plan finding and a realization for any other, in the order found. While its
    gap entry is open it owes no realization, and a pending revision owes none of these."""
    ns = e.ns
    t = rev(e, "PRD-001")
    x, at = ns["state"](t), [ns["subject"]("requirement", "PRD-001", 1)]
    fs = [ns["finding"]("graph", at, "block", "shape"), ns["finding"]("coverage", at, "incomplete", "tests"),
          ns["finding"]("coverage", at, "incomplete", "plan"), ns["finding"]("signatures", at, "incomplete", "unbound")]
    e.review(t)
    assert ns["owes"](x, fs) == [("repair", fs[0]), ("evidence", fs[1]), ("evidence", fs[2]), ("realization", fs[3])]
    assert ns["owes"](x, fs[1:2] + fs[:1]) == [("evidence", fs[1]), ("repair", fs[0])]
    e.review(t, False, note="too broad", gap="no export")
    _, q = e.attend(t, *(e.reply(t, False, note="still too broad", gap="no export") for _ in range(3)))
    assert sorted(q) == ["dispute", "gap"]
    assert ns["owes"](x, fs) == [("repair", fs[0]), ("evidence", fs[1]), ("evidence", fs[2])]
    e.decide(e.decision("defer", entry=q["gap"], reason="later"))
    assert x.rounds == 0 and ns["owes"](x, []) == [], "deferred, the gap still waits for its human"
    u, _ = e.generate("agent", "intent", [rev(e, "INT-002")], [e.item("INT-002", "capability", text="sharper")],
                      reason="sharper")
    assert ns["owes"](ns["state"](u.outputs[0]), fs) == [("review", "independent judgment")]


def case_a_derivation_is_owed_tier_by_tier(e):
    "D53, cut 9: a revision asked to derive at two tiers owes both, in the order of the tier names."
    x = e.ns["current"]("PRD-001")
    c = e.line()
    for t in ("usm", "system"):
        e.ns["need"](c, x, "derive", t)  # as a pass asks once a revision is promoted
    assert e.ns["owes"](x, [])[-2:] == [("derive", "system"), ("derive", "usm")]


def case_a_ruling_asks_for_repair_of_code_that_stands(e):
    """D53, cut 9: an accept through a dispute that redirects to its own target asks for a code repair of a live
    item that has code. No other ruling does, and no other revision owes it."""
    ns = e.ns
    a, b = "src/a/lib.rs", "src/b/lib.rs"
    e.submit({a: "1", b: "1"}, tests={**verifies(a, "PRD-001"), **verifies(b, "PRD-002", id="two")})
    code = lambda k: [d for kind, d in ns["owes"](ns["current"](k), []) if kind == "code"]
    has = lambda k: bool(ns["code_paths"](ns["accepted"](), k))
    t = rev(e, "INT-002")
    dissent(e, t)
    _, q = e.attend(t)
    e.decide(e.decision("accept", entry=q["dispute"], redirect=[t.id, "PRD-001"]))
    c, _ = e.attend(t)
    assert not has(t.id) and not [k for k in c.requests if k.kind == "code"], "no code realizes the item"
    assert has("PRD-001") and not code("PRD-001"), "the ruling was on another revision: this one is only revisited"
    t = rev(e, "PRD-001")
    key = dissent(e, t)
    _, q = e.attend(t)
    e.decide(e.decision("accept", entry=q["dispute"], reason="overruled"))
    assert not code("PRD-001"), "an accept that redirects nowhere overrules the dissent"
    t = rev(e, "PRD-002")
    key = dissent(e, t)
    _, q = e.attend(t)
    e.decide(e.decision("reject", entry=q["dispute"], redirect=[t.id], reason="replace it"))
    assert has(t.id) and ns["owes"](ns["state"](t), []) == [("repair", "replacement")], "a reject asks for the item anew"
    gone = e.change("PRD-002", "gone", removed=True)
    dissent(e, gone)
    _, q = e.attend(gone)
    e.decide(e.decision("accept", entry=q["dispute"], redirect=["PRD-002"]))
    c, _ = e.attend(gone)
    assert ns["revision_view"](gone).removed and has("PRD-002")
    assert not [k for k in c.requests if k.kind == "code"], "a removed item asks for no repair of its code"


def case_the_first_ruling_asks_for_its_repair(e):
    "D53, cut 9: the first dispute ruling of a project asks for the code repair it names, and for nothing else."
    lib = "src/a/lib.rs"
    e.submit({lib: "1"}, tests=verifies(lib, "PRD-001"))
    t = rev(e, "PRD-001")
    key = dissent(e, t)
    _, q = e.attend(t)
    e.decide(e.decision("accept", entry=q["dispute"], redirect=[t.id]))
    assert e.ns["owes"](e.ns["state"](t), []) == [("code", key)]


def case_an_editorial_revision_asks_for_no_derivation(e):
    "D53, cut 9: a revision promoted as editorial owes no derivation where none was owed before it."
    ns = e.ns
    e.files["INT-001"] = e.item("INT-001", "capability", text="Store contacts, please")
    full_pass(e)
    t = e.edit("INT-001")
    c = full_pass(e, decisions=[e.decision("accept", [t])], replies=[(e.reply(t), [])])
    x = ns["state"](t)
    assert t in c.promoted and ns["editorial"](x) and ns["children"](x, ns["live_graph"]())
    assert not [q for q in c.requests if q.kind == "derive"]


def case_an_answered_derivation_stays_answered_for_an_editorial_successor(e):
    """D53, cut 9: a derivation answered for a revision is owed by no editorial successor, whatever older request
    of the predecessor stays unanswered."""
    ns = e.ns
    x = ns["current"]("INT-001")
    ns["need"](e.line(), x, "derive", "prd")  # as a pass asks once a revision is promoted
    e.change("PRD-001", "The system shall store addresses.")
    c, _ = e.attend(rev(e, x.id))
    q, = [q for q in c.requests if q.kind == "derive"]
    child = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts and notes.")
    e.drafts.append(e.result([child]))
    ns["generate"]("derive", "prd", [rev(e, "INT-001")], answer_ids=[q.id])
    assert [k.id for k in e.log[-1].answers] == [q.id] and q.id != "REQ-001"
    assert ns["asked"](x, "derive", "prd") and ns["fulfilled"](x, "derive", "prd"), "one request lapsed, one was answered"
    e.files["INT-001"] = e.item("INT-001", "capability", text="Store contacts, please")
    full_pass(e)
    t = e.edit("INT-001")
    c = full_pass(e, decisions=[e.decision("accept", [t])], replies=[(e.reply(t), [])])
    assert t in c.promoted and ns["editorial"](ns["state"](t))
    assert not [k for k in c.requests if k.kind == "derive"]


def case_a_proposal_opens_with_its_reason(e):
    "D53, cut 9: a proposal entry opens with the reason its generation gave, an approval entry with none."
    u, _ = e.generate("agent", "intent", [rev(e, "INT-002")], [e.item("INT-002", "capability", text="sharper")],
                      reason="sharper")
    _, q = e.attend(u.outputs[0])
    assert e.ns["entry"](q["proposal"]).reasons[0] == "sharper"
    child = e.item("PRD-001", "functional_requirement", ["INT-001"], "No EARS here.")
    v, _ = e.generate("derive", "prd", [rev(e, "INT-001")], [child], reason="rewritten")
    _, q = e.attend(v.outputs[0])
    held = e.ns["entry"](q["approval"]).reasons
    assert v.outcome == "ok" and held and "rewritten" not in held, "a derivation that a guard holds back"


def case_round_stops_once_a_human_has_ruled(e):
    "Check 1: a dissent asks for no further round once a human has accepted the revision through its dispute."
    u, x = derived_scenario(e, ["INT-001"])
    t, other, gap = e.promote(u.outputs[0]), rev(e, "INT-002"), "no scenario for export"
    aside, _ = e.generate("agent", "intent", [rev(e, "INT-003")],
                          [e.item("INT-003", "constraint", [], "a tighter limit", constraint_type="limit")],
                          reason="tightened")
    e.review(t, False, note="too broad", gap=gap)
    e.review(other, False, note="too vague")
    _, q = e.attend(t, *(e.reply(t, False, note="still too broad", gap=gap) for _ in range(3)))
    _, far = e.attend(other)
    assert sorted(q) == ["dispute", "gap"], "three rounds without agreement end in both entries"
    unresolved, latest, y = e.ns["unresolved"], e.ns["latest_review"], e.ns["state"](other)
    assert unresolved(latest(x), "dispute") and unresolved(latest(y), "dispute")
    one, two = e.decide(e.decision("accept", entry=far["dispute"], reason="vague is fine"),
                        e.decision("accept", [aside.outputs[0]], reason="a ruling on no review"))
    assert (one.id, two.id) == ("DEC-004", "DEC-005"), "two decisions of one batch"
    assert unresolved(latest(x), "dispute"), "a ruling on another review"
    assert not unresolved(latest(y), "dispute")
    e.decide(e.decision("defer", entry=q["dispute"], reason="not now"))
    assert unresolved(latest(x), "dispute"), "a deferral leaves the dissent open"
    e.decide(e.decision("accept", entry=q["gap"], reason="the gap can wait"))
    assert unresolved(latest(x), "dispute"), "a ruling on the gap entry is no ruling on the dissent"
    assert not unresolved(latest(x), "gap"), "and it closes the gap"
    e.decide(e.decision("accept", entry=q["dispute"], reason="the scope is right"))
    assert not unresolved(latest(x), "dispute") and refused(e, "round", "intent", [t]), "the dissent is resolved"


def case_ears_exclusions(e):
    "Check 4, of this harness's parser: one statement per requirement, by the I4 lexical exclusions."
    assert _ears("When a contact is stored, the system shall log it.") == ("the system", False)
    assert _ears("If the export fails, then the exporter shall retry once.") == ("the exporter", True)
    for two in ("Who? The system shall stop.", "Go! The system shall stop.",
                "The system shall stop.\nStart again.", "The system shall stop.\rStart again.",
                "The system shall stop.\tRestart.", "The\nsystem shall stop.",
                "When a contact\nis stored, the system shall log it.", "The system shall stop.\u2028Start again.",
                "The system shall stop\t.", "The system shall stop\n.", "When ready\t, the system shall stop.",
                "The system shall stop. Restart.", "The system shall stop! Restart.", "The system shall stop? Restart.",
                "When ready. Set, the system shall stop.", "The system shall stop..",
                "When ready., the system shall stop.", "The system shall stop. restart.",
                "When ready! Set, the system shall stop.", "When ready? Set, the system shall stop.",
                "When ready. set, the system shall stop."):
        assert _ears(two) is None, two


def case_parent_shapes(e):
    "Harness: I5 `valid_shape`, as transcribed from I2, I3 and M3, takes each lawful item and refuses its neighbour."
    e.add("USM-003", "epic", ["PRD-001"])
    e.add("USM-004", "acceptance_criterion", ["USM-002"], "When a contact is saved, the system shall show it.")
    e.add("PRD-003", "non_functional_requirement", ["INT-003"], "The system shall answer within a second.")
    g, sys = e.ns["live_graph"](), dict(owns=["src/c"])

    def fault(id, kind, parents=(), text="", **kw):
        return shape_fault(e.item(id, kind, parents, text, **kw), g, e.ns["TIERS"], e.ns["EARS_KINDS"])

    def ok(*a, **kw):
        return fault(*a, **kw) is None
    # M3 parents
    assert ok("USM-009", "story", ["USM-001"]) and ok("USM-009", "story", ["USM-001", "PRD-001"])
    assert fault("USM-009", "story", ["PRD-001"]), "a story lies in an epic or a flow"
    assert ok("USM-009", "flow", ["USM-001"]), "a flow has one epic"
    assert fault("USM-009", "flow", ["USM-001", "USM-003"]), "a flow has one epic"
    assert fault("USM-009", "story", ["USM-001", "DOM-001"]), "a bounded context is no parent of a story"
    assert ok("INT-009", "capability") and fault("INT-009", "capability", ["INT-002"]), "a capability is a root"
    assert ok("SYS-009", "component", ["SYS-001", "PRD-001"], **sys)
    assert fault("SYS-009", "component", ["SYS-001"], **sys), "a component derives from more than its container"
    assert ok("UX-009", "interaction", ["UX-001", "USM-004"], "The system shall confirm a save."), \
        "an interaction may derive from an acceptance criterion"
    # a parent that is not live
    assert ok("USM-009", "story", ["USM-404"]), "a parent that is not live is the graph check's to report"
    assert fault("USM-009", "story", ["USM-404", "DOM-001"]), "the live parents are still held to their kinds"
    assert fault("USM-009", "flow", ["USM-001", "USM-003", "USM-404"]), "and to the upper counts"
    # I2 identity and tier, the closed kind
    assert fault("USM-09", "story", ["USM-001"]) and fault("XYZ-009", "story", ["USM-001"]), "an item ID"
    assert fault("usm-009", "story", ["USM-001"]) and fault("USM-0091x", "story", ["USM-001"])
    assert fault("PRD-009", "story", ["USM-001"]), "a story is of the story-map tier"
    assert fault("USM-009", "saga", ["USM-001"]), "a kind outside the table"
    # I3 fields
    assert fault("USM-009", "story", ["USM-001", "USM-001"]), "a parent named twice"
    assert fault("SYS-009", "component", ["SYS-001", "PRD-001"], depends_on=["sys-4"], **sys), "a relation names IDs"
    req = ("PRD-009", "functional_requirement", ["INT-001"], "The system shall archive contacts.")
    assert ok(*req) and ok(*req, untestable_reason="needs a year of data")
    assert fault(*req, untestable_reason=" "), "a supplied reason is nonblank"
    assert fault("USM-009", "story", ["USM-001"], untestable_reason="prose"), "and specific to EARS"
    assert ok("INT-009", "constraint", constraint_type="default") and fault("INT-009", "constraint")
    assert fault("INT-009", "constraint", constraint_type="soft"), "an intent constraint is typed"
    unit = ("SYS-009", "container", ["PRD-001"])
    assert ok(*unit, container_layer="domain") and fault(*unit), "a container names its layer"
    assert fault(*unit, container_layer="edge"), "one of the four layers"
    assert fault("SYS-009", "component", ["SYS-001", "PRD-001"], container_layer="domain", **sys), "a container's field"
    assert ok("PRD-009", "product_constraint", ["INT-003"], "The system shall run in one region.",
              container_layer="domain"), "which a product constraint may carry"
    line = ("SYS-009", "trust_boundary", ["PRD-003"])
    assert ok(*line, separates=["SYS-001"]) and fault(*line), "a trust boundary separates something"
    # M3 relations
    assert fault(*unit, container_layer="domain", owns=["src/c"]), "only a component owns code"
    assert fault("SYS-009", "component", ["SYS-001", "PRD-001"], separates=["SYS-001"], **sys)
    assert fault("INT-009", "capability", depends_on=["SYS-004"])
    assert ok(*unit, container_layer="infrastructure", depends_on=["SYS-004"]), "an infrastructure container may depend"
    assert fault(*unit, container_layer="application", depends_on=["SYS-004"])
    # Codex 4, G21 to G23
    assert ok("INT-1000", "capability") and fault("INT-\u0660\u0660\u0661", "capability"), "three or more ASCII digits"
    assert ok("INT-009", "scenario", ["INT-001"]), "a scenario of one capability"
    assert fault("INT-009", "scenario", ["INT-001"], departs_from={"XYZ-005": "PDR-001"}), "every relation names item IDs"
    twice = dict(owns=["src/c"], depends_on=["SYS-004", "SYS-004"])
    assert fault("SYS-009", "component", ["SYS-001", "PRD-001"], **twice), "and each of them once"
    assert all(ok("INT-009", "constraint", constraint_type=k) for k in ("limit", "default", "mandate"))


def case_fixture_check(e):
    "Harness: a helper refuses the fixture the canon refuses, and the closing check finds a state written past them."
    lib, at, tag, sig = "src/a/lib.rs", "src/a/tests/t.rs", ["ears:PRD-001"], e.ns["sig"]

    def refuses(why, act):
        "On a project of its own, which the end of this case does not check."
        o = project(e.source)
        try:
            act(o)
            lawful(o)
        except AssertionError as err:
            return why in str(err)
        return False
    plain = dict(files={lib: "h1"}, tests={at: [("t1", [lib], tag)]})
    assert not refuses("", lambda o: o.submit(**plain)), "a submission the canon accepts"
    assert not refuses("", lambda o: (o.add("DOM-002", "bounded_context", ["PRD-001"]),
                                      o.add("DOM-003", "aggregate", ["DOM-002"]),
                                      o.submit(declared=[sig("a::Book", lib, "pub struct Book", ["DOM-003"])],
                                               **plain))), "a declaration may realize an aggregate"
    for why, kw in (
            ("('run', 'invalid_evidence')", dict(files={lib: "h1", "src/a/x.rs": "h1"},
                                                 tests={"src/a/x.rs": [("t1", [lib], tag)]})),      # no test file
            ("('run', 'invalid_evidence')", dict(tests={at: [("t1", [], tag)]})),                   # no code
            ("('run', 'invalid_evidence')", dict(tester=("astra", "gpt"))),                         # one family
            ("('run', 'test failed')", dict(failing=["t1"])),
            ("('coverage', 'target')", dict(tests={at: [("t1", [lib], tag + ["ears:USM-002"])]})),
            ("('coverage', 'tags')", dict(tests={at: [("t1", [lib], tag), ("t2", [lib], [])]})),
            ("('coverage', 'tags')", dict(tests={at: [("t1", [lib], tag + ["smoke:PRD-001"])]})),
            ("('coverage', 'tags')", dict(tests={at: [("t1", [lib], tag + ["negative:PRD-002"])]})),
            ("('coverage', 'tags')", dict(tests={at: [("t1", [lib], tag), ("t2", [lib], ["ears:PRD-001x"])]})),
            ("('coverage', 'tests')", dict(tests={}, asserts={lib: [(3, "PRD-001")]})),
            ("('signatures', 'target')", dict(declared=[sig("a::f", lib, "pub fn f()", ["PRD-001"])])),
            ("('signatures', 'realization')", dict(declared=[sig("a::f", lib, "pub fn f()", [])])),
            ("('signatures', 'target')", dict(asserts={lib: [(3, "USM-002")]})),
            ("('signatures', 'target')", dict(asserts={lib: [(3, "PRD-001"), (5, "USM-002")]})),      # the second
            ("('signatures', 'target')", dict(declared=[sig("a::f", lib, "pub fn f()", ["SYS-003", "PRD-001"])])),
            ("('graph', 'ownership')", dict(files={lib: "h1", "lib/z.rs": "h1"}))):
        for said in ("I8 `check_submission` gives reject", why):
            assert refuses(said, lambda o: o.submit(**{**plain, **kw})), (why, kw)
    part = dict(owns=["src/c"])
    for why, act in (
            ("('missing', 'SYS-404')", lambda o: o.add("SYS-005", "component", ["SYS-001", "PRD-001"],
                                                       depends_on=["SYS-404"], **part)),
            ("hosting", lambda o: (o.add("SYS-009", "container", ["PRD-001"], container_layer="infrastructure"),
                                   o.add("SYS-005", "component", ["SYS-009", "PRD-001"], **part))),
            ("syntax", lambda o: o.add("SYS-005", "system_requirement", ["PRD-001"], "Contacts get stored.")),
            ("syntax", lambda o: o.add("SYS-005", "system_requirement", ["PRD-001"],
                                       "The system shall stop. Restart.")),
            ("shape", lambda o: o.add("USM-009", "story", ["PRD-001"])),
            ("no accept covers it", lambda o: o.promote(_stale(o)))):
        assert refuses("I9 `approved` refuses", act) and refuses(why, act), why
    assert refuses("I9 `decide` refuses", lambda o: o.add("INT-001", "capability")), "a file that says nothing new"
    assert refuses("I9 `decide` refuses", lambda o: o.decide(o.decision("accept", [rev(o, "INT-099")])))
    assert refuses("I9 `decide` refuses", lambda o: o.decide(o.decision(
        "reject", [_stale(o)], redirect=["INT-099"]))), "a redirect to an item nobody knows"

    def crossed(o):
        t = rev(o, "INT-002")
        dissent(o, t)
        _, q = o.attend(t)
        o.decide(o.decision("accept", [rev(o, "INT-001")], entry=q["dispute"]))
    assert refuses("I9 `decide` refuses", crossed), "a decision on an entry that names another revision"
    assert refuses("I6 `valid_review` refuses", lambda o: o.review(
        derived_scenario(o, ["INT-001"])[0].outputs[0], by=("astra", "gpt"))), "a review by the author's family"
    assert refuses("asked for fewer rounds", lambda o: o.attend(rev(o, "INT-001"), o.reply(rev(o, "INT-001"))))

    def by_hand(o):
        o.ns["create"](o.item("INT-009", "capability"), "human", None, None, None).lifecycle = "current"
    assert refuses("no change line promoted it", by_hand)
    assert refuses("no change line promoted it", lambda o: by_hand(bare(o, o.item("INT-001", "capability")))), \
        "in a further project of the case"
    assert refuses("no change line promoted it", lambda o: (
        bare(o, o.item("INT-001", "capability")),
        by_hand(bare(o, o.item("INT-001", "capability"))))), "in its second further project (Codex 4, G24)"

    def retired_by_hand(o):
        o.ns["create"](o.item("INT-009", "capability"), "human", None, None, None).lifecycle = "superseded"
    assert refuses("no change line promoted it", retired_by_hand), "a superseded revision was current once (G24)"
    assert refuses("the graph check finds record", lambda o: o.record("XDR-001", ["INT-001"], "no such prefix"))
    assert refuses("the graph check finds record", lambda o: (
        o.change("INT-002", "gone", removed=True),    # leaves its requirement without a parent, which may stand
        o.record("XDR-001", ["INT-001"], "no such prefix"))), "behind a finding that a removal explains"
    assert refuses("accepted code changes only by a submission",
                   lambda o: o.code.tests.append(o.ns["test"]("t1", at, [lib], tag)))
    assert refuses("accepted code, folded again, differs", lambda o: (
        o.submit({"src/a/old.rs": "h1", lib: "h1"}, tests=verifies(lib, "PRD-001"),
                 declared=[sig("a::run", "src/a/old.rs", "pub fn run()", ["SYS-003"])]),
        o.submit({"src/a/old.rs": None}, declared=[]),
        o.change("SYS-002", "narrower", owns=[lib, "src/a/tests"]),
        o.horizon.clear())), "the graph a submission was read on is dropped, so its file reads as unowned (50)"
    assert refuses("a pending revision the graph check would hold", lambda o: o.generate(
        "derive", "intent", [rev(o, "INT-001")], [o.item("INT-005", "scenario", ["INT-001", "INT-003"])])), \
        "admission does not check the shape (for the build)"
    assert refuses("a pending revision the graph check would hold", lambda o: o.generate(
        "agent", "intent", [rev(o, "INT-001")], [o.item("INT-001", "capability", ["INT-002"])], reason="nested")), \
        "nor the shape of a rewrite"


def case_primitives_follow_i5(e):
    "Harness: a work ID is used once, an attention entry is read as a copy, a confirming review judges real inputs."
    e.submit({"src/a/lib.rs": "h1"}, tests=verifies("src/a/lib.rs", "PRD-001"), work="W-2")
    assert handoff(e, "SYS-002").outcome == "ok" and handoff(e, "SYS-004").outcome == "ok"
    assert [w.work_id for w in e.work] == ["W-2", "W-1", "W-3"], "the first work ID that no work has used"
    t = rev(e, "INT-002")
    dissent(e, t)
    _, q = e.attend(t)
    e.ns["entry"](q["dispute"]).options.clear()
    assert e.ns["entry"](q["dispute"]).options == ["accept", "reject", "defer"]
    e.ns["entries"]()[0].options.clear()                                                   # Codex 4, G27
    assert e.ns["entry"](q["dispute"]).options == ["accept", "reject", "defer"], "`entries` hands out copies too"
    c, x = e.line(), e.ns["entry"](q["dispute"])                                           # Codex 4, G26
    e.ns["put"](c, x)
    e.ns["put"](c, x)
    assert c.attention == [x], "an entry put twice on a line is on it once"
    again = e.change("INT-002", "Capability INT-002.", editorial=True)
    assert e.ns["latest_review"](e.ns["state"](again)).same_meaning, "the review that confirmed the wording stands"


def case_refused_operation_leaves_no_line(e):
    "Harness: an operation that aborts leaves neither a change line nor a used change ID (I8)."
    lines, last = len(e.log), e.counter
    assert refused(e, "round", "intent", [rev(e, "INT-001")]) and (len(e.log), e.counter) == (lines, last)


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
                draft(True, " ", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]),      # Codex 3, G27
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


def case_own_revisions_keep_the_upstream_accept(e):
    """D56, build item 21 closed: what a generation itself wrote does not end its upstream accept. Of two system
    requirements written together, the second still takes force under that accept once the first is current, and
    while the first is only reworded. A change of the first one's meaning ends the accept, and so does an item
    that the generation never saw."""
    def pair(o):
        one = o.item("SYS-005", "system_requirement", ["PRD-002"], "The system shall export nightly.")
        two = o.item("SYS-006", "system_requirement", ["PRD-002"], "The system shall export as CSV.")
        u, _ = o.generate("derive", "system", [rev(o, "PRD-002")], [one, two])
        a, b = (o.ns["state"](k) for k in u.outputs)
        assert o.ns["cascade"](a) and o.ns["cascade"](b)
        o.promote(u.outputs[0])
        assert o.ns["cascade"](b), "its sibling of the same generation took force"
        return b
    b = pair(e)
    e.change("SYS-005", "The system shall export every night.", editorial=True)
    assert e.ns["cascade"](b), "the sibling was reworded"
    e.change("SYS-005", "The system shall export every hour.")
    assert not e.ns["cascade"](b), "the sibling now means something else"
    o = project(e.source)
    e.others.append(o)
    b = pair(o)
    o.add("SYS-007", "system_requirement", ["PRD-002"], "The system shall export weekly.")
    assert not o.ns["cascade"](b), "an item the generation never saw stands in its slice"


def case_each_own_revision_in_force_keeps_the_upstream_accept(e):
    """D56, I9 `unwritten`: of three system requirements written together, the third still takes force under the
    upstream accept once both others are current."""
    drafts = [e.item(f"SYS-00{n}", "system_requirement", ["PRD-002"], f"The system shall export {how}.")
              for n, how in ((5, "nightly"), (6, "as CSV"), (7, "in one file"))]
    u, _ = e.generate("derive", "system", [rev(e, "PRD-002")], drafts)
    for t in u.outputs:
        assert e.ns["cascade"](e.ns["state"](t)), t.id
        e.promote(t)


def case_a_revised_pair_takes_force_under_one_accept(e):
    """D56, row 15 of the simulated run. A requirement changes meaning, and one generation revises the container and
    the component below it. The component waits for the container, then takes force under the same upstream
    accept, on a review that read the container as it now stands. No human is asked."""
    ns = e.ns
    use_pass(e)
    _accepted(e, e.item("PRD-001", "functional_requirement", ["INT-001"],
                        "The system shall store contacts and their notes."))
    root = ns["ref"](ns["current"]("PRD-001"))
    box = e.item("SYS-001", "container", ["PRD-001"], "The service, with notes.", container_layer="application")
    part = e.item("SYS-002", "component", ["SYS-001", "PRD-001"], "Stores contacts and notes.", owns=["src/a"],
                  depends_on=["SYS-004"])
    u, _ = e.generate("derive", "system", [root], [box, part])
    one, two = u.outputs
    asked = lambda: [q.type for q in ns["entries"]() if ns["entry_open"](q)]
    c = full_pass(e, replies=[(e.reply(o, True, False, note="fits"), []) for o in u.outputs])
    assert c.promoted == [one] and ns["state"](two).lifecycle == "pending", "the component waits for its container"
    assert ns["cascade"](ns["state"](two)) and not asked(), "and the accept still covers it"
    assert ns["latest_review"](ns["state"](two)) is None, "its review read the container that was"
    c = full_pass(e, replies=[(e.reply(two, True, False, note="fits the container as it stands"), [])])
    assert c.promoted == [two] and not asked()


def case_a_dissented_design_derivation_offers_no_accept(e):
    """D56, row 14 of the simulated run. Dissent holds a downward design revision whatever accept it has (M6), so
    its dispute offers rejection and deferral, and an accept through it is refused. Every other dispute still
    offers the accept that upholds the revision: on a downward contract revision, on an agent's design proposal
    and on a design revision that is current."""
    ns = e.ns
    use_pass(e)
    def dispute(t):
        e.replies[:] = [e.reply(t, False, note="still wrong") for _ in range(3)]
        full_pass(e, replies=[(e.reply(t, False, note="wrong"), [])])
        q, = [q for q in ns["entries"]() if ns["entry_open"](q) and q.type == "dispute" and t in q.targets]
        return q
    part = e.item("SYS-005", "component", ["SYS-001", "PRD-002"], "Exports contacts.", owns=["src/c"], depends_on=[])
    u, _ = e.generate("derive", "system", [rev(e, "PRD-002")], [part])
    t = u.outputs[0]
    q = dispute(t)
    assert q.options == ["reject", "defer"]
    n = len(e.refusals)
    full_pass(e, decisions=[e.decision("accept", entry=q.id, reason="I want this component")])
    assert len(e.refusals) == n + 1 and ns["state"](t).lifecycle == "pending", "the batch is refused"
    assert not [k for k in ns["entries"]() if ns["entry_open"](k) and k.type == "held"]
    u, _ = e.generate("derive", "usm", [rev(e, "USM-001")], [e.item("USM-003", "story", ["USM-001"], "A second story.")])
    assert dispute(u.outputs[0]).options == ["accept", "reject", "defer"], "a downward contract revision"
    again = e.item("SYS-004", "component", ["SYS-001", "UX-001"], "Renders the contact list.", owns=["src/b"], depends_on=[])
    u, _ = e.generate("repair", "system", [rev(e, "SYS-004")], [again], reason="its text said nothing")
    assert u.outcome == "ok" and dispute(u.outputs[0]).options == ["accept", "reject", "defer"], "an agent's design proposal"
    rule = e.item("SYS-006", "system_requirement", ["PRD-002"], "The system shall export as CSV.")
    u, _ = e.generate("derive", "system", [rev(e, "PRD-002")], [rule])
    c = full_pass(e, replies=[(e.reply(u.outputs[0], True), [])])
    assert c.promoted == [u.outputs[0]]
    assert dispute(u.outputs[0]).options == ["accept", "reject", "defer"], "a design revision that is current"


def case_three_answered_gaps_then_a_human(e):
    """D56, row 1 of the simulated run. Every answer to a gap adds a child and so changes the inputs of the next
    review, and the count goes on through it. Three gaps are answered and a human accepts each answer. While an
    answer is in draft its gap is asked of nobody and goes to no human. The fourth gap goes to a human, with no
    further request. A review that agrees and names no gap starts the count again."""
    ns = e.ns
    use_pass(e)
    x = ns["current"]("PRD-001")
    t = ns["ref"](x)
    asked = lambda: [q for q in ns["outstanding"]() if q.kind == "realization" and q.subjects[0].ref == t.id
                     and isinstance(q.detail, str)]
    waits = lambda: [q.type for q in ns["entries"]() if ns["entry_open"](q)]
    for k in range(3):
        full_pass(e, replies=[(e.reply(t, True, gap=f"nothing for case {k}"), [])])
        q, = asked()
        assert not waits() and x.rounds == k
        e.drafts.append(e.result([e.item(f"USM-01{k}", "epic", ["PRD-001"], f"Covers case {k}.")]))
        u = ns["generate"]("derive", "usm", [t], [q.id])
        assert u.outcome == "ok" and x.rounds == k + 1
        assert not asked() and waits() == ["approval"], "the answer is in draft"
        c = full_pass(e, replies=[(e.reply(u.outputs[0], True), [])], decisions=[e.decision("accept", u.outputs)])
        assert c.promoted == [u.outputs[0]] and ns["latest_review"](x) is None and x.rounds == k + 1
    full_pass(e, replies=[(e.reply(t, True, gap="nothing for case 3"), [])])
    assert not asked() and waits() == ["gap"] and x.rounds == 3, "the limit is reached"
    full_pass(e, replies=[(e.reply(t, True, note="nothing is missing after all"), [])])
    assert x.rounds == 0 and not waits()


def case_a_removal_in_draft_answers_no_gap(e):
    "D56: a pending removal of a child stands in for no realization. The gap is still asked."
    ns = e.ns
    use_pass(e)
    t = ns["ref"](ns["current"]("PRD-001"))
    asked = lambda: [q.id for q in ns["outstanding"]() if q.kind == "realization" and q.subjects[0].ref == t.id
                     and isinstance(q.detail, str)]
    full_pass(e, replies=[(e.reply(t, True, gap="nothing for notes"), [])])
    before = asked()
    e.files["DOM-001"] = None
    full_pass(e, changed={"DOM-001"})
    assert ns["revision_view"](ns["pending"]("DOM-001")[0]).removed and len(before) == 1 and asked() == before


def case_an_answer_in_draft_stands_in_for_its_request(e):
    """D56. An item asks for nothing new while an answer to it awaits its decision: no second acceptance criterion
    while one is in draft. A draft of another kind stands in for nothing. When the answer is rejected, the same
    pass asks for the criterion again."""
    ns = e.ns
    use_pass(e)
    full_pass(e, changed={"USM-002"})
    asked = lambda: [q for q in ns["outstanding"]() if q.subjects[0].ref == "USM-002" and q.kind == "realization"]
    q, = asked()
    u, _ = e.generate("derive", "ux", [rev(e, "USM-002")], [e.item("UX-009", "screen", ["USM-002"], "A second screen.")])
    assert u.outcome == "ok" and asked() == [q], "a screen in draft is no acceptance criterion"
    e.drafts.append(e.result([e.item("USM-020", "acceptance_criterion", ["USM-002"],
                                     "When a user saves a contact, the system shall confirm it.")]))
    u = ns["generate"]("derive", "usm", [rev(e, "USM-002")], [q.id])
    assert u.outcome == "ok" and [a.id for a in e.log[-1].answers] == [q.id]
    full_pass(e, changed={"USM-002"})
    assert not asked() and ns["current"]("USM-002").status == "unverified"
    full_pass(e, decisions=[e.decision("reject", [u.outputs[0]], redirect=["INT-002"], reason="users see no such message")])
    again, = asked()
    assert again.id != q.id, "the pass that retires the answer comes back to the story, wherever the human points it"


def case_a_replacement_in_draft_is_not_asked_again(e):
    """D56. A human turns a disputed requirement down and asks for it anew. The request goes to an agent, and while
    the agent's draft awaits its decision the requirement asks for no second replacement."""
    ns = e.ns
    use_pass(e)
    t = rev(e, "PRD-002")
    e.replies[:] = [e.reply(t, False, note="still wrong") for _ in range(3)]
    full_pass(e, replies=[(e.reply(t, False, note="wrong"), [])])
    d, = [q for q in ns["entries"]() if ns["entry_open"](q) and q.type == "dispute"]
    full_pass(e, decisions=[e.decision("reject", entry=d.id, redirect=[t.id], reason="write it anew")])
    asked = lambda: [q for q in ns["outstanding"]() if q.subjects[0].ref == t.id and q.kind == "repair"]
    q, = asked()
    assert q.detail == "replacement"
    e.drafts.append(e.result([e.item("PRD-002", "functional_requirement", ["INT-002"], "The system shall export names.")],
                             reason="written anew"))
    u = ns["generate"]("repair", "prd", [t], [q.id])
    assert u.outcome == "ok" and ns["pending"]("PRD-002")
    full_pass(e, changed={"PRD-002"})
    assert ns["replacing"](ns["state"](t)) and not asked()


def case_a_draft_from_the_former_revision_stands_in(e):
    """D56: a draft derived from an item stands in for a realization of the item's later revision too, until the
    draft is decided. Here the draft is the oldest active revision of the project."""
    o = Engine(e.source)
    e.others.append(o)
    o.start()
    o.add("INT-001", "capability", text="Keep contacts.")
    o.generate("derive", "prd", [rev(o, "INT-001")],
               [o.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts.")])
    o.change("INT-001", "Keep contacts and notes.")
    assert o.ns["active"]()[0].id == "PRD-001" and o.ns["pending_below"](o.ns["current"]("INT-001"))


def case_a_draft_alone_keeps_the_pass_whole(e):
    """D56, the `reconciled` rule. A flow lacks only its story. Once a story is in draft, nothing is asked of the
    flow and nothing about it awaits a human, and the pass still ends: the flow awaits the decision on that draft."""
    ns = e.ns
    e.add("USM-003", "flow", ["USM-001"], "Saving a contact.")
    e.review(rev(e, "USM-003"))
    use_pass(e)
    full_pass(e, changed={"USM-003"})
    x = ns["current"]("USM-003")
    q, = ns["requests_for"](x)
    assert q.kind == "realization" and not ns["waiting"](x)
    e.drafts.append(e.result([e.item("USM-030", "story", ["USM-003"], "A user saves a contact.")]))
    u = ns["generate"]("derive", "usm", [rev(e, "USM-003")], [q.id])
    assert u.outcome == "ok"
    full_pass(e, changed={"USM-003"})
    assert x.status == "unverified" and not ns["requests_for"](x) and not ns["waiting"](x)


def case_a_removed_parent_leaves_the_others_covered(e):
    """D56, row 16 of the simulated run. An epic joins three requirements and one of them is removed. The epic owes
    its own repair, and the two requirements that stay are still realized by it: neither is uncovered and neither
    asks for a second epic. While the repair is in draft it is asked of nobody again."""
    ns = e.ns
    e.add("PRD-003", "functional_requirement", ["INT-002"], "The system shall print contacts.")
    e.write(e.item("USM-001", "epic", ["PRD-001", "PRD-002", "PRD-003"], "Contact handling."))
    use_pass(e)
    e.files["PRD-003"] = None
    full_pass(e, decisions=[e.decision("accept", ["PRD-003"])])
    asked = lambda id, kind: [q for q in ns["outstanding"]() if q.subjects[0].ref == id and q.kind == kind]
    for k in ("PRD-001", "PRD-002"):
        fs = [f.detail for f in ns["findings_about"](ns["current"](k))]
        assert not [d for d in fs if not isinstance(d, str)] and not asked(k, "realization"), (k, fs)
    q, = asked("USM-001", "repair")
    t = ns["ref"](ns["current"]("USM-001"))
    e.drafts.append(e.result([e.item("USM-001", "epic", ["PRD-001", "PRD-002"], "Contact handling.")],
                             reason="the requirement on printing has gone"))
    u = ns["generate"]("repair", "usm", [t], [q.id])
    assert u.outcome == "ok" and [a.id for a in e.log[-1].answers] == [q.id]
    full_pass(e, changed={"USM-001"})
    assert not asked("USM-001", "repair") and ns["current"]("USM-001").status == "drift", "its repair awaits a decision"


def case_only_a_lost_relation_leaves_a_child_its_place(e):
    """D56, I7 `realization` on the graph as a human's waiting edit would leave it. An epic that names a requirement
    which is not there still realizes the requirement it keeps. An epic with any other violation realizes nothing."""
    def judged(epic):
        o = project(e.source); ns = o.ns
        o.files[epic.id] = epic
        full_pass(o, [epic.id])
        x, = ns["pending"](epic.id)
        g = ns["live_graph"](x)
        blocks = ns["structural"](g, ns["accepted"]())
        return (sorted({f.detail if isinstance(f.detail, str) else f.detail[0] for f in blocks if ns["names"](f, x)}),
                [f.detail[1] for f in ns["realization"](g, ns["accepted"](), blocks, {"PRD-001"})
                 if not isinstance(f.detail, str)])
    assert judged(e.item("USM-001", "epic", ["PRD-001", "PRD-009"])) == (["missing"], [])
    assert judged(e.item("USM-001", "epic", ["PRD-001", "INT-001"])) == (["shape"], [{"epic"}])


def case_a_violation_counts_wherever_it_stands(e):
    """I7 `realization`: one epic lost a requirement and another has a parent it may not have. The first violation
    found is the lost relation. The second epic still realizes nothing."""
    o = project(e.source)
    ns = o.ns
    o.add("PRD-003", "functional_requirement", ["INT-002"], "The system shall print contacts.")
    o.write(o.item("USM-001", "epic", ["PRD-001", "PRD-003"], "Contact handling."))
    o.add("USM-003", "epic", ["PRD-002"], "Exports.")
    o.change("PRD-003", "gone", removed=True)
    o.files["USM-003"] = o.item("USM-003", "epic", ["PRD-002", "INT-001"], "Exports.")
    full_pass(o, ["USM-003"])
    x, = ns["pending"]("USM-003")
    blocks = [f.detail[0] for f in ns["structural"](ns["live_graph"](x), ns["accepted"]())]
    assert blocks == ["missing", "shape"]
    assert ("uncovered", {"epic"}) in [f[3] for f in _uncovered(o, "PRD-002", x=x)]


def _uncovered(e, *keys, x=None):
    "What I7 `realization` finds on the named items: check, disposition, item and detail."
    ns = e.ns
    g, a = ns["live_graph"](x), ns["accepted"]()
    out = [(f.check, f.disposition, [u.ref if isinstance(u.ref, str) else u.ref.id for u in f.subjects], f.detail)
           for f in ns["realization"](g, a, ns["structural"](g, a), set(keys))]
    return sorted(out, key=repr)


def case_a_story_out_of_the_plan_is_uncovered(e):
    """I7 `realization`: a story that no plan entry names, itself or through its epic, is uncovered. No other kind is
    held to the plan. The finding is one of coverage and blocks nothing."""
    plan = lambda *ks: [f for f in _uncovered(e, *ks) if f[3] == "plan"]
    assert plan("USM-001", "USM-002", "PRD-001") == [("coverage", "incomplete", ["USM-002"], "plan")]
    e.submit({"src/a/lib.rs": "1", "src/b/plan.md": "p1"}, tests=verifies("src/a/lib.rs", "PRD-001"),
             plan={"src/b/plan.md": ["Keep contacts, USM-001."]})
    assert not plan("USM-001", "USM-002", "PRD-001")


def case_an_untested_requirement_is_uncovered(e):
    "I7 `realization`: an EARS item without its tests is a finding of coverage that blocks nothing. A test ends it."
    tests = lambda: [f for f in _uncovered(e, "PRD-001") if f[3] == "tests"]
    assert tests() == [("coverage", "incomplete", ["PRD-001"], "tests")]
    e.submit({"src/a/lib.rs": "1"}, tests=verifies("src/a/lib.rs", "PRD-001"))
    assert not tests()


def case_each_required_part_is_asked_for(e):
    """M3 Kinds: a bounded context is realized by an aggregate and by a component. Each part that is not there is a
    finding of its own, and each goes when its part arrives."""
    owed = lambda: [f[3][1] for f in _uncovered(e, "DOM-001") if f[3][0] == "uncovered"]
    assert _uncovered(e, "DOM-001") == [("coverage", "incomplete", ["DOM-001"], ("uncovered", {k}))
                                        for k in ("aggregate", "component")]
    e.add("DOM-002", "aggregate", ["DOM-001"])
    assert owed() == [{"component"}]
    e.add("SYS-005", "container", ["PRD-001"], container_layer="domain")
    e.add("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/c"], depends_on=[])
    assert owed() == []


def case_a_container_is_realized_by_its_components(e):
    "M3 Kinds: a component realizes its container, whatever its container layer."
    assert _uncovered(e, "SYS-001") == []
    e.change("SYS-002", "gone", removed=True)
    assert _uncovered(e, "SYS-001") == [], "the other component stands"
    e.change("SYS-004", "gone", removed=True)
    assert [f[3] for f in _uncovered(e, "SYS-001")] == [("uncovered", {"component"})]


def case_a_pending_revision_is_held_to_no_realization(e):
    "I7 `realization` asks parts, tests and a plan entry of current revisions alone."
    u, _ = e.generate("derive", "usm", [rev(e, "USM-001")], [e.item("USM-003", "story", ["USM-001"], "A second story.")])
    x = e.ns["state"](u.outputs[0])
    assert x.lifecycle == "pending" and _uncovered(e, "USM-003", x=x) == []
    e.promote(u.outputs[0], accept=True)
    assert [f[3] for f in _uncovered(e, "USM-003")] == ["plan", ("uncovered", {"acceptance_criterion"})]


def case_a_violation_takes_the_place_of_its_own_item_alone(e):
    "M3 Kinds: a child supplies its realization while it is valid itself. A violation on another item takes nothing from it."
    o = project(e.source)
    o.files["UX-001"] = o.item("UX-001", "screen", ["USM-002", "INT-001"])
    full_pass(o, ["UX-001"])
    x, = o.ns["pending"]("UX-001")
    g = o.ns["live_graph"](x)
    assert [f.detail[0] for f in o.ns["structural"](g, o.ns["accepted"]()) if o.ns["names"](f, x)] == ["shape"]
    assert [f[3] for f in _uncovered(o, "PRD-001", x=x)] == ["tests"], "its epic stands"


def case_imported_components_may_depend_on_each_other(e):
    """D56 with D53, cut 7: an import candidate waits for the earlier-tier items it depends on and for no candidate
    of its own tier. Two components that depend on each other are both ready once their container is in force."""
    unit = e.item("SYS-005", "container", ["DOM-001"], container_layer="application")
    one = e.item("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/c"], depends_on=["SYS-007"])
    two = e.item("SYS-007", "component", ["SYS-005", "DOM-001"], owns=["src/d"], depends_on=["SYS-006"])
    u, _ = e.generate("import", None, [], [unit, one, two], reason="scan",
                      evidence=evidence(e, "SYS-005", "SYS-006", "SYS-007"), summary=scan(e, 3))
    assert u.outcome == "ok"
    a, b = (e.ns["state"](k) for k in u.outputs[1:])
    assert not e.ns["import_ready"](a) and not e.ns["import_ready"](b), "the container goes first"
    e.promote(u.outputs[0], accept=True)
    assert e.ns["import_ready"](a) and e.ns["import_ready"](b)


def case_cowritten_dependency_is_waited_for(e):
    "Codex V1: inherited approval waits for every relative written with the revision, not only a parent."
    e.add("SYS-005", "external_system", ["PRD-002"])
    root = e.change("PRD-002", "The system shall export all contacts.")
    peer = e.item("SYS-005", "external_system", ["PRD-002"], "a reworked external system")
    part = e.item("SYS-006", "component", ["SYS-001", "PRD-002"], owns=["src/c"], depends_on=["SYS-005"])
    free = e.item("SYS-007", "component", ["SYS-001", "PRD-002"], owns=["src/d"], depends_on=[])
    u, p = e.generate("derive", "system", [root], [peer, part, free])
    assert u.outcome == "ok"
    x, y, z = (e.ns["state"](k) for k in u.outputs)
    assert "SYS-005" not in ids(y.sources.requirements), "what it was written with is no recorded input"
    assert e.ns["cascade"](x) and e.ns["cascade"](z), "revisions that relate to nothing written with them"
    assert not e.ns["cascade"](y), "it depends on a revision that is not in force yet"


def case_cowritten_relatives_in_any_order(e):
    "Codex E12 and V2: a revision waits for each relative written with it, before or after it in the draft."
    e.add("USM-003", "flow", ["USM-001"])
    e.add("USM-005", "flow", ["USM-001"])
    e.add("USM-004", "story", ["USM-001"])
    epic = e.change("USM-001", "an epic with another meaning")
    one = e.item("USM-003", "flow", ["USM-001"], "a reworked first flow")
    story = e.item("USM-004", "story", ["USM-001", "USM-003", "USM-005"])
    two = e.item("USM-005", "flow", ["USM-001"], "a reworked second flow")
    u, p = e.generate("derive", "usm", [epic], [one, story, two])
    assert u.outcome == "ok"
    s = e.ns["state"](u.outputs[1])
    assert not {"USM-003", "USM-005"} & set(ids(s.sources.requirements)), "neither flow is a recorded input"
    assert not e.ns["cascade"](s)
    e.promote(u.outputs[0])
    assert not e.ns["cascade"](s), "the flow drafted after the story is still pending"
    e.promote(u.outputs[2])
    assert e.ns["cascade"](s)


def case_cowritten_relative_drafted_later(e):
    "Codex E12: the story is drafted before the flow it sits in, and still waits for it."
    e.add("USM-003", "flow", ["USM-001"])
    e.add("USM-004", "story", ["USM-001"])
    epic = e.change("USM-001", "an epic with another meaning")
    story = e.item("USM-004", "story", ["USM-001", "USM-003"])
    flow = e.item("USM-003", "flow", ["USM-001"], "a reworked flow")
    u, p = e.generate("derive", "usm", [epic], [story, flow])
    s = e.ns["state"](u.outputs[0])
    assert u.outcome == "ok" and "USM-003" not in ids(s.sources.requirements)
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
    e.add("DOM-002", "bounded_context", ["PRD-001"])
    unit = e.item("SYS-005", "container", ["DOM-001"], container_layer="application")
    part = e.item("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/c"], depends_on=[])
    peer = e.item("SYS-007", "component", ["SYS-005", "DOM-002"], owns=["src/d"], depends_on=[])
    u, p = e.generate("import", None, [], [unit, part, peer], reason="scan",
                      evidence=evidence(e, "SYS-005", "SYS-006", "SYS-007"), summary=scan(e, 3))
    assert u.outcome == "ok"
    a, b, c = (e.ns["state"](k) for k in u.outputs)
    e.promote(u.outputs[0], accept=True)
    assert e.ns["import_ready"](b) and e.ns["import_ready"](c)
    e.change("DOM-001", "a different context")        # the second parent of SYS-006, a live one
    assert not e.ns["import_ready"](b) and e.ns["import_ready"](c)
    e.change("SYS-005", "Container SYS-005.", editorial=True)
    assert e.ns["import_ready"](c), "an editorial revision of the imported parent keeps it in force"
    e.change("SYS-005", "a container nobody imported")  # the parent imported with SYS-007
    assert not e.ns["import_ready"](c)


def case_secondary_root_is_in_the_slice_alone(e):
    "Codex E13 and V5: every root is in the generation's slice, and a revision's sources hold only its relatives."
    e.add("INT-005", "scenario", ["INT-002"])
    first = e.change("INT-002", "a second capability")
    u, p = e.generate("derive", "intent", [first, rev(e, "INT-001")], [
        e.item("INT-005", "scenario", ["INT-002"], "a rewritten scenario")])
    x = e.ns["state"](u.outputs[0])
    assert u.inputs.requirements == [rev(e, "INT-001"), first] and first == rev(e, "INT-002", 2)
    assert x.sources.requirements == [first] and e.ns["cascade"](x)
    e.change("INT-001", "a different capability")     # the second root, no relative of the draft
    assert not e.ns["cascade"](x)


def case_inherited_approval_is_the_generating_triggers(e):
    "Codex V6: a draft inherits the decision that approved the trigger it was written from."
    u, x = derived_scenario(e, ["INT-001"])
    t = e.change("INT-001", "Capability INT-001.", editorial=True)    # the editorial revision takes its own accept
    assert (e.ns["state"](t).approved_by, x.approved_by) == ("DEC-004", "DEC-003") and e.ns["cascade"](x)
    e.decide(e.decision("accept", [u.outputs[0]], reason="as drafted"))
    assert x.approved_by == "DEC-005" and not e.ns["cascade"](x), "another approval than the trigger's is not inherited"


def case_slice_outside_a_revisions_sources(e):
    "Codex E13 and V7: a derivation's slice holds design descendants, and their items, records and code all count."
    lib = "src/b/lib.rs"
    e.submit({lib: "h1"}, tests=verifies(lib, "PRD-001"))

    def epic(id):
        e.add(id, "epic", ["PRD-001"])
        root = e.change("PRD-001", f"The system shall store contacts for {id}.")
        u, p = e.generate("derive", "usm", [root], [e.item(id, "epic", ["PRD-001"], "a rewritten epic")])
        assert u.outcome == "ok"
        return u, e.ns["state"](u.outputs[0])
    u, x = epic("USM-005")
    assert "SYS-004" in ids(u.inputs.requirements) and "SYS-004" not in ids(x.sources.requirements)
    assert [f[0] for f in u.inputs.code] == [lib, "src/b/tests/lib.rs"]
    assert [f[0] for f in x.sources.code] == ["src/b/tests/lib.rs"], "the test of the requirement, not the code"
    assert e.ns["cascade"](x)
    e.submit({lib: "h2"})
    assert not e.ns["cascade"](x), "the code of a design descendant"
    e.submit({lib: "h1"})
    assert e.ns["cascade"](x)
    e.record("ADR-001", ["SYS-004"], "why SYS-004")
    assert not e.ns["cascade"](x), "a decision record about a design descendant"
    u, x = epic("USM-006")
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
    assert v.outcome == "ok" and e.ns["state"](v.outputs[0]).sources.requirements == [root]
    req = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall import contacts.")
    w, p = e.generate("import", None, [root], [req], reason="scan", evidence=evidence(e, "PRD-003"),
                      summary=scan(e, 1))
    y = e.ns["state"](w.outputs[0])
    assert w.outcome == "ok" and y.sources.requirements == [root] and not e.ns["import_ready"](y)
    e.promote(root, accept=True)
    assert e.ns["import_ready"](y)


def dissent(e, t, note="too broad", agrees=False, gap=None):
    "An independent review of the revision on its current inputs, taken in by a pass. Returns its key."
    return e.ns["key"](e.review(t, agrees, note=note, gap=gap))


def case_rewrite_records_its_own_relatives(e):
    "Codex V9: a repair, an upward proposal and a round record what the rewrite relates to, not the task's slice."
    text = "The system shall store contacts."
    for task in ("repair", "upward"):
        again = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store every contact.")
        u, p = e.generate(task, "prd", [rev(e, "PRD-001")], [again], reason="tidy")
        assert u.outcome == "ok" and len(u.inputs.requirements) > 2, task
        assert e.ns["state"](u.outputs[0]).sources.requirements == [rev(e, "INT-001")], task
    req = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall merge contacts.")
    u, p = e.generate("derive", "prd", [rev(e, "INT-001")], [req])
    dissent(e, u.outputs[0])
    again = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall merge two contacts.")
    v, p = e.generate("round", "prd", [u.outputs[0]], [again], reason="narrowed")
    assert v.outcome == "ok" and len(v.inputs.requirements) > 1
    assert e.ns["state"](v.outputs[0]).sources.requirements == [rev(e, "INT-001")]


def case_departure_is_a_recorded_source(e):
    "Codex E17 and V10: the default a revision departs from is among its sources."
    e.add("INT-004", "constraint", constraint_type="default")
    e.add("PRD-003", "functional_requirement", ["INT-001"], "The system shall merge two contacts.")
    root = e.change("INT-001", "a capability with another meaning")
    req = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall merge contacts.",
                 departs_from={"INT-004": "PDR-001"})
    u, p = e.generate("derive", "prd", [root], [req])
    x = e.ns["state"](u.outputs[0])
    assert u.outcome == "ok" and x.sources.requirements == [root, rev(e, "INT-004")]
    assert e.ns["cascade"](x)


def case_human_edit_has_no_sources(e):
    "Codex V12: a human edit enters as a pending revision with no author and no recorded sources."
    e.files["INT-009"] = e.item("INT-009", "capability")
    e.reconcile("intent")
    (x,) = e.ns["pending"]("INT-009")
    assert (x.origin, x.author, x.sources, x.imported) == ("human", None, None, None)
    assert not e.ns["lineage"](x) and not e.ns["cascade"](x)


def case_import_boundary_separates_only_what_it_read(e):
    """Codex V13, 18 and D53, cut 7: an import reads the common items of its tier, so a trust boundary may
    separate a container of the system design, and only one that exists."""
    nfr = e.item("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    u, p = e.generate("import", "prd", [], [nfr], reason="scan", evidence=evidence(e, "PRD-007"), summary=scan(e, 1))
    assert u.outcome == "ok" and "SYS-001" not in ids(p.common + p.near + p.targets)
    line = e.item("SYS-line", "trust_boundary", [u.outputs[0].id], separates=["SYS-404"])
    v, p = e.generate("import", "system", [u.outputs[0]], [line], reason="scan", evidence=evidence(e, "SYS-line"),
                      summary=scan(e, 1))
    assert v.outcome == "failed" and v.outputs == []
    line = e.item("SYS-line", "trust_boundary", [u.outputs[0].id], separates=["SYS-001"])
    v, p = e.generate("import", "system", [u.outputs[0]], [line], reason="scan", evidence=evidence(e, "SYS-line"),
                      summary=scan(e, 1))
    assert v.outcome == "ok" and "SYS-001" in ids(p.common), "the system design is common to system work"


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
        assert u.task == task and e.ns["generation_of"](e.ns["state"](u.outputs[0])).task == task  # Codex 3, G19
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
    cand = e.item("DOM-002", "bounded_context", ["PRD-001"])
    assert origin("import", None, root, cand, reason="scan", evidence=evidence(e, "DOM-002"),
                  summary=scan(e, 1))[1] == "import"


def case_a_derivation_that_adopts_an_item_inherits_outside_the_owned_tiers(e):
    """D60: a derivation may rewrite an existing item into a child of an accepted item that it did not relate to. That
    follows from the accept as a new child would: it takes it, unless the tier of the item is human-decided."""
    ns = e.ns
    new = e.add("PRD-003", "functional_requirement", ["INT-002"], "The system shall print contacts.")
    u, _ = e.generate("derive", "system", [new, rev(e, "PRD-001")], [e.item(
        "SYS-002", "component", ["SYS-001", "PRD-001", "PRD-003"], "Prints.", owns=["src/a"], depends_on=["SYS-004"])])
    x = ns["state"](u.outputs[0])
    assert u.outcome == "ok" and ns["cascade"](x) and x.approved_by == ns["state"](new).approved_by
    u, _ = e.generate("derive", "usm", [new, rev(e, "PRD-001")], [e.item("USM-001", "epic", ["PRD-001", "PRD-003"], "Keeping and printing.")])
    x = ns["state"](u.outputs[0])
    assert u.outcome == "ok" and not ns["cascade"](x) and x.approved_by is None


def case_every_relation_to_a_cowritten_revision_is_waited_for(e):
    "A revision waits for what it departs from or separates, written with it, as it does for a parent written with it."
    e.add("INT-004", "scenario", ["INT-001"])
    e.add("INT-005", "scenario", ["INT-001"])
    root = e.change("INT-001", "a capability with another meaning")
    default = e.item("INT-004", "constraint", [], "a default in place of the scenario", constraint_type="default")
    scenario = e.item("INT-005", "scenario", ["INT-001"], departs_from={"INT-004": "PDR-001"})
    u, p = e.generate("derive", "intent", [root], [default, scenario])
    x = e.ns["state"](u.outputs[1])
    assert u.outcome == "ok" and not e.ns["cascade"](x), "the default it departs from is still pending"
    assert e.ns["cascade"](e.ns["state"](u.outputs[0])), "what it was a child of changed, though it is one no more"
    e.promote(u.outputs[0])
    assert e.ns["cascade"](x)
    e.add("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    e.add("SYS-005", "container", ["PRD-007"], container_layer="application")
    unit = e.item("SYS-005", "container", ["PRD-007"], "a reworked container", container_layer="application")
    line = e.item("SYS-008", "trust_boundary", ["PRD-007"], separates=["SYS-005"])
    extra = e.item("SYS-009", "system_requirement", ["PRD-007"], "The system shall log each stored contact.")
    u, p = e.generate("derive", "system", [rev(e, "PRD-007")], [unit, line, extra])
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


def _stale(o):
    "A derived scenario whose trigger has since changed: nothing approves it."
    u, _ = derived_scenario(o, ["INT-001"])
    o.change("INT-001", "a different capability")
    return u.outputs[0]


def each_change_ends_approval(e, x, changes):
    "Each submission ends the inherited approval, and the submission that undoes it restores it."
    assert e.ns["cascade"](x)
    for label, change, undo in changes:
        e.submit(**change)
        assert not e.ns["cascade"](x), label
        e.submit(**undo)
        assert e.ns["cascade"](x), label


def case_code_paths_of_a_relative(e):
    "Codex V24, of this harness's `paths_for`: owned and linked paths, their tests and what those tests exercise."
    e.add("SYS-006", "component", ["SYS-001", "PRD-001"], owns=["src/bb"], depends_on=[])   # a namesake folder
    e.add("PRD-009", "functional_requirement", ["INT-001"], "The system shall archive contacts.")
    tests = {"src/a/tests/b.rs": [("t1", ["src/b/lib.rs", "src/a/util.rs"], ["ears:PRD-009"])],
             "src/a/tests/tagged.rs": [("t2", ["src/a/exp.rs"], ["ears:PRD-002", "ears:PRD-001"])]}
    paths = ["src/a/api.rs", "src/a/exp.rs", "src/a/guard.rs", "src/a/lib.rs", "src/a/tests/b.rs",
             "src/a/tests/tagged.rs", "src/a/util.rs", "src/b/lib.rs", "src/bb/lib.rs"]
    e.submit({p: "h1" for p in paths}, tests=tests, asserts={"src/a/guard.rs": [(7, "PRD-001")]},
             declared=[e.ns["sig"]("a::screen", "src/a/api.rs", "pub fn screen()", ["UX-001"])])
    x = dependent_component(e)
    aside = ("src/a/exp.rs", "src/a/lib.rs", "src/bb/lib.rs")
    reached = [p for p in paths if p not in aside]
    assert [f[0] for f in x.sources.code] == reached, \
        "all but another component's files, a namesake folder and what a tagged test alone exercises"

    def touch(p, rev):
        return dict(files={p: rev}, tests={p: tests[p]} if p in tests else None)
    each_change_ends_approval(e, x, [(p, touch(p, "h2"), touch(p, "h1")) for p in reached])
    for p in aside:
        e.submit({p: "h2"})
        assert e.ns["cascade"](x), p


def case_code_fingerprint_of_a_relative(e):
    "Codex V25, of this harness's `fingerprints`: hash, role, authorship, tests, declarations and links all count."
    ns = e.ns
    artifact, link, test, sig = (ns[k] for k in ("artifact", "link", "test", "sig"))
    lib, at = "src/b/lib.rs", "src/b/tests/t.rs"
    api, t1 = sig("b::screen", lib, "pub fn screen()", ["UX-001"]), ("t1", [lib], ["ears:PRD-001"])
    e.submit({lib: "h1", at: "h1"}, declared=[api], asserts={lib: [(7, "PRD-001")]}, tests={at: [t1]})
    x = dependent_component(e)
    assert [f[0] for f in x.sources.code] == [lib, at]
    # What a later submission changes, each undone by the submission that restores it.
    each_change_ends_approval(e, x, [
        ("bytes", dict(files={lib: "h2"}), dict(files={lib: "h1"})),
        ("author", dict(files={lib: "h1"}, by=("neon", "gpt")), dict(files={lib: "h1"})),
        ("a test", dict(files={at: "h2"}, tests={at: [("t9",) + t1[1:]]}), dict(files={at: "h1"}, tests={at: [t1]})),
        ("a declaration", dict(files={lib: "h3"}, asserts={lib: [(7, "PRD-001")]},
                               declared=[sig("b::screen", lib, "pub fn screen(n: u8)", ["UX-001"])]),
         dict(files={lib: "h1"}, declared=[api], asserts={lib: [(7, "PRD-001")]})),
        ("an assertion", dict(files={lib: "h4"}, declared=[api], asserts={lib: [(8, "PRD-001")]}),
         dict(files={lib: "h1"}, declared=[api], asserts={lib: [(7, "PRD-001")]}))])
    # One field at a time, which no submission changes alone: the primitive on two snapshots.
    a = e.code
    rows = dict(artifacts=a.artifacts, tests=a.tests, declared=a.declared, links=a.links)
    told = ns["fingerprints"](a, [lib, at])

    def other(field, new, old=None):
        old = old if old is not None else next(v for v in rows[field] if getattr(v, "ref", lib) == lib)
        swapped = dict(rows, **{field: [new if v is old else v for v in rows[field]]})
        assert swapped[field] != rows[field]
        code = ns["code_snapshot"](*(swapped[f] for f in ("artifacts", "tests", "declared", "links")))
        return ns["fingerprints"](code, [lib, at]) != told
    for new in (artifact(lib, "h2", "code", "astra", "gpt"), artifact(lib, "h1", "test", "astra", "gpt"),
                artifact(lib, "h1", "code", "neon", "gpt"), artifact(lib, "h1", "code", "astra", "gemini")):
        assert other("artifacts", new), new
    for new in (sig("b::screen", lib, "pub fn screen()", ["SYS-003"]), sig("b::screen", lib, "pub fn screen(n: u8)",
                ["UX-001"]), sig("b::view", lib, "pub fn screen()", ["UX-001"])):
        assert other("declared", new, a.declared[0]), new
    for new in (test("t1", at, [lib], ["ears:PRD-002"]), test("t9", at, [lib], ["ears:PRD-001"]),
                test("t1", at, [lib, at], ["ears:PRD-001"])):
        assert other("tests", new, a.tests[0]), new
    kinds = sorted(ns["EARS_KINDS"])
    for new in (link("assertion", lib, 8, "PRD-001", kinds), link("assertion", lib, 7, "PRD-002", kinds),
                link("test", lib, 7, "PRD-001", kinds)):
        assert other("links", new, a.links[0]), new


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
    assert "SYS-007" in ids(e.ns["context"](e.ns["state"](rev(e, "SYS-001"))).requirements), "a boundary that separates it"
    first(e, "INT-003")
    assert "INT-003" in e.ns["basis"]({"PRD-001"}, e.ns["live_graph"]()), "a constraint that binds it"
    assert start(e, "derive", "prd", "INT-001") == ["INT-001", "INT-003"], "a constraint in a slice below intent"
    first(e, "USM-001")
    g = e.ns["live_graph"]()
    assert sorted(j.id for j in e.ns["children"](g["PRD-001"], g)) == ["DOM-001", "SYS-001", "SYS-002", "USM-001"]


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
    """For the story delivery: a handoff of an interface asks for no criterion, reads the requirement two steps above,
    and is stale once its governing item is removed."""
    h = _hand(e, "SYS-003")
    assert h.criteria == [] and "PRD-001" in ids(h.slice.requirements)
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
    joined = e.item("PRD-003", "functional_requirement", ["INT-004", "INT-006"], "The system shall merge contacts.")
    w, p = e.generate("agent", "prd", [a, b], [joined], reason="joined")
    assert w.outcome == "ok" and p.targets == [a, b] and p.bases == [rev(e, "INT-004"), rev(e, "INT-006")]
    assert [t for t in w.inputs.requirements if t.id in ("INT-004", "INT-006")] == [a, b]
    sources = e.ns["state"](w.outputs[0]).sources.requirements
    assert sources == [rev(e, "INT-001"), rev(e, "INT-002"), a, b]


def case_common_items(e):
    "Closed 1: common are the intent tier for intent work, constraints and terms below it, and the design for design."
    e.add("PRD-005", "product_constraint", ["INT-003"], "The system shall run in one region.",
          container_layer="application")
    e.add("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    e.add("DOM-002", "bounded_context", ["PRD-001"])
    e.add("INT-004", "term", words=["ledger"])
    u, p = e.generate("agent", "intent", [rev(e, "INT-001")], [], reason="none")
    assert ids(p.common) == ["INT-001", "INT-002", "INT-003", "INT-004"]
    u, p = e.generate("agent", "prd", [rev(e, "PRD-001")], [], reason="none")
    assert ids(p.common) == ["INT-003", "INT-004"], "the constraints and the terms, and no bounded context"
    u, p = e.generate("agent", "system", [rev(e, "SYS-002")], [], reason="none")
    assert ids(p.common) == ["DOM-001", "DOM-002", "INT-003", "INT-004", "PRD-005", "PRD-007",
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


def case_replacement_ends_rounds(e):
    "43. Rejection through the dispute ends rounds."
    t = rev(e, "INT-002")
    dissent(e, t)
    _, q = e.attend(t)
    e.decide(e.decision("reject", entry=q["dispute"], redirect=["INT-002"], reason="too broad indeed"))
    assert e.ns["replacing"](e.ns["state"](t)), "the pass asks for a repair of this revision"
    assert refused(e, "round", "intent", [t])


def case_editorial_design_preserves_approval(e):
    "49. An editorial promotion carries its automatic justification."
    draft = e.item("SYS-005", "system_requirement", ["SYS-002"], "The system shall export nightly.")
    u, _ = e.generate("derive", "system", [rev(e, "SYS-002")], [draft])
    x = e.ns["state"](u.outputs[0])
    assert u.outcome == "ok" and "SYS-004" in ids(x.sources.requirements) and e.ns["cascade"](x)
    again = e.item("SYS-004", "component", ["SYS-001", "UX-001"], "Component SYS-004.", owns=["src/b"], depends_on=[])
    v, _ = e.generate("agent", "system", [rev(e, "SYS-004")], [again], reason="wording")
    e.review(v.outputs[0], True, True, note="the wording alone")
    e.promote(v.outputs[0], accept=True)
    assert e.ns["equivalent"](rev(e, "SYS-004"), v.outputs[0]), "the reworded item counts as unchanged"
    assert [(p.id, p.about) for p in e.ns["records"]()] == [("ADR-001", ["SYS-004"])], "and a record about it is new"
    assert e.ns["cascade"](x)


# ---------------------------------------------- the second Codex diff check
# One case for each edit that check proposed (rows V1 to V37 of
# `2026-12-17-d49-codex-diff-check-2.md`); NAMED holds the edits.

def narrower(e, t, key):
    "A round on the revision is admitted and its pack names that review."
    again = e.item("INT-005", "scenario", ["INT-001"], "a narrower one")
    v, p = e.generate("round", "intent", [t], [again], reason="narrowed")
    return v.outcome == "ok" and p.review == key


def case_gap_ruling_leaves_the_dissent(e):
    "Codex 2, V1: a human who accepts only the gap of a dissent has not answered the dissent: a round follows."
    u, x = derived_scenario(e, ["INT-001"])
    t, gap = e.promote(u.outputs[0]), "no scenario covers export"
    e.review(t, False, note="too broad", gap=gap)
    _, q = e.attend(t, *(e.reply(t, False, note="still too broad", gap=gap) for _ in range(3)))
    e.decide(e.decision("accept", entry=q["gap"], reason="the gap can wait"))
    assert narrower(e, t, e.ns["key"](e.ns["latest_review"](x)))


def case_direct_accept_does_not_answer_a_later_dissent(e):
    "Codex 2, V2: a revision a human accepted directly still takes a round when a later review dissents."
    u, x = derived_scenario(e, ["INT-001"])
    t = e.promote(u.outputs[0], accept=True)
    assert e.ns["direct"](x)
    assert narrower(e, t, dissent(e, t, "on a second reading, too broad"))


def case_ruling_answers_the_review_it_cites(e):
    "Codex 2, V3: a ruling answers the review it cites: a fresh dissent on the same revision opens a round again."
    u, x = derived_scenario(e, ["INT-001"])
    t = u.outputs[0]
    key = dissent(e, t)
    _, q = e.attend(t)
    e.decide(e.decision("accept", entry=q["dispute"], reason="the scope is right"))
    e.promote(t)
    assert refused(e, "round", "intent", [t])
    fresh = dissent(e, t, "a different objection")
    assert fresh != key and e.ns["unresolved"](e.ns["latest_review"](x), "dispute")
    assert narrower(e, t, fresh)


def case_rulings_are_matched_by_the_whole_key(e):
    "Codex 2, V4: a ruling is matched by the whole review key, and an earlier ruling stands after a later one."
    u, x = derived_scenario(e, ["INT-001"])
    a, b = u.outputs[0], rev(e, "INT-002")
    ka, kb = dissent(e, a), dissent(e, b, "too vague")
    assert ka != kb and ka.split("/")[2] == kb.split("/")[2], "the same place on two change lines"
    _, qa = e.attend(a)
    _, qb = e.attend(b)
    e.decide(e.decision("accept", entry=qb["dispute"], reason="vague is fine"))
    assert e.ns["unresolved"](e.ns["latest_review"](x), "dispute"), "a review at the same place of another line"
    e.decide(e.decision("accept", entry=qa["dispute"], reason="the scope is right"))
    assert refused(e, "round", "intent", [b]), "the earlier ruling stands"
    assert refused(e, "round", "intent", [a])


def wording_alone(e):
    "A pending editorial rewrite of INT-002: (the revision before, the new one, its state)."
    one = rev(e, "INT-002")
    again = e.item("INT-002", "capability", text="Capability INT-002.")
    u, _ = e.generate("agent", "intent", [one], [again], reason="wording")
    assert u.outcome == "ok"
    return one, u.outputs[0], e.ns["state"](u.outputs[0])


def case_dissent_on_the_revision_before(e):
    "Codex 2, V5: a dissent on the revision before is not a review of its editorial successor."
    one, two, x = wording_alone(e)
    e.review(two, True, True, note="the wording alone")
    dissent(e, one, "too broad")
    e.promote(two, accept=True)
    assert e.ns["editorial"](x) and e.ns["latest_review"](x).target == two
    assert refused(e, "round", "intent", [two])


def case_latest_review_is_sought_on_every_line(e):
    "Codex 2, V6: a review of another item on a later line leaves the revision's own dissent its latest review."
    key = dissent(e, rev(e, "PRD-001"))
    dissent(e, rev(e, "INT-002"))
    assert not refused(e, "round", "prd", [rev(e, "PRD-001")]) and e.packs[-1].review == key


def case_dissent_outlives_an_editorial_parent(e):
    "Codex 2, V7: a dissent still stands after a parent of the revision was reworded."
    t = rev(e, "PRD-001")
    key = dissent(e, t)
    e.change("INT-001", "Capability INT-001.", editorial=True)
    assert not refused(e, "round", "prd", [t]) and e.packs[-1].review == key


def case_new_record_ends_a_review(e):
    "Codex 2, V8: a new decision record about the item ends the standing of its review."
    t = rev(e, "PRD-001")
    dissent(e, t)
    assert not refused(e, "round", "prd", [t])
    e.record("PDR-001", ["PRD-001"], "first")
    assert refused(e, "round", "prd", [t])


def case_child_at_another_tier_ends_a_review(e):
    "Codex 2, V9: a review of a capability reads its children at every tier: a changed requirement ends it."
    t = rev(e, "INT-001")
    dissent(e, t)
    e.change("PRD-001", "The system shall archive contacts.")
    assert refused(e, "round", "intent", [t])


def case_asserting_code_ends_a_review(e):
    "Codex 2, V10: a review reads the code that asserts the requirement: a change to that file ends it."
    lib = "src/a/lib.rs"
    e.submit({lib: "h1", "src/a/api.rs": "h1"}, asserts={lib: [(7, "PRD-001")]},
             tests=verifies("src/a/api.rs", "PRD-001"))
    t = rev(e, "PRD-001")
    dissent(e, t)
    assert not refused(e, "round", "prd", [t])
    e.submit({lib: "h2"})
    assert refused(e, "round", "prd", [t])


def case_round_is_recorded_as_a_round(e):
    "Codex 2, V11 and Codex 3, G20: a round's generation and its pack name the task, its change line the tier."
    t = rev(e, "INT-002")
    dissent(e, t)
    again = e.item("INT-002", "capability", text="a narrower capability")
    v, p = e.generate("round", "intent", [t], [again], reason="narrowed")
    assert v.task == "round" and e.ns["generation_of"](e.ns["state"](v.outputs[0])).task == "round"
    assert p.task == "round" and e.log[-1].generations == [v] and e.log[-1].entry_tier == "intent"


def case_design_is_followed_by_descent(e):
    "Codex 2, V12: a slice follows the design down by descent: a component is read with no dependency leading to it."
    assert "SYS-004" in start(e, "derive", "system", "PRD-001")
    e.change("SYS-002", "component SYS-002", depends_on=[])
    assert "SYS-004" in start(e, "derive", "system", "PRD-001")


def case_revision_waits_for_each_cowritten_relative(e):
    "Codex 2, V13: a revision waits for every relative written with it, whichever is promoted first."
    e.add("USM-003", "flow", ["USM-001"])
    e.add("USM-005", "flow", ["USM-001"])
    e.add("USM-004", "story", ["USM-001"])
    epic = e.change("USM-001", "an epic with another meaning")
    one = e.item("USM-003", "flow", ["USM-001"], "a reworked first flow")
    story = e.item("USM-004", "story", ["USM-001", "USM-003", "USM-005"])
    two = e.item("USM-005", "flow", ["USM-001"], "a reworked second flow")
    u, _ = e.generate("derive", "usm", [epic], [one, story, two])
    s = e.ns["state"](u.outputs[1])
    e.promote(u.outputs[2])
    assert not e.ns["cascade"](s), "the flow drafted before the story is still pending"
    e.promote(u.outputs[0])
    assert e.ns["cascade"](s)


def case_last_review_before_promotion_decides(e):
    "Codex 2, V14: of two reviews before promotion, the last decides whether the revision is editorial."
    one, two, x = wording_alone(e)
    e.reconcile("intent", reviews=[e.reply(two, True, True, note="the wording alone"),
                                   e.reply(two, True, False, note="no: it now excludes groups")])
    e.promote(two, accept=True)
    assert not e.ns["editorial"](x)


def case_editorial_revision_is_compared_with_its_base(e):
    "Codex 2, V15 and V16: an editorial revision is compared with its base, across a retired revision between them."
    one = rev(e, "INT-002")
    wider = e.item("INT-002", "capability", text="a wider capability")
    u, _ = e.generate("agent", "intent", [one], [wider], reason="wider")
    two = u.outputs[0]
    _, y = derived_scenario(e, ["INT-001", "INT-002"])
    assert e.ns["cascade"](y)
    three = e.change("INT-002", "Capability INT-002.", editorial=True)
    x = e.ns["state"](three)
    assert e.ns["state"](two).lifecycle == "retired" and (three.revision, x.base) == (3, 1)
    assert e.ns["equivalent"](one, three) and e.ns["cascade"](y)
    assert e.ns["review_pack"](x).bases == [one]


def case_superseding_record_ends_inherited_approval(e):
    "Codex 2, V17: one decision record in place of another is a change of the recorded inputs."
    e.record("PDR-001", ["INT-002"], "why INT-002")
    u, x = derived_scenario(e, ["INT-001", "INT-002"])
    assert x.sources.records == ["PDR-001"] and e.ns["cascade"](x)
    e.record("PDR-002", ["INT-002"], "why, after all", supersedes=["PDR-001"])
    assert not e.ns["cascade"](x)


def case_the_pass_that_writes_a_draft_asks_for_the_accept_it_needs(e):
    """D60: the pass that creates a revision knows whether an upstream accept covers it. A rewrite after an accepted
    change asks a human for nothing. A new item beside it, in a human-decided tier, asks for approval at once."""
    root = e.change("PRD-001", "The system shall store contacts and notes.")
    use_pass(e)
    u, _ = e.generate("derive", "usm", [root], [e.item("USM-001", "epic", ["PRD-001"], "Keeping contacts and notes.")])
    assert u.outcome == "ok" and not e.log[-1].attention, "the rewrite inherits and asks for no approval"
    u, _ = e.generate("derive", "usm", [root], [e.item("USM-005", "epic", ["PRD-001"], "Keeping notes.")])
    assert [(q.type, q.targets) for q in e.log[-1].attention] == [("approval", u.outputs)], "the new item waits"


def case_one_evaluation_approves_and_asks(e):
    "D53, cut 20: one evaluation says whether a pending revision may become current, which entry is due and why."
    ns = e.ns
    approved, judged = ns["approved"], ns["eligibility"]
    assert not approved(ns["current"]("INT-001")), "only a pending revision is approved"
    u, x = derived_scenario(e, ["INT-001"])
    assert ns["cascade"](x) and judged(x) == (False, None, ["direct decision"]), "it waits for its review alone"
    dissent(e, u.outputs[0])
    assert ns["cascade"](x) and not approved(x), "a dissent approves nothing"
    e.review(u.outputs[0])
    assert approved(x) and judged(x)[1] is None, "the upstream accept covers an agreed revision"
    bad = e.item("PRD-001", "functional_requirement", ["INT-001"], "Contacts are nice.")
    u, _ = e.generate("derive", "prd", [_now(e, "INT-001")], [bad])
    y = ns["state"](u.outputs[0])
    e.review(u.outputs[0])
    ok, due, why = judged(y)
    assert ns["cascade"](y) and (ok, due, len(why)) == (False, "approval", 1), "a finding holds it and asks the human"
    _, q = e.attend(u.outputs[0])
    assert sorted(q) == ["approval"] and ns["entry"](q["approval"]).reasons == why
    _, _, w = wording_alone(e)
    up = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store every contact.")
    e.decide(e.decision("reject", [u.outputs[0]], redirect=["PRD-001"]))
    u, _ = e.generate("upward", "prd", [rev(e, "PRD-001")], [up], reason="tidy")
    assert [judged(v)[1] for v in (w, ns["state"](u.outputs[0]))] == ["proposal", "proposal"]


def case_a_direct_accept_is_held_or_free(e):
    "D53, cuts 20 and 14: a direct accept with nothing in its way asks nothing, a held one says why, also while deferred."
    ns = e.ns
    judged = ns["eligibility"]
    e.files["INT-006"] = e.item("INT-006", "capability")
    e.files["PRD-004"] = e.item("PRD-004", "functional_requirement", ["INT-009"], "Contacts are nice.")
    e.reconcile()
    free, held = ns["state"](e.edit("INT-006")), ns["state"](e.edit("PRD-004"))
    ok, due, why = judged(held)
    assert (ok, due, len(why)) == (False, "approval", 2), "before the accept, each finding is a reason to decide"
    e.decide(e.decision("accept", ["INT-006", "PRD-004"]))
    assert judged(free) == (True, None, []) and not e.attend(e.edit("INT-006"))[1]
    ok, due, why = judged(held)
    assert (ok, due, len(why)) == (False, "held", 2), "each finding of the graph check is a reason"
    _, q = e.attend(e.edit("PRD-004"))
    entry = ns["entry"](q["held"])
    assert sorted(q) == ["held"] and (entry.reasons, entry.options) == (why, ["reject", "defer"])
    e.decide(e.decision("defer", entry=q["held"], reason="later"))
    assert judged(held) == (False, "held", why + ["deferred"]), "a deferral is one more reason on the same entry"
    assert e.attend(e.edit("PRD-004"))[1] == q, "and the entry stays the one it was"
    e.decide(e.decision("defer", [e.edit("INT-006")]))
    assert judged(free) == (False, "held", ["deferred"]), "a deferred accept is held"
    e.decide(e.decision("accept", [e.edit("INT-006")]))
    assert judged(free) == (True, None, []), "until a new decision on the revision"


def case_a_deferral_keeps_the_entry(e):
    "D53, cut 14: a deferral is no entry of its own. The revision's entry stays open, and a deferred revision has one."
    ns = e.ns
    root = e.change("INT-002", "a capability with another meaning")
    req = e.item("PRD-002", "functional_requirement", ["INT-002"], "The system shall merge contacts.")
    u, _ = e.generate("derive", "prd", [root], [req])
    y, upstream = ns["state"](u.outputs[0]), ns["state"](root).approved_by
    e.review(u.outputs[0])
    assert ns["eligibility"](y) == (True, None, ["direct decision"]), "it inherits and asks nothing"
    e.decide(e.decision("defer", [u.outputs[0]], redirect=["INT-003"]))
    assert ns["eligibility"](y) == (False, "approval", ["direct decision"]) and y.approved_by == upstream
    _, mine = e.attend(u.outputs[0])
    assert sorted(mine) == ["approval"] and ns["deferral"](y).redirect == ["INT-003"]
    e.decide(e.decision("accept", entry=mine["approval"]))
    assert ns["approved"](y) and ns["deferral"](y) is None and not ns["entry_open"](ns["entry"](mine["approval"]))
    t = _stale(e)
    x = ns["state"](t)
    _, q = e.attend(t)
    assert sorted(q) == ["approval"] and ns["eligibility"](x)[1] == "approval"
    e.decide(e.decision("defer", entry=q["approval"], reason="later"))
    assert ns["eligibility"](x)[1] == "approval" and e.attend(t)[1] == q, "the same entry, still open"
    assert ns["deferral"](x) and ns["deferral"](y) is None, "the latest decision on the revision itself counts"
    o = bare(e)
    o.files["INT-001"] = o.item("INT-001", "capability")
    o.reconcile(decisions=[o.decision("defer", ["INT-001"])])
    assert o.ns["deferral"](o.ns["state"](o.edit("INT-001"))), "also where it is the first decision of the project"


def case_a_new_item_waits_for_a_human_in_the_tiers_they_own(e):
    """D60: an item that an agent derives anew takes the accept of the parent it was derived from, unless its
    tier is human-decided in the mode of the project. Whether the tier already holds items makes no difference."""
    drafts = {"prd": ("PRD-009", "functional_requirement", "INT-002", "The system shall print contacts."),
              "domain": ("DOM-009", "bounded_context", "PRD-002", ""), "usm": ("USM-009", "epic", "PRD-002", ""),
              "ux": ("UX-009", "screen", "USM-002", ""),
              "system": ("SYS-009", "system_requirement", "PRD-002", "The system shall export nightly.")}
    owned = {"vibe": set(), "pm": {"prd", "domain", "usm", "ux"}, "ux": {"prd", "ux"}, "dev": {"system"},
             "expert": set(drafts)}
    empty = bare(e, e.item("INT-002", "capability"),
                 e.item("PRD-002", "functional_requirement", ["INT-002"], "The system shall export contacts."),
                 e.item("USM-001", "epic", ["PRD-002"]), e.item("USM-002", "story", ["USM-001"]))
    for o, tiers in ((e, list(drafts)), (empty, ["domain", "ux", "system"])):
        ns, made = o.ns, {}
        for t in tiers:
            id, kind, above, text = drafts[t]
            u, _ = o.generate("derive", t, [rev(o, above)], [o.item(id, kind, [above], text)])
            made[t] = ns["state"](u.outputs[0])
            assert made[t].approved_by == ns["current"](above).approved_by, t
        for mode, held in owned.items():
            o.reconcile(mode=mode)                    # the human switches the mode, and a pass logs it
            assert ns["config"].mode == mode
            assert {t for t, x in made.items() if not ns["cascade"](x)} == held & set(tiers), mode


def case_roots_are_distinct_items_that_exist(e):
    "Codex 2, V19 and V20, Codex 3, G14: no item is a root twice, and a root that never existed is refused."
    a = rev(e, "INT-001")
    assert refused(e, "agent", "intent", [a, rev(e, "INT-002"), a]), "the same root again, after another"
    u, _ = e.generate("agent", "intent", [a], [e.item(a.id, "capability", text="revised")], reason="edit")
    assert refused(e, "agent", "intent", [a, u.outputs[0]])
    assert refused(e, "agent", "intent", [rev(e, "INT-099")])


def case_draft_ids_are_unique(e):
    "Codex 2, V21 and Codex 3, G15: drafted items that share an ID are refused whole, wherever the two stand."
    for drafted in (("INT-004", "INT-004"), ("INT-004", "INT-006", "INT-004")):
        items = [e.item(k, "scenario", ["INT-001"], f"scenario {n}") for n, k in enumerate(drafted)]
        u, _ = e.generate("derive", "intent", [rev(e, "INT-001")], items)
        assert u.outcome == "failed" and u.outputs == [] and not e.ns["pending"]("INT-004"), drafted


def case_round_states_its_reason(e):
    "Codex 2, V22: a round's rewrite with a blank reason is refused."
    t = rev(e, "INT-001")
    dissent(e, t)
    u, _ = e.generate("round", "intent", [t], [e.item(t.id, "capability", text="revised")], reason=" ")
    assert u.outcome == "failed" and not e.ns["pending"](t.id)


def case_derivation_rewrites_only_its_trigger_s_children(e):
    "Codex 2, V23: a derivation that rewrites an item which is no child of its trigger is refused."
    e.add("INT-004", "scenario", ["INT-002"])
    u, _ = e.generate("derive", "intent", [rev(e, "INT-001")], [e.item("INT-004", "scenario", ["INT-002"], "changed")])
    assert u.outcome == "failed" and u.outputs == []


def case_failed_draft_is_on_its_change_line(e):
    "Codex 2, V24 and Codex 3, G18: a failed draft is recorded on its change line with its author, reason and scan."
    item = e.item("INT-005", "scenario", ["INT-001"])
    e.drafts.append(e.ns["draft_result"](False, "astra", "gpt", [item], {}, "a scenario", None))
    u = e.ns["generate"]("agent", "intent", [rev(e, "INT-001")])
    assert u.outcome == "failed" and e.log[-1].generations == [u]
    assert (u.model, u.family, u.reason) == ("astra", "gpt", "a scenario")      # Codex 4, G14
    part = scan(e, 0)
    e.drafts.append(e.ns["draft_result"](False, "astra", "gpt", [], {}, "timeout", part))
    v = e.ns["generate"]("import", None, [], paths=["src"])
    assert v.outcome == "failed" and e.log[-1].generations == [v]
    assert (v.model, v.family, v.reason, v.summary) == ("astra", "gpt", "timeout", part)


def case_import_parents_all_come_earlier(e):
    "Codex 2, V25 and Codex 3, G22: an import candidate is refused when any one of its parents is drafted after it."
    for parents in (["INT-004", "INT-006"], ["INT-006", "INT-004"]):
        items = [e.item("INT-004", "capability"), e.item("INT-005", "scenario", parents),
                 e.item("INT-006", "capability")]
        u, _ = e.generate("import", None, [], items, reason="scan", evidence=evidence(e, *[i.id for i in items]),
                          summary=scan(e, 3))
        assert u.outcome == "failed" and u.outputs == [], parents


def case_scan_counts_every_candidate(e):
    "Codex 2, V26: an import whose scan reports fewer candidates than the draft holds is refused."
    u, _ = e.generate("import", None, [], [e.item("INT-004", "capability")], reason="scan",
                      evidence=evidence(e, "INT-004"), summary=scan(e, 0))
    assert u.outcome == "failed" and u.outputs == []


def case_empty_import_keeps_its_scan(e):
    "Codex 2, V27 and Codex 3, G23: an empty import keeps its scan and owes no reason; a wrong or absent scan fails."
    summary = scan(e, 0)
    u, _ = e.generate("import", None, [], [], reason="scan", summary=summary)
    assert u.outcome == "ok" and u.summary == summary
    v, _ = e.generate("import", None, [], [], reason="scan")
    assert v.outcome == "failed"
    w, _ = e.generate("import", None, [], [], reason="scan", summary=scan(e, 1))
    assert w.outcome == "failed", "the scan counts a candidate the draft does not hold"
    x, _ = e.generate("import", None, [], [], summary=summary)
    assert x.outcome == "ok" and x.reason is None and x.summary.candidates == 0, "no items, so no reason owed"


def case_import_evidence_goes_by_id(e):
    "Codex 2, V28: each import candidate records the evidence filed under its ID, whatever the order of the map."
    unit = e.item("SYS-005", "container", ["DOM-001"], container_layer="application")
    part = e.item("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/c"], depends_on=[])
    proof = {"SYS-006": e.ns["import_evidence"](0.4, ["src/c.rs"], ["one caller only"]),
             "SYS-005": e.ns["import_evidence"](0.8, ["src/a.rs"], [])}
    u, _ = e.generate("import", None, [], [unit, part], reason="scan", evidence=proof, summary=scan(e, 2))
    assert u.outcome == "ok"
    assert [e.ns["state"](k).imported for k in u.outputs] == [proof["SYS-005"], proof["SYS-006"]]


def case_import_tiers_in_order(e):
    """Codex 2, V29 and D54: a domain candidate is ready before a UX candidate, whose tier lies a level
    lower, and a design candidate after both."""
    items = [e.item("PRD-003", "non_functional_requirement", ["INT-003"], "The system shall answer within a second."),
             e.item("DOM-002", "bounded_context", ["PRD-003"]),
             e.item("UX-002", "ux_constraint", ["PRD-003"], "The user interface shall show progress."),
             e.item("SYS-005", "container", ["DOM-001"], container_layer="application")]
    runs, outs = imported(e, [], items)
    assert [u.outcome for u in runs] == ["ok"] * 4

    def ready():
        return [e.ns["import_ready"](e.ns["state"](k)) for k in outs[1:]]
    assert ready() == [False, False, False]
    e.promote(outs[0], accept=True)
    assert ready() == [True, False, False]
    e.promote(outs[1], accept=True)
    assert ready() == [True, True, False], "the UX candidate is still pending"
    e.promote(outs[2], accept=True)
    assert ready()[2] is True


def case_rejected_candidate_holds_nothing_back(e):
    "Codex 2, V30: an earlier import candidate that was turned down holds no later candidate back."
    items = [e.item("INT-004", "capability"),
             e.item("SYS-005", "container", ["DOM-001"], container_layer="application")]
    runs, outs = imported(e, [], items)
    later = e.ns["state"](outs[1])
    assert [u.outcome for u in runs] == ["ok", "ok"] and not e.ns["import_ready"](later)
    e.decide(e.decision("reject", [outs[0]], redirect=["INT-004"], reason="not ours"))
    assert e.ns["import_ready"](later)
    draft, _ = derived_scenario(e, ["INT-001"])
    assert e.ns["state"](draft.outputs[0]).lifecycle == "pending" and e.ns["import_ready"](later), (
        "D53, cut 7: pending work of another origin at an earlier tier holds no candidate back")


def case_an_import_starts_a_project(e):
    """D53, cut 7: a project that holds nothing yet is imported tier by tier, and its first candidate holds the
    later tiers back like any other."""
    o = bare(e)
    cap, more = o.item("INT-001", "capability"), o.item("INT-002", "capability")
    req = o.item("PRD-001", "functional_requirement", ["INT-002"], "The system shall import contacts.")
    runs, outs = imported(o, [], [cap, more, req])
    assert [(u.outcome, u.tier, u.roots) for u in runs] == [("ok", "intent", []), ("ok", "prd", outs[:2])]
    a, m, b = (o.ns["state"](k) for k in outs)
    assert o.ns["active"]() == [a, m, b] and o.ns["import_ready"](a) and not o.ns["import_ready"](b)
    o.promote(outs[1], accept=True)
    assert o.ns["active"]()[0] == a and not o.ns["import_ready"](b), "its parent is current, the first candidate is not"
    o.promote(outs[0], accept=True)
    assert o.ns["import_ready"](b)


def handoff(e, root, goal="goal"):
    "Draft a handoff for the item and return the generation."
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, goal, ["why"], ["inv"]))
    return e.ns["generate"]("handoff", "system", [rev(e, root)])


def case_handoff_states_its_goal(e):
    "Codex 2, V31: a handoff draft that omits its goal is refused and appends no handoff."
    n = len(e.work)
    assert handoff(e, "SYS-002", goal=None).outcome == "failed" and len(e.work) == n


def case_handoff_signatures_are_the_touched_ones(e):
    "Codex 2, V32: a handoff lists the signatures in its write scope; one the pack shows from elsewhere is read only."
    e.add("SYS-005", "interface", ["SYS-004"])
    api = e.ns["sig"]("a::export", "src/a/api.rs", "pub fn export()", ["SYS-005"])
    e.submit({"src/a/api.rs": "h1"}, declared=[api], tests=verifies("src/a/api.rs", "PRD-001"))
    assert handoff(e, "SYS-004").outcome == "ok"
    h = e.work[-1]
    assert h.write_scope == ["src/b"] and h.pack.signatures == [api] and h.signatures == []
    assert e.ns["slice_current"](h, e.ns["live_graph"](), e.code)


def case_handoff_keeps_every_criterion(e):
    "Codex 2, V33, for the story delivery: a handoff carries every EARS item that realizes what it governs, in order."
    e.add("SYS-006", "system_requirement", ["SYS-002"], "The service shall export nightly.")
    e.add("SYS-005", "system_requirement", ["SYS-002"], "The service shall log every export.")
    h = _hand(e, "SYS-002")
    assert h.criteria == ["SYS-005", "SYS-006"] and e.ns["slice_current"](h, e.ns["live_graph"](), e.code)


def case_pack_signature_of_an_unrelated_common_item(e):
    "Codex 2, V34: a pack shows no signature of an interface it holds only as common design."
    e.add("SYS-005", "component", ["SYS-001", "PRD-002"], owns=["src/c"], depends_on=[])
    e.add("SYS-006", "interface", ["SYS-005"])
    e.submit({"src/c/api.rs": "h1"}, declared=[e.ns["sig"]("c::api", "src/c/api.rs", "pub fn api()", ["SYS-006"])],
             tests=verifies("src/c/api.rs", "PRD-001", "PRD-002"))
    u, p = e.generate("agent", "system", [rev(e, "SYS-002")], [], reason="none")
    assert "SYS-006" in ids(p.common) and "SYS-006" not in ids(p.near) and p.signatures == []


def case_pack_roots_as_named_targets_sorted(e):
    "Codex 2, V35: a pack keeps the roots in the order the task named them and lists its targets sorted."
    roots = [rev(e, "PRD-002"), rev(e, "PRD-001")]
    u, p = e.generate("agent", "prd", list(roots), [], reason="none")
    assert p.roots == roots and p.targets == sorted(roots)


def case_near_items_are_at_the_task_s_tier(e):
    "Codex 2, V36: a derivation into another tier is not shown the root's siblings at the root's own tier."
    e.add("PRD-003", "functional_requirement", ["INT-001"], "The system shall log events.")
    _, p = e.generate("derive", "usm", [rev(e, "PRD-001")], [])
    assert "PRD-003" not in ids(p.near)


def case_review_pack_names_tier_and_base(e):
    "Codex 2, V37: the pack for reviewing a pending rewrite names its tier and the live revision it replaces."
    a = rev(e, "INT-001")
    u, _ = e.generate("agent", "intent", [a], [e.item(a.id, "capability", text="new")], reason="rewrite")
    p = e.ns["review_pack"](e.ns["state"](u.outputs[0]))
    assert p.tier == "intent" and p.bases == [a]


# ---------------------------------------------- the third Codex diff check
# The engine edits that check proposed (rows G2 to G34 of `2026-12-17-d49-codex-diff-check-3.md`, and
# row E45): a case for each here, or a line added to the case above that its row extends. NAMED holds
# the edits.

def case_declaring_code_ends_a_review(e):
    "Codex 3, G5: a review of an interface reads the file that declares it: a change to that file ends it."
    lib = "src/a/lib.rs"
    e.submit({lib: "h1"}, declared=[e.ns["sig"]("a::run", lib, "pub fn run()", ["SYS-003"])],
             tests=verifies(lib, "PRD-001"))
    t = rev(e, "SYS-003")
    dissent(e, t)
    assert not refused(e, "round", "system", [t])
    e.submit({lib: "h2"})
    assert refused(e, "round", "system", [t])


def case_review_reads_every_test_file_of_its_item(e):
    "Codex 3, E45: a review of a requirement reads every test file that verifies it."
    e.submit({"src/a/lib.rs": "h1", "src/b/lib.rs": "h1"},
             tests={**verifies("src/a/lib.rs", "PRD-001"), **verifies("src/b/lib.rs", "PRD-001", id="t2")})
    code = e.ns["context"](e.ns["state"](rev(e, "PRD-001"))).code
    assert {"src/a/tests/lib.rs", "src/b/tests/lib.rs"} <= {p[0] for p in code}


def case_review_skips_the_justification_of_its_own_revision(e):
    "Codex 3, G6: a review leaves out the record that justifies its revision, not one that justified a revision before."
    one = rev(e, "SYS-002")
    e.record("ADR-001", ["SYS-002"], "why SYS-002", justifies=one)
    assert e.ns["context"](e.ns["state"](one)).records == []
    two = e.change("SYS-002", "a changed component")
    assert e.ns["context"](e.ns["state"](two)).records == ["ADR-001"]


def case_boundary_is_read_with_each_container_it_separates(e):
    "Codex 3, G7: a review of a container reads the trust boundary that separates it, the second one as the first."
    e.add("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    e.add("SYS-005", "container", ["PRD-007"], container_layer="infrastructure")
    e.add("SYS-006", "trust_boundary", ["PRD-007"], separates=["SYS-005", "SYS-001"])
    t = rev(e, "SYS-001")
    dissent(e, t)
    assert not refused(e, "round", "system", [t])
    e.change("SYS-006", "a wider boundary")
    assert refused(e, "round", "system", [t])


def case_editorial_revision_keeps_the_fields_of_its_base(e):
    "Codex 3, G8: an editorial revision keeps its base's fields, whatever a retired revision between them held."
    one = rev(e, "PRD-001")
    wider = e.item("PRD-001", "functional_requirement", ["INT-001", "INT-002"], "The system shall store contacts.")
    u, _ = e.generate("agent", "prd", [one, rev(e, "INT-002")], [wider], reason="also for the second capability")
    assert u.outcome == "ok"
    three = e.change("PRD-001", "The system shall store each contact.", editorial=True)
    x = e.ns["state"](three)
    assert e.ns["state"](u.outputs[0]).lifecycle == "retired" and (three.revision, x.base) == (3, 1)
    assert e.ns["editorial"](x) and e.ns["equivalent"](one, three)


def case_each_recorded_input_is_compared(e):
    "Codex 3, G9: of two decision records among the inputs, a change of the second alone ends inherited approval."
    e.record("PDR-001", ["INT-002"], "why INT-002")
    e.record("PDR-002", ["INT-002"], "and how far")
    u, x = derived_scenario(e, ["INT-001", "INT-002"])
    assert x.sources.records == ["PDR-001", "PDR-002"] and e.ns["cascade"](x)
    e.record("PDR-003", ["INT-002"], "not that far", supersedes=["PDR-002"])
    assert not e.ns["cascade"](x)


def case_a_new_design_item_waits_unless_it_was_derived(e):
    """D60: outside the human-decided tiers, a new item takes the accept of its parent only where a derivation from that
    parent wrote it. What an agent adds of its own accord waits for a direct accept."""
    ns = e.ns
    part = e.item("SYS-009", "interface", ["SYS-002"], "Exports a contact.")
    for task, inherits in (("derive", True), ("agent", False), ("repair", False)):
        u, _ = e.generate(task, "system", [rev(e, "SYS-002")], [part], reason="an interface is missing")
        x = ns["state"](u.outputs[0])
        assert u.outcome == "ok" and ns["cascade"](x) is inherits, task
        assert x.approved_by == (ns["current"]("SYS-002").approved_by if inherits else None), task


def case_revision_waits_for_a_relative_drafted_between(e):
    "Codex 3, G12: a revision waits for a co-written relative wherever that one stands among the outputs."
    e.add("USM-003", "flow", ["USM-001"])
    e.add("USM-004", "story", ["USM-001"])
    epic = e.change("USM-001", "an epic with another meaning")
    lone = e.item("USM-006", "story", ["USM-001"])
    flow = e.item("USM-003", "flow", ["USM-001"], "a reworked flow")
    story = e.item("USM-004", "story", ["USM-001", "USM-003"])
    u, _ = e.generate("derive", "usm", [epic], [lone, flow, story])
    s = e.ns["state"](u.outputs[2])
    assert u.outcome == "ok" and not e.ns["cascade"](s), "the flow between the two stories is still pending"
    e.promote(u.outputs[1])
    assert e.ns["cascade"](s)


def case_retired_revision_is_no_root(e):
    "Codex 3, G13: a retired revision is no root, whether a current revision stands beside it or none ever did."
    wider = e.item("INT-002", "capability", text="a wider capability")
    u, _ = e.generate("agent", "intent", [rev(e, "INT-002")], [wider], reason="wider")
    e.change("INT-002", "a second capability, as its owner words it")
    assert e.ns["state"](u.outputs[0]).lifecycle == "retired" and e.ns["current"]("INT-002").revision == 3
    assert refused(e, "agent", "intent", [u.outputs[0]])
    v, _ = e.generate("derive", "intent", [rev(e, "INT-001")], [e.item("INT-005", "scenario", ["INT-001"])])
    x = e.ns["state"](v.outputs[0])
    e.decide(e.decision("reject", [v.outputs[0]], redirect=[x.id], reason="not ours"))
    assert x.lifecycle == "retired" and e.ns["current"](x.id) is None
    assert refused(e, "agent", "intent", [v.outputs[0]])


def case_repair_and_proposal_state_their_reason(e):
    "Codex 3, G16: a repair and an upward proposal with a blank reason are refused."
    for task in ("repair", "upward"):
        again = e.item("INT-001", "capability", text="changed")
        u, _ = e.generate(task, "intent", [rev(e, "INT-001")], [again], reason=" ")
        assert u.outcome == "failed" and not e.ns["pending"]("INT-001"), task


def case_derivation_rewrites_no_child_of_a_later_root(e):
    "Codex 3, G17: a derivation rewrites children of its trigger: a child of a later root alone is refused."
    e.add("INT-004", "scenario", ["INT-002"])
    again = e.item("INT-004", "scenario", ["INT-002"], "changed")
    u, _ = e.generate("derive", "intent", [rev(e, "INT-001"), rev(e, "INT-002")], [again])
    assert u.outcome == "failed" and u.outputs == []


def case_import_scans_the_paths_it_was_given(e):
    "Codex 3, G21: the paths an import was given reach the draft that scans them."
    e.generate("import", None, [], [], summary=scan(e, 0))
    assert e.scopes[-1] == ["src"]
    e.generate("agent", "intent", [rev(e, "INT-001")], [], reason="none")
    assert e.scopes[-1] == []


def case_import_evidence_in_draft_order_and_of_any_confidence(e):
    "Codex 3, G24: evidence goes by ID when candidates are drafted out of ID order, and a confidence of zero counts."
    items = [e.item("PRD-zz", "non_functional_requirement", ["INT-003"], "The system shall answer within a second."),
             e.item("PRD-aa", "functional_requirement", ["INT-001"], "The system shall merge contacts.")]
    proof = {"PRD-aa": e.ns["import_evidence"](0.0, ["src/b.rs"], ["a guess from one name"]),
             "PRD-zz": e.ns["import_evidence"](0.8, ["src/a.rs"], [])}
    u, _ = e.generate("import", "prd", [rev(e, "INT-001")], items, reason="scan", evidence=proof, summary=scan(e, 2))
    assert u.outcome == "ok"
    assert [e.ns["state"](k).imported for k in u.outputs] == [proof["PRD-zz"], proof["PRD-aa"]]


def case_story_map_candidate_waits_for_a_product_one(e):
    "Codex 3, G25: a story-map candidate waits for a product candidate, whichever was drafted first."
    for product, epic, flip in (("PRD-003", "USM-003", False), ("PRD-004", "USM-004", True)):
        drafts = [("prd", e.item(product, "non_functional_requirement", ["INT-003"], "The system shall answer within a second.")),
                  ("usm", e.item(epic, "epic", ["PRD-001"]))]
        by = {}
        for t, i in drafts[::-1] if flip else drafts:
            u, _ = e.generate("import", t, [rev(e, "PRD-001")], [i], reason="scan", evidence=evidence(e, i.id),
                              summary=scan(e, 1))
            assert u.outcome == "ok"
            by[i.id] = u.outputs[0]
        waiting = e.ns["state"](by[epic])
        assert not e.ns["import_ready"](waiting), epic
        e.promote(by[product], accept=True)
        assert e.ns["import_ready"](waiting), epic


def case_candidate_under_a_rejected_candidate_is_not_ready(e):
    "Codex 3, G26: an import candidate whose parent candidate was turned down is not ready: no parent is in force."
    items = [e.item("INT-004", "capability"), e.item("INT-006", "scenario", ["INT-004"])]
    u, _ = e.generate("import", None, [], items, reason="scan", evidence=evidence(e, "INT-004", "INT-006"),
                      summary=scan(e, 2))
    assert u.outcome == "ok"
    e.decide(e.decision("reject", [u.outputs[0]], redirect=["INT-004"], reason="not ours"))
    assert e.ns["state"](u.outputs[0]).lifecycle == "retired"
    assert not e.ns["import_ready"](e.ns["state"](u.outputs[1]))


def case_handoff_reasons_and_invariants_are_free_lists(e):
    "Codex 3, G28: a handoff's reasons and invariants need not pair up, and either may say a thing twice."
    for reasons, invariants in ((["a", "b"], ["x"]), (["a", "a"], ["x", "y"]), (["a"], ["x", "x"])):
        e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", reasons, invariants))
        u = e.ns["generate"]("handoff", "system", [rev(e, "SYS-002")])
        assert u.outcome == "ok" and (e.work[-1].reasons, e.work[-1].invariants) == (reasons, invariants)


def case_handoff_criteria_at_every_tier(e):
    """Codex 3, G29, for the story delivery: a handoff's criteria are the EARS items below its governing items at every
    tier, itself included, and its pack shows each."""
    _modelled(e)
    e.add("UX-002", "ux_constraint", ["USM-002"], "The user interface shall show progress.")
    e.add("UX-003", "interaction", ["UX-001", "USM-003"], "When a user saves, the screen shall show the address.")
    h = _hand(e, "PRD-001")
    assert h.criteria == ["DOM-003", "PRD-001", "USM-003", "UX-002", "UX-003"]
    assert set(h.criteria) <= set(ids(h.pack.near + h.pack.targets)) and set(h.criteria) <= set(ids(h.slice.requirements))
    assert e.ns["slice_current"](h, e.ns["live_graph"](), e.code)


def case_review_shows_a_declaration_by_any_of_its_targets(e):
    "Codex 3, G30: a review pack shows a declaration that realizes its item, wherever the item stands in its targets."
    lib = "src/b/lib.rs"
    run = e.ns["sig"]("b::run", lib, "pub fn run()", ["UX-001", "SYS-003"])
    e.submit({lib: "h1"}, declared=[run], tests=verifies(lib, "PRD-001"))
    for k in ("UX-001", "SYS-003"):
        assert e.ns["review_pack"](e.ns["state"](rev(e, k))).signatures == [run], k


def case_pack_lists_are_in_id_order(e):
    "Codex 3, G31: a pack lists its common items and its near items in ID order."
    e.add("INT-004", "term", words=["ledger"])
    _, p = e.generate("agent", "prd", [rev(e, "PRD-001")], [], reason="none")
    assert len(p.common) > 1 and p.common == sorted(p.common)
    assert len(p.near) > 1 and p.near == sorted(p.near)


def case_pack_bases_are_in_id_order(e):
    "Codex 3, G32: a pack lists the bases of its pending roots in ID order, whatever order the roots came in."
    drafts = [e.item(k, "capability", text=f"a wider {k}") for k in ("INT-002", "INT-001")]
    u, _ = e.generate("agent", "intent", [rev(e, "INT-002"), rev(e, "INT-001")], drafts, reason="wider")
    assert u.outcome == "ok" and [k.id for k in u.outputs] == ["INT-002", "INT-001"]
    _, p = e.generate("agent", "intent", list(u.outputs), [], reason="none")
    assert p.roots == u.outputs and p.bases == [rev(e, "INT-001"), rev(e, "INT-002")]


def case_derivation_into_another_tier(e):
    "Codex 3, G33: a derivation into another tier names that tier in its pack and is shown the root's siblings there."
    e.add("INT-004", "scenario", ["INT-001"])
    _, p = e.generate("derive", "prd", [rev(e, "INT-004")], [])
    assert p.tier == "prd" and "PRD-001" in ids(p.near)


def case_design_descent_takes_every_kind(e):
    "Codex 3, G34: a slice follows a requirement down to an external system and to a trust boundary."
    e.add("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    e.add("SYS-005", "external_system", ["PRD-001"])
    e.add("SYS-006", "trust_boundary", ["PRD-007"], separates=["SYS-001"])
    assert "SYS-005" in start(e, "derive", "system", "PRD-001")
    assert "SYS-006" in start(e, "derive", "system", "PRD-007")


def case_findings_are_records(e):
    "Harness: a finding is an I3 record on subjects, an evaluation holds its own findings, a result holds each once."
    ns = e.ns
    x = ns["state"](rev(e, "INT-001"))

    def inner():
        ns["emit"]("graph", "block", "inner", x)
        return ns["result"]()

    def outer():
        ns["emit"]("graph", "block", "outer", x)
        ns["emit"]("graph", "block", "outer", x)
        ns["emit"]("graph", "block", ("outer", 2), x)
        return e.evaluation(inner)(), ns["result"]()
    mine, found = e.evaluation(outer)()
    assert [f.detail for f in mine] == ["inner"] and [f.detail for f in found] == ["outer", ("outer", 2)]
    assert found[0] == ns["finding"]("graph", [ns["subject"]("requirement", "INT-001", 1)], "block", "outer")
    assert ns["names"](found[0], x) and not ns["names"](found[0], ns["state"](rev(e, "INT-002")))
    assert e.stack == [], "an evaluation leaves nothing behind"
    lib, at = "src/a/lib.rs", "src/a/tests/t.rs"
    s = e.submit({lib: "h1", "lib/z.rs": "h1", "src/a/plan.md": "p1"}, expect="reject",
                 tests={at: [("t1", [lib], ["ears:PRD-001"]), ("t2", [lib], [])]}, failing=["t1"],
                 declared=[e.ns["sig"]("a::f", lib, "pub fn f()", ["PRD-001"])], asserts={lib: [(3, "USM-002")]},
                 plan={"src/a/plan.md": ["Store contacts."]})
    told = {(f.check, str(f.detail)): [(u.type, u.ref, u.revision) for u in f.subjects]
            for f in e.log[-1].checks[-1].findings}
    line = e.log[-1].id
    assert told[("graph", "ownership")] == [("artifact", "lib/z.rs#h1", None)]
    assert told[("graph", "citation")] == [("plan_entry", "src/a/plan.md#1", None)]
    assert told[("coverage", "tags")] == [("test", "t2", None)]
    assert told[("run", "test failed")] == [("test", "t1", None)]
    assert told[("signatures", "target")] in ([("relation", f"{lib}#0#signature#PRD-001", None)],
                                              [("relation", f"{lib}#3#assertion#USM-002", None)])
    assert ("graph", "write scope") not in told and s.change_id == line, "one fault, one finding"


def case_human_files(e):
    "Harness, of `edits`: a file is taken in once, a newer text replaces the open edit, a removal is the item marked."
    pending = e.ns["pending"]
    e.files["INT-009"] = e.item("INT-009", "capability")
    e.reconcile("intent")
    e.reconcile("intent")
    (x,) = pending("INT-009")                         # taken in once, however often a pass looks
    e.files["INT-009"] = e.item("INT-009", "capability", text="a second thought")
    e.reconcile("intent")
    (y,) = pending("INT-009")
    assert x.lifecycle == "retired" and (y.revision, y.base) == (2, None), "the newer text replaces the open edit"
    e.decide(e.decision("reject", ["INT-009"], redirect=["INT-001"], reason="not ours"))
    e.reconcile("intent")
    assert not pending("INT-009") and "INT-009" not in e.files, "a rejected edit leaves the file as it was"
    e.files["INT-002"] = None                         # the human deletes the section
    e.reconcile("intent")
    gone = e.ns["revision_view"](e.edit("INT-002"))
    assert gone.removed and gone.text == "capability INT-002" and e.ns["state"](e.edit("INT-002")).base == 1
    e.files["INT-002"] = e.item("INT-002", "capability")    # and writes it back as it was
    e.reconcile("intent")
    assert not pending("INT-002"), "the open removal is retired and nothing takes its place"
    e.files["INT-001"] = e.item("INT-001", "capability")    # a file that says what is current
    e.reconcile("intent")
    assert not pending("INT-001")
    t = e.change("INT-001", "a sharper capability")
    assert "INT-001" not in e.files and e.ns["current"]("INT-001").revision == t.revision == 2
    e.generate("agent", "intent", [rev(e, "INT-003")],
               [e.item("INT-003", "constraint", [], "a tighter limit", constraint_type="limit")], reason="tightened")
    e.files["INT-003"] = e.item("INT-003", "constraint", [], "a looser limit", constraint_type="limit")
    e.reconcile("intent")
    assert len(pending("INT-003")) == 2, "an agent's proposal is no edit of the human's: both wait"


def case_a_deleted_file_leaves_the_accepted_code(e):
    "Harness, of `overlay`: a deletion takes the file out of the accepted code, with the assertions it held."
    lib, util = "src/a/lib.rs", "src/a/util.rs"
    e.submit({lib: "h1", util: "h1"}, tests=verifies(lib, "PRD-001"), asserts={util: [(3, "PRD-001")]})
    assert [(z.path, z.target) for z in e.code.links] == [(util, "PRD-001")]
    e.submit({util: None})
    assert [v.ref for v in e.code.artifacts] == [lib, "src/a/tests/lib.rs"] and e.code.links == []


def case_rounds_end_with_agreement_or_an_alternative(e):
    "A dispute is raised when the rounds end without agreement, and a reviewer's alternative asks for a repair."
    u, x = derived_scenario(e, ["INT-001"])
    t, other = u.outputs[0], rev(e, "INT-002")
    dissent(e, t)
    c, q = e.attend(t, e.reply(t, False, note="still too broad"), e.reply(t, note="fine now"))
    assert "dispute" not in q and (x.rounds, c.rounds, len(c.reviews)) == (0, 2, 2), "the second round agreed"
    dissent(e, other)
    c, q = e.attend(other, "alternative")
    y = e.ns["state"](other)
    assert sorted(q) == ["dispute"] and (y.rounds, c.rounds) == (1, 1)
    assert [(r.kind, r.detail) for r in c.requests] == [("repair", "reviewed alternative")]
    assert e.sent == c.requests, "a request is sent as it is made"


def case_an_entry_is_read_as_last_put(e):
    "Harness: an attention entry is read as the pass last put it, with every reason it has gathered."
    t = _stale(e)
    _, q = e.attend(t)
    assert sorted(q) == ["approval"] and e.ns["entry"](q["approval"]).reasons == ["direct decision"]
    e.change("INT-001", "gone", removed=True)         # its parent is removed: the graph check now names it
    c, again = e.attend(t)
    assert again == q and len(e.ns["entry"](q["approval"]).reasons) == 2
    assert [v.id for v in e.ns["entries"]()] == [q["approval"]] and len(c.attention) == 1


def case_first_decision_may_be_a_ruling(e):
    "A ruling counts wherever it stands among the decisions, the first of a project included."
    o = bare(e)
    u, _ = o.generate("import", None, [], [o.item("INT-004", "capability")], reason="scan",
                      evidence=evidence(o, "INT-004"), summary=scan(o, 1))
    t = u.outputs[0]
    dissent(o, t)
    _, q = o.attend(t)
    assert sorted(q) == ["dispute", "proposal"]
    d = o.decide(o.decision("accept", entry=q["dispute"], reason="it is ours"))
    assert o.ns["history"]("decisions") == [d] and d.cites
    assert not o.ns["unresolved"](o.ns["latest_review"](o.ns["state"](t)), "dispute")
    assert refused(o, "round", "intent", [t])






# D50. The added pass cases bind the same blocks in a separate namespace with
# the three evaluation collectors and the implementation's own reconcile_pass.
def full_pass(e, changed=(), decisions=(), replies=()):
    ns = dict(e.ns)
    for block in _compiled(e.source):
        exec(block, ns)
    for name in ("structural", "realization", "submission_findings"):
        ns[name] = e.ns[name]
    ns["reconcile"](set(changed), None, None, list(replies), [], list(decisions))
    return e.log[-1]


def case_a_change_of_meaning_leaves_the_other_tests_of_the_submission(e):
    """1, for the evidence rule. Two requirements have a test each in one accepted submission. One changes its meaning:
    its test is no evidence any more, and the other requirement stays `ok` and owes nothing."""
    ns, a, b = e.ns, "src/a/lib.rs", "src/b/lib.rs"
    e.submit({a: "1", b: "1"}, tests={**verifies(a, "PRD-001"), **verifies(b, "PRD-002", id="two")})
    e.review(rev(e, "PRD-001"))
    x = ns["current"]("PRD-001")
    assert ns["status"](x, ns["findings_about"](x)) == "ok" and _evidence(e, "PRD-002") == ["two"]
    e.change("PRD-002", "The system shall export names.")
    full_pass(e, ["PRD-001", "PRD-002"])
    assert ns["status"](x, ns["findings_about"](x)) == "ok" and _evidence(e, "PRD-002") == []
    asked = {q.subjects[0].ref for q in ns["outstanding"]() if q.kind == "evidence"}
    assert "PRD-002" in asked and "PRD-001" not in asked


def case_unseen_identity(e):
    "2. A derivation cannot adopt an unseen live ID, and import cannot reuse a reserved one."
    req = e.item("PRD-002", "functional_requirement", ["INT-001"], "The system shall erase contacts.")
    root = rev(e, "INT-001")
    u, p = e.generate("derive", "prd", [root], [req])
    assert unread(e, u, p, req.id) and u.outcome == "failed"
    e.change(req.id, "gone", removed=True)
    u, _ = e.generate("import", None, [root], [req], reason="scan", evidence=evidence(e, req.id), summary=scan(e, 1))
    assert u.outcome == "failed"


def case_deep_handoff(e):
    "4. Handoffs reach components through product, story map and UX."
    for root in ("INT-001", "USM-002"):
        assert handoff(e, root).outcome == "ok"
        h = e.work[-1]
        assert "SYS-004" in ids(h.pack.targets) and "src/b" in h.write_scope
        assert e.ns["slice_current"](h, e.ns["live_graph"](), e.code)


def case_relation_ends(e):
    "5. Both old and new dependency targets are evaluated."
    e.add("SYS-005", "external_system", ["PRD-002"])
    e.files["SYS-002"] = e.item("SYS-002", "component", ["SYS-001", "PRD-001"],
                                owns=["src/a"], depends_on=["SYS-005"])
    c = full_pass(e, decisions=[e.decision("accept", ["SYS-002"])])
    assert {"SYS-004", "SYS-005"} <= set(ids(c.requirements))


def case_derive_refresh(e):
    "7. A stale derivation request is renewed while its children are due."
    x = e.ns["current"]("INT-001")
    e.ns["need"](e.line(), x, "derive", "prd")
    e.change("PRD-001", "The system shall store addresses.")
    assert not e.ns["outstanding"]()
    c, _ = e.attend(rev(e, x.id))
    assert any(q.kind == "derive" and q.detail == "prd" and q.id != "REQ-001" for q in c.requests)


def case_external_signature(e):
    """8, for the story delivery: a declaration in write scope can realize a live item beyond the slice that the pack
    shows. The submission does not rest on that item, and no later change of it makes the handoff stale. A
    declaration that realizes an item the handoff did not show is sent back for a refreshed one."""
    e.add("UX-002", "screen", ["USM-002"])
    path, sig = "src/b/lib.rs", e.ns["sig"]
    draw = sig("b::draw", path, "pub fn draw()", ["UX-002"])
    e.submit({path: "1"}, declared=[draw], tests=verifies(path, "PRD-001"))
    h = _hand(e, "SYS-004")
    assert "UX-002" in ids(h.pack.near) and "UX-002" not in ids(h.slice.requirements)
    s = e.submit({path: "2"}, declared=[draw], under=h)
    assert "UX-002" not in ids(s.basis.requirements)
    h = _hand(e, "SYS-004")
    e.change("UX-002", "A changed screen")
    e.submit({path: "3"}, declared=[draw], under=h)
    e.add("USM-004", "story", ["USM-001"])
    e.add("UX-003", "screen", ["USM-004"])
    h = _hand(e, "SYS-004")
    assert "UX-003" not in ids(h.pack.near + h.pack.common + h.pack.targets + h.slice.requirements)
    e.submit({path: "4"}, declared=[draw, sig("b::list", path, "pub fn list()", ["UX-003"])], under=h, expect="reject")
    assert _refused(e) == ["refresh"]


def case_one_comparison_holds_the_write_scope(e):
    """D53, cut 11: a handoff's write scope is held against each path whose file, authorship, declarations or
    tests differ from the accepted ones, and against no path that is listed again as it stands."""
    sig, at = e.ns["sig"], "src/a/tests/lib.rs"
    a, b = "src/a/lib.rs", "src/b/lib.rs"
    fa, fb = sig("a::f", a, "pub fn f()", ["SYS-003"]), sig("b::g", b, "pub fn g()", ["UX-001"])
    e.submit({a: "1", b: "1"}, declared=[fa, fb], tests=verifies(b, "PRD-001"))

    def outside(expect="reject", **kw):
        handoff(e, "SYS-004")
        assert e.work[-1].write_scope == ["src/b"]
        s = e.submit(under=e.work[-1], expect=expect, **kw)
        found = [f for f in e.log[-1].checks[-1].findings if f.check == "graph" and f.detail[0] == "write scope"]
        assert all([(u.type, u.ref) for u in f.subjects] == [("submission", s.work_id)] for f in found)
        return [f.detail[1] for f in found]
    e.submit({a: "1", b: "2"}, declared=[fb]), "code listed as it stands keeps its component's declarations"
    assert outside("accept", files={a: "1", b: "3"}, declared=[fa, fb]) == [], "a file and a declaration listed as they stand"
    e.submit({}, tests={at: [("t2", [a], ["ears:PRD-001"])]})
    kept = next(v.rev for v in e.code.artifacts if v.ref == at)
    assert outside(files={a: "2", b: "4", "src/a/new.rs": "1"}) == [a, "src/a/new.rs"], "a changed file and a new one"
    assert outside(files={a: "1", b: "4"}, by=("other", "gpt")) == [a], "another author of the same bytes"
    assert outside(files={a: None, b: "4"}, declared=[fb]) == [a], "a removed file"
    told = outside(files={b: "4", at: kept}, tests={at: [("t2", [a], ["ears:PRD-001"]), ("t3", [a], ["ears:PRD-001"])]})
    assert told == [at], "a test added to a file that keeps its bytes"
    again = sig("a::f", a, "pub fn f()", ["PRD-001"])
    assert outside(files={b: "4"}, declared=[again, fb]) == [a], "a link alone"
    assert e.submit({"lib/z.rs": None}).verdict == "accept", "a row that removes no accepted file changes nothing"


def case_impact_follows_the_changed_paths(e):
    """D53, cut 11, of `impact`: the owners of each changed path and of each listed test's file, the targets of
    the links there before and after, and the requirements and exercised owners of each test that stands
    there or exercises a changed path. A plan and an untouched test add nothing."""
    ns = e.ns
    art, test, sig, snap = ns["artifact"], ns["test"], ns["sig"], ns["code_snapshot"]
    own = {"SYS-10" + k: "src/" + k for k in "abcdefgi"} | {"SYS-11g": "src/g/in", "SYS-11i": "src/i/in"}
    g = {k: e.item(k, "component", owns=[p]) for k, p in own.items()}

    def code(p, rev="1", role="code"):
        return art(p, rev, role, "astra", "gpt")
    def held(*rows):
        return [art(p, "1", "test" if "/tests/" in p else "code", "astra", "gpt") for p in rows]
    t1 = test("t1", "src/c/tests/x.rs", ["src/a/lib.rs"], ["ears:PRD-101"])
    t2 = test("t2", "src/d/tests/y.rs", ["src/e/lib.rs", "src/g/in/lib.rs"], ["ears:PRD-102"])
    t3 = test("t3", "src/f/tests/z.rs", ["src/f/lib.rs"], ["ears:PRD-103"])
    t5 = test("t5", "src/b/tests/w.rs", ["src/b/lib.rs"], ["ears:PRD-105"])
    rest = held("src/c/tests/x.rs", "src/d/tests/y.rs", "src/f/tests/z.rs", "src/b/tests/w.rs", "src/e/lib.rs",
                "src/g/in/lib.rs", "src/f/lib.rs", "src/b/lib.rs")
    a = snap([code("src/a/lib.rs"), code("src/i/in/lib.rs")] + rest, [t1, t2, t3, t5], [], [])
    b = snap([code("src/a/lib.rs", "2"), code("src/i/in/lib.rs", "2")] + rest, [t1, t2, t3, t5], [], [])
    s = ns["submission"]("0.4.0", "w", True, None, [], [], b.artifacts, None, [t2, t5])
    assert ns["changed"](a, b) == {"src/a/lib.rs", "src/i/in/lib.rs"}
    assert ns["impact"](s, a, b, g) == {
        "SYS-10a", "SYS-10i", "SYS-11i",                # the owners of the changed paths, each of them
        "SYS-10d", "SYS-10b",                           # the owners of the listed tests' files
        "PRD-101",                                      # a test elsewhere that exercises a changed path
        "PRD-102", "SYS-10e", "SYS-10g", "SYS-11g",     # a listed test: its requirement, the owners of what it exercises
        "PRD-105"}, "and nothing of `t3`, which stands and exercises elsewhere"
    link = ns["link"]
    was = snap([code("src/a/lib.rs"), code("src/b/plan.md", "1", "plan")], [],
               [sig("a::f", "src/a/lib.rs", "pub fn f()", ["UX-101"])], [link("assertion", "src/a/lib.rs", 3, "USM-101", [])])
    now = snap([code("src/a/lib.rs", "2"), code("src/b/plan.md", "2", "plan")], [],
               [sig("a::f", "src/a/lib.rs", "pub fn f()", ["UX-102"])], [link("assertion", "src/a/lib.rs", 3, "USM-102", [])])
    s = ns["submission"]("0.4.0", "w", True, None, [], [], now.artifacts, now.declared, [])
    assert ns["impact"](s, was, now, g) == {"SYS-10a", "UX-101", "USM-101", "UX-102", "USM-102"}, \
        "what the changed file realized and asserted before, what it does now, and nothing for the plan"


def case_a_declaration_names_submitted_bound_code(e):
    "D53, cut 11: a declaration stands only in a code file of the binding that the submission lists."
    sig, a = e.ns["sig"], "src/a/lib.rs"

    def refused(path, **files):
        d = sig("a::f", path, "pub fn f()", ["SYS-003"])
        e.submit(files, declared=[d], expect="reject")
        return [[(u.type, u.ref) for u in f.subjects] for f in e.log[-1].checks[-1].findings
                if (f.check, f.detail) == ("signatures", "declaration scope")]
    here = [[("signature", "a::f")]]
    assert refused(a, **{"src/a/other.rs": "1"}) == here, "a file the submission does not list"
    assert refused("src/a/tests/lib.rs", **{"src/a/tests/lib.rs": "1"}) == here, "a test file"
    assert refused("src/a/notes.txt", **{"src/a/notes.txt": "1"}) == here, "a file outside the binding"
    e.submit({a: "1"}, declared=[sig("a::f", a, "pub fn f()", ["SYS-003"])], tests=verifies(a, "PRD-001"))


def case_plan_scope(e):
    "9. A delegated plan must stay within its governing scope."
    handoff(e, "SYS-004")
    h = e.work[-1]
    e.submit({"plan.md": "p"}, plan={"plan.md": ["Deliver PRD-002"]}, work=h.work_id,
             hotfix=False, input_revisions=h.slice.requirements, expect="reject")
    assert any(f.detail == "refresh" for f in e.log[-1].checks[0].findings)


def case_runner_drift(e):
    "3, 10, 36 and D53, cut 18. A runner for a path applies to a declaration-only edit under it. A failure persists."
    o = Engine(e.source)
    e.others.append(o)
    ns = o.ns
    ns["config"] = type(ns["config"])("0.4.0", runners=[ns["runner"]("lint", "lint", "src"),
                                                       ns["runner"]("unit", "tests", "workspace")])
    o.start()
    o.write(o.item("INT-001", "capability"),
            o.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall work.",
                   untestable_reason="manual"),
            o.item("SYS-001", "container", ["PRD-001"], container_layer="application"),
            o.item("SYS-002", "component", ["SYS-001", "PRD-001"], owns=["src"]),
            o.item("SYS-003", "interface", ["SYS-002"]), o.item("SYS-004", "interface", ["SYS-002"]))
    path = "src/lib.rs"
    sig = ns["sig"]("a::run", path, "pub fn run()", ["SYS-003"])
    old = o.submit({path: "a"}, declared=[sig])
    new = ns["sig"]("a::run", path, "pub fn run()", ["SYS-004"])
    s = o.submit({path: "a"}, declared=[new])
    assert {r.runner for r in s.runner_outcomes} == {"unit","lint"}
    handoff(o,"SYS-002")
    h = o.work[-1]
    w = ns["submission"]("0.4.0", h.work_id, False, input_revisions=h.slice.requirements,
                         artifacts=old.artifacts)
    outcomes = [ns["runner_outcome"](k, v, ns["inputs_digest"](w)) for k,v in (("lint","fail"), ("unit","pass"))]
    o.submit({path: "a"}, declared=[new], work=h.work_id, hotfix=False, input_revisions=h.slice.requirements,
             runner_outcomes=outcomes, expect="reject")
    assert [f.detail for f in o.log[-1].checks[0].findings] == ["runner failed"]
    assert ns["status"](ns["current"]("SYS-002"), []) == "drift"
    assert ns["status"](ns["current"]("PRD-001"), []) != "drift"


def case_a_runner_covers_a_path(e):
    "D53, cuts 18 and 11: a runner is in scope where a submission lists a path under its scope, changed or relied on."
    o = Engine(e.source)
    e.others.append(o)
    ns = o.ns
    ns["config"] = type(ns["config"])("0.4.0", runners=[ns["runner"]("lint", "lint", "src/a"),
                                                       ns["runner"]("unit", "tests", "workspace")])
    o.start()

    def lint(*files):
        rows = [ns["artifact"](p, "1", "code", "astra", "gpt") for p in files]
        s = ns["submission"]("0.4.0", "w", True, None, [], [], rows, None, [])
        scoped = [r.id for r in ns["runners"](s)]
        assert "unit" in scoped, "the workspace runner is always in scope"
        return "lint" in scoped
    a, b = "src/a/lib.rs", "src/b/lib.rs"
    assert lint(a) and not lint(b) and lint("lib/x.rs", "src/a/y.rs") and not lint("src/ab/lib.rs") and not lint()
    assert lint(b, "src/a/tests/t.rs") and lint("src/a/y.rs", b), "any listed path, wherever it stands in the list"
    covers, part, wide = ns["covers"], ns["runner"]("part", "lint", "src/a/core"), ns["runner"]("all", "lint", "workspace")
    assert covers(part, ["src/b", "src/a"]) and not covers(part, ["src/b"]), "a component that owns the path above it"
    assert covers(ns["config"].runners[0], ["src/a/core"]) and covers(wide, [])


def case_negative_condition(e):
    "12. A negative tag needs the clause it names."
    path = "src/a/lib.rs"
    e.submit({path: "a"}, tests=verifies(path, "PRD-001", negative=["PRD-001"]), expect="reject")
    assert any(f.detail == "tags" for f in e.log[-1].checks[0].findings)


def case_retry_surface(e):
    """13 and D53, cut 10. A waiting attempt is completed by a supplement, which carries observations and no
    work: the new attempt is the same work, evaluated again. A second submission under the work ID is refused."""
    ns, path = e.ns, "src/a/lib.rs"
    sig = ns["sig"]("a::run", path, "pub fn run()", ["SYS-003"])
    first = e.submit({path: "1"}, declared=[sig], tests=verifies(path, "PRD-001"), work="w1", ci_evidence=None, expect=None)
    q, = e.log[-1].requests
    assert (q.kind, [f.detail for f in q.detail]) == ("evidence", ["build"])
    s = e.supply("w1", ci_evidence=True)
    assert s is not first and s.follows == first.change_id and first.follows is None
    assert (s.declared, s.tests, s.artifacts, s.input_revisions, s.hotfix) == (
        first.declared, first.tests, first.artifacts, first.input_revisions, first.hotfix), "the work, as it was"
    assert (s.runs, s.runner_outcomes) == (first.runs, first.runner_outcomes), "observations it does not give stay"
    assert [a.id for a in e.log[-1].answers] == [q.id] and e.code.declared == [sig]
    for attempt, state in (("accept", "accepted"), ("reject", "refused")):
        try:
            e.supply("w1", ci_evidence=True, answers=[q.id])
            raise AssertionError(f"an attempt that is {state} takes a supplement")
        except Abort:
            pass
        if attempt == "accept":
            e.submit({path: "2"}, declared=[sig], work="w1", expect="reject")
            assert [f.detail for f in e.log[-1].checks[0].findings] == ["work identity"], "a work ID is used once"
    try:
        e.supply("w9", ci_evidence=True)
        raise AssertionError("a supplement to no attempt is taken")
    except Abort:
        pass


def case_a_submission_cannot_pose_as_a_supplement(e):
    "D53, cut 10: the engine alone says which attempt a submission follows."
    path = "src/a/lib.rs"
    first = e.submit({path: "1"}, tests=verifies(path, "PRD-001"), work="w1", ci_evidence=None, expect=None)
    q, = e.log[-1].requests
    s = e.submit({path: "2"}, tests=verifies(path, "PRD-001"), work="w1", answers=[q.id], follows=first.change_id,
                 expect="reject")
    assert [f.detail for f in e.log[-1].checks[0].findings] == ["work identity"]
    assert s.follows is None and not e.log[-1].answers


def case_a_supplement_names_its_request(e):
    "D53, cut 10: a supplement that leaves out the evidence request of its attempt is refused as another work."
    path = "src/a/lib.rs"
    e.submit({path: "1"}, tests=verifies(path, "PRD-001"), work="w1", ci_evidence=None, expect=None)
    q, = e.log[-1].requests
    more = "src/a/more.rs"
    e.submit({more: "1"}, tests=verifies(more, "PRD-001", id="t2"), work="w2", ci_evidence=None, expect=None)
    other, = e.log[-1].requests
    e.supply("w1", "reject", answers=[other.id], ci_evidence=True)
    assert [f.detail for f in e.log[-1].checks[0].findings] == ["work identity"] and not e.log[-1].answers
    assert q not in e.ns["outstanding"]() and other in e.ns["outstanding"](), "the refused attempt is now the latest"
    e.supply("w2", ci_evidence=True)


def case_a_supplement_replaces_what_it_gives(e):
    "D53, cut 10: runs, runner outcomes and the build observation of a supplement each replace the attempt's."
    ns, path = e.ns, "src/a/lib.rs"
    first = e.submit({path: "1"}, tests=verifies(path, "PRD-001"), work="w1", runs=None, runner_outcomes=[],
                     ci_evidence=None, expect=None)
    digest = ns["inputs_digest"](first)
    assert sorted(str(f.detail) for f in e.log[-1].checks[0].findings) == ["build", "runner", "runs"]
    s = e.supply("w1", None, runs=[ns["run_outcome"]("t1", "pass", "unit", digest)])
    assert sorted(str(f.detail) for f in e.log[-1].checks[0].findings) == ["build", "runner"] and s.ci_evidence is None
    s = e.supply("w1", None, runner_outcomes=[ns["runner_outcome"]("unit", "pass", digest)])
    assert [str(f.detail) for f in e.log[-1].checks[0].findings] == ["build"] and len(s.runs) == 1
    s = e.supply("w1", "reject", runs=[], ci_evidence=True)
    assert [str(f.detail) for f in e.log[-1].checks[0].findings] == ["invalid_evidence"], "a test is left without its run"
    assert s.runs == [] and s.ci_evidence is True and len(s.runner_outcomes) == 1, "an empty array is given, an absent one is not"


def case_response_validation(e):
    "14, 29. A draft receives its exact obligation. A blocked child leaves that obligation open."
    ns = e.ns
    x = ns["current"]("INT-001")
    ns["need"](e.line(), x, "derive", "prd")
    q, = ns["outstanding"]()
    child = e.item("PRD-001", "functional_requirement", [x.id], "No EARS here.")
    e.drafts.append(e.result([child]))
    u = ns["generate"]("derive", "prd", [rev(e, x.id)], [q.id])
    assert e.goals == [q] and e.goals[0].detail == "prd"
    assert u.outcome == "ok" and ns["guards"](ns["state"](u.outputs[0]))
    assert e.log[-1].answers == [] and q in ns["outstanding"]()


def case_repaired_by_deletion(e):
    "15. Deletion of the linked code answers the repair named by a ruling."
    lib, bad = "src/a/lib.rs", "src/a/bad.rs"
    e.submit({lib: "1", bad: "1"}, tests=verifies(lib, "PRD-001"), asserts={bad: [(3, "PRD-001")]})
    first = rev(e, "INT-002")
    dissent(e, first)
    _, entries = e.attend(first)
    e.decide(e.decision("accept", entry=entries["dispute"], reason="D53, cut 9: a ruling on another dissent comes first"))
    t = rev(e, "PRD-001")
    dissent(e, t)
    _, entries = e.attend(t)
    e.decide(e.decision("accept", entry=entries["dispute"], redirect=[t.id]))
    c, _ = e.attend(t)
    q, = [q for q in c.requests if q.kind == "code"]
    e.submit({"src/b/x.rs": "1"}, answers=[q.id])
    assert e.log[-1].answers == [] and q in e.ns["outstanding"](), "work on another path leaves the repair owed"
    e.submit({bad: None}, answers=[q.id])
    assert [a.id for a in e.log[-1].answers] == [q.id]
    c, _ = e.attend(t)
    assert not [k for k in c.requests if k.kind == "code"], "D53, cut 9: the ruling stands, and its answered repair is owed no more"


def case_an_invalid_record_waits_for_a_human(e):
    "6, 31 and D53, cut 15. An invalid decision record goes to a human, and a superseding record corrects it."
    def found(c):
        return [f.subjects[0].ref for k in c.checks for f in k.findings if f.detail == "record"]
    e.record("PDR-001", ["PRD-999"], "about an item that never existed")
    c = full_pass(e)
    assert found(c) == ["PDR-001"] and {q.kind for q in c.requests} == {"reading"}, "no agent is asked for a repair"
    assert e.ns["recommend_next"]([]) == "query attention", "a human is"
    e.record("PDR-002", ["PRD-001"], "the corrected record", supersedes=["PDR-001"])
    _take(e, _reading(e))
    assert not found(full_pass(e)) and e.ns["recommend_next"]([]) is None, "superseded, it breaks no rule"
    e.record("PDR-003", ["PRD-001"], "a record that replaces one never written", supersedes=["PDR-009"])
    assert found(full_pass(e)) == ["PDR-003"]
    e.record("PDR-004", ["PRD-001"], "and its successor", supersedes=["PDR-003"])
    assert not found(full_pass(e)), "whatever rule it broke"


def case_record_tiers(e):
    "16. Both record prefixes are checked against their subjects."
    for prefix, target in (("PDR", "SYS-002"), ("ADR", "INT-001")):
        o = project(e.source)
        o.record(prefix + "-001", [target], "scope")
        assert any(f.detail == "record" for f in o.ns["structural"](o.ns["live_graph"](), o.code))
        try:
            lawful(o)
        except AssertionError as err:
            assert "the graph check finds record" in str(err)
        else:
            raise AssertionError("invalid record stood")


def case_inventory(e):
    "17. Load detects a missing revision that never became current."
    o = bare(e)
    o.files["INT-001"] = o.item("INT-001", "capability")
    c = full_pass(o)
    assert c.requirements[0].lifecycle == "pending"
    try:
        o.ns["load"](o.ns["store"]("0.4.0", []))
    except Abort:
        return
    raise AssertionError("missing pending item")


def case_upward_source(e):
    "19. An upward proposal needs a source."
    assert refused(e, "upward", "prd", [])


def case_restoration(e):
    "20 and D53, cut 13. An unsubmitted change is read from the files: no entry is stored, and restoring the path ends it."
    e.differences = [("SYS-002", ["src/a/x"])]
    c = full_pass(e)
    assert not c.attention and not e.ns["entries"](), "the pass stores no entry for it"
    assert e.ns["recommend_next"]([]) == "query attention", "and the next step is to look"
    e.differences = []
    _take(e, _reading(e))
    assert e.ns["recommend_next"]([]) is None


def case_equal_reports_on_different_items_stand_apart(e):
    """I9 `raise_entry`: a report with no item of its own is matched by its references and its reason. The same words
    about another item are another entry, the same words about the same item are not, and each has an I2 ID."""
    ns = e.ns
    use_pass(e)
    for k in ("SYS-002", "SYS-004", "SYS-002"):
        ns["reconcile"](set(), None, None, [], [ns["problem_report"]("cannot build it", [k])], [])
    assert [q.refs for q in ns["entries"]()] == [["SYS-002"], ["SYS-004"]]
    assert all(q.id.startswith("ATT-") for q in ns["entries"]())


def case_a_problem_report_waits_for_its_decision(e):
    "D53, cut 13: a problem report is the one kind of report entry. It stays open until a human decides it."
    ns = e.ns
    stuck = ns["problem_report"]("cannot parse the export format", ["SYS-002"])

    def file(*reports):
        ns["reconcile"](set(), None, None, [], list(reports), [])
        return [(q.id, q.type, q.targets, q.refs, q.reasons) for q in e.log[-1].attention]
    first = file(stuck)
    assert [row[1:] for row in first] == [("report", [], ["SYS-002"], ["cannot parse the export format"])]
    assert file(stuck) == first, "the same report again is the same entry"
    assert len(file(ns["problem_report"]("another problem", ["SYS-002"]))) == 1 and len(ns["entries"]()) == 2
    q = ns["entry"](first[0][0])
    assert ns["entry_open"](q) and ns["recommend_next"]([]) == "query attention"
    e.decide(e.decision("defer", entry=q.id, reason="later"))
    assert ns["entry_open"](q), "a deferral keeps it open"
    e.decide(e.decision("accept", entry=q.id, reason="read"))
    assert not ns["entry_open"](q) and file(stuck)[0][0] != q.id, "decided, it is closed, and a new report is a new entry"


def case_import_bindings(e):
    "23, 27, 40. Import retains scope and records just the applicable design binders."
    for k,layer in (("PRD-003","application"), ("PRD-004","domain")):
        e.add(k, "product_constraint", ["INT-003"], "The system shall keep logs.", container_layer=layer)
    e.add("SYS-005", "system_requirement", ["PRD-001"], "The system shall keep history.")
    i = e.item("SYS-006", "container", ["DOM-001"], container_layer="application")
    u, _ = e.generate("import", None, [], [i], reason="scan", summary=scan(e,1), evidence=evidence(e,i.id))
    assert {"PRD-003","SYS-005"} <= set(ids(u.inputs.requirements)) and "PRD-004" not in ids(u.inputs.requirements)
    e.generate("import", None, [], [], summary=scan(e,0))
    v = e.log[-1].checks[0]
    assert (v.kind, v.target, v.scope) == ("import", None, ["src"])


def case_import_evidence_only(e):
    "28. Only imports attach import evidence."
    i = e.item("INT-004", "scenario", ["INT-001"])
    u, _ = e.generate("derive", "intent", [rev(e,"INT-001")], [i], evidence=evidence(e,i.id))
    assert e.ns["state"](u.outputs[0]).imported is None


def case_alternative_expires(e):
    "32. A later agreement ends an alternative request."
    t = rev(e, "INT-001")
    dissent(e,t)
    c, _ = e.attend(t,"alternative")
    assert c.requests[0] in e.ns["outstanding"]()
    e.review(t)
    assert c.requests[0] not in e.ns["outstanding"]()
    t = rev(e, "INT-002")
    dissent(e, t)
    c, q = e.attend(t, "alternative")
    assert c.requests[0] in e.ns["outstanding"]()
    e.decide(e.decision("accept", entry=q["dispute"], reason="the scope is right"))
    assert c.requests[0] not in e.ns["outstanding"](), "D53, cut 9: nor does it outlive a human's ruling on the dissent"


def case_staged_review(e):
    "33. A review responds to a live request with its own staged locator."
    t = rev(e, "INT-001")
    c, _ = e.attend(t)
    q, = [q for q in c.requests if q.kind == "review"]
    e.ns["reconcile"](set(), "intent", None, [(e.reply(t), [q.id])], [], [])
    c = e.log[-1]
    assert [(a.id,a.result) for a in c.answers] == [(q.id, c.id + "/reviews/0")]


def case_redirect_resurfaces(e):
    "34. The redirect alone brings the deferred entry into a pass."
    t = derived_scenario(e, ["INT-001"])[0].outputs[0]
    c = full_pass(e, decisions=[e.decision("defer", [t], redirect=["INT-002"])])
    assert [(q.type, q.targets) for q in c.attention] == [("approval", [t])], "the pass that defers opens its entry"
    c = full_pass(e, ["INT-002"])
    assert t.id not in ids(c.requirements)
    assert [(q.type, q.targets) for q in c.attention] == [("approval", [t])]


def case_author_is_impact(e):
    "35. Changing authorship alone changes the path and its impact."
    p = "src/a/lib.rs"
    e.submit({p: "h"}, tests=verifies(p, "PRD-001"))
    a = e.code
    s = e.submit({p: "h"}, by=("other", "other"))
    assert e.ns["changed"](a, e.ns["overlay"](a, s)) == {p}


def case_build_manifest(e):
    "37. A manifest edit with retained bound code requires build observations."
    o = bare(e, e.item("INT-001","capability"),
             e.item("PRD-001","functional_requirement",["INT-001"],"The system shall work.",untestable_reason="manual"),
             e.item("SYS-001","container",["PRD-001"],container_layer="application"),
             e.item("SYS-002","component",["SYS-001","PRD-001"],owns=["src"]))
    o.submit({"src/lib.rs":"1"})
    o.submit({"src/Cargo.toml":"2"}, expect=None)
    assert [f.detail for f in o.log[-1].checks[0].findings] == ["build"]
    o.submit({"src/Cargo.toml":"2"}, ci_evidence=True)
    o.submit({"src/notes.txt":"1"}), "an accepted manifest that stays as it is asks for nothing"


def case_import_reconsidered(e):
    "38. Resolving an unrelated earlier tier releases the held import in this pass."
    i = e.item("INT-004", "capability")
    j = e.item("SYS-005", "container", ["DOM-001"], container_layer="application")
    _, (a, b) = imported(e, [], [i, j])
    e.review(b)
    e.decide(e.decision("accept",[b]))
    assert not e.ns["approved"](e.ns["state"](b))
    c = full_pass(e, decisions=[e.decision("reject",[a],redirect=[a.id])])
    assert c.promoted == [b]


def case_stale_confirmation(e):
    "39. An obsolete review cannot establish a permanent editorial join."
    one, two, x = wording_alone(e)
    e.review(two)
    e.record("PDR-001", [one.id], "now a different criterion")
    e.decide(e.decision("accept", [two]))
    assert not e.ns["approved"](x) and e.ns["latest_review"](x) is None, "its review is obsolete, so it waits for another"
    e.review(two, True, False)
    assert e.ns["approved"](x)
    e.ns["promote"](x, e.line())
    e.seal(e.log[-1])
    assert not e.ns["equivalent"](one,two), "the review that counted found another meaning"


def case_slice_consumer(e):
    "42. A changed system descendant brings an otherwise unrelated pending epic back into scope."
    e.add("USM-005", "epic", ["PRD-001"])
    root = e.change("PRD-001", "The system shall store contacts and notes.")
    i = e.item("USM-005", "epic", ["PRD-001"], "a rewritten epic")
    u,_ = e.generate("derive","usm",[root],[i])
    x = e.ns["state"](u.outputs[0])
    assert e.ns["cascade"](x) and "SYS-004" not in ids(x.sources.requirements)
    e.record("ADR-001", ["SYS-004"], "decision about the descendant")
    c = full_pass(e)
    assert x.id in ids(c.requirements) and any(q.type == "approval" and q.targets == u.outputs for q in c.attention)


def case_departure_reason(e):
    "47 and D53, cut 17. A departure names the accepted record about its item that explains it."
    e.add("INT-004","constraint",constraint_type="default")
    i = e.item("PRD-003","functional_requirement",["INT-001"],"The system shall work.",departs_from={"INT-004": "PDR-002"})
    u,_ = e.generate("derive","prd",[rev(e,"INT-001")],[i])
    x = e.ns["state"](u.outputs[0])
    waits = lambda: [f.detail for f in e.ns["guards"](x)] == [("departure record", "INT-004")]
    assert waits(), "no record yet"
    e.record("PDR-001",[x.id],"a reason about the item, and not the record the departure names")
    assert waits(), "another record about the item explains nothing"
    e.record("PDR-002",[x.id],"the reason for the departure")
    assert not e.ns["guards"](x)
    e.record("PDR-004",["PRD-001"],"a reason about another requirement")
    j = e.item("PRD-004","functional_requirement",["INT-001"],"The system shall rest.",
               departs_from={"INT-004": "PDR-004", "INT-003": "PDR-004"})
    u,_ = e.generate("derive","prd",[rev(e,"INT-001")],[j])
    found = [f.detail for f in e.ns["guards"](e.ns["state"](u.outputs[0]))]
    assert found == [("departure record", "INT-004"), ("departure", "INT-003"), ("departure record", "INT-003")], \
        "a record about another item explains nothing, and a limit is no default"
    e.record("PDR-003",[x.id],"a reason in its place",supersedes=["PDR-002"])
    assert waits(), "a superseded record explains nothing until the item names its successor"



def case_missing_attribution(e):
    "52 and D53, cut 10. A supplement gives the unknown author names of the same work and leaves the known ones."
    ns, path = e.ns, "src/a/lib.rs"
    tests = verifies(path, "PRD-001")
    at, = tests
    e.submit({path: "1"}, tests=tests, by=(None, "gpt"), tester=("opus", None), work="missing", expect=None)
    q, = e.log[-1].requests
    art = ns["artifact"]
    s = e.supply("missing", None, authors=[art(path, "2", "code", "astra", "gemini"), art(at, e.work[-1].artifacts[-1].rev, "code", "x", "y")])
    assert [(v.model, v.family) for v in s.artifacts] == [(None, "gpt"), ("opus", None)], "another hash or role names nothing"
    rev_at = s.artifacts[-1].rev
    s = e.supply("missing", authors=[art(at, rev_at, "test", "neon", "claude"), art(path, "1", "code", "astra", "gemini")])
    assert [(v.ref, v.model, v.family) for v in s.artifacts] == [(path, "astra", "gpt"), (at, "opus", "claude")]
    assert e.log[-1].answers and e.code.artifacts == s.artifacts


def case_justification_is_local(e):
    "49, 52, R1. The record a promotion writes is no input: a handoff outlives it. A human's record ends it."
    e.record("ADR-001", ["SYS-001"], "earlier choice")
    handoff(e, "SYS-002")
    h = e.work[-1]
    i = e.item("SYS-004","component",["SYS-001","UX-001"],"New wording.",owns=["src/b"])
    u,_ = e.generate("agent","system",[rev(e,i.id)],[i],reason="punctuation")
    assert not e.log[-1].checks
    e.promote(u.outputs[0],accept=True)
    assert e.log[-1].records == ["ADR-002"] and e.records[-1].automatic
    assert e.ns["slice_current"](h,e.ns["live_graph"](),e.code)
    e.record("ADR-003", ["SYS-004"], "a human's reason")
    assert not e.ns["slice_current"](h,e.ns["live_graph"](),e.code)

def case_admission_uses_recorded_scope(e):
    "53. A possible design binder cannot authorize a parent outside the actual slice and pack."
    e.add("SYS-008", "system_requirement", ["PRD-002"], "The system shall measure.")
    item = e.item("SYS-009", "external_system", ["PRD-002"])
    u, p = e.generate("agent", "system", [], [item], reason="measure")
    assert "PRD-002" not in ids(p.targets + p.common + p.near)
    assert u.outcome == "failed" and not u.outputs and not e.ns["pending"](item.id)
    v, _ = e.generate("agent", "system", [rev(e, "PRD-002")], [item], reason="measure")
    assert v.outcome == "ok" and "PRD-002" in ids(v.inputs.requirements)
    w, _ = e.generate("agent", "system", [rev(e, "PRD-001")], [e.item("SYS-010", "external_system", ["PRD-001"])],
                      reason="measure")
    context = lambda k: ids(e.ns["context"](e.ns["state"](k)).requirements)
    assert w.outcome == "ok" and "SYS-008" in ids(w.inputs.requirements) and "SYS-008" not in context(w.outputs[0]), (
        "D53 sweep: a system-wide requirement binds components and containers, not an external system")
    assert "SYS-008" in context(rev(e, "SYS-002"))


# The places where a case writes a state, a log row or accepted code itself: function -> why.
HAND_SET = {
    "case_lineage": "sets an author and drops the recorded sources, which no operation does, and puts both back",
    "case_fixture_check": "breaks projects of its own to show that the closing check refuses them",
    "first": "reorders the store, which holds the same revisions afterwards",
    "case_primitives_follow_i5": "empties the copy of an attention entry it was handed, to show that it is a copy",
}
_MUTATORS = {"append", "extend", "insert", "pop", "remove", "clear", "update", "sort", "reverse", "setdefault",
             "add", "discard", "popitem"}
_TABLES = {"store", "log", "work", "content", "horizon", "issued", "counter", "refusals", "folded", "records",
           "__dict__"}
_FOUND = {}


def writers(e, section):
    """The functions of `section` that write a field of an I3 record or a table of the engine:
    an assignment to it or into it, a deletion from it, or a call that changes it in place.
    What a case hands in from outside is none of these: `drafts`, `replies` and `files`."""
    shapes = ("requirement_state", "change", "code_snapshot", "config", "submission", "handoff", "generation",
              "decision", "attention_entry", "review", "reading", "request", "decision_record")
    fields = _TABLES | {f for k in shapes for f, _ in e.ns[k]._spec}

    def field(node):
        while isinstance(node, ast.Subscript):
            node = node.value
        return isinstance(node, ast.Attribute) and node.attr in fields

    def writes(node):
        if isinstance(node, (ast.Assign, ast.AugAssign, ast.AnnAssign, ast.Delete)):
            targets = node.targets if isinstance(node, (ast.Assign, ast.Delete)) else [node.target]
            flat = [t for target in targets for t in (target.elts if isinstance(target, ast.Tuple) else [target])]
            return any(field(t) for t in flat)
        if isinstance(node, ast.Call):
            f = node.func
            if isinstance(f, ast.Name):
                return f.id in ("setattr", "delattr")
            return isinstance(f, ast.Attribute) and f.attr in _MUTATORS and field(f.value)
        return False
    return sorted(fn.name for fn in ast.parse(section).body if isinstance(fn, ast.FunctionDef)
                  and any(writes(node) for node in ast.walk(fn)))


def hand_set(e):
    "The functions of this file's case section that `writers` finds."
    if "found" not in _FOUND:
        text = open(__file__, encoding="utf-8").read()
        _FOUND["found"] = writers(e, text[text.index("\ndef ids(refs):"):text.index("\n" + MARK)])
    return _FOUND["found"]


def case_no_state_is_written_by_hand(e):
    "Harness: no case writes a state, a log row or accepted code itself, apart from the places HAND_SET names."
    assert hand_set(e) == sorted(HAND_SET), sorted(set(hand_set(e)) ^ set(HAND_SET))
    for write in ("c.promoted.append(t)", "del e.store[k]", "x.origin, y = a, b", "e.log.pop()",
                  "setattr(x, name, v)", "e.store[k][1].lifecycle = v", "c.cost += 1"):       # Codex 4, G25
        assert writers(e, f"def probe(e):\n    {write}\n") == ["probe"], write
    for handed in ("e.drafts.append(d)", "e.replies[:] = rs", "e.files[k] = i", "found.append(x)"):
        assert writers(e, f"def probe(e):\n    {handed}\n") == [], handed


# ---------------------------------------------- the fourth Codex diff check

def case_ruling_resolves_the_dissent_it_cites(e):
    "Codex 4, G1: a ruling resolves the dissent it cites and leaves another dissent on the same change line open."
    r, s = e.reply(rev(e, "INT-001"), False), e.reply(rev(e, "INT-002"), False)
    e.reconcile("intent", reviews=[r, s])
    _, q = e.attend(rev(e, "INT-001"))
    e.decide(e.decision("accept", entry=q["dispute"]))
    assert not e.ns["unresolved"](r, "dispute") and e.ns["unresolved"](s, "dispute")


def case_constraint_binds_a_story_without_its_epic(e):
    "Codex 4, G2: an intent constraint binds at the story-map tier itself: a story whose epic is gone still reads it."
    state = lambda k: e.ns["state"](rev(e, k))
    e.change("USM-001", "gone", removed=True)
    dissent(e, rev(e, "USM-002"))
    assert e.ns["latest_review"](state("USM-002"))
    e.change("INT-003", "limit changed")
    assert e.ns["latest_review"](state("USM-002")) is None


def case_layer_constraint_reaches_a_component(e):
    "Codex 4, G3: a product constraint scoped to a layer binds a component through the layer of its container."
    e.add("PRD-005", "product_constraint", ["INT-003"], "The system shall run in one region.",
          container_layer="application")
    _, p = e.generate("upward", "prd", [rev(e, "SYS-002")], [], reason="check constraints")
    assert "PRD-005" in ids(p.near)


def case_boundary_and_its_containers_read_each_other(e):
    "Codex 4, G4: a boundary's review reads both containers it separates; each container's review reads the boundary."
    context = lambda k: ids(e.ns["context"](e.ns["state"](rev(e, k))).requirements)
    e.add("PRD-007", "non_functional_requirement", ["INT-003"], "The system shall encrypt contacts at rest.")
    e.add("SYS-005", "container", ["PRD-007"], container_layer="application")
    e.add("SYS-006", "trust_boundary", ["PRD-007"], separates=["SYS-005", "SYS-001"])
    assert "SYS-001" in context("SYS-006") and "SYS-005" in context("SYS-006")
    assert "SYS-006" in context("SYS-005") and "SYS-006" in context("SYS-001")


def case_review_reads_the_justification_of_a_dependency(e):
    "Codex 4, G5: a review reads the record that justifies a dependency, also where both stand at one revision number."
    e.record("ADR-001", ["SYS-004"], "a dependency", justifies=rev(e, "SYS-004"))
    assert e.ns["context"](e.ns["state"](rev(e, "SYS-002"))).records == ["ADR-001"]


def case_review_snapshot_is_in_id_order(e):
    "Codex 4, G6: the items of a review's snapshot are in ID order."
    b = e.ns["context"](e.ns["state"](rev(e, "SYS-002")))
    assert len(b.requirements) > 1 and b.requirements == sorted(b.requirements)


def case_handoff_reads_a_domain_invariant_no_governing_item_depends_on(e):
    """Codex 4, G7, for the story delivery: an invariant that a component in the slice derives from is read and is no
    criterion. It is one once an item below the governing ones depends on it."""
    e.add("DOM-002", "bounded_context", ["PRD-001"])
    e.add("DOM-003", "aggregate", ["DOM-002"])
    e.add("DOM-004", "invariant", ["DOM-003"], "The aggregate shall retain its owner.")
    e.change("SYS-004", "uses aggregate", parents=["SYS-001", "UX-001", "DOM-004"])
    h = _hand(e, "USM-002")
    assert h.criteria == [] and "DOM-004" in ids(h.slice.requirements)
    e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves, the system shall confirm it.",
          depends_on=["DOM-004"])
    h = _hand(e, "USM-002")
    assert h.criteria == ["DOM-004", "USM-003"] and "DOM-004" in ids(h.pack.near)


def case_review_shows_a_declaration_with_three_targets(e):
    "Codex 4, G8: a review pack shows a declaration that realizes its item as the middle one of three targets."
    e.add("UX-002", "screen", ["USM-002"])
    lib = "src/a/lib.rs"
    sig = e.ns["sig"]("a::run", lib, "pub fn run()", ["UX-001", "SYS-003", "UX-002"])
    e.submit({lib: "h1"}, declared=[sig], tests=verifies(lib, "PRD-001"))
    assert e.ns["review_pack"](e.ns["state"](rev(e, "SYS-003"))).signatures == [sig]


def case_round_on_a_later_revision_names_its_review(e):
    "Codex 4, G9: a round on a revision after the first names the review it answers, and an intent round gets the seed."
    t = e.change("INT-001", "changed")
    k = dissent(e, t)
    u, p = e.generate("round", "intent", [t], [e.item(t.id, "capability", text="new")], reason="narrowed")
    assert p.review == k and e.seeds[-1] == e.log[0].seed


def case_handoff_refuses_a_blank_reason_anywhere(e):
    "Codex 4, G10: a handoff with a blank reason between two others is not published."
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["a", " ", "b"], ["x"]))
    u = e.ns["generate"]("handoff", "system", [rev(e, "SYS-002")])
    assert u.outcome == "failed" and not e.work


def case_superseded_root_between_live_ones_is_refused(e):
    "Codex 4, G11: a generation refuses a superseded root also where it stands between two live ones."
    e.change("INT-002", "new")
    assert refused(e, "agent", "intent", [rev(e, "INT-001"), rev(e, "INT-002"), rev(e, "INT-003")])


def case_handoff_refuses_a_removed_root_beside_a_live_one(e):
    "Codex 4, G12: one live root does not carry a handoff whose other root is a removal."
    gone = e.change("SYS-003", "gone", removed=True)
    z = e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["a"], ["x"])
    assert refused(e, "handoff", "system", [rev(e, "SYS-002"), gone], z)


def case_import_scans_every_path_given(e):
    "Codex 4, G13: an import hands its draft every path it was given, the evidence path beside the code path."
    e.drafts.append(e.result([], summary=scan(e, 0)))
    e.ns["generate"]("import", None, [], paths=["src", "evidence"])
    assert e.scopes[-1] == ["src", "evidence"]


def case_generation_answers_each_request_named(e):
    "Codex 4, G15: a repair that names two requests answers both."
    for k in ("INT-001", "INT-002"):
        dissent(e, rev(e, k))
        _, q = e.attend(rev(e, k))
        e.decide(e.decision("reject", entry=q["dispute"], redirect=[k], reason="replace it"))
    c = e.line("intent")
    for k in ("INT-001", "INT-002"):  # as a pass asks of a current revision that a human turned down
        e.ns["need"](c, e.ns["state"](rev(e, k)), "repair", "replacement")
    qs = [q.id for q in e.ns["outstanding"]()]
    assert len(qs) == 2
    e.drafts.append(e.result([e.item(k, "capability", text="fixed") for k in ("INT-001", "INT-002")], reason="fixed"))
    e.ns["generate"]("repair", "intent", [rev(e, "INT-001"), rev(e, "INT-002")], answer_ids=qs)
    assert [a.id for a in e.log[-1].answers] == qs


def case_import_refuses_an_id_shown_only_near(e):
    "Codex 4, G16: an import does not rewrite an existing item that its pack shows only in the near part."
    i = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall import contacts.")
    u, p = e.generate("import", None, [rev(e, "INT-001")], [i], reason="scan", summary=scan(e, 1),
                      evidence=evidence(e, i.id))
    assert i.id in ids(p.near) and i.id not in ids(p.common + p.targets + u.inputs.requirements)
    assert u.outcome == "failed" and not u.outputs


def case_import_parents_all_come_earlier_among_three(e):
    "Codex 4, G17: an import is refused where the middle one of a candidate's three parents is drafted after it."
    cs = [e.item(k, "capability") for k in ("INT-004", "INT-005", "INT-006")]
    items = [cs[0], cs[1], e.item("INT-007", "scenario", ["INT-004", "INT-006", "INT-005"]), cs[2]]
    u, _ = e.generate("import", None, [], items, reason="scan", summary=scan(e, 4),
                      evidence=evidence(e, *[i.id for i in items]))
    assert u.outcome == "failed" and not u.outputs


def case_import_evidence_needs_no_uncertainty(e):
    "Codex 4, G18: import evidence of zero confidence with no stated uncertainty is evidence."
    ev = e.ns["import_evidence"](0.0, ["src/a.rs"], [])
    u, _ = e.generate("import", None, [], [e.item("INT-004", "capability")], reason="scan", summary=scan(e, 1),
                      evidence={"INT-004": ev})
    assert u.outcome == "ok" and e.ns["state"](u.outputs[0]).imported == ev


def case_repair_proposal_and_round_write_their_own_tier(e):
    "Codex 4, G19: a repair, an upward proposal and a round write no item of another tier."
    for task in ("repair", "upward", "round"):
        if task == "round":
            dissent(e, rev(e, "INT-001"))
        i = e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall import contacts.")
        u, _ = e.generate(task, "intent", [rev(e, "INT-001")], [i], reason="fix")
        assert u.outcome == "failed" and not u.outputs


def case_story_map_candidate_waits_for_the_domain_one(e):
    """D55 and Codex 4, G20: imports resolve in tier order, the domain before the story map and UX after both.
    An imported domain candidate is ready beside a pending story-map candidate. The story-map candidate waits
    until the domain one is promoted, not merely accepted, and the UX candidate until both are."""
    items = [e.item("INT-004", "capability"),
             e.item("PRD-003", "functional_requirement", ["INT-004"], "The system shall import contacts."),
             e.item("PRD-004", "non_functional_requirement", ["INT-003"], "The system shall answer within a second."),
             e.item("USM-003", "epic", ["PRD-003"]), e.item("DOM-002", "bounded_context", ["PRD-003"]),
             e.item("UX-002", "ux_constraint", ["PRD-004"], "The user interface shall show progress.")]
    runs, (a, b, n, c, d, x) = imported(e, [], items)
    assert [u.outcome for u in runs] == ["ok"] * 5
    ready = lambda k: e.ns["import_ready"](e.ns["state"](k))
    assert not ready(c) and not ready(d), "both wait for the requirement"
    for k in (a, b, n):
        e.promote(k, accept=True)
    assert ready(d) and not ready(c), "the model comes first"
    assert not ready(x), "its own parent is in force, and candidates of earlier tiers are pending"
    e.decide(e.decision("accept", [d]))
    assert not ready(c), "accepted is not yet in force"
    e.promote(d)
    assert ready(c) and not ready(x)
    e.decide(e.decision("accept", [c]))
    assert not ready(x)
    e.generate("agent", "intent", [rev(e, "INT-001")], [], reason="none")
    assert not ready(x)
    e.promote(c)
    assert ready(x)


def case_inherited_approval_ends_on_meaning_and_on_a_human_record(e):
    "49, the other side: a meaning change of an item a derivation read, or a human record on it, ends the approval."
    def derived(o):
        u, _ = o.generate("derive", "system", [rev(o, "SYS-002")],
                          [o.item("SYS-005", "system_requirement", ["SYS-002"], "The system shall export nightly.")])
        return o.ns["state"](u.outputs[0])
    x = derived(e)
    assert e.ns["cascade"](x)
    v, _ = e.generate("agent", "system", [rev(e, "SYS-004")], [e.item(
        "SYS-004", "component", ["SYS-001", "UX-001"], "Component SYS-004 anew.", owns=["src/b"], depends_on=[])],
        reason="meaning")
    e.review(v.outputs[0], True, False, note="it means something else")
    e.promote(v.outputs[0], accept=True)
    assert not e.ns["cascade"](x)
    other = project(e.source)
    e.others.append(other)
    y = derived(other)
    assert other.ns["cascade"](y)
    other.record("ADR-001", ["SYS-004"], "a human decision about the dependency")
    assert not other.ns["cascade"](y)


def case_deleted_declaration_stays_deleted(e):
    "50. Accepted code is read on the graph of each submission: a later change of ownership returns no declaration."
    old, lib = "src/a/old.rs", "src/a/lib.rs"
    sig = e.ns["sig"]("a::run", old, "pub fn run()", ["SYS-003"])
    e.submit({old: "h1", lib: "h1"}, tests=verifies(lib, "PRD-001"), declared=[sig])
    e.submit({old: None}, declared=[])
    assert not e.code.declared
    e.change("SYS-002", "narrower", owns=[lib, "src/a/tests"])
    assert not e.ns["accepted"]().declared
    e.submit({lib: "h2"}, declared=[])
    e.submit({"src/b/b.rs": "h1"})
    e.submit({"src/b/plan.md": "p1"}, plan={"src/b/plan.md": ["Store contacts for USM-002."]})
    assert not e.code.declared and e.ns["extract"](e.code) == []


# ---------------------------------------------- D50, the swept edits

def case_editorial_record_window(e):
    "52, R1. No record that a promotion writes enters recorded inputs: inherited approval holds across rewordings."
    def wording(k, text):
        t = e.ns["ref"](e.ns["current"](k))
        item = e.item(k, "component", ["SYS-001", "UX-001"], text, owns=["src/b"], depends_on=[])
        u, _ = e.generate("agent", "system", [t], [item], reason="wording")
        return e.promote(u.outputs[0], accept=True)

    base = wording("SYS-004", "Exporter")
    child = e.item("SYS-005", "system_requirement", ["SYS-002"], "The importer shall log.")
    u, _ = e.generate("derive", "system", [rev(e, "SYS-002")], [child])
    x = e.ns["state"](u.outputs[0])
    assert base in u.inputs.requirements and u.inputs.records == [] and e.ns["cascade"](x)
    wording("SYS-004", "The exporter")
    wording("SYS-004", "The exporter.")
    assert len(e.records) == 3 and e.ns["cascade"](x)
    # An overlapping numeric interval on another ID must not erase the old justification.
    e.change("SYS-001", "The application.", editorial=True)
    assert e.ns["cascade"](x)


def case_first_pair_is_design(e):
    "A system item can sort before every other member of its slice."
    e.change("INT-003", "gone", removed=True)
    e.change("USM-002", "gone", removed=True)
    t = e.add("SYS-005", "container", ["UX-001"], container_layer="presentation")
    child = e.item("SYS-006", "component", [t.id, "UX-001"], owns=[], depends_on=[])
    u, _ = e.generate("derive", "system", [t], [child])
    assert ids(u.inputs.requirements) == [t.id, "UX-001"]
    v, _ = e.generate("agent", "system", [t], [
        e.item(t.id, "container", ["UX-001"], "Display", container_layer="presentation")], reason="title")
    e.promote(v.outputs[0], accept=True)
    assert e.ns["cascade"](e.ns["state"](u.outputs[0]))


def case_later_human_justification(e):
    "A human record with a DEC and an editorial ref arrives on a different line from that promotion."
    t = rev(e, "SYS-002")
    u, _ = e.generate("derive", "system", [t], [
        e.item("SYS-005", "system_requirement", [t.id], "The importer shall log.")])
    x = e.ns["state"](u.outputs[0])
    later = e.change("SYS-004", "The exporter.", editorial=True)
    assert e.ns["cascade"](x)
    p = e.record("ADR-001", [later.id], "Further rationale", justifies=later,
                 decision_id=e.ns["state"](later).approved_by)
    c = full_pass(e)
    assert p.id in c.records and later not in c.promoted and not e.ns["cascade"](x)


def case_human_record_at_promotion(e):
    "An editorial human edit and its human justification without a DEC can enter the same pass."
    t = rev(e, "SYS-002")
    u, _ = e.generate("derive", "system", [t], [
        e.item("SYS-005", "system_requirement", [t.id], "The importer shall log.")])
    x = e.ns["state"](u.outputs[0])
    k = "SYS-004"
    e.files[k] = e.item(k, "component", ["SYS-001", "UX-001"], "The exporter.", owns=["src/b"], depends_on=[])
    e.reconcile()
    y = e.edit(k)
    p = e.record("ADR-001", [k], "Rationale", justifies=y)
    c = full_pass(e, decisions=[e.decision("accept", [y])], replies=[(e.reply(y), [])])
    assert p.id in c.records and y in c.promoted and e.ns["editorial"](y)
    assert not e.ns["cascade"](x)


def case_pack_records_and_target_signature(e):
    "Pack records include both a common-only term and a target-only screen. Its signature is visible."
    e.add("INT-004", "term", words=["ledger"])
    e.record("PDR-001", ["INT-004"], "term")
    e.record("PDR-002", ["UX-001"], "screen")
    p = "src/a/api.rs"
    d = e.ns["sig"]("a::show", p, "pub fn show()", ["UX-001"])
    e.submit({p: "1"}, tests=verifies(p, "PRD-001"), declared=[d])
    _, pack = e.generate("agent", "usm", [rev(e, "UX-001")], [])
    assert pack.records == ["PDR-001", "PDR-002"] and pack.signatures == [d]


def case_first_child_in_pack(e):
    "Revising the parent leaves the child first in graph order. Derivation still targets it."
    o = bare(e, e.item("INT-001", "capability"), e.item("INT-002", "scenario", ["INT-001"]))
    root = o.change("INT-001", "Updated")
    assert next(iter(o.ns["live_graph"]())) == "INT-002"
    _, p = o.generate("derive", "intent", [root], [])
    assert ids(p.targets) == [root.id, "INT-002"]


def case_default_departure_in_slice(e):
    "The departed default is a source of the proposal but does not bind the rootless generation."
    k = e.add("INT-004", "constraint", constraint_type="default")
    i = e.item("PRD-003", "non_functional_requirement", ["INT-003"], "The system shall log.",
               departs_from={k.id: "PDR-001"})
    u, _ = e.generate("agent", "prd", [], [i], reason="exception")
    assert ids(u.inputs.requirements) == ["INT-003"] and k in e.ns["state"](u.outputs[0]).sources.requirements


def case_unparsed_pending_system_requirement(e):
    "A syntax hold on a pending design root still allows a repair pack."
    i = e.item("SYS-005", "system_requirement", ["SYS-002"], "Shall log.")
    u, _ = e.generate("agent", "system", [rev(e, "SYS-002")], [i], reason="logging")
    assert any(f.detail == "syntax" for f in e.ns["guards"](e.ns["state"](u.outputs[0])))
    v, p = e.generate("repair", "system", u.outputs, [], reason="retry")
    assert v.outcome == "ok" and p.targets == u.outputs


def case_design_seeds_and_descent(e):
    "Skip missing seeds. Traverse intervening tiers without selecting every intermediate descendant."
    e.submit({"src/a/plan.md": "1"}, plan={"src/a/plan.md": ["Missing USM-999."]}, expect="reject")
    assert any(f.detail == ("citation", "USM-999") for f in e.log[-1].checks[0].findings)
    e.add("USM-003", "story", ["USM-001"])
    assert handoff(e, "INT-001").outcome == "ok"
    assert "USM-003" not in ids(e.work[-1].pack.targets)
    k = e.add("SYS-005", "container", ["UX-001"], container_layer="presentation")
    assert {k, rev(e, "SYS-004")} <= set(e.ns["slice"]({"UX-001"}, e.ns["live_graph"](), e.code).requirements)
    assert rev(e, "SYS-002") in e.ns["slice"]({"PRD-001"}, e.ns["live_graph"](), e.code).requirements


def case_slice_two_hops(e):
    "A container's component is two design edges below a requirement and has no direct link to it."
    k = e.add("SYS-005", "container", ["PRD-002"], container_layer="presentation")
    c = e.add("SYS-006", "component", [k.id, "UX-001"], owns=[], depends_on=[])
    assert c in e.ns["slice"]({"PRD-002"}, e.ns["live_graph"](), e.code).requirements


def case_owned_paths_and_later_justification(e):
    "Review reads the second owned prefix and drops the target's justification after an unrelated record."
    t = e.change("SYS-002", "Importer", owns=["src/a", "src/x"])
    p = "src/x/lib.rs"
    e.submit({p: "1"}, tests=verifies(p, "PRD-001"))
    e.record("ADR-001", [t.id], "earlier context")
    e.record("ADR-002", [t.id], "this change", justifies=t)
    b = e.ns["context"](e.ns["state"](t))
    assert b.records == ["ADR-001"] and p in [f[0] for f in b.code]


def case_slice_follows_both_tests(e):
    "Tests of selected code pull in both outside test files and each additional exercised file."
    main, a, b = "src/b/lib.rs", "src/a/a.rs", "src/a/b.rs"
    tests = {"src/a/tests/a.rs": [("a", [main, a], ["ears:PRD-001"])],
             "src/a/tests/b.rs": [("b", [main, b], ["ears:PRD-001"])]}
    e.submit({main: "1", a: "1", b: "1"}, tests=tests)
    snap = e.ns["slice"]({"SYS-004"}, e.ns["live_graph"](), e.code)
    assert {v[0] for v in snap.code} == {main, a, b, *tests}


def case_projected_requirement_in_both_orders(e):
    "The new subject binds the co-written container in either order. Capture uses its pre-write ref."
    k = e.add("SYS-005", "system_requirement", ["PRD-002"], "The exporter shall log.")
    requirement = e.item(k.id, "system_requirement", ["PRD-002"], "The system shall log.")
    container = e.item("SYS-logs", "container", ["PRD-002"], container_layer="application")
    for writes in ([requirement, container], [container, requirement]):
        u, _ = e.generate("agent", "system", [rev(e, "INT-002")], writes, reason="system logging")
        assert u.outcome == "ok" and k in u.inputs.requirements


def case_projection_of_new_binder(e):
    "A co-imported binder has no input revision. A failed draft retains the opening scope."
    items = [e.item("SYS-log", "system_requirement", ["PRD-002"], "The system shall log."),
             e.item("SYS-box", "container", ["PRD-002"], container_layer="application")]
    u, _ = e.generate("import", "system", [rev(e, "PRD-002")], items, reason="scan", summary=scan(e, 2),
                      evidence=evidence(e, *[i.id for i in items]))
    assert u.outcome == "ok" and ids(u.outputs) == ["SYS-005", "SYS-006"]
    assert ids(u.inputs.requirements) == ["INT-002", "INT-003", "PRD-002"], "the requirement binds the container and is no input"
    e.add("SYS-009", "system_requirement", ["PRD-002"], "The system shall log.")
    v, _ = e.generate("agent", "system", [], [e.item("SYS-new", "interface", ["SYS-002"])])
    assert v.outcome == "failed" and "SYS-009" in ids(v.inputs.requirements)


def case_graph_check_does_not_confirm_meaning(e):
    "A pending projection names the ref but gives no editorial confirmation."
    e.files["INT-001"] = e.item("INT-001", "capability", text="Different")
    c = full_pass(e)
    t = e.edit("INT-001")
    kinds = [(v.kind, v.target) for v in c.checks]
    assert ("graph", None) in kinds and ("graph", t) in kinds and not e.ns["editorial"](t)


def case_interface_of_missing_dependency(e):
    "Removing a dependency leaves its interface in the graph but outside the dependent's near items."
    j = e.add("SYS-005", "interface", ["SYS-004"])
    e.change("SYS-004", "gone", removed=True)
    _, p = e.generate("agent", "ux", [rev(e, "SYS-002")], [])
    assert j not in p.near


def case_second_request_only(e):
    "Only the second request is named. It alone reaches draft, and neither reaches a draft with no IDs."
    c = e.line()
    for k in ("INT-001", "INT-002"):
        e.ns["need"](c, e.ns["current"](k), "derive", "prd")
    a, b = e.ns["outstanding"]()
    e.drafts.append(e.result([]))
    e.ns["generate"]("derive", "prd", [rev(e, "INT-002")], [b.id])
    assert e.goals == [b] and e.ns["outstanding"]() == [a, b]
    e.generate("derive", "prd", [rev(e, "INT-002")], [])
    assert e.goals == []


def case_promotion_retires_every_rival(e):
    "The winner supersedes the old head and retires both competitors."
    t = rev(e, "INT-001")
    refs = [e.generate("agent", "intent", [t], [e.item(t.id, "capability", text=s)], reason=s)[0].outputs[0]
            for s in ("one", "two", "three")]
    e.promote(refs[-1], accept=True)
    assert [e.ns["state"](k).lifecycle for k in [t] + refs] == ["superseded", "retired", "retired", "current"]


def case_downward_justification(e):
    "A downward promotion takes the agreeing reviewer's note even when the draft supplied a reason."
    child = e.item("SYS-005", "system_requirement", ["SYS-002"], "The importer shall log.")
    u, _ = e.generate("derive", "system", [rev(e, "SYS-002")], [child], reason="draft")
    e.review(u.outputs[0], note="review")
    t = e.promote(u.outputs[0])
    assert e.records[-1].text == "review" and e.records[-1].justifies == t


def case_second_dispute_requests_replacement(e):
    "Replacement follows the second dispute only. It settles dissent but does not itself rule on the gap."
    a, b = rev(e, "INT-001"), rev(e, "INT-002")
    for t, action in ((a, "accept"), (b, "reject")):
        r = e.review(t, False, gap="missing example")
        _, q = e.attend(t)
        e.decide(e.decision(action, entry=q["dispute"], redirect=[t.id] if action == "reject" else []))
    assert e.ns["replacing"](b) and not e.ns["replacing"](a)
    assert not e.ns["unresolved"](r, "dispute") and e.ns["unresolved"](r, "gap")


def case_shape_hold_then_correction(e):
    "A human edit with an untyped constraint is held until the human replaces it."
    k = "INT-004"
    e.files[k] = e.item(k, "constraint")
    e.reconcile()
    x = e.ns["state"](e.edit(k))
    assert any(f.detail[0] == "shape" for f in e.ns["guards"](x))
    e.add(k, "constraint", constraint_type="limit")
    assert x.lifecycle == "retired"


def case_failed_and_handoff_inputs(e):
    "Failed item drafts retain potential binders. A handoff ignores item drafts and keeps its own scope."
    k = e.add("SYS-005", "system_requirement", ["PRD-002"], "The system shall log.")
    i = e.item("SYS-006", "interface", ["SYS-002"])
    e.drafts.append(e.ns["draft_result"](False, "astra", "gpt", [i], {}, "timeout"))
    u = e.ns["generate"]("agent", "system", [])
    assert u.outcome == "failed" and k in u.inputs.requirements
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [i], {}, "unexpected", None, "g", ["r"], ["i"]))
    v = e.ns["generate"]("handoff", "system", [rev(e, "INT-002")])
    assert v.outcome == "failed" and v.inputs == handoff(e, "INT-002").inputs == e.work[-1].slice


# ---------------------------------------- D50, Codex's final review of the merged text

def _accepted(e, *items):
    """A human rewrites the items in words alone. One pass takes the edits in, a reviewer agrees with each and finds its
    meaning changed, and the next pass takes in the reviews and the accept. Returns the line of that pass."""
    e.files.update((i.id, i) for i in items)
    full_pass(e)
    given = [(e.reply(e.edit(i.id), True, False), []) for i in items]
    return full_pass(e, replies=given, decisions=[e.decision("accept", [i.id for i in items])])


def use_pass(e):
    "Run the real I9 pass on this project from here on."
    n = dict(e.ns)
    for block in _compiled(e.source):
        exec(block, n)
    for k in ("structural", "realization", "submission_findings"):
        n[k] = e.ns[k]
    e.ns["reconcile_pass"] = n["reconcile_pass"]


def case_trace(e):
    "Codex 5, V1 to V3: the first line carries its origin, a generation runs the pass, and shared origins are kept."
    o = Engine(e.source)
    e.others.append(o)
    n = o.ns
    seed = n["seed"]("start", ["spec"])
    n["init"](n["config"], seed)
    c, = o.log
    assert c.continues == [c.id] and c.seed == seed and c.settings == n["config"] and c.mode == "pm"
    o.files["INT-001"] = o.item("INT-001", "capability")
    a = full_pass(o)
    o.files["INT-002"] = o.item("INT-002", "capability")
    b = full_pass(o)
    c = full_pass(o, decisions=[o.decision("accept", ["INT-001", "INT-002"])])
    q = next(q for q in c.requests if q.kind == "realization")
    k = q.subjects[0].ref
    use_pass(o)
    i = o.item("PRD-001", "functional_requirement", [k], "The system shall store contacts.")
    o.drafts.append(o.result([i]))
    n["generate"]("derive", "prd", [rev(o, k)], [q.id])
    z = o.log[-1]
    assert [ans.id for ans in z.answers] == [q.id]
    assert any(t.kind == "review" and t.subjects[0].ref == i.id for t in z.requests)
    assert c.continues == z.continues == [a.id, b.id]


def case_release(e):
    "Codex 5, V4, V5: an accepted submission runs the pass, which releases a held revision; the next step follows."
    e.change("PRD-001", "The system shall work.", untestable_reason="manual")
    p = "src/a/lib.rs"
    e.submit({p: "v"})
    e.files["SYS-002"] = e.item("SYS-002", "component", ["SYS-001", "PRD-001"],
                                owns=["other"], depends_on=["SYS-004"])
    c = full_pass(e, decisions=[e.decision("accept", ["SYS-002"])])
    t = e.edit("SYS-002")
    x = e.ns["state"](t)
    assert not e.ns["approved"](x) and any(q.type == "held" for q in c.attention)
    assert e.ns["recommend_next"]([x]) == "query attention"
    use_pass(e)
    e.submit({p: None})
    assert t.id in ids(e.log[-1].requirements) and e.ns["approved"](x)
    assert e.ns["recommend_next"]([x]) == "reconcile"
    assert full_pass(e, [t.id]).promoted == [t]


def case_gate(e):
    "Codex 5, V6, V7: a review from the author's family is not taken; a mode change revisits every pending revision."
    o = Engine(e.source)
    e.others.append(o)
    n = o.ns
    n["config"] = type(n["config"])("0.4.0", families=["gpt", "gemini"])
    o.start()
    o.add("INT-001", "capability")
    i = o.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall read.")
    u, _ = o.generate("derive", "prd", [rev(o, "INT-001")], [i])
    t, = u.outputs
    assert not full_pass(o, replies=[(o.reply(t, by=("other", "gpt")), [])]).reviews
    r = o.reply(t, by=("other", "gemini"))
    c = full_pass(o, replies=[(r, [])])
    assert c.reviews == [r] and not c.promoted
    use_pass(o)
    assert o.reconcile(mode="vibe").promoted == [t]


def case_competing(e):
    "Codex 5, V8: one batch that accepts two rival revisions of an item is refused whole."
    rivals = e.ns["pending"](case_inherited_approval_needs_a_sole_pending_revision(e))
    assert len(rivals) == 2
    ds = [e.decision("accept", [e.ns["ref"](x)]) for x in rivals]
    c = full_pass(e, decisions=ds)
    assert e.refusals == [ds] and not c.decisions and not c.promoted


def case_inputs(e):
    "Codex 5, V9, V10: evidence is signed over the work, its inputs and its artifacts; an old run is not replayed."
    p = "src/a/lib.rs"
    s = e.submit({p: "v"}, tests=verifies(p, "PRD-001"))
    expected = e.ns["hash_json"]([s.work_id, sorted(s.input_revisions), sorted((a.ref, a.rev) for a in s.artifacts)])
    assert s.runs[0].inputs == s.runner_outcomes[0].inputs == expected
    r = e.submit({p: "v2"}, runs=s.runs, expect="reject")
    assert not r.valid_runs and [f.detail for f in e.log[-1].checks[0].findings] == ["invalid_evidence"]


def case_surface(e):
    "Codex 5, V11: code that stays while its declaration is dropped is a signature mismatch."
    p = "src/a/lib.rs"
    sig = e.ns["sig"]("a::run", p, "pub fn run()", ["SYS-003"])
    e.submit({p: "1"}, declared=[sig], tests=verifies(p, "PRD-001"))
    e.submit({p: "2"}, declared=[], expect="reject")
    assert [f.detail for f in e.log[-1].checks[0].findings] == ["mismatch"]


def case_failure(e):
    "Codex 5, V12: a decision record alone leaves a confirmed test failure decisive."
    p = "src/a/lib.rs"
    e.submit({p: "v"}, tests={k: v + [("t2", [p], ["ears:PRD-001"])] for k, v in verifies(p, "PRD-001").items()})
    f = e.submit({}, failing=["t1", "t2"], expect="reject")
    x = e.ns["current"]("PRD-001")
    assert e.ns["failures"](x) == [(f.change_id, "t1"), (f.change_id, "t2")]
    e.record("PDR-001", [x.id], "why")
    c = full_pass(e)
    assert x.status == "drift"
    assert [q.detail for q in c.requests if q.kind == "code"] == [(f.change_id, "t1"), (f.change_id, "t2")], (
        "D53, cut 9: each failing run is owed its own repair")


def case_inventory_pair(e):
    "Codex 5, V13: a store loads with each revision once and aborts on a repeated one."
    o = bare(e)
    i = o.item("INT-001", "capability")
    o.files[i.id] = i
    c = full_pass(o)
    v = o.ns["revision"](i, c.requirements[0])
    o.ns["load"](o.ns["store"]("0.4.0", [v]))
    try:
        o.ns["load"](o.ns["store"]("0.4.0", [v, v]))
    except Abort:
        return
    raise AssertionError("duplicate stored ref")


def case_boundary(e):
    "Codex 5, V14: a digest lists the automatic promotions after its cutoff line, not the cutoff's own or direct ones."
    before = e.log[-1].id
    t = e.promote(derived_scenario(e, ["INT-001"])[0].outputs[0])
    at = e.log[-1].id
    e.change("INT-002", "new capability")
    assert e.ns["digest"](before) == [t] and e.ns["digest"](at) == []


def case_replacement(e):
    "Codex 5, V15: a new handoff answers the request that a refused return left."
    case_plan_scope(e)
    q, = e.ns["outstanding"]()
    assert q.kind == "handoff"
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "replan", ["why"], ["inv"]))
    u = e.ns["generate"]("handoff", "system", [rev(e, "SYS-004")], [q.id])
    assert [(a.id, a.result) for a in e.log[-1].answers] == [(q.id, "handoffs/" + u.work_id)]
    assert q not in e.ns["outstanding"]()


def case_human_record_on_an_editorial_line_ends_the_inherited_accept(e):
    "Codex 5, E1: a human record citing a decision that enters with an editorial promotion ends the inherited accept."
    ns = e.ns
    t = rev(e, "SYS-002")
    u, _ = e.generate("derive", "system", [t],
                      [e.item("SYS-005", "system_requirement", [t.id], "The importer shall log.")])
    x = ns["state"](u.outputs[0])
    e.files["SYS-004"] = e.item("SYS-004", "component", ["SYS-001", "UX-001"], "The exporter.",
                                owns=["src/b"], depends_on=[])
    e.reconcile()
    y = e.edit("SYS-004")
    p = e.record("ADR-001", ["SYS-004"], "Rationale", justifies=y,
                 decision_id=ns["current"]("SYS-004").approved_by)
    c = full_pass(e, decisions=[e.decision("accept", [y])], replies=[(e.reply(y), [])])
    assert p.id in c.records and y in c.promoted and ns["editorial"](y)
    e.review(u.outputs[0])
    assert not ns["cascade"](x) and not ns["approved"](x)


def case_automatic_records_pair_with_their_promotions(e):
    "Codex 5, E1: on a line promoting an agent's requirement and two reworded design items, both records are marked."
    ns = e.ns
    u, _ = e.generate("derive", "system", [rev(e, "SYS-002")],
                      [e.item("SYS-005", "system_requirement", ["SYS-002"], "The importer shall log.")])
    x = ns["state"](u.outputs[0])
    assert {"SYS-003", "SYS-004"} <= set(ids(u.inputs.requirements)) and "PRD-002" not in ids(u.inputs.requirements)
    def wording(k, text):
        t = ns["ref"](ns["current"](k))
        old = View(*e.store[(k, t.revision)])
        kept = {f: getattr(old, f) for f, _ in ns["requirement"]._spec
                if f not in ("id", "aliases", "kind", "title", "text", "derives_from")}
        v, _ = e.generate("agent", ns["tier"](k), [t], [e.item(k, old.kind, old.derives_from, text, **kept)],
                          reason="wording")
        return v.outputs[0]
    outs = [wording("PRD-002", "The system shall export data."), wording("SYS-003", "Importer API"),
            wording("SYS-004", "Exporter")]
    c = full_pass(e, decisions=[e.decision("accept", outs)], replies=[(e.reply(t), []) for t in outs])
    assert c.promoted == outs and c.records == ["ADR-001", "ADR-002"] and ns["cascade"](x)
    assert [(p.automatic, p.justifies) for p in e.records] == [(True, outs[1]), (True, outs[2])]


def case_editorial_design_promotion_leaves_readers_current(e):
    "52, R1. An agent's reworded design item leaves a reader's inherited accept, standing review and passing tests."
    ns = e.ns
    lib = "src/a/lib.rs"
    e.submit({lib: "h1"}, tests=verifies(lib, "PRD-001"))
    u, _ = e.generate("derive", "system", [rev(e, "SYS-002")],
                      [e.item("SYS-005", "system_requirement", ["SYS-002"], "The system shall export nightly.")])
    x = ns["state"](u.outputs[0])
    r = e.review(u.outputs[0], True, note="fine")
    assert ns["cascade"](x) and ns["latest_review"](x) == r and ns["approved"](x)
    for k in ("SYS-002", "SYS-004"):
        old = View(*e.store[(k, ns["current"](k).revision)])
        again = e.item(k, "component", old.derives_from, f"Component {k}, reworded.", owns=old.owns,
                       depends_on=old.depends_on)
        v, _ = e.generate("agent", "system", [rev(e, k)], [again], reason="wording")
        said = e.review(v.outputs[0], True, True, note="the wording alone")
        e.promote(v.outputs[0], accept=True)
        w, = [w for w in e.log[-1].checks if w.kind == "review"]
        assert (w.target, w.scope, w.inputs) == (v.outputs[0], [ns["key"](said)], said.basis.requirements)
        assert (w.checks, w.findings) == (["review"], [])
        assert ns["editorial"](ns["state"](v.outputs[0])) and e.log[-1].records and e.records[-1].automatic
    assert ns["cascade"](x) and ns["latest_review"](x) == r and ns["approved"](x)
    assert _evidence(e, "PRD-001") == ["t1"]


def case_the_automatic_mark_belongs_to_a_promotion(e):
    "R7. The mark on a record that justifies nothing, or a human's revision, is a graph finding. The engine's passes."
    def faults(o):
        return [u.ref for f in o.ns["structural"](o.ns["live_graph"](), o.ns["accepted"]()) if f.detail == "record"
                for u in f.subjects]
    old = View(*e.store[("SYS-004", 1)])
    again = e.item("SYS-004", "component", old.derives_from, "Component, reworded.", owns=old.owns,
                   depends_on=old.depends_on)
    v, _ = e.generate("agent", "system", [rev(e, "SYS-004")], [again], reason="wording")
    e.promote(v.outputs[0], accept=True)
    p = e.records[-1]
    assert (p.automatic, p.justifies, p.about) == (True, v.outputs[0], ["SYS-004"]) and not faults(e)
    e.record("ADR-002", ["SYS-002"], "a human's justification of a human's revision", justifies=rev(e, "SYS-002"))
    assert not faults(e)
    for justifies in (None, rev(e, "SYS-002")):
        o = project(e.source)
        o.record("ADR-001", ["SYS-002"], "marked by hand", justifies=justifies, automatic=True)
        assert faults(o) == ["ADR-001"]


def case_a_test_file_listed_again_without_its_tests(e):
    "51, R8. A submission that drops a requirement's only test is refused, also where the test file keeps its bytes."
    ns = e.ns
    lib, t = "src/a/lib.rs", "src/a/tests/lib.rs"
    e.submit({lib: "h1"}, tests=verifies(lib, "PRD-001"))
    same = next(v.rev for v in ns["accepted"]().artifacts if v.ref == t)
    for files in ({t: same}, {t: "other bytes"}, {t: None}):
        e.submit(files, expect="reject")
        blocks = [(f.check, f.detail, [u.ref for u in f.subjects]) for f in e.log[-1].checks[0].findings
                  if f.disposition == "block"]
        assert blocks == [("coverage", "tests", ["PRD-001"])], blocks
        v = e.log[-1].checks[0]
        assert (v.kind, v.target, v.scope) == ("submission", None, [])
        assert [v.id for v in ns["accepted"]().tests] == ["t1"]
    o = project(e.source)
    e.others.append(o)
    o.submit({lib: "h1"}, tests={**verifies(lib, "PRD-001"), "src/a/tests/more.rs": [("t2", [lib], ["ears:PRD-001"])]})
    o.submit({t: same})
    assert [v.id for v in o.ns["accepted"]().tests] == ["t2"]


def case_editorial_successor_keeps_the_derivation_due(e):
    "Codex 5, E2: an editorial revision of a changed item inherits the derivation its predecessor still owes."
    ns = e.ns
    c = _accepted(e, e.item("INT-001", "capability", text="Store everything"))
    owed = {q.detail for q in c.requests if q.kind == "derive"}
    assert owed
    for text in ("Store everything.", "Store everything!"):  # D53, cut 9: also through a second editorial revision
        e.files["INT-001"] = e.item("INT-001", "capability", text=text)
        full_pass(e)
        t = e.edit("INT-001")
        c = full_pass(e, decisions=[e.decision("accept", [t])], replies=[(e.reply(t), [])])
        x = ns["state"](t)
        assert t in c.promoted and ns["editorial"](x)
        assert {q.detail for q in ns["requests_for"](x) if q.kind == "derive"} == owed and x.status == "unverified"
        assert {u.revision for q in ns["outstanding"]() for u in q.subjects if u.ref == "INT-001"} == {x.revision}, (
            "D53, cut 9: the requests of the superseded revision are outstanding no more")
    assert x.revision == 4
    q, = [q for q in ns["requests_for"](x) if (q.kind, q.detail) == ("derive", "prd")]
    child = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts and notes.")
    e.drafts.append(e.result([child]))
    u = ns["generate"]("derive", "prd", [t], answer_ids=[q.id])
    assert u.outcome == "ok" and [a.id for a in e.log[-1].answers] == [q.id]
    assert ns["asked"](ns["state"](rev(e, "INT-001", 2)), "derive", "prd") and ("derive", "prd") not in ns["owes"](x, []), (
        "D53, cut 9: the predecessor's request stays unanswered, and the chain owes the derivation no more")


def case_one_path_listed_twice_is_refused(e):
    "Codex 5, E4: a return that lists one path twice, once without a hash, is refused as an inventory fault."
    rows = [e.ns["artifact"]("src/a/lib.rs", r, "code", "a", "b") for r in (None, "2")]
    e.submit({}, artifacts=rows, expect="reject")
    assert ("graph", "inventory") in [(f.check, f.detail) for f in e.log[-1].checks[-1].findings]


def case_expired_runner_failure_is_recomputed(e):
    """Codex 5, E5, restated by D58: when an input of a failed runner changes, the pass revisits every item of
    the failure's basis, and the failure stays, since the runner was not run again. It ends when accepted work
    changes code under the runner that the basis owns, and the pass of that work recomputes the item."""
    case_runner_drift(e)
    o = e.others[0]
    ns = o.ns
    path = "src/lib.rs"
    sig = ns["sig"]("a::run", path, "pub fn run()", ["SYS-004"])
    o.write(o.item("INT-002", "capability"))
    o.submit({path: "b"}, declared=[sig])
    o.drafts.append(ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    ns["generate"]("handoff", "system", [rev(o, "SYS-002"), rev(o, "INT-002")])
    h = o.work[-1]
    w = ns["submission"]("0.4.0", h.work_id, False, input_revisions=h.slice.requirements, artifacts=o.code.artifacts)
    outcomes = [ns["runner_outcome"](k, v, ns["inputs_digest"](w)) for k, v in (("lint", "fail"), ("unit", "pass"))]
    o.submit({path: "b"}, declared=[sig], work=h.work_id, hotfix=False, input_revisions=h.slice.requirements,
             runner_outcomes=outcomes, expect="reject")
    full_pass(o, replies=[(o.reply(rev(o, "SYS-002")), [])])
    x = ns["current"]("SYS-002")
    assert x.status == "drift" and ns["failures"](x)
    o.files["INT-002"] = o.item("INT-002", "capability", text="A changed capability")
    c = full_pass(o, decisions=[o.decision("accept", ["INT-002"])])
    assert ns["failures"](x) and "SYS-002" in ids(c.requirements) and x.status == ns["status"](x, []) == "drift"
    use_pass(o)
    o.submit({path: "c"}, declared=[sig])
    x = ns["current"]("SYS-002")
    assert not ns["failures"](x) and x.status == ns["status"](x, ns["findings_about"](x)) != "drift"


def case_a_failed_test_outlives_what_it_did_not_run(e):
    """D58, I7 `failures`: a test that fails on accepted code keeps its item's failure while another item of the
    failed submission's basis changes its meaning and while accepted work changes code the test does not run.
    An earlier pass that still stands does not outvote it. It ends when accepted work changes the code the test
    exercises."""
    ns = e.ns
    a, c = "src/a/lib.rs", "src/c/far.rs"
    e.submit({a: "v"}, tests=verifies(a, "PRD-001"))
    e.add("SYS-005", "component", ["SYS-001", "PRD-002"], owns=["src/c"], depends_on=[])
    both = {**verifies(a, "PRD-001"), **verifies(c, "PRD-002", id="t2")}
    e.submit({c: "v"}, tests=both)
    f = e.submit({}, failing=["t1"], expect="reject")
    x, key = ns["current"]("PRD-001"), [(f.change_id, "t1")]
    assert ns["failures"](x) == key and not ns["failures"](ns["current"]("PRD-002"))
    e.change("PRD-002", "The system shall export contacts as a file.")
    assert ns["failures"](x) == key, "another requirement of the failed run's basis changed its meaning"
    assert ns["linked"](x, ns["live_graph"](), ns["accepted"]()), "the first delivery's pass stands beside it"
    e.submit({c: "w"}, tests=both)
    assert ns["failures"](x) == key, "accepted work changed code the test does not run"
    e.submit({a: "w"}, tests=both)
    assert not ns["failures"](x), "accepted work changed the code under the test, which ran again to be accepted"


def case_a_failed_test_ends_with_its_item(e):
    """D58, I7 `failures`: a failed run counts against accepted code where its submission changed none of what
    was run. The failure stays through an editorial revision of its item and ends when the item changes its
    meaning."""
    ns = e.ns
    a = "src/a/lib.rs"
    e.submit({a: "v"}, tests=verifies(a, "PRD-001"))
    e.submit({a: "w"}, tests=verifies(a, "PRD-001"), failing=["t1"], expect="reject")
    assert not ns["failures"](ns["current"]("PRD-001")), "the run was on code that was never accepted"
    f = e.submit({}, failing=["t1"], expect="reject")
    key = [(f.change_id, "t1")]
    assert ns["failures"](ns["current"]("PRD-001")) == key
    e.change("PRD-001", "The system shall store all contacts.", editorial=True)
    assert ns["failures"](ns["current"]("PRD-001")) == key, "the same meaning in other words"
    e.change("PRD-001", "The system shall store every contact twice.")
    assert not ns["failures"](ns["current"]("PRD-001")), "the test spoke about another statement"


def case_a_failed_test_ends_with_the_code_it_rests_on(e):
    """D58, I7 `reaches`: what a test runs is its own file, the paths it names and the code owned within the
    basis of their owners. A failed run counts where its submission changed none of that, and the failure ends
    when accepted work changes any of it: here the component that `src/a` depends on, then the test's own file,
    which lies with another component."""
    ns = e.ns
    a, b, c, t = "src/a/lib.rs", "src/b/lib.rs", "src/c/far.rs", "src/c/tests/it.rs"
    e.add("SYS-005", "component", ["SYS-001", "PRD-002"], owns=["src/c"], depends_on=[])
    both = {t: [("t1", [a], ["ears:PRD-001"])], **verifies(c, "PRD-002", id="t2")}
    e.submit({a: "v", b: "v", c: "v"}, tests=both)
    failed = lambda: ns["failures"](ns["current"]("PRD-001"))
    e.submit({b: "w"}, tests=both, failing=["t1"], expect="reject")
    assert not failed(), "the submission changed the component that `src/a` depends on"
    f = e.submit({c: "w"}, tests=both, failing=["t1"], expect="reject")
    assert failed() == [(f.change_id, "t1")], "the submission changed nothing that the test runs"
    e.submit({b: "w"}, tests=both)
    assert not failed(), "accepted work changed the component that `src/a` depends on"
    f = e.submit({}, tests=both, failing=["t1"], expect="reject")
    assert failed() == [(f.change_id, "t1")]
    e.submit({t: "w"}, tests=both)
    assert not failed(), "accepted work wrote the test's file again"


def case_a_removed_criterion_leaves_the_handoff_to_be_drawn_again(e):
    "D58, I7 `scope`: work under a handoff whose completion criterion has been removed since is refused with `refresh`."
    e.add("SYS-005", "system_requirement", ["SYS-002"], "The store shall log each write.")
    handoff(e, "SYS-002")
    h = e.work[-1]
    assert "SYS-005" in h.criteria
    e.change("SYS-005", "gone", removed=True)
    lib = "src/a/lib.rs"
    e.submit({lib: "h1"}, under=h, tests=verifies(lib, "PRD-001"), expect="reject")
    assert [(f.check, f.detail) for f in e.log[-1].checks[0].findings] == [("graph", "refresh")]


def case_a_test_rests_on_every_path_it_names(e):
    """D58, I7 `reaches`: a test that names code of two components rests on what either depends on, and work that
    changes several components ends the failures of every test that rests on one of them."""
    ns = e.ns
    a, b, c, d = (f"src/{k}/lib.rs" for k in "abcd")
    e.add("SYS-006", "component", ["SYS-001", "PRD-002"], owns=["src/d"], depends_on=[])
    e.add("SYS-005", "component", ["SYS-001", "PRD-002"], owns=["src/c"], depends_on=["SYS-006"])
    both = {"src/a/tests/it.rs": [("t1", [a, c], ["ears:PRD-001"])],
            "src/c/tests/it.rs": [("t2", [c], ["ears:PRD-002"])], "src/b/tests/it.rs": [("t3", [a], ["ears:PRD-002"])]}
    e.submit({k: "v" for k in (a, b, c, d)}, tests=both)
    failed = lambda k: {t for _, t in ns["failures"](ns["current"](k))}
    for path in (b, d):
        e.submit({}, tests=both, failing=["t1"], expect="reject")
        assert failed("PRD-001") == {"t1"}
        e.submit({path: "w"}, tests=both)
        assert not failed("PRD-001"), f"{path} serves one of the two paths"
    e.submit({}, tests=both, failing=["t2", "t3"], expect="reject")
    assert failed("PRD-002") == {"t2", "t3"}
    e.submit({d: "x"}, tests=both)
    assert failed("PRD-002") == {"t3"}, "of two failures of one item, the work ends the one it reaches"
    e.submit({}, tests=both, failing=["t2"], expect="reject")
    e.submit({b: "x", d: "y"}, tests=both)
    assert not failed("PRD-002")


def _linted(e, *lints):
    """A project of two components, `SYS-002` with code in `src/a` and `lib/a` and `SYS-003` with code in `src/b`. The
    runners named in `lints` cover `src`. With it comes a function: work under a handoff of one component that lists
    one of its files as it stands, for which the runners give the outcomes named."""
    o = Engine(e.source)
    e.others.append(o)
    ns = o.ns
    ns["config"] = type(ns["config"])("0.4.0", runners=[ns["runner"]("unit", "tests", "workspace")] + [
        ns["runner"](k, "lint", "src") for k in lints])
    o.start()
    o.write(o.item("INT-001", "capability"),
            o.item("PRD-001", "functional_requirement", ["INT-001"], "The service shall work.",
                   untestable_reason="manual"),
            o.item("SYS-001", "container", ["PRD-001"], container_layer="application"),
            o.item("SYS-002", "component", ["SYS-001", "PRD-001"], owns=["lib/a", "src/a"]),
            o.item("SYS-003", "component", ["SYS-001", "PRD-001"], owns=["src/b"]))
    o.submit({"src/a/x.rs": "1", "lib/a/x.rs": "1", "src/b/x.rs": "1"})

    def work(id, path, expect, **outcomes):
        h = _hand(o, id)
        w = ns["submission"]("0.4.0", h.work_id, False, input_revisions=h.slice.requirements,
                             artifacts=[v for v in o.code.artifacts if v.ref == path])
        return o.submit({}, under=h, artifacts=w.artifacts, expect=expect, runner_outcomes=[
            ns["runner_outcome"](k, v, ns["inputs_digest"](w)) for k, v in {"unit": "pass", **outcomes}.items()])
    return o, work


def case_a_runner_failure_ends_with_code_the_runner_ran(e):
    """D58, I7 `touches`: a failed runner keeps its component in drift until accepted work changes code that lies
    under the runner and belongs to the failed submission's basis. Another component's code under the runner does not
    end it, and neither does the component's own code elsewhere, though that answers the request for a repair: the
    next pass asks again. Work on two components ends the failures of both."""
    o, work = _linted(e, "lint")
    ns, under, aside, other = o.ns, "src/a/x.rs", "lib/a/x.rs", "src/b/x.rs"
    failed = lambda id: ns["failures"](ns["current"](id))
    key = work("SYS-002", under, "reject", lint="fail").change_id, "runner", "lint"
    asks = lambda: [q for q in ns["outstanding"]() if (q.kind, q.detail) == ("code", key)]
    assert failed("SYS-002") == [key] and not failed("SYS-003"), "the work rests on one of the two components"
    o.submit({other: "2"})
    assert failed("SYS-002") == [key], "code under the runner that the failed work did not rest on"
    full_pass(o, ["SYS-002"])
    q, = asks()
    o.submit({aside: "2"}, answers=[q.id])
    assert q not in ns["outstanding"]() and failed("SYS-002") == [key], "the component's code outside the runner"
    full_pass(o, ["SYS-002"])
    q, = asks()
    assert ns["current"]("SYS-002").status == "drift"
    more = work("SYS-003", other, "reject", lint="fail").change_id, "runner", "lint"
    assert failed("SYS-003") == [more]
    o.submit({under: "2", other: "3"}, answers=[q.id])
    assert not failed("SYS-002") and not failed("SYS-003") and not asks()


def case_every_failed_runner_counts_and_no_missing_one(e):
    "D58, I7 `failures`: each runner that failed marks the component, and one whose outcome is missing does not."
    o, work = _linted(e, "lint", "style")
    failed = lambda: o.ns["failures"](o.ns["current"]("SYS-002"))
    work("SYS-002", "src/a/x.rs", None, lint="pass")
    assert ("run", "runner") in [(f.check, f.detail) for f in o.log[-1].checks[0].findings] and not failed()
    s = work("SYS-002", "src/a/x.rs", "reject", lint="fail", style="fail")
    assert failed() == [(s.change_id, "runner", "lint"), (s.change_id, "runner", "style")]


def case_second_redirect_moves_the_deferral(e):
    "Codex 5, E6: a deferral redirected a second time is shown with the second redirect."
    e.files["INT-004"] = e.item("INT-004", "capability")
    full_pass(e)
    t = e.edit("INT-004")
    full_pass(e, decisions=[e.decision("defer", [t], redirect=["INT-001"])])
    full_pass(e, decisions=[e.decision("defer", [t], redirect=["INT-002"])])
    c = full_pass(e, ["INT-002"])
    assert [(q.type, q.targets) for q in c.attention] == [("approval", [t])]
    assert e.ns["deferral"](e.ns["state"](t)).redirect == ["INT-002"]
    assert not full_pass(e, ["INT-001"]).attention, "the first redirect brings it back no longer"


def case_request_outside_the_roots_is_refused_before_the_draft(e):
    "Codex 5, C1: a generation that names a request about an item outside its roots is refused before any draft."
    e.record("PDR-001", ["PRD-001", "PRD-002"], "about both requirements")
    full_pass(e)
    qs = e.ns["outstanding"]()
    a = next(q for q in qs if q.subjects[0].ref == "PRD-001")
    b = next(q for q in qs if q.subjects[0].ref == "PRD-002" and q.kind == "realization")
    assert qs.index(a) < qs.index(b)
    e.drafts.append(e.result([e.item("USM-001", "epic", ["PRD-001"], "Epic USM-001, again.")], reason="tidy"))
    for named in ([b.id], [a.id, b.id]):
        try:
            e.ns["generate"]("derive", "usm", [rev(e, "PRD-001")], named)
            raise AssertionError("the draft was shown a request about an item outside its roots")
        except Abort:
            assert len(e.drafts) == 1 and not hasattr(e, "goals")
    e.drafts.pop()


def case_handoff_request_follows_its_governing_items(e):
    "Codex 5, C1: a request about a refused return goes only to a handoff rooted at what its handoff governed."
    case_plan_scope(e)
    q, = e.ns["outstanding"]()
    def replan(*roots):
        e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "replan", ["why"], ["inv"]))
        return e.ns["generate"]("handoff", "system", [rev(e, k) for k in roots], [q.id])
    try:
        replan("SYS-002")
        raise AssertionError("a handoff rooted elsewhere was shown the request")
    except Abort:
        assert len(e.drafts) == 1 and e.drafts.pop() and q in e.ns["outstanding"]()
    u = replan("SYS-002", "SYS-004")
    assert [(a.id, a.result) for a in e.log[-1].answers] == [(q.id, "handoffs/" + u.work_id)]


def case_contract_edit_leads_a_negative_tag(e):
    "Codex 5, E7, not taken (R9): a requirement drops its unwanted condition under a live negative test; its tag ends."
    ns = e.ns
    e.change("PRD-001", "If busy, then the system shall retry.")
    p = "src/a/lib.rs"
    e.submit({p: "1"}, tests=verifies(p, "PRD-001", negative=["PRD-001"]))
    old = View(*e.store[("PRD-001", ns["current"]("PRD-001").revision)])
    c = _accepted(e, e.item("PRD-001", old.kind, old.derives_from, "The system shall retry."))
    x = ns["current"]("PRD-001")
    assert ns["ref"](x) in c.promoted and x.status == "unverified"
    assert any(q.kind == "evidence" and q.detail.detail == "tests" for q in ns["requests_for"](x))
    e.submit({p: "2"}, tests=verifies(p, "PRD-001", negative=["PRD-001"]), expect="reject")
    assert [f.detail for f in e.log[-1].checks[0].findings] == ["tags"]
    e.submit({p: "3"}, tests=verifies(p, "PRD-001"))


def case_a_delivery_rests_on_its_slice_and_not_on_what_its_code_realizes(e):
    """Codex 5, E3, ruled (R2), for the story delivery: a return is accepted after an unseen parent of an item its
    declarations realize changed its meaning, and it rests neither on that item nor on its parent."""
    e.add("USM-003", "story", ["USM-001"])
    e.add("UX-002", "screen", ["USM-003"])
    path = "src/b/lib.rs"
    sig = e.ns["sig"]("b::draw", path, "pub fn draw()", ["UX-002"])
    e.submit({path: "1"}, declared=[sig], tests=verifies(path, "PRD-001"))
    h = _hand(e, "SYS-004")
    assert "USM-003" not in ids(h.pack.near + h.pack.common + h.pack.targets + h.slice.requirements)
    e.change("USM-003", "A changed story")
    s = e.submit({path: "2"}, declared=[sig], under=h)
    assert s.basis.requirements == h.slice.requirements and not {"USM-003", "UX-002"} & set(ids(s.basis.requirements))


# ------------------------------- the fourth Codex diff check, the harness rows

def case_run_finding_names_the_submission_and_its_line(e):
    "Harness (Codex 4, G28): a finding about a submission names its work ID and the change line that judged it."
    lib = "src/a/lib.rs"
    s = e.submit({lib: "h1"}, tests=verifies(lib, "PRD-001"), ci_evidence=False, expect="reject")
    f = next(f for f in e.log[-1].checks[-1].findings if f.detail == "inactive assertions")
    assert s.change_id and f.subjects == [e.ns["subject"]("submission", s.work_id, s.change_id)]


def case_finding_names_one_revision(e):
    "Harness (Codex 4, G29): `names` holds for the revision a finding is about, not for a later one of the item."
    x = e.ns["state"](rev(e, "INT-001"))
    f = e.ns["finding"]("graph", [e.ns["subject"]("requirement", x.id, 1)], "block", "test")
    t = e.change("INT-001", "Capability INT-001, said anew.")
    assert e.ns["names"](f, x) and not e.ns["names"](f, e.ns["state"](t))


def case_record_about_two_items_reaches_both(e):
    "Harness (Codex 4, G30): a human's record about two items is about each; the second ends inherited approval."
    u, x = derived_scenario(e, ["INT-001", "INT-002"])
    assert e.ns["cascade"](x)
    e.record("PDR-001", ["PRD-001", "INT-002"], "both")
    assert not e.ns["cascade"](x)


def case_promotion_reviews_again_after_the_inputs_changed(e):
    "Harness (Codex 4, G31): `promote` asks for a review where the earlier one no longer stands for the revision."
    i = e.item("SYS-005", "system_requirement", ["PRD-001"], "The system shall export nightly.")
    u, _ = e.generate("agent", "system", [rev(e, "PRD-001")], [i], reason="new")
    t = u.outputs[0]
    x = e.ns["state"](t)
    e.review(t)
    assert e.ns["latest_review"](x) is not None
    e.change("PRD-001", "The system shall store contacts daily.")
    assert e.ns["latest_review"](x) is None, "the review read the earlier requirement"
    e.promote(t, accept=True)
    assert e.ns["latest_review"](x) is not None and x.lifecycle == "current"


def case_promotion_of_an_import_needs_its_accept(e):
    "Harness (Codex 4, G32): `promote` supplies no accept of its own, so an import candidate is refused without one."
    u, _ = e.generate("import", None, [], [e.item("INT-004", "capability")], reason="scan", summary=scan(e, 1),
                      evidence=evidence(e, "INT-004"))
    try:
        e.promote(u.outputs[0])
    except AssertionError as err:
        assert "no accept covers it" in str(err)
    else:
        assert False, "the helper promoted an import that no human accepted"
    assert e.ns["state"](u.outputs[0]).lifecycle == "pending"
    e.promote(u.outputs[0], accept=True)


def case_attending_reads_the_findings_about_its_revision(e):
    "Harness (Codex 4, G33): `attend` hands a current revision the graph findings about it, not its neighbour's."
    e.change("INT-001", "gone", removed=True)
    c, _ = e.attend(rev(e, "INT-002"))
    assert not [q for q in c.requests if q.kind == "repair"], "the missing relative is another item's finding"


def case_one_write_promotes_in_id_order(e):
    "Harness (Codex 4, G34): items written together are promoted in the order I9 gives, whatever order they came in."
    e.write(e.item("INT-005", "capability"), e.item("INT-004", "capability"))
    c = e.log[-1]
    assert c.promoted == [rev(e, "INT-004"), rev(e, "INT-005")] and len(c.decisions) == 1


def case_code_outside_every_component_is_unbound(e):
    "Harness (Codex 4, G35): a Rust file no component owns is outside the binding, so the helper reports no CI for it."
    g = e.ns["live_graph"]()
    assert e.ns["bound_path"]("src/a/lib.rs", g) and not e.ns["bound_path"]("lib/z.rs", g)
    assert not e.ns["bound_path"]("src/a/notes.txt", g), "nor a file that is not Rust"
    s = e.submit({"lib/z.rs": "h1"}, expect="reject")
    assert not s.ci_evidence


def case_reassigned_path_keeps_the_new_owners_declaration(e):
    "Harness (Codex 4, G36): a deletion is read on its own graph: the path's later owner keeps its declaration."
    old, lib, b = "src/a/old.rs", "src/a/lib.rs", "src/b/b.rs"
    sig = e.ns["sig"]("a::run", old, "pub fn run()", ["SYS-003"])
    peer = e.ns["sig"]("b::run", b, "pub fn run()", ["UX-001"])
    e.submit({old: "h1", lib: "h1", b: "h1"}, tests=verifies(lib, "PRD-001"), declared=[sig, peer])
    e.submit({old: None}, declared=[])
    assert e.code.declared == [peer]
    e.change("SYS-002", "narrower", owns=[lib, "src/a/tests"])
    e.change("SYS-004", "wider", owns=["src/b", old])
    e.submit({lib: "h2"})
    assert e.code.declared == [peer]


def case_signatures_compare_without_their_spacing(e):
    "Harness (Codex 4, G37): I7 normalization folds runs of whitespace, so formatting alone is no mismatch."
    a, b = (e.ns["extracted_sig"]("a::f", "src/a/lib.rs", s) for s in ("pub fn f()", "pub   fn f()"))
    assert e.ns["normalized"]([a]) == e.ns["normalized"]([b])
    assert e.ns["normalized"]([a]) != e.ns["normalized"]([e.ns["extracted_sig"]("a::f", "src/a/lib.rs", "pub fn g()")])


def case_one_hash_holds_one_content(e):
    "Harness (Codex 4, G38): `submit` refuses a second content for bytes it has already described."
    lib = "src/a/lib.rs"
    e.submit({lib: "h1"}, tests=verifies(lib, "PRD-001"), asserts={lib: [(1, "PRD-001")]})
    try:
        e.submit({lib: "h1"}, asserts={lib: [(2, "PRD-001")]})
    except AssertionError as err:
        assert "two contents" in str(err)
    else:
        assert False, "the helper took two contents under one hash"


def case_extraction_reads_the_file_not_the_declaration(e):
    "Harness (Codex 4, G39): the helper reports what the file holds, also where the declaration was withdrawn."
    lib = "src/a/lib.rs"
    sig = e.ns["sig"]("a::run", lib, "pub fn run()", ["SYS-003"])
    e.submit({lib: "h1"}, tests=verifies(lib, "PRD-001"), declared=[sig])
    s = e.submit({lib: "h2"}, declared=[], expect="reject")
    assert [f.detail for f in e.log[-1].checks[0].findings] == ["mismatch"]
    assert [z.path for z in e.ns["extract"](e.ns["overlay"](e.ns["accepted"](), s))] == ["a::run"]

# ------------------------------------------------------------------ D54: the terms


def _reviewed(e):
    "The live items whose current revision has a review that still counts."
    return {x.id for x in e.ns["active"]() if x.lifecycle == "current" and e.ns["latest_review"](x)}


def _review_all(e):
    "One pass takes in a review of every live item that has none."
    e.reconcile(reviews=[e.reply(e.ns["ref"](x)) for x in e.ns["active"]()
                         if x.lifecycle == "current" and not e.ns["latest_review"](x)])
    return _reviewed(e)


def case_a_term_binds_the_items_that_use_it(e):
    """D54: a term binds every item whose text uses one of its words, at every tier, and no other. What it
    binds holds it in the basis, and so does everything below that."""
    ns = e.ns
    e.add("INT-004", "term", text="A contact is a person the user keeps details of.", words=["contact", "contacts"])
    e.add("INT-005", "capability", text="Users keep their contacts in one place.")
    g = ns["live_graph"]()

    def bound(k):
        return "INT-004" in ns["binders"](ns["tier"](k), g, g[k])
    assert bound("PRD-001") and bound("PRD-002"), "the requirements that store and export contacts"
    assert bound("INT-005"), "an intent item is bound as well"
    assert "INT-003" not in ns["binders"]("intent", g, g["INT-005"]), "and no intent constraint binds it"
    assert not bound("USM-002") and not bound("INT-001"), "an item that does not use the word"
    assert not bound("INT-004"), "a term does not bind itself, whatever its own text says"
    assert "INT-004" in ns["inputs"](g["PRD-001"], g) and "INT-004" not in ns["inputs"](g["USM-002"], g)
    assert "INT-004" in ns["basis"]({"USM-002"}, g), "the story stands below a requirement that uses the word"
    assert "INT-004" not in ns["basis"]({"INT-001"}, g), "and the capability above the requirement does not"
    assert ns["binders"]("usm", g) == {"INT-003", "INT-004"}, "before a draft is known every term may bind it"
    assert ns["binders"]("intent", g) == {"INT-004"}


def case_a_word_is_used_whole_and_whatever_the_case(e):
    """D54, I5 `whole` and I6 `uses`: a word is used where it stands with no letter or digit beside it, whatever
    the case and however its spaces are written. A term binds by any one of its words and never itself."""
    ns = e.ns
    t = e.item("INT-004", "term", words=["contact", "review walk"])

    def uses(text):
        return ns["uses"](e.item("PRD-009", "functional_requirement", ["INT-001"], text), t)
    assert uses("The system shall store a contact.") and uses("Contact details shall stay private.")
    assert uses("The system shall store a CONTACT."), "whatever the case"
    assert uses("The system shall re-contact the user (contact, twice)."), "a hyphen or a bracket is no letter"
    assert not uses("The system shall store contacts."), "another form is another word, for the term to list"
    assert not uses("The system shall be contactless.") and not uses("The system shall read contact2.")
    assert uses("The system shall open the review\n  walk.") and uses("The Review  Walk shall end.")
    assert not uses("The system shall review the walk.") and not uses("The system shall store a name.")
    assert not ns["uses"](t, t), "its own text names it and does not bind it"
    assert ns["fold"]("  The Review\n Walk ") == "the review walk"
    assert ns["fold"]("Cafe\u0301") == ns["fold"]("CAF\u00c9") == "caf\u00e9", "normalization form C, then case"
    assert ns["whole"]("Walk", "a walk.") and not ns["whole"]("walk", "a walkway") and not ns["whole"]("walk", "sidewalk")


def case_a_change_of_meaning_in_a_term_ends_the_reviews_that_read_its_word(e):
    """D54, for the direct review: when a term changes its meaning, the review ends of every item that uses the word
    and of each parent and child of such an item. What lies further below keeps its review, although the term
    stands in its basis. A rewording that an independent review confirms ends none."""
    ns = e.ns
    e.add("INT-004", "term", text="A person the user keeps details of.", words=["contact", "contacts"])
    e.add("PRD-003", "functional_requirement", ["INT-002"], "The system shall sign users in.")
    everything = _review_all(e)
    assert everything == set(ns["live_graph"]())
    e.change("INT-004", "A person whose details the user keeps.", editorial=True)
    assert _reviewed(e) == everything, "an editorial revision of a term ends no review"
    e.change("INT-004", "A person. An organisation is an account.")
    kept = {"INT-003", "PRD-003", "USM-002", "UX-001", "SYS-003", "SYS-004"}
    assert _reviewed(e) == kept | {"INT-004"}, sorted(_reviewed(e))
    assert ns["affected"]({"INT-004"}) == set(ns["live_graph"]()) - kept
    assert all("INT-004" in ns["basis"]({k}, ns["live_graph"]()) for k in kept - {"INT-003", "PRD-003"})


def case_a_pass_asks_for_the_reviews_a_term_ended(e):
    """D54, for the direct review: the pass that makes a term's new meaning current asks for a fresh review of each
    item whose review reads its word and of no other, and asks nothing of the term itself: it took force with its
    review, and a term has nothing to derive."""
    ns = e.ns
    e.add("INT-004", "term", text="A person the user keeps details of.", words=["contact", "contacts"])
    e.add("PRD-003", "functional_requirement", ["INT-002"], "The system shall sign users in.")
    _review_all(e)
    c = _accepted(e, e.item("INT-004", "term", text="A person. An organisation is an account.",
                            words=["contact", "contacts"]))
    asked = {(q.kind, q.subjects[0].ref) for q in c.requests}
    assert not [k for k, ref in asked if ref == "INT-004"]
    assert {ref for k, ref in asked if k == "review"} == set(ns["live_graph"]()) - {
        "INT-003", "INT-004", "PRD-003", "USM-002", "UX-001", "SYS-003", "SYS-004"}
    assert not [k for k, ref in asked if k == "derive"], "a change of meaning in a word re-derives nothing by itself"


def case_a_new_term_ends_the_reviews_that_read_its_word(e):
    """D54, for the direct review: a term that arrives late binds the items that already use its word, so the reviews
    of these items, their parents and their children end as each gains an item to read. One step further below,
    and for a word that nothing uses yet, none ends."""
    ns = e.ns
    read = ("INT-001", "PRD-001", "PRD-002", "USM-001", "USM-002")
    for k in read:
        e.review(rev(e, k))
    e.add("INT-004", "term", words=["ledger"])
    assert all(ns["latest_review"](ns["current"](k)) for k in read)
    e.add("INT-005", "term", words=["contacts"])
    assert [k for k in read if ns["latest_review"](ns["current"](k))] == ["USM-002"]


def case_a_changed_story_asks_nothing_of_a_term(e):
    """D54: a story that uses a word is no parent of its term. When the story changes its meaning the pass does
    not reach the term, whose review stands."""
    ns = e.ns
    e.add("INT-004", "term", text="A person the user keeps details of.", words=["contact", "contacts"])
    e.add("USM-003", "story", ["USM-001"], "A user merges two contacts.")
    e.review(rev(e, "INT-004"))
    assert "INT-004" in ns["basis"]({"USM-003"}, ns["live_graph"]())
    e.files["USM-003"] = e.item("USM-003", "story", ["USM-001"], "A user merges two contacts and keeps the newer one.")
    c = full_pass(e, decisions=[e.decision("accept", ["USM-003"])])
    assert "INT-004" not in ids(c.requirements) and "INT-004" not in ns["affected"]({"USM-003"})
    assert ns["latest_review"](ns["current"]("INT-004"))
    assert not [q for q in c.requests if q.subjects[0].ref == "INT-004"]


def case_a_term_is_a_root_of_the_intent_tier(e):
    """D54, harness: I5 `valid_shape` takes a term as a root of the intent tier that lists its words, and
    refuses its neighbours. Only a term carries words, and a term is the parent of nothing."""
    e.add("INT-004", "term", words=["contact"])
    g = e.ns["live_graph"]()

    def fault(id, kind, parents=(), text="", **kw):
        return shape_fault(e.item(id, kind, parents, text, **kw), g, e.ns["TIERS"], e.ns["EARS_KINDS"])
    assert fault("INT-009", "term", words=["ledger", "ledgers"]) is None
    assert fault("INT-009", "term", ["INT-001"], words=["ledger"]), "a term is a root"
    assert fault("INT-009", "term", ["USM-002"], words=["ledger"]), "and no story is its parent"
    assert fault("DOM-009", "term", words=["ledger"]), "a term is of the intent tier"
    assert fault("INT-009", "term"), "a term lists its words"
    assert fault("INT-009", "term", words=["ledger", " "]) and fault("INT-009", "term", words=["ledger", ""])
    assert fault("INT-009", "term", words=["Ledger", "ledger"]), "the words are distinct whatever the case"
    assert fault("INT-009", "term", words=["review walk", "Review  walk"]), "and however their spaces are written"
    assert fault("INT-009", "term", words=["ledger", "-"]) and fault("INT-009", "term", words=["..."]), \
        "a word holds a letter or digit (Neon's review, defect 4)"
    assert fault("INT-009", "term", words=["caf\u00e9", "cafe\u0301"]), "one word in two encodings is one word"
    assert fault("INT-009", "term", words=["caf\u00e9", "cafe"]) is None
    assert fault("INT-009", "capability", words=["ledger"]), "only a term carries words"
    assert fault("SYS-009", "container", ["INT-004"], container_layer="application"), "a term is no parent"
    assert fault("DOM-009", "bounded_context", ["INT-004"]) and fault("USM-009", "story", ["USM-001", "INT-004"])


def case_each_word_belongs_to_one_term(e):
    """D54: two live terms may not share a word, whatever its case. The graph check names both, and the pending
    term that would bring the clash is held, also under a direct accept. A phrase that contains another
    term's word is a word of its own."""
    ns = e.ns
    e.add("INT-004", "term", words=["contact", "contacts"])
    e.add("INT-005", "term", words=["contact list"])
    assert not ns["structural"](ns["live_graph"](), ns["accepted"]())
    e.files["INT-006"] = e.item("INT-006", "term", words=["customer", "Contacts"])
    e.reconcile("intent", decisions=[e.decision("accept", ["INT-006"])])
    x = ns["state"](e.edit("INT-006"))
    found = [(f.check, f.disposition, f.detail, [u.ref for u in f.subjects]) for f in ns["guards"](x)]
    assert found == [("graph", "block", "word", ["INT-004", "INT-006"])], found
    assert ns["direct"](x) and not ns["approved"](x) and ns["eligibility"](x)[1] == "held"
    e.files["INT-006"] = e.item("INT-006", "term", words=["customer"])
    e.reconcile("intent", decisions=[e.decision("accept", ["INT-006"])])
    y = ns["state"](e.edit("INT-006"))
    assert not ns["guards"](y) and ns["approved"](y)


def case_a_generation_opens_on_every_term_and_keeps_those_its_items_use(e):
    """D54: before a draft is known every term may bind it, so the opening basis holds them all. The inputs
    recorded for an admitted draft hold the terms its items use, and a failed draft keeps the opening basis."""
    ns = e.ns
    e.add("INT-004", "term", words=["contact", "contacts"])
    e.add("INT-005", "term", words=["ledger"])
    root = rev(e, "INT-002")
    opening = ns["generation_basis"]("derive", "prd", [root], ns["live_graph"](), e.code)
    assert {"INT-004", "INT-005"} <= set(ids(opening.requirements))
    u, _ = e.generate("derive", "prd", [root], [e.item("PRD-009", "functional_requirement", ["INT-002"],
                                                        "The system shall keep a ledger.")])
    assert u.outcome == "ok" and "INT-005" in ids(u.inputs.requirements) and "INT-004" not in ids(u.inputs.requirements)
    u, _ = e.generate("derive", "prd", [root], [e.item("PRD-009", "functional_requirement", ["INT-001"],
                                                        "The system shall keep a ledger.")])
    assert u.outcome == "failed" and u.inputs == opening, "the draft left the trigger out of its parents"


def case_a_term_change_ends_an_inherited_approval(e):
    """D54: a pending derivation that uses a term keeps its upstream accept while the term keeps its meaning.
    A term it does not use may change freely."""
    ns = e.ns
    e.add("INT-004", "term", words=["contact", "contacts"])
    e.add("INT-005", "term", words=["ledger"])
    e.add("INT-009", "scenario", ["INT-001"])
    root = e.change("INT-001", "a capability with another meaning")
    u, _ = e.generate("derive", "intent", [root],
                      [e.item("INT-009", "scenario", ["INT-001"], "A user loses a contact.")])
    x = ns["state"](u.outputs[0])
    assert u.outcome == "ok" and ns["cascade"](x)
    assert "INT-004" in ids(u.inputs.requirements) and "INT-005" not in ids(u.inputs.requirements)
    e.change("INT-005", "another meaning of ledger")
    assert ns["cascade"](x)
    e.change("INT-004", "what contact means.", editorial=True)
    assert ns["cascade"](x)
    e.change("INT-004", "another meaning of contact")
    assert not ns["cascade"](x)


def case_a_term_change_ends_a_handoff(e):
    """D54: a handoff stays current while its slice is unchanged, and the slice holds the terms that its items
    use. A new meaning of such a term ends the handoff, and a confirmed rewording does not."""
    ns = e.ns
    e.add("INT-004", "term", words=["contact", "contacts"])
    assert handoff(e, "SYS-002").outcome == "ok"
    h = e.work[-1]
    live = lambda: ns["slice_current"](h, ns["live_graph"](), e.code)
    assert "INT-004" in ids(h.slice.requirements) and live()
    e.change("INT-004", "what contact means.", editorial=True)
    assert live()
    e.change("INT-004", "another meaning of contact")
    assert not live()


def case_an_agent_proposes_a_term_and_a_human_accepts_it(e):
    """D54: a term is a root, so no derivation writes one. An agent proposes it, upward from the story that
    needs the word, and it waits for a human's direct accept whatever a reviewer says."""
    ns = e.ns
    word = lambda: e.item("INT-009", "term", text="A person the user keeps details of.", words=["contact", "contacts"])
    u, _ = e.generate("derive", "intent", [rev(e, "INT-001")], [word()])
    assert u.outcome == "failed", "a term derives from nothing"
    u, p = e.generate("upward", "intent", [rev(e, "USM-002")], [word()], reason="the story needs the word")
    assert u.outcome == "ok" and p.tier == "intent"
    x = ns["state"](u.outputs[0])
    assert x.origin == "upward" and not ns["cascade"](x) and ns["eligibility"](x)[1] == "proposal"
    e.review(u.outputs[0])
    assert not ns["approved"](x), "model agreement only proposes"
    e.promote(u.outputs[0], accept=True)
    assert ns["current"](x.id) is x and "PRD-001" in ns["live_graph"]() and x.id in ns["inputs"](
        ns["live_graph"]()["PRD-001"], ns["live_graph"]())


def case_an_import_takes_the_terms_with_the_intent_tier(e):
    """D54: an import proposes the terms with the intent tier, and a candidate of a later tier waits for them
    as for any earlier candidate."""
    o = bare(e)
    word = o.item("INT-001", "term", words=["contact", "contacts"])
    cap = o.item("INT-002", "capability")
    req = o.item("PRD-001", "functional_requirement", ["INT-002"], "The system shall import contacts.")
    runs, outs = imported(o, [], [word, cap, req])
    assert [(u.outcome, u.tier) for u in runs] == [("ok", "intent"), ("ok", "prd")]
    w, c, r = (o.ns["state"](k) for k in outs)
    assert o.ns["import_ready"](w) and o.ns["import_ready"](c) and not o.ns["import_ready"](r)
    o.promote(outs[1], accept=True)
    assert not o.ns["import_ready"](r), "its parent is current, the term is still a candidate"
    o.promote(outs[0], accept=True)
    assert o.ns["import_ready"](r)


def case_the_words_of_a_term_are_naming_data(e):
    """D54 (Neon's review, section 4): the words of a term are naming data. A revision that changes only them
    is editorial once a review confirms the meaning. An item that keeps the binding keeps its review, and the
    items that gain or lose the binding are reviewed again. Without that review the same revision is a change
    of meaning, and every bound item is reviewed again."""
    ns = e.ns
    e.add("INT-004", "term", text="A person the user keeps details of.", words=["contact", "contacts"])
    e.add("PRD-003", "functional_requirement", ["INT-002"], "The system shall list people.")
    e.add("PRD-004", "functional_requirement", ["INT-002"], "The system shall greet each contact.")
    for k in ("PRD-001", "PRD-003", "PRD-004"):
        e.review(rev(e, k))
    t = e.change("INT-004", "A person the user keeps details of.", editorial=True, words=["contact", "people"])
    assert ns["editorial"](ns["state"](t)), "the review confirmed the meaning"

    def bound(k):
        g = ns["live_graph"]()
        return "INT-004" in ns["inputs"](g[k], g)
    kept = lambda k: bool(ns["latest_review"](ns["current"](k)))
    assert not bound("PRD-001") and bound("PRD-003") and bound("PRD-004")
    assert kept("PRD-004"), "it says `contact`, a word of the term before and after"
    assert not kept("PRD-001") and not kept("PRD-003"), "one lost the term and one gained it"
    for k in ("PRD-001", "PRD-003"):
        e.review(rev(e, k))
    t = e.change("INT-004", "A person the user keeps details of.", words=["contact", "people", "persons"])
    assert not ns["editorial"](ns["state"](t)), "no review confirmed the meaning"
    assert kept("PRD-001") and not kept("PRD-003") and not kept("PRD-004")


def case_a_removed_term_binds_nothing(e):
    """D54: a removed term leaves the graph, so it binds nothing, its word is free for another term, and the
    reviews of the items that used it end."""
    ns = e.ns
    e.add("INT-004", "term", words=["contacts"])
    e.review(rev(e, "PRD-001"))
    e.change("INT-004", "gone", removed=True)
    g = ns["live_graph"]()
    assert "INT-004" not in g and "INT-004" not in ns["basis"]({"PRD-001"}, g)
    assert not ns["latest_review"](ns["current"]("PRD-001"))
    e.add("INT-005", "term", words=["contacts"])
    assert not ns["structural"](ns["live_graph"](), ns["accepted"]())


def case_a_title_names_what_an_item_uses(e):
    """D54 (Neon's review, defect 1 and counterexample 3): an item uses a term by its title as by its text. An
    entity titled with the word is bound although its text never says it."""
    ns = e.ns
    e.add("INT-004", "term", text="A finalized demand for payment.", words=["invoice", "invoices"])
    e.add("DOM-002", "aggregate", ["DOM-001"], "Tracks what is owed.", title="Receivable")
    e.add("DOM-003", "entity", ["DOM-002"], "Identified by number, with an amount due and a due date.", title="Invoice")
    g = ns["live_graph"]()
    assert g["DOM-003"].title == "Invoice"
    assert "INT-004" in ns["inputs"](g["DOM-003"], g) and "INT-004" not in ns["inputs"](g["DOM-002"], g)
    assert not ns["uses"](e.item("DOM-009", "entity", ["DOM-002"], "Identified by number."), g["INT-004"]), \
        "no title and no word in the text"
    e.review(rev(e, "DOM-003"))
    e.change("INT-004", "A demand for payment, final or draft.", words=["invoice", "invoices"])
    assert not ns["latest_review"](ns["current"]("DOM-003")), "the entity named for the word is reviewed again"


def case_terms_may_define_each_other(e):
    """D54 (Neon's review, section 4): two terms may use each other's words. Each stands in the other's basis,
    both become current in one pass and hold a review at once, and a change of meaning in one ends the review
    of the other."""
    ns = e.ns
    use_pass(e)
    e.files["INT-004"] = e.item("INT-004", "term", text="A request that a customer places.", words=["order", "orders"])
    e.files["INT-005"] = e.item("INT-005", "term", text="A party that has placed an order.",
                                words=["customer", "customers"])
    full_pass(e, decisions=[e.decision("accept", ["INT-004", "INT-005"])])
    g = ns["live_graph"]()
    assert ns["basis"]({"INT-004"}, g) == {"INT-004", "INT-005"} == ns["basis"]({"INT-005"}, g)
    a, b = rev(e, "INT-004"), rev(e, "INT-005")
    full_pass(e, replies=[(e.reply(a), []), (e.reply(b), [])])
    status = lambda k: ns["status"](ns["current"](k), ns["findings_about"](ns["current"](k)))
    assert status("INT-004") == status("INT-005") == "ok"
    assert not [q for q in ns["outstanding"]() if q.subjects[0].ref in ("INT-004", "INT-005")]
    c = _accepted(e, e.item("INT-005", "term", text="A person or firm that has placed an order.",
                            words=["customer", "customers"]))
    assert not ns["latest_review"](ns["state"](a)), "the word it is defined with changed its meaning"
    assert sorted(q.subjects[0].ref for q in c.requests if q.kind == "review") == ["INT-004"]


def case_a_story_is_no_parent_of_the_model(e):
    """D54, harness: I5 `valid_shape` takes a model item under the product tier and its own tier, and refuses a
    story or an acceptance criterion as its parent."""
    e.add("DOM-002", "aggregate", ["DOM-001"])
    e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves a contact, the system shall confirm it.")
    g = e.ns["live_graph"]()

    def fault(id, kind, parents=(), text="", **kw):
        return shape_fault(e.item(id, kind, parents, text, **kw), g, e.ns["TIERS"], e.ns["EARS_KINDS"])
    rule = "The aggregate shall retain its owner."
    assert fault("DOM-009", "bounded_context", ["PRD-001"]) is None
    assert fault("DOM-009", "bounded_context", ["USM-002"]), "a story alone"
    assert fault("DOM-009", "bounded_context", ["PRD-001", "USM-002"]), "a story beside a requirement"
    assert fault("DOM-009", "aggregate", ["DOM-001"]) is None and fault("DOM-009", "aggregate", ["DOM-001", "USM-002"])
    assert fault("DOM-009", "entity", ["DOM-002"]) is None and fault("DOM-009", "entity", ["DOM-002", "USM-002"])
    assert fault("DOM-009", "value_object", ["DOM-002", "USM-002"])
    assert fault("DOM-009", "invariant", ["DOM-002"], rule) is None
    assert fault("DOM-009", "invariant", ["DOM-002", "PRD-001"], rule) is None, "a requirement may stand behind a rule"
    assert fault("DOM-009", "invariant", ["DOM-002", "USM-002"], rule) and fault("DOM-009", "invariant", ["DOM-002", "USM-003"], rule)
    assert fault("UX-009", "screen", ["USM-002"]) is None, "the UX tier stays below the story map"


def case_the_model_and_the_story_map_leave_each_other_alone(e):
    """D54, kept under D55 and for the direct review: a story-map item that depends on no model item stands apart from
    the model. A change of meaning in a story ends no review in the domain tier and asks nothing of it, and a
    change in the model ends no review of such a story. A change in the requirement above them reaches the first
    item below it on both sides, and no further while that one stands as written."""
    ns = e.ns
    e.add("DOM-002", "aggregate", ["DOM-001"])
    _review_all(e)
    domain = {"DOM-001", "DOM-002"}
    c = _accepted(e, e.item("USM-002", "story", ["USM-001"], "A user merges two entries of the address book."))
    assert domain <= _reviewed(e) and not domain & ns["affected"]({"USM-002"})
    assert not [q for q in c.requests if q.subjects[0].ref in domain or (q.kind, q.detail) == ("derive", "domain")]
    assert ("derive", "ux") in {(q.kind, q.detail) for q in c.requests}, "the screen below the story is derived again"
    _review_all(e)
    e.change("DOM-001", "A wider context.")
    assert {"USM-001", "USM-002"} <= _reviewed(e) and not {"USM-001", "USM-002"} & ns["affected"]({"DOM-001"})
    _review_all(e)
    e.change("PRD-001", "The system shall keep contacts.")
    assert (domain | {"USM-001", "USM-002"}) & _reviewed(e) == {"DOM-002", "USM-002"}


def case_a_handoff_reaches_the_model_through_its_governing_items(e):
    """D54, for the story delivery: a story has no component of the domain layer below it, so a handoff governed by
    the story writes the code below its screens and answers for the story's own criterion. Governed by the story and
    a bounded context, it also writes the code of the component that hosts the context."""
    e.add("SYS-005", "container", ["PRD-001"], container_layer="domain")
    e.add("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/d"], depends_on=[])
    e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves a contact, the system shall confirm it.")

    def scope(*roots):
        h = _hand(e, *roots)
        return h.write_scope, h.criteria
    assert scope("USM-002") == (["src/b"], ["USM-003"]), "the component below the story's screen, and its criterion"
    assert scope("USM-002", "USM-003") == scope("USM-002"), "naming the criterion as well adds nothing"
    assert scope("USM-002", "DOM-001") == (["src/b", "src/d"], ["USM-003"])
    assert scope("DOM-001") == (["src/d"], [])


def case_binding_errs_on_the_side_of_use(e):
    """D54 (Neon's review, counterexample 2): use is decided on the words alone, so it errs on the side of
    binding. A phrase and a word inside it both bind, and an idiom binds like a domain use. A word run together
    with letters, or joined to them by an underscore as in an identifier, is another word and does not."""
    ns = e.ns
    login = e.item("INT-004", "term", text="A user's login identity.", words=["account", "accounts"])
    bank = e.item("INT-005", "term", text="Where a payout goes.", words=["bank account", "bank accounts"])
    order = e.item("INT-006", "term", text="A request to buy.", words=["order", "orders"])

    def uses(text, t):
        return ns["uses"](e.item("PRD-009", "functional_requirement", ["INT-001"], text), t)
    pays = "The system shall pay into the seller's bank account."
    assert uses(pays, bank) and uses(pays, login), "the phrase and the word inside it"
    assert uses("The system shall take fees into account.", login), "an idiom"
    assert uses("The system shall sort entries in order to list them.", order)
    assert uses("The system shall log the account-id and the account's owner.", login), "a hyphen, an apostrophe"
    for name in ("account_id", "accountId", "_account", "account_"):
        assert not uses("The system shall log the %s on retry." % name, login), name
    assert not uses(pays, order)
    for k in (login, bank):
        e.files[k.id] = k
    e.reconcile("intent", decisions=[e.decision("accept", ["INT-004", "INT-005"])])
    assert not [f for f in ns["structural"](ns["live_graph"](), ns["accepted"]()) if f.detail == "word"], \
        "a phrase that holds another term's word shares no word with it"


def case_a_term_in_a_constraint_reaches_what_the_constraint_binds(e):
    """D54 (Neon's review, counterexample 1): an intent constraint binds every item below intent, so a term it
    uses stands in the basis of each of them, whether or not they use the word. The intent items the constraint
    does not bind stay outside."""
    ns = e.ns
    e.change("INT-003", "Keep contact data in one region.")
    e.add("INT-004", "term", text="What the user records about a person.", words=["contact data"])
    g = ns["live_graph"]()
    assert not ns["uses"](g["SYS-003"], g["INT-004"]) and "INT-004" in ns["basis"]({"SYS-003"}, g)
    reached = {k for k in g if "INT-004" in ns["basis"]({k}, g)} - {"INT-004"}
    assert reached == set(g) - {"INT-001", "INT-002", "INT-004"}


def case_a_term_ends_executable_evidence_too(e):
    """D54 (Neon's review, section 4): a requirement with accepted code and a passing test is `ok`. When a term
    arrives for a word it uses, it is `unverified` and owes a review and its evidence again. The review and the
    old code and test, run again under a handoff of the requirement, make it `ok`."""
    ns, lib = e.ns, "src/a/lib.rs"
    e.submit({lib: "h1"}, tests=verifies(lib, "PRD-001"))
    e.review(rev(e, "PRD-001"))
    full_pass(e, ["PRD-001"])
    status = lambda: ns["status"](ns["current"]("PRD-001"), ns["findings_about"](ns["current"]("PRD-001")))
    owed = lambda: sorted({q.kind for q in ns["outstanding"]() if q.subjects[0].ref == "PRD-001"})
    assert status() == "ok" and owed() == []
    use_pass(e)
    e.files["INT-004"] = e.item("INT-004", "term", text="A person the user keeps details of.", words=["contact", "contacts"])
    full_pass(e, decisions=[e.decision("accept", ["INT-004"])])
    assert status() == "unverified" and owed() == ["evidence", "review"]
    full_pass(e, replies=[(e.reply(rev(e, "PRD-001")), [])])
    assert status() == "unverified" and owed() == ["evidence"]
    e.submit({}, under=_hand(e, "PRD-001"))
    assert status() == "ok" and owed() == []


def case_a_word_is_read_whatever_its_case_or_normal_form(e):
    """D54 (Neon's second review, major 2): a word is folded by decomposing it, folding its case and composing
    it, so one word reads the same in any case and either normal form. Capital iota with dialytika and tonos
    has no single code point, and its case folding is a sequence the small letter's folding composes to. A
    combining mark continues a word, so `x` is no whole word in the mean written as x with a macron."""
    ns = e.ns
    feed = e.item("INT-004", "term", text="To give an animal its food.", words=["\u03c4\u03b1\u0390\u03b6\u03c9"])
    x = e.item("INT-005", "term", text="One observed value.", words=["x"])

    def uses(text, t):
        return bool(ns["uses"](e.item("PRD-009", "functional_requirement", ["INT-001"], text), t))
    small, capital = "\u03c4\u03b1\u0390\u03b6\u03c9", "\u03a4\u0391\u03aa\u0301\u0396\u03a9"
    assert unicodedata.normalize("NFC", small.upper()) == capital, "the capitals of the word, composed"
    for written in (small, capital, small.upper(), unicodedata.normalize("NFD", small)):
        assert uses("The system shall log each %s." % written, feed), [hex(ord(c)) for c in written]
    assert uses("The system shall plot x for each sample.", x) and uses("The system shall plot (X).", x)
    assert not uses("The system shall plot x\u0304 for each sample.", x), "a combining mark continues the word"
    assert not uses("The system shall plot \u0130 for each sample.",
                    e.item("INT-006", "term", words=["i"])), "the dotted capital folds to i and a combining dot"


def case_a_word_that_moves_between_terms_ends_what_read_it(e):
    """D54 (Neon's second review, section 4): a snapshot holds each use of a term's word. A requirement says
    `account` and `billing account`, both words of the ledger term, and `login`, a word of the identity term.
    The ledger term drops `account` and then the identity term takes it, each a confirmed rewording. Each time
    the review of the requirement ends, and so does the review of the epic below it, which says none of the
    words, though both terms stand in the basis of each throughout. A requirement that says only `ledger`
    keeps its review."""
    ns = e.ns
    ledger, identity = "A ledger of what a customer owes.", "An identity a person signs in with."
    e.add("INT-004", "term", text=ledger, words=["billing account", "account", "ledger"])
    e.add("INT-005", "term", text=identity, words=["login"])
    e.add("PRD-003", "functional_requirement", ["INT-002"],
          "When a login fails three times, the system shall lock the account on the billing account.")
    e.add("USM-003", "epic", ["PRD-003"], "The user lifts the lock.")
    e.add("PRD-004", "functional_requirement", ["INT-002"], "The system shall close each ledger monthly.")
    read, apart = ("PRD-003", "USM-003"), "PRD-004"
    kept = lambda k: bool(ns["latest_review"](ns["current"](k)))
    terms = lambda k: ns["basis"]({k}, ns["live_graph"]()) & {"INT-004", "INT-005"}
    said = lambda k: [(u.requirement, u.term, u.word) for u in ns["context"](ns["current"](k)).uses]
    for k in read + (apart,):
        e.review(rev(e, k))
    assert all(map(kept, read + (apart,)))
    assert said("USM-003") == [("PRD-003", "INT-004", "account"), ("PRD-003", "INT-004", "billing account"),
                               ("PRD-003", "INT-005", "login")], "the uses in its basis, none its own"
    t = e.change("INT-004", ledger, editorial=True, words=["billing account", "ledger"])
    assert ns["editorial"](ns["state"](t)), "a confirmed rewording"
    assert all(terms(k) == {"INT-004", "INT-005"} for k in read), "both terms still stand in each basis"
    assert not kept("PRD-003") and not kept("USM-003") and kept(apart)
    for k in read:
        e.review(rev(e, k))
    t = e.change("INT-005", identity, editorial=True, words=["login", "account"])
    assert ns["editorial"](ns["state"](t)) and all(terms(k) == {"INT-004", "INT-005"} for k in read)
    assert not kept("PRD-003") and not kept("USM-003") and kept(apart)
    assert ("PRD-003", "INT-005", "account") in said("PRD-003"), "the word now carries the other meaning"


def case_a_term_reworded_where_no_item_reads_it_ends_nothing(e):
    """D54: the uses a snapshot holds are the words an item reads, whatever their order in the term. A confirmed
    rewording that reorders a term's words, or adds a word that no item says, ends no review. One that drops a
    word an item says ends that item's review."""
    ns = e.ns
    text = "A person the user keeps details of."
    e.add("INT-004", "term", text=text, words=["contact", "contacts"])
    e.add("PRD-003", "functional_requirement", ["INT-002"], "The system shall list the contacts of each contact.")
    e.review(rev(e, "PRD-003"))
    kept = lambda: bool(ns["latest_review"](ns["current"]("PRD-003")))
    for words in (["contacts", "contact"], ["Contacts", "CONTACT"], ["contacts", "acquaintance", "contact"]):
        t = e.change("INT-004", text, editorial=True, words=words)
        assert ns["editorial"](ns["state"](t)) and kept(), words
    t = e.change("INT-004", text, editorial=True, words=["contact", "acquaintance"])
    assert ns["editorial"](ns["state"](t)) and not kept(), "the requirement said `contacts`"


def case_the_first_item_of_a_project_has_its_uses_in_the_snapshot(e):
    """D54: a snapshot holds every use between the items of a basis, the first by ID included, whether that item
    is the term or the one that says its word. A capability says `ledger` and `account`, two words of one term. The
    term drops `account`, a confirmed rewording, and the review of the capability ends."""
    text = "A ledger of what a customer owes."
    for term, reader in (("INT-001", "INT-002"), ("INT-002", "INT-001")):
        o = bare(e, e.item(term, "term", text=text, words=["ledger", "account"]),
                 e.item(reader, "capability", text="Users close the ledger of an account."))
        ns = o.ns
        o.review(rev(o, reader))
        kept = lambda: bool(ns["latest_review"](ns["current"](reader)))
        said = lambda: [(u.requirement, u.term, u.word) for u in ns["context"](ns["current"](reader)).uses]
        assert kept() and min(ns["live_graph"]()) == "INT-001"
        assert said() == [(reader, term, "account"), (reader, term, "ledger")]
        t = o.change(term, text, editorial=True, words=["ledger"])
        assert ns["editorial"](ns["state"](t)) and not kept(), (term, "first" if term == "INT-001" else "second")


def case_a_use_that_changes_ends_executable_evidence_too(e):
    """D54 (Neon's second review, section 4): evidence follows the words of its item too. A requirement with accepted
    code and a passing test is `ok`. Its term drops the word the requirement says and keeps another, a
    confirmed rewording, and the requirement is `unverified` and owes a review and its evidence again. The
    review and the old code and test, run again under a handoff of the requirement, make it `ok`."""
    ns, lib, text = e.ns, "src/a/lib.rs", "A person the user keeps details of."
    e.add("INT-004", "term", text=text, words=["contact", "contacts"])
    e.submit({lib: "h1"}, tests=verifies(lib, "PRD-001"))
    e.review(rev(e, "PRD-001"))
    full_pass(e, ["PRD-001"])
    status = lambda: ns["status"](ns["current"]("PRD-001"), ns["findings_about"](ns["current"]("PRD-001")))
    owed = lambda: sorted({q.kind for q in ns["outstanding"]() if q.subjects[0].ref == "PRD-001"})
    assert status() == "ok" and owed() == [] and _evidence(e, "PRD-001") == ["t1"]
    t = e.change("INT-004", text, editorial=True, words=["contact"])
    assert ns["editorial"](ns["state"](t)) and _evidence(e, "PRD-001") == [], "the requirement said `contacts`"
    full_pass(e, ["PRD-001"])
    assert status() == "unverified" and owed() == ["evidence", "review"]
    use_pass(e)
    full_pass(e, replies=[(e.reply(rev(e, "PRD-001")), [])])
    assert status() == "unverified" and owed() == ["evidence"]
    e.submit({}, under=_hand(e, "PRD-001"))
    assert status() == "ok" and owed() == []


def case_story_map_and_ux_work_rest_on_the_model_they_depend_on(e):
    """D55, for the direct review: the domain tier stands above the story map, and UX below it. A story-map or UX item
    depends on the model items it relies on. The dependency stands in its basis and in that of everything below
    it. Its own review reads the dependency with its domain children and ends when one of them arrives or changes
    meaning. No review below it reads them, and none there ends. Every bounded context is a common item of
    story-map and UX work, and no other model item is. The model reads no story, and a story's change reaches no
    model item."""
    ns = e.ns
    e.add("DOM-002", "aggregate", ["DOM-001"], "Changed as one unit.")
    e.add("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold at least one address.")
    e.add("DOM-004", "entity", ["DOM-002"], "Identified by its number.")
    e.add("DOM-005", "value_object", ["DOM-002"], "A postal address.")
    e.add("DOM-006", "bounded_context", ["PRD-002"], "Another part of the business.")
    e.add("DOM-007", "aggregate", ["DOM-006"], "Changed apart from the first.")
    e.add("USM-002", "story", ["USM-001"], "A user saves a contact.", depends_on=["DOM-002"])
    e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves, the system shall confirm it.",
          depends_on=["DOM-003"])
    e.add("UX-002", "interaction", ["UX-001", "USM-003"], "When a user saves, the screen shall show the address.",
          depends_on=["DOM-005"])
    g, a = ns["live_graph"](), ns["accepted"]()
    assert not [f for f in ns["structural"](g, a) if f.disposition == "block"], "the graph takes these dependencies"
    read = lambda p: {r.id for r in p.common + p.near + p.targets}
    pack = lambda k: ns["review_pack"](ns["current"](k))
    common = lambda k: {r.id for r in pack(k).common}
    model = lambda ks: {k for k in ks if ns["tier"](k) == "domain"}
    basis = lambda k: ns["basis"]({k}, g)
    # the basis: what an item depends on, and no more of the model
    assert model(basis("USM-002")) == {"DOM-001", "DOM-002"} and model(basis("USM-003")) == {"DOM-001", "DOM-002", "DOM-003"}
    assert model(basis("UX-001")) == {"DOM-001", "DOM-002"}, "a screen inherits what its story depends on"
    assert model(basis("UX-002")) == {"DOM-001", "DOM-002", "DOM-003", "DOM-005"}
    assert not {k for k in basis("DOM-002") | basis("DOM-003") if ns["tier"](k) in ("usm", "ux")}
    # the reading of a review: contexts for all, then the item's own dependencies with their domain children
    contexts = {"DOM-001", "DOM-006"}
    for k in ("USM-001", "USM-002", "USM-003", "UX-001", "UX-002"):
        assert model(common(k)) == contexts, k
    for k in ("PRD-001", "DOM-002", "INT-001"):
        assert not model(common(k)), k
    assert model(read(pack("USM-002"))) == contexts | {"DOM-002", "DOM-003", "DOM-004", "DOM-005"}
    assert model(read(pack("USM-003"))) == contexts | {"DOM-003"}, "neither its story's aggregate nor the interaction's part"
    assert model(read(pack("UX-001"))) == contexts and model(read(pack("UX-002"))) == contexts | {"DOM-005"}
    assert "DOM-004" in ns["exposed"](g["USM-002"], g) and not ns["exposed"](g["USM-003"], g), "a rule has no children"
    for t in ("usm", "ux"):
        derive = ns["pack_for"]("derive", t, [rev(e, "USM-002", 2)], ns["capture"]({"USM-002"}, g, a), g, a)
        assert model(read(derive)) >= {"DOM-002", "DOM-003", "DOM-004", "DOM-005"}, "what is derived below the story"
        assert "DOM-007" not in read(derive)
    for k in ("DOM-002", "DOM-003"):
        assert not {j for j in read(pack(k)) if ns["tier"](j) in ("usm", "ux")}, "the model reads no story"
    # the reach
    below = {"USM-001", "USM-002", "USM-003", "UX-001", "UX-002"}
    assert below | {"DOM-002", "DOM-003"} <= _review_all(e)
    e.change("DOM-003", "The aggregate shall hold at least two addresses.")
    assert below - _reviewed(e) == {"USM-002", "USM-003"}, "what depends on the rule or on its aggregate"
    _review_all(e)
    e.change("DOM-003", "The aggregate shall hold two addresses or more.", editorial=True)
    assert below <= _reviewed(e), "a rewording reopens nothing"
    e.add("DOM-008", "invariant", ["DOM-002"], "The aggregate shall hold at most ten addresses.")
    assert below - _reviewed(e) == {"USM-002"}, "a new rule reopens what depends on its aggregate, and that alone"
    assert "DOM-002" not in _reviewed(e), "and the aggregate, as its parent"
    assert "USM-002" in ns["affected"]({"DOM-008"}) and not {"USM-003", "UX-001", "UX-002"} & ns["affected"]({"DOM-008"})
    assert "DOM-008" in read(pack("USM-002")), "and the review that follows reads it"
    _review_all(e)
    e.add("DOM-009", "aggregate", ["DOM-006"], "A third unit.")
    assert below <= _reviewed(e), "nothing here depends on that context"
    _review_all(e)
    e.add("USM-002", "story", ["USM-001"], "A user saves a contact and its address.", depends_on=["DOM-002"])
    assert model(ns["live_graph"]()) <= _reviewed(e) and not model(ns["affected"]({"USM-002"})), "a story reaches no model item"


def case_a_dependency_on_the_model_runs_from_the_story_map_and_ux_alone(e):
    """D55: M3 `depends on` runs from a story-map or UX item to a domain item, beside the dependencies among
    components and external systems. I7 `structural` blocks a story or a screen that depends on anything else
    and a component that depends on a model item, and I5 `valid_shape` refuses the field on a model item, a
    requirement and a term."""
    ns = e.ns

    def held(act):
        "Why the canon keeps the edit from becoming current, on a project of its own."
        o = project(e.source)
        o.add("DOM-002", "aggregate", ["DOM-001"], "Changed as one unit.")
        o.add("SYS-005", "external_system", ["PRD-001"], "The postal service.")
        try:
            act(o)
        except AssertionError as err:
            return str(err)
        return ""
    story = lambda *ks: lambda o: o.add("USM-002", "story", ["USM-001"], "A user saves a contact.", depends_on=list(ks))
    assert held(story("DOM-001", "DOM-002")) == ""
    assert "('dependency', 'SYS-005')" in held(story("DOM-002", "SYS-005")), "an external system is the system design's"
    assert "('dependency', 'SYS-002')" in held(story("SYS-002")) and "('dependency', 'USM-001')" in held(story("USM-001"))
    assert "('dependency', 'PRD-001')" in held(story("PRD-001")), "a requirement is a parent, where the kinds allow it"
    screen = lambda *ks: lambda o: o.add("UX-001", "screen", ["USM-002"], "The contact form.", depends_on=list(ks))
    assert held(screen("DOM-002")) == "" and "('dependency', 'USM-002')" in held(screen("DOM-002", "USM-002"))
    part = lambda *ks: lambda o: o.add("SYS-002", "component", ["SYS-001", "PRD-001"], "Stores contacts.",
                                       owns=["src/a"], depends_on=list(ks))
    assert held(part("SYS-004", "SYS-005")) == ""
    assert "('dependency', 'DOM-002')" in held(part("SYS-004", "DOM-002")), "a component reaches the model as its parent"
    e.add("DOM-002", "aggregate", ["DOM-001"], "Changed as one unit.")
    g = ns["live_graph"]()
    fault = lambda i: shape_fault(i, g, ns["TIERS"], ns["EARS_KINDS"])
    assert fault(e.item("USM-002", "story", ["USM-001"], depends_on=["DOM-002"])) is None
    assert fault(e.item("DOM-003", "entity", ["DOM-002"], depends_on=["DOM-001"])), "the model depends on nothing"
    assert fault(e.item("PRD-003", "functional_requirement", ["INT-001"], "The system shall sort.", depends_on=["DOM-002"]))
    assert fault(e.item("INT-004", "term", text="A person.", words=["contact"], depends_on=["DOM-002"]))


def case_a_reason_for_being_untestable_is_read_for_terms_too(e):
    """D54 (Neon's third review, section 1): the stated reason why an EARS item is untestable stands in for
    its tests, so a term binds the item that says one of its words there. A requirement whose reason says
    `sandbox` is bound by the term of that word, though its text says none. When that term drops the word and
    another term takes it, each a confirmed rewording, the requirement's review ends each time."""
    ns = e.ns
    one, two = "An isolated copy of the product.", "The environment before release."
    e.add("INT-004", "term", text=one, words=["sandbox", "harness"])
    e.add("INT-005", "term", text=two, words=["staging"])
    e.add("PRD-003", "functional_requirement", ["INT-002"], "When power is lost, the system shall keep its state.",
          untestable_reason="Power loss cannot be produced in the sandbox.")
    g = ns["live_graph"]()
    assert ns["uses"](g["PRD-003"], g["INT-004"]) == ["sandbox"] and not ns["uses"](g["PRD-003"], g["INT-005"])
    assert "INT-004" in ns["inputs"](g["PRD-003"], g) and "INT-005" not in ns["basis"]({"PRD-003"}, g)
    kept = lambda: bool(ns["latest_review"](ns["current"]("PRD-003")))
    e.review(rev(e, "PRD-003"))
    t = e.change("INT-004", one, editorial=True, words=["harness"])
    assert ns["editorial"](ns["state"](t)) and not kept(), "the reason said `sandbox`"
    e.review(rev(e, "PRD-003"))
    t = e.change("INT-005", two, editorial=True, words=["staging", "sandbox"])
    assert ns["editorial"](ns["state"](t)) and not kept(), "the word now carries the other meaning"



def case_a_criterion_and_an_invariant_delivered_together_stand_alone(e):
    """D54, for the joined trial: a story's criterion and an invariant of the model that it does not depend on are
    delivered under one handoff. The invariant changes its meaning, and the criterion keeps its evidence. It keeps it
    through a delivery of the model alone, which has to run the criterion's test again and pass it."""
    ns = e.ns
    b, d, tb, td = "src/b/lib.rs", "src/d/lib.rs", "src/b/tests/lib.rs", "src/d/tests/lib.rs"
    model, both = ("DOM-001", "DOM-002", "DOM-003"), ("USM-002", "USM-003", "DOM-001", "DOM-002", "DOM-003")
    e.add("SYS-005", "container", ["PRD-001"], container_layer="domain")
    e.add("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/d"], depends_on=[])
    e.add("USM-003", "acceptance_criterion", ["USM-002"],
          "When a user merges two contacts, the system shall keep both addresses.")
    e.add("DOM-002", "aggregate", ["DOM-001"])
    e.add("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold at least one address.")

    def status(k):
        return ns["status"](ns["current"](k), ns["findings_about"](ns["current"](k)))
    rule = lambda id: {td: [(id, [d], ["ears:DOM-003"])]}
    e.submit({b: "h1", d: "h1"}, under=_hand(e, *both),
             tests={tb: [("t_criterion", [b, d], ["ears:USM-003"])], **rule("t_invariant")})
    for k in both:
        e.review(rev(e, k))
    full_pass(e, both)
    assert status("USM-003") == "ok" and status("DOM-003") == "ok"
    e.change("DOM-003", "The aggregate shall hold exactly one address.")
    full_pass(e, both)
    assert status("USM-003") == "ok" and _evidence(e, "DOM-003") == []
    e.submit({d: "h2"}, under=_hand(e, *model), tests=rule("t_invariant2"), failing=("t_criterion",), expect="reject")
    assert _refused(e) == ["test failed"], "the criterion's test runs on the code the model items change"
    e.submit({d: "h2"}, under=_hand(e, *model), tests=rule("t_invariant2"))
    assert _evidence(e, "DOM-003") == ["t_invariant2"] and _evidence(e, "USM-003") == ["t_criterion"]
    assert status("USM-003") == "ok"


# ------------------------------------------------------------------ D55: what depends on the model


def _modelled(e):
    """Give the standard project a model and what rests on it: an aggregate with an invariant and an entity, a
    story that depends on the aggregate and a criterion of that story that depends on the invariant."""
    e.add("DOM-002", "aggregate", ["DOM-001"], "Changed as one unit.")
    e.add("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold at least one address.")
    e.add("DOM-004", "entity", ["DOM-002"], "Identified by its number.")
    e.add("USM-002", "story", ["USM-001"], "A user saves a contact.", depends_on=["DOM-002"])
    e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves, the system shall confirm it.",
          depends_on=["DOM-003"])


def _now(e, id):
    "The ref of the item's current revision."
    return e.ns["ref"](e.ns["current"](id))


def _lost(e, act):
    "The live items whose review the act ends: all are reviewed first."
    before = _review_all(e)
    act()
    return before & set(e.ns["live_graph"]()) - _reviewed(e)


def _hand(e, *roots, tier="system"):
    "A handoff governed by the current revisions of the items."
    e.drafts.append(e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    assert e.ns["generate"]("handoff", tier, [_now(e, k) for k in roots]).outcome == "ok"
    return e.work[-1]


def case_contract_work_reads_the_signatures_of_its_own_tier(e):
    """D55: a generation at the story-map or UX tier reads no declared signature of a domain item it depends on.
    It reads those of its targets and of near items of its own tier. Domain work reads the domain's, and
    system-design work and a handoff those of every near item, a handoff at whatever tier it was asked for. A
    review reads those of its target alone."""
    ns, lib = e.ns, "src/b/lib.rs"
    _modelled(e)
    e.add("UX-001", "screen", ["USM-002"], "The contact form.", depends_on=["DOM-002"])
    e.add("UX-002", "screen", ["USM-002"], "The contact list.")
    made = {"unit": "DOM-002", "rule": "DOM-003", "part": "DOM-004", "form": "UX-001", "list": "UX-002"}
    e.submit({lib: "h1"}, tests=verifies(lib, "PRD-001", "DOM-003"),
             declared=[ns["sig"](f"b::{n}", lib, f"pub fn {n}()", [k]) for n, k in made.items()])
    shown = lambda p: {d.path[3:] for d in p.signatures}
    near = lambda p: {k for k in ids(p.near + p.targets) if k in made.values()}

    def reads(task, tier, root):
        _, p = e.generate(task, tier, [_now(e, root)], [], reason="none")
        assert near(p) & {"DOM-002", "DOM-003"}, "every one of these packs holds a domain item that a signature realizes"
        return shown(p)
    model, screens = {"unit", "rule", "part"}, {"form", "list"}
    for task in ("derive", "agent", "upward"):
        assert reads(task, "usm", "USM-002") == set() == reads(task, "usm", "USM-003"), task
        assert reads(task, "ux", "UX-001") == screens == reads(task, "ux", "USM-002"), task
        assert reads(task, "domain", "DOM-002") == model, task
        assert reads(task, "system", "UX-001") == {"form"} | model, "a sibling is near at the task's own tier alone"
    assert shown(_hand(e, "USM-002").pack) == model | screens
    assert not _hand(e, "USM-003").write_scope and shown(e.work[-1].pack) == {"rule"}, "none is in a write scope"
    assert shown(_hand(e, "USM-003", tier="usm").pack) == {"rule"}, "the task decides, not the tier it was asked for"
    for k in ("USM-001", "USM-002", "USM-003", "DOM-001"):
        assert shown(ns["review_pack"](ns["current"](k))) == set(), k
    for n, k in made.items():
        assert shown(ns["review_pack"](ns["current"](k))) == {n}, k


def case_a_handoff_holds_the_work_to_the_rules_its_governing_items_depend_on(e):
    """D55 with M7, for the story delivery: a handoff governed by a story whose criterion depends on an invariant has
    the invariant among its completion criteria. A submission that leaves the invariant without a test is rejected,
    and one with a test naming it is accepted. An invariant that is only covered, as a child of the aggregate the
    story depends on, is read and is no completion criterion."""
    lib = "src/b/lib.rs"
    _modelled(e)
    e.add("DOM-005", "invariant", ["DOM-002"], "The aggregate shall have one owner.")
    h = _hand(e, "USM-002")
    assert h.criteria == ["DOM-003", "USM-003"] and h.write_scope == ["src/b"]
    assert "DOM-005" in ids(h.pack.near) and "DOM-005" not in ids(h.slice.requirements), "covered, and read"
    e.submit({lib: "h1"}, under=h, tests=verifies(lib, "USM-003"), expect="reject")
    assert [(f.detail, [u.ref for u in f.subjects]) for f in e.log[-1].checks[0].findings] == [("tests", ["DOM-003"])]
    e.submit({lib: "h1"}, under=_hand(e, "USM-002"), tests=verifies(lib, "USM-003", "DOM-003"))


def case_a_removed_domain_item_blocks_what_depends_on_it(e):
    """D55: when a domain item is removed, each item that still depends on it is in `drift` and owes a repair, and
    a rewrite that keeps the dependency is held. It is free again once the dependency goes or the item returns.
    A removed aggregate exposes none of the children it leaves behind."""
    ns = e.ns
    _modelled(e)
    e.add("USM-004", "acceptance_criterion", ["USM-002"], "When a user saves twice, the system shall save once.",
          depends_on=["DOM-003"])
    status = lambda k: ns["status"](ns["current"](k), ns["findings_about"](ns["current"](k)))
    found = lambda: sorted((f.disposition, f.detail, f.subjects[0].ref)
                           for f in ns["structural"](ns["live_graph"](), ns["accepted"]()))
    e.files["DOM-003"] = None
    c = full_pass(e, decisions=[e.decision("accept", ["DOM-003"])])
    gone = ("missing", "DOM-003")
    assert found() == [("block", gone, "USM-003"), ("block", gone, "USM-004")] and status("USM-002") != "drift"
    assert status("USM-003") == status("USM-004") == "drift"
    assert {q.subjects[0].ref for q in c.requests if q.kind == "repair"} == {"USM-003", "USM-004"}
    says = "When a user saves, the system shall say so."

    def rewrite(*ks):
        e.files["USM-003"] = e.item("USM-003", "acceptance_criterion", ["USM-002"], says, depends_on=list(ks))
        return full_pass(e, decisions=[e.decision("accept", ["USM-003"])]).promoted
    assert rewrite("DOM-003") == [] and ns["eligibility"](ns["pending"]("USM-003")[0])[1] == "held"
    assert [t.id for t in rewrite()] == ["USM-003"] and status("USM-003") == "unverified"
    assert found() == [("block", gone, "USM-004")]
    e.files["DOM-003"] = e.item("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold at least one address.")
    full_pass(e, decisions=[e.decision("accept", ["DOM-003"])])
    assert found() == [] and status("USM-004") == "unverified"
    e.change("DOM-002", "gone", removed=True)
    g = ns["live_graph"]()
    assert g["DOM-004"].derives_from == ["DOM-002"] == g["USM-002"].depends_on and not ns["exposed"](g["USM-002"], g)
    assert "DOM-004" not in ids(ns["context"](ns["current"]("USM-002")).requirements)


def case_a_changed_dependency_reaches_both_of_its_ends(e):
    """D55, M5 relation class: when a story takes on, moves or drops a dependency, the pass reaches the story, the
    former and the new target and whatever else depends on them. The review of the story ends, and that of no
    model item does."""
    ns = e.ns
    _modelled(e)
    e.add("DOM-005", "aggregate", ["DOM-001"], "A unit of its own.")
    e.add("DOM-006", "invariant", ["DOM-005"], "The unit shall keep its owner.")
    e.add("USM-004", "story", ["USM-001"], "A user deletes a contact.", depends_on=["DOM-005"])
    model = {"DOM-001", "DOM-002", "DOM-003", "DOM-004", "DOM-005", "DOM-006"}
    first, second = {"DOM-002", "DOM-003", "DOM-004"}, {"DOM-005", "DOM-006", "USM-004"}
    for ks, reached, apart in ((["DOM-005"], first | second, set()), (["DOM-005", "DOM-002"], first, second),
                               (["DOM-002"], second, set()), ([], first, second), (["DOM-005"], second, first)):
        before = _review_all(e)
        e.files["USM-002"] = e.item("USM-002", "story", ["USM-001"], "A user saves a contact.", depends_on=ks)
        c = full_pass(e, decisions=[e.decision("accept", ["USM-002"])])
        scope = set(ids(c.requirements))
        assert {"USM-002", "USM-003", "UX-001"} | reached <= scope and not apart & scope, (ks, sorted(scope))
        lost = before - _reviewed(e)
        assert "USM-002" in lost and not lost & (model | {"USM-004"}), (ks, sorted(lost))


def case_a_draft_depends_on_items_of_its_pack(e):
    """D55 with M2 Generation: a story derived under an epic may depend on any bounded context, which its pack holds
    as a common item, and on an aggregate that the epic's dependency exposes. An aggregate of another context
    stands outside the pack, and a draft that depends on it is refused until the task takes the aggregate among
    its governing items. So does an invariant of the exposed aggregate."""
    e.add("DOM-002", "aggregate", ["DOM-001"], "Changed as one unit.")
    e.add("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold at least one address.")
    e.add("DOM-006", "bounded_context", ["PRD-002"], "Another part of the business.")
    e.add("DOM-007", "aggregate", ["DOM-006"], "Changed apart from the first.")
    e.add("USM-001", "epic", ["PRD-001"], "Keeping contacts.", depends_on=["DOM-001"])

    def drafted(on, *more):
        u, p = e.generate("derive", "usm", [_now(e, k) for k in ("USM-001", *more)],
                          [e.item("USM-merge", "story", ["USM-001"], "A user merges two contacts.", depends_on=on)])
        assert (u.outcome == "ok") == (set(on) <= set(ids(p.common + p.near + p.targets)))
        assert u.outcome == "failed" or not e.ns["guards"](e.ns["state"](u.outputs[0]))
        return u.outcome
    assert drafted(["DOM-001", "DOM-006", "DOM-002"]) == "ok"
    assert drafted(["DOM-007"]) == "failed" == drafted(["DOM-002", "DOM-007"])
    assert drafted(["DOM-007"], "DOM-007") == "ok", "once the task takes the aggregate"
    assert drafted(["DOM-003"]) == "failed" and drafted(["DOM-003"], "DOM-002") == "ok"


def case_an_imported_story_waits_for_the_model_it_depends_on(e):
    """D55 with M8 Import: a story-map candidate depends on a domain candidate of an earlier draft and becomes ready
    once that candidate is in force. Where the domain candidate is turned down, the story stays held to the
    revision it used (D56): another item written under that ID does not release it, and a fresh candidate is due."""
    def scanned(o):
        items = [o.item("PRD-req", "functional_requirement", ["INT-001"], "The system shall import contacts."),
                 o.item("DOM-part", "bounded_context", ["PRD-req"]), o.item("DOM-unit", "aggregate", ["DOM-part"]),
                 o.item("USM-epic", "epic", ["PRD-req"]),
                 o.item("USM-one", "story", ["USM-epic"], "A user imports a file.", depends_on=["DOM-unit"])]
        runs, outs = imported(o, [rev(o, "INT-001")], items)
        assert [(u.outcome, u.tier) for u in runs] == [("ok", "prd"), ("ok", "domain"), ("ok", "usm")]
        return outs
    ready = lambda o, k: o.ns["import_ready"](o.ns["state"](k))
    req, part, unit, epic, one = scanned(e)
    assert e.ns["revision_view"](e.ns["state"](one)).depends_on == [unit.id], "the permanent ID, not the label"
    for k in (req, part):
        e.promote(k, accept=True)
    assert ready(e, unit) and not ready(e, epic) and not ready(e, one), "a candidate of the domain is pending"
    e.promote(unit, accept=True)
    assert ready(e, epic) and not ready(e, one)
    e.promote(epic, accept=True)
    assert ready(e, one) and not e.ns["holds"](e.ns["state"](one))
    e.promote(one, accept=True)
    o = project(e.source)
    e.others.append(o)
    req, part, unit, epic, one = scanned(o)
    for k in (req, part):
        o.promote(k, accept=True)
    o.decide(o.decision("reject", [unit], redirect=[unit.id], reason="no unit of ours"))
    o.promote(epic, accept=True)
    x = o.ns["state"](one)
    assert not ready(o, one) and [f.detail for f in o.ns["guards"](x)] == [("missing", unit.id)]
    o.add(unit.id, "aggregate", [part.id], "Another unit, written by hand.")
    assert not o.ns["guards"](x) and not ready(o, one), "the story never read this unit"
    assert "resolve earlier tiers or replace from current parents" in o.ns["holds"](x)
    assert len(o.ns["holds"](x)) == 1 and not o.ns["approved"](x)


def case_an_imported_story_waits_for_each_model_item(e):
    """D56: an imported story depends on two aggregates of an earlier draft. One takes force and the other is turned
    down, and another item is written under the ID of that one. The story is ready in neither order of the two."""
    for order in (["DOM-one", "DOM-two"], ["DOM-two", "DOM-one"]):
        o = project(e.source)
        e.others.append(o)
        items = [o.item("PRD-req", "functional_requirement", ["INT-001"], "The system shall import contacts."),
                 o.item("DOM-part", "bounded_context", ["PRD-req"]), o.item("DOM-one", "aggregate", ["DOM-part"]),
                 o.item("DOM-two", "aggregate", ["DOM-part"]), o.item("USM-epic", "epic", ["PRD-req"]),
                 o.item("USM-one", "story", ["USM-epic"], "A user imports a file.", depends_on=order)]
        _, (req, part, one, two, epic, story) = imported(o, [rev(o, "INT-001")], items)
        for k in (req, part, one):
            o.promote(k, accept=True)
        o.decide(o.decision("reject", [two], redirect=[two.id], reason="no such unit"))
        o.promote(epic, accept=True)
        o.add(two.id, "aggregate", [part.id], "Another unit, written by hand.")
        x = o.ns["state"](story)
        assert not o.ns["guards"](x) and not o.ns["import_ready"](x), order


def case_a_covered_child_reworded_ends_no_review(e):
    """D55: an item that depends on an aggregate keeps its review when a child of the aggregate is reworded and the
    review of that edit confirms the meaning. A human's decision record about that child ends it, as a record
    about any item a review covers does: the reviews of the child, of its aggregate and of the story that
    depends on the aggregate end, the pass asks for the three again, and what lies below the story stands."""
    _modelled(e)
    assert _lost(e, lambda: e.change("DOM-004", "Known by its number.", editorial=True)) == set()
    told = {"DOM-002", "DOM-004", "USM-002"}
    assert _lost(e, lambda: e.record("PDR-001", ["DOM-004"], "why a number and no name")) == told
    c = full_pass(e)
    assert {q.subjects[0].ref for q in c.requests if q.kind == "review"} == told == set(ids(c.requirements))


def case_a_screen_inherits_a_dependency_in_its_basis_and_not_in_its_review(e):
    """D55, for the direct review: a screen has its story's dependency in its basis, and its review does not rest on
    it. A change of meaning in the aggregate ends the reviews of the aggregate's parent and children and of the
    story, and the screen's stands. A new child of the aggregate ends the story's review and not the screen's,
    unless the screen depends on the aggregate itself."""
    ns = e.ns
    _modelled(e)
    part = lambda n: lambda: e.add(f"DOM-00{n}", "value_object", ["DOM-002"], "A postal address.")
    assert "DOM-002" in ns["basis"]({"UX-001"}, ns["live_graph"]()) and not ns["live_graph"]()["UX-001"].depends_on
    assert _lost(e, part(5)) == {"DOM-002", "USM-002"}
    assert _lost(e, lambda: e.change("DOM-002", "Changed and deleted as one unit.")) == {
        "DOM-001", "DOM-003", "DOM-004", "DOM-005", "USM-002"}
    e.add("UX-001", "screen", ["USM-002"], "The contact form.", depends_on=["DOM-002"])
    assert _lost(e, part(6)) == {"DOM-002", "USM-002", "UX-001"}


def case_a_pass_asks_for_the_reviews_a_new_rule_ends(e):
    """D55, M5 Propagation, for the direct review: after a new invariant arrives, the pass reaches it, its parents and
    each item that depends on its aggregate, asks for their reviews and derives nothing. It reaches nothing below
    those items and no parent of theirs. When a requirement behind a covered invariant changes its meaning, the
    pass asks for the reviews of the requirement's parent and the invariant. The dependents of the aggregate
    follow once the invariant is written anew. An item that a human rewrites has its review already."""
    _modelled(e)
    e.add("USM-004", "story", ["USM-001"], "A user deletes a contact.")
    e.add("UX-002", "interaction", ["UX-001", "USM-003"], "When a user saves, the screen shall show the address.",
          depends_on=["DOM-002"])
    reached = {"DOM-005", "DOM-002", "PRD-002", "USM-002", "UX-002"}
    asked = lambda c, kind: {q.subjects[0].ref for q in c.requests if q.kind == kind}
    rule = lambda n: e.item("DOM-005", "invariant", ["DOM-002", "PRD-002"], f"The aggregate shall hold {n} addresses.")
    _review_all(e)
    e.files["DOM-005"] = rule("ten")
    c = full_pass(e, decisions=[e.decision("accept", ["DOM-005"])])
    assert asked(c, "review") == reached == set(ids(c.requirements)) and not asked(c, "derive")
    _review_all(e)
    c = _accepted(e, e.item("PRD-002", "functional_requirement", ["INT-002"], "The system shall export names."))
    assert asked(c, "review") == {"INT-002", "DOM-005"}
    _review_all(e)
    c = _accepted(e, rule("twenty"))
    assert asked(c, "review") == reached - {"DOM-005"}


def case_a_system_requirement_stays_below_the_contract_it_serves(e):
    """D57 with M2 Basis: nothing in system design stands in the basis of a contract item. A system requirement
    that names an aggregate and the component it holds for stands in the basis of the component and of the
    component's interface, and in no basis of the aggregate or of a story that depends on it. A change of its
    meaning ends the review of the aggregate, which covers its children, and no review of the story, its criterion
    or its screen. Neither does a change of the component. Until D57 either change ended all four."""
    ns = e.ns
    _modelled(e)
    system = lambda k: {j for j in ns["basis"]({k}, ns["live_graph"]()) if ns["tier"](j) == "system"}
    e.add("SYS-005", "system_requirement", ["SYS-002", "DOM-002"], "The component shall store each unit whole.")
    assert not any(system(k) for k in ns["live_graph"]() if ns["tier"](k) != "system"), "no contract item rests on the design"
    assert "SYS-005" in system("SYS-002") and "SYS-005" in system("SYS-003")
    assert "SYS-005" not in ids(ns["review_pack"](ns["current"]("USM-002")).near)
    lost = _lost(e, lambda: e.change("SYS-005", "The component shall store each unit in one row."))
    assert {"DOM-002", "SYS-002", "SYS-003"} <= lost and not lost & {"USM-002", "USM-003", "UX-001"}, lost
    lost = _lost(e, lambda: e.change("SYS-002", "Another component."))
    assert "SYS-003" in lost and not lost & {"USM-002", "USM-003", "UX-001"}, lost


def case_a_design_item_brings_its_requirements_as_written(e):
    """D57 with M2 Basis, for the direct review: each system-design item in a basis brings its child interfaces and
    system requirements, as written, and each one a review reads as a parent or dependency does the same. When the
    product requirement behind such a system requirement changes its meaning, the review of the system requirement
    ends and that of a component that depends on its component stands. That one ends once the system requirement is
    written anew, and the review of its own interface stands. A delivery to the dependent component answers for the
    system requirement, which is EARS, and not for the product requirement behind it."""
    ns = e.ns
    e.add("SYS-005", "system_requirement", ["SYS-004", "PRD-002"], "The component shall export contacts nightly.")
    basis = lambda k: ns["basis"]({k}, ns["live_graph"]())
    assert {"SYS-005", "SYS-003"} <= basis("SYS-002") and not {"PRD-002", "INT-002"} & basis("SYS-002")
    assert {"PRD-002", "INT-002", "SYS-004"} <= basis("SYS-005") and "SYS-002" not in basis("SYS-004")
    assert {k for k in basis("SYS-002") if ns["is_ears"](ns["live_graph"]()[k])} == {"PRD-001", "SYS-005"}
    lost = _lost(e, lambda: e.change("PRD-002", "The system shall export contacts and notes."))
    assert lost == {"INT-002", "SYS-005"}, lost
    lost = _lost(e, lambda: e.change("SYS-005", "The component shall export contacts and notes nightly."))
    assert lost == {"SYS-004", "PRD-002", "SYS-002"}, lost


def case_a_design_item_without_its_contract_parent_keeps_its_requirements(e):
    """D57 with M2 Basis: a removal leaves a container without its only contract parent, and nothing binds it. Its
    basis is the container with its system requirement."""
    o = Engine(e.source)
    e.others.append(o)
    o.start()
    o.add("INT-001", "capability")
    o.add("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts.")
    o.add("SYS-001", "container", ["PRD-001"], container_layer="application")
    o.add("SYS-002", "system_requirement", ["SYS-001"], "The service shall answer in one second.")
    o.change("PRD-001", "gone", removed=True)
    assert o.ns["basis"]({"SYS-001"}, o.ns["live_graph"]()) == {"SYS-001", "SYS-002"}


def case_a_design_change_reaches_no_pending_contract_derivation(e):
    """D57: a product requirement has a system requirement of one component below it. That requirement stands in no
    basis of another component under the same product requirement, so a delivery to that one owes it no test. A
    story derived while it stands records no design item among its sources, and keeps its upstream accept when
    the component changes."""
    ns = e.ns
    e.add("SYS-005", "system_requirement", ["SYS-002", "PRD-001"], "The component shall store each contact once.")
    assert "SYS-005" not in ns["basis"]({"SYS-004"}, ns["live_graph"]())
    e.add("USM-010", "story", ["USM-001"], "A user exports contacts.")
    root = e.change("USM-001", "an epic with another meaning")
    story = e.item("USM-010", "story", ["USM-001"], "A user exports a contact.")
    u, _ = e.generate("derive", "usm", [root], [story])
    x = ns["state"](u.outputs[0])
    assert ns["cascade"](x) and not any(ns["tier"](k.id) == "system" for k in x.sources.requirements)
    e.change("SYS-002", "Another component.")
    assert ns["cascade"](x), "the design is no source of a contract revision"


def case_a_rewrite_after_a_rule_changed_takes_the_accept_of_the_rule(e):
    """D60 (D55, open question 1): when an invariant changes its meaning, an agent's repair of a criterion that depends on it
    takes the accept of the invariant and takes force with an agreeing review, in every mode. No derivation from
    the invariant writes it, since the invariant is no parent of the criterion."""
    says = "When a user saves two addresses, the system shall confirm it."
    for mode, task in [(m, t) for m in e.ns["MODES"] for t in ("agent", "repair")]:
        o = project(e.source)
        e.others.append(o)
        ns = o.ns
        ns["config"] = copy.copy(ns["config"])
        _modelled(o)
        _review_all(o)
        o.reconcile(mode=mode)
        rule = ns["state"](o.change("DOM-003", "The aggregate shall hold at least two addresses."))
        i = o.item("USM-003", "acceptance_criterion", ["USM-002"], says, depends_on=["DOM-003"])
        u, _ = o.generate("derive", "usm", [_now(o, "DOM-003")], [i])
        assert u.outcome == "failed", mode
        u, _ = o.generate(task, "usm", [_now(o, "USM-003")], [i], reason="the rule changed")
        x = ns["state"](u.outputs[0])
        assert x.origin == "agent" and x.approved_by == rule.approved_by, (mode, task)
        assert not ns["approved"](x), "no reviewer has agreed yet"
        o.review(u.outputs[0])
        assert ns["cascade"](x) and ns["eligibility"](x)[:2] == (True, None), (mode, task)
        o.promote(u.outputs[0])


def case_a_criterion_derived_again_takes_the_accept_of_the_rule_that_changed(e):
    """D60 (D55, open question 1, the other way in): the story is the criterion's parent, so a derivation from the story
    may rewrite the criterion after an invariant changed. That rewrite takes the accept of the invariant's change,
    not the older one of the story, and an agreeing review makes it eligible in every mode. No pass asks for the
    derivation: it follows a request only when a caller starts it."""
    says = "When a user saves two addresses, the system shall confirm it."
    for mode in e.ns["MODES"]:
        o = project(e.source)
        e.others.append(o)
        ns = o.ns
        ns["config"] = copy.copy(ns["config"])
        _modelled(o)
        _review_all(o)
        o.reconcile(mode=mode)
        c = _accepted(o, o.item("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold at least two addresses."))
        assert not [q for q in c.requests if q.kind == "derive"], mode
        story, rule = ns["current"]("USM-002"), ns["current"]("DOM-003")
        u, _ = o.generate("derive", "usm", [ns["ref"](story)], [
            o.item("USM-003", "acceptance_criterion", ["USM-002"], says, depends_on=["DOM-003"])])
        x = ns["state"](u.outputs[0])
        assert x.origin == "downward" and x.approved_by == rule.approved_by != story.approved_by, mode
        assert ns["cascade"](x) and not ns["approved"](x), mode
        o.promote(u.outputs[0])
        assert ns["current"]("USM-003") is x and x.id in {k.id for k in ns["digest"](c.id)}, "listed in the digest"


def case_an_epic_on_a_context_is_reviewed_when_an_aggregate_arrives(e):
    """D55: a dependency covers the children of its target and no further. The review of an epic that depends on a
    bounded context ends when an aggregate arrives in the context, changes its meaning or leaves, and stands
    when an invariant arrives or changes inside one of the aggregates. A container that derives from the context
    is a child of another tier and is not covered."""
    e.add("DOM-002", "aggregate", ["DOM-001"], "Changed as one unit.")
    e.add("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold at least one address.")
    e.add("DOM-005", "aggregate", ["DOM-001"], "A unit of its own.")
    e.add("USM-001", "epic", ["PRD-001"], "Keeping contacts.", depends_on=["DOM-001"])
    ends = lambda act: "USM-001" in _lost(e, act)
    assert not ends(lambda: e.change("DOM-003", "The aggregate shall hold at least two addresses."))
    assert not ends(lambda: e.add("DOM-004", "invariant", ["DOM-002"], "The aggregate shall hold at most ten addresses."))
    assert not ends(lambda: e.add("SYS-005", "container", ["DOM-001"], container_layer="domain"))
    assert ends(lambda: e.add("DOM-006", "aggregate", ["DOM-001"], "The history of a unit."))
    assert ends(lambda: e.change("DOM-006", "The history of a unit, a year of it."))
    assert ends(lambda: e.change("DOM-005", "gone", removed=True))


def case_a_covered_child_may_be_the_first_item_of_a_project(e):
    """D55: a dependency covers its target's domain children whatever the order in which the items were written.
    Here the aggregate stands first in the store, before the context it belongs to."""
    o = bare(e, e.item("DOM-001", "aggregate", ["DOM-002"], "Changed as one unit."),
             e.item("DOM-002", "bounded_context", ["PRD-001"]), e.item("INT-001", "capability"),
             e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts."),
             e.item("USM-001", "epic", ["PRD-001"], depends_on=["DOM-002"]))
    g = o.ns["live_graph"]()
    assert next(iter(g)) == "DOM-001" and o.ns["exposed"](g["USM-001"], g) == {"DOM-001"}
    assert "DOM-001" in ids(o.ns["context"](o.ns["current"]("USM-001")).requirements)


def case_an_infrastructure_container_depends_on_external_systems_alone(e):
    """M3 `depends on`, kept under D55: an infrastructure container may depend on an external system and on nothing
    else, neither a component nor a domain item."""
    def held(k):
        o = project(e.source)
        o.add("SYS-005", "external_system", ["PRD-001"], "The postal service.")
        try:
            o.add("SYS-006", "container", ["PRD-001"], "The queue.", container_layer="infrastructure", depends_on=[k])
        except AssertionError as err:
            return str(err)
        return ""
    assert held("SYS-005") == ""
    for k in ("SYS-002", "SYS-001", "DOM-001"):
        assert f"('dependency', '{k}')" in held(k), k


def case_an_imported_domain_candidate_waits_for_every_product_one(e):
    """D55 with M8 Import: a domain candidate whose own parent is in force waits while another product candidate is
    still pending."""
    runs, (fast, part) = imported(e, [rev(e, "INT-001"), rev(e, "INT-003"), rev(e, "PRD-001")], [
        e.item("PRD-fast", "non_functional_requirement", ["INT-003"], "The system shall answer within a second."),
        e.item("DOM-part", "bounded_context", ["PRD-001"])])
    assert [u.outcome for u in runs] == ["ok", "ok"]
    ready = lambda: e.ns["import_ready"](e.ns["state"](part))
    assert e.ns["in_force"]([rev(e, "PRD-001")]) and not ready()
    e.promote(fast, accept=True)
    assert ready()


def case_a_changed_boundary_reaches_the_containers_it_separates(e):
    """M5 Propagation: when a trust boundary changes its meaning, the pass reaches the containers it separates, whose
    reviews covered it, and asks for their reviews again."""
    e.add("PRD-003", "non_functional_requirement", ["INT-003"], "The system shall encrypt what leaves it.")
    e.add("SYS-005", "container", ["PRD-002"], container_layer="application")
    e.add("SYS-006", "trust_boundary", ["PRD-003"], "All traffic is encrypted.", separates=["SYS-001"])
    _review_all(e)
    c = _accepted(e, e.item("SYS-006", "trust_boundary", ["PRD-003"], "All traffic is signed.", separates=["SYS-001"]))
    asked = {q.subjects[0].ref for q in c.requests if q.kind == "review"}
    assert {"SYS-001", "PRD-003"} <= asked == set(ids(c.requirements)) - {"SYS-006"} and "SYS-005" not in asked


def case_the_graph_check_names_each_broken_relation(e):
    """I7 `structural`: over human edits that wait together, the check names a parent the kinds table does not allow
    beside one it does, a cycle on each of its items, a `separates` that names no container, a context hosted twice
    and two components whose paths overlap, whichever of them holds the wider path. Of three terms it names the two that share a word. It names nothing
    else, and the place of an item in the graph makes no difference."""
    def found(*items, first=()):
        o = project(e.source); ns = o.ns
        for i in first:
            o.write(i)
        for i in items:
            o.files[i.id] = i
        full_pass(o, [i.id for i in items])
        g = ns["live_graph"]() | {x.id: ns["revision_view"](x) for x in ns["active"]() if x.lifecycle == "pending"}
        assert {i.id for i in items} <= {x.id for x in ns["active"]() if x.lifecycle == "pending"}
        return sorted((f.detail if isinstance(f.detail, str) else f.detail[0], *(u.ref for u in f.subjects))
                      for f in ns["structural"](g, ns["accepted"]()))
    part = lambda id, ps, *owns: e.item(id, "component", ps, owns=list(owns), depends_on=[])
    layer = lambda id: e.item(id, "container", ["PRD-001"], container_layer="domain")
    wall = lambda *ks: e.item("SYS-010", "trust_boundary", ["PRD-003"], "All traffic is encrypted.",
                              separates=["SYS-001", *ks])
    rule = e.item("PRD-003", "non_functional_requirement", ["INT-003"], "The system shall encrypt what leaves it.")
    unit = lambda ps, id="DOM-002": e.item(id, "aggregate", ps, "Changed as one unit.")
    assert found(unit(["DOM-001"]), rule, wall("SYS-005"), layer("SYS-005"), part("SYS-006", ["SYS-005", "DOM-001"], "src/d")) == []
    assert found(unit(["DOM-001", "PRD-001", "INT-001"])) == [("shape", "DOM-002")]
    assert found(e.item("DOM-002", "widget", ["DOM-001"])) == [("shape", "DOM-002")], "a kind M3 does not know"
    assert found(unit(["DOM-001", "DOM-003"]), unit(["DOM-001", "DOM-002"], "DOM-003")) == [
        ("cycle", "DOM-002"), ("cycle", "DOM-003"), ("shape", "DOM-002"), ("shape", "DOM-003")]
    assert found(e.item("INT-001", "capability", ["PRD-001"], "Users keep contacts.")) == [
        ("cycle", "INT-001"), ("cycle", "PRD-001"), ("shape", "INT-001")]
    assert found(rule, wall("SYS-002")) == [("separates", "SYS-010")]
    assert found(rule, wall("SYS-002", "DOM-001")) == [("separates", "SYS-010")] * 2
    assert found(layer("SYS-005"), part("SYS-006", ["SYS-005", "DOM-001"], "src/d"),
                 part("SYS-007", ["SYS-005", "DOM-001"], "src/e")) == [("multiple hosts", "DOM-001", "SYS-006", "SYS-007")]
    for first, second in ((["src/x", "src/y"], ["src/y/in", "src/z"]), (["src/y/in", "src/z"], ["src/x", "src/y"])):
        assert found(part("SYS-006", ["SYS-001", "PRD-001"], *first),
                     part("SYS-007", ["SYS-001", "PRD-001"], *second)) == [("overlap", "SYS-006", "SYS-007")]
    for late, pair in (("SYS-006", ("SYS-002", "SYS-006")), ("SYS-000", ("SYS-000", "SYS-002"))):
        assert found(part(late, ["SYS-001", "PRD-001"], "src/a/in")) == [("overlap", *pair)]
    term = lambda id, *words: e.item(id, "term", text="A definition.", words=list(words))
    assert found(term("INT-010", "ledger"), term("INT-011", "account"), term("INT-012", "Account")) == [
        ("word", "INT-011", "INT-012")]
    assert found(term("INT-011", "account"), first=[term("INT-012", "account")]) == [("word", "INT-011", "INT-012")]


def case_a_justification_names_a_promoted_design_revision_it_is_about(e):
    """R7: a record that justifies a revision is about that item, and the revision has been promoted. Otherwise the
    graph check names the record."""
    o = project(e.source); ns = o.ns
    faults = lambda: [u.ref for f in ns["structural"](ns["live_graph"](), ns["accepted"]()) if f.detail == "record"
                      for u in f.subjects]
    o.record("ADR-001", ["SYS-002"], "why", justifies=rev(e, "SYS-002"))
    assert faults() == []
    o.record("ADR-002", ["SYS-004"], "about another item", justifies=rev(e, "SYS-002"))
    o.record("ADR-003", ["SYS-002"], "a revision never promoted", justifies=rev(e, "SYS-002", 7))
    assert faults() == ["ADR-002", "ADR-003"]


def case_the_graph_check_reads_every_plan_entry_and_every_link(e):
    """I7 `structural`: whatever its place in the plan, an entry that cites nothing or an unknown item is a finding.
    Whatever its place among the accepted tests, so is a tag whose requirement has gone."""
    e.submit({"src/a/plan.md": "1"}, expect="reject", plan={"src/a/plan.md": [
        "Store contacts for USM-002.", "Store contacts for USM-002 and USM-999.", "Store contacts."]})
    cited = [(f.detail, f.subjects[0].ref) for f in e.log[-1].checks[0].findings if "citation" in f.detail]
    unknown, blank = (("citation", "USM-999"), "src/a/plan.md#2"), ("citation", "src/a/plan.md#3")
    assert len(cited) == 2 and unknown in cited and blank in cited
    for gone in ("PRD-001", "PRD-002"):
        o = project(e.source); a, b = "src/a/lib.rs", "src/b/lib.rs"
        o.submit({a: "1", b: "1"}, tests={**verifies(a, "PRD-001"), **verifies(b, "PRD-002", id="two")})
        o.change(gone, "gone", removed=True)
        left = [f for f in o.ns["structural"](o.ns["live_graph"](), o.ns["accepted"]()) if f.detail == "target"]
        assert len(left) == 1, gone


def case_a_term_reaches_the_reviews_that_read_its_word_wherever_it_stands(e):
    """Direct review, D54: a change of meaning in a term reaches the reviews that read its word. A word that no item
    uses ends no review: the term has the one it took force with. In a requirement it ends the reviews of the requirement, its parent and
    its children, in a constraint those of all that the constraint binds. In the definition of a second term it
    ends that one's review and those that read the second word."""
    at_requirement = {"INT-001", "PRD-001", "USM-001", "DOM-001", "SYS-001", "SYS-002"}
    for place, expected in (("nowhere", set()), ("requirement", at_requirement),
                            ("constraint", {"INT-003"} | set(e.ns["live_graph"]()) - {"INT-001", "INT-002"}),
                            ("second term", at_requirement | {"INT-004"})):
        o = project(e.source)
        k, text = "INT-004", "What names a living person, and the pictures of one."
        if place == "constraint":
            o.add("INT-003", "constraint", text="Personal data stays on the device.", constraint_type="limit")
        if place in ("requirement", "second term"):
            o.add("PRD-001", "functional_requirement", ["INT-001"], "The system shall store personal data of contacts.")
        o.add("INT-004", "term", text="What names a living person.", words=["personal data"])
        if place == "second term":
            o.add("INT-005", "term", text="A human being alive today.", words=["living person"])
            k, text = "INT-005", "A human being, alive or dead."
        lost = _lost(o, lambda: o.change(k, text))
        assert lost == expected, (place, sorted(lost))


def case_a_term_reaches_a_review_through_every_item_it_reads(e):
    """Direct review, D54: whatever a review reads, it reads with the terms that item uses. So a change of meaning in a
    term ends the review of the parent of an item that uses the word, of its child, of an item that depends on the
    aggregate of an invariant that uses it, and of a component that depends on one whose system requirement uses
    it. An item two steps away keeps its review."""
    _modelled(e)
    e.add("USM-004", "story", ["USM-001"], "A user prints a ledger.")
    e.add("UX-002", "screen", ["USM-004"], "The print view.")
    e.add("INT-004", "term", text="A list of all entries.", words=["ledger"])
    lost = _lost(e, lambda: e.change("INT-004", "A list of all entries by date."))
    assert lost == {"USM-004", "USM-001", "UX-002"}, "its parent and its child"
    e.add("DOM-005", "invariant", ["DOM-002"], "The aggregate shall appear in one tariff.")
    e.add("INT-005", "term", text="A table of prices.", words=["tariff"])
    lost = _lost(e, lambda: e.change("INT-005", "A table of prices by date."))
    assert lost == {"DOM-005", "DOM-002", "USM-002"}, "its aggregate and the story that depends on it"
    e.add("SYS-005", "system_requirement", ["SYS-004", "PRD-002"], "The component shall answer within a tick.")
    e.add("INT-006", "term", text="A tenth of a second.", words=["tick"])
    lost = _lost(e, lambda: e.change("INT-006", "A hundredth of a second."))
    assert lost == {"SYS-005", "SYS-004", "PRD-002", "SYS-002"}, "and the component that depends on its component"
    o = bare(e, e.item("INT-001", "term", text="A list of all entries.", words=["ledger"]),
             e.item("INT-002", "capability", text="A user prints a ledger."),
             e.item("PRD-001", "functional_requirement", ["INT-002"], "The system shall print."))
    assert next(iter(o.ns["live_graph"]())) == "INT-001"
    assert ids(o.ns["context"](o.ns["current"]("PRD-001")).requirements) == ["INT-001", "INT-002", "PRD-001"], \
        "a term is found wherever it stands among the items"


def case_a_review_below_a_component_reads_its_interfaces_and_requirements(e):
    """Direct review with M2 Basis: a component that a review reads as a parent brings its child interfaces and system
    requirements. So a change of meaning in one interface ends the review of the component's other interface and of
    its system requirement, and a change in that requirement ends the reviews of both interfaces. A component beside
    it, which depends on neither, keeps its review. Nothing else binds these items here."""
    e.change("INT-003", "gone", removed=True)
    e.add("SYS-005", "interface", ["SYS-002"], "Saves a contact.")
    e.add("SYS-006", "system_requirement", ["SYS-002"], "The component shall answer within a second.")
    lost = _lost(e, lambda: e.change("SYS-005", "Saves a contact and its notes."))
    assert lost == {"SYS-002", "SYS-003", "SYS-006"}, lost
    lost = _lost(e, lambda: e.change("SYS-006", "The component shall answer within a minute."))
    assert lost == {"SYS-002", "SYS-003", "SYS-005"}, lost


def case_a_change_waits_at_the_item_between(e):
    """Direct review, M5 Propagation: when a requirement changes its meaning, the review of the epic below it ends and
    that of the story below the epic stands. It still stands once the epic is reviewed again and confirmed as
    written. It ends when the epic is revised, and the review of the screen below the story stands."""
    chain = {"PRD-001", "USM-001", "USM-002", "UX-001"}
    assert chain <= _review_all(e)
    e.change("PRD-001", "The system shall store contacts and notes.")
    assert chain & _reviewed(e) == {"PRD-001", "USM-002", "UX-001"}, "the requirement has the review it took force with"
    e.review(rev(e, "USM-001"))
    assert chain & _reviewed(e) == {"PRD-001", "USM-001", "USM-002", "UX-001"}, "the epic is confirmed as written"
    e.change("USM-001", "Keeping contacts and notes.")
    assert chain & _reviewed(e) == {"USM-001", "UX-001"}, "the epic is written anew, so its story is read again"


def case_a_pass_asks_for_exactly_the_reviews_that_ended(e):
    """Direct review, M5 Propagation: whichever item a human rewrites and accepts, the pass asks for the review of each
    live item whose review no longer stands, and for no other."""
    for k in ("INT-001", "INT-003", "PRD-001", "DOM-002", "DOM-003", "USM-002", "USM-003", "SYS-002", "SYS-004"):
        o = project(e.source)
        _modelled(o)
        _review_all(o)
        ns = o.ns
        old = ns["live_graph"]()[k]
        rest = {f: getattr(old, f) for f in ("depends_on", "owns", "container_layer", "constraint_type")}
        c = _accepted(o, o.item(k, old.kind, old.derives_from, old.text.rstrip(".") + " anew.", **rest))
        asked = {q.subjects[0].ref for q in c.requests if q.kind == "review"}
        ended = set(ns["live_graph"]()) - _reviewed(o)
        assert k not in ended and asked == ended != set(), (k, sorted(asked ^ ended))


def case_a_removal_reaches_the_other_parents_of_its_children(e):
    """Direct review, M5 Propagation: a component stands on its container and on the context it hosts. When one of the
    two is removed, the component has no lawful place, so it no longer realizes the other. The pass takes the
    status of the other one back and asks for its realization, although its review stands. A change of any kind
    reaches the other parents of its children."""
    for gone, other in (("DOM-001", "SYS-005"), ("SYS-005", "DOM-001")):
        o = project(e.source)
        o.add("SYS-005", "container", ["PRD-002"], container_layer="domain")
        o.add("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/d"], depends_on=[])
        o.add("DOM-002", "aggregate", ["DOM-001"], "Changed as one unit.")
        _review_all(o)
        full_pass(o, changed=set(o.ns["live_graph"]()))
        assert o.ns["current"](other).status == "ok", other
        o.files[gone] = None
        c = full_pass(o, decisions=[o.decision("accept", [gone])])
        assert gone not in o.ns["live_graph"]() and other in _reviewed(o)
        assert o.ns["current"](other).status == "unverified", other
        assert ("realization", other) in {(q.kind, q.subjects[0].ref) for q in c.requests}
    o = bare(e, e.item("DOM-001", "bounded_context", ["PRD-001", "PRD-002"]), e.item("INT-001", "capability"),
             e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts."),
             e.item("PRD-002", "functional_requirement", ["INT-001"], "The system shall export contacts."))
    g = o.ns["live_graph"]()
    assert next(iter(g)) == "DOM-001" and "PRD-001" not in o.ns["rests"](g["PRD-002"], g)
    assert o.ns["walk"]({"PRD-001"}) == {"PRD-001", "DOM-001", "INT-001", "PRD-002"}


def _draft(e, task, roots, item, agrees=True):
    """An agent writes one item from the roots, and an independent reviewer judges it. Returns the revision, as the two
    real passes left it."""
    use_pass(e)
    u, _ = e.generate(task, e.ns["tier"](item.id), [_now(e, k) for k in roots], [item], reason="as asked")
    assert u.outcome == "ok", "the draft is admitted"
    x = e.ns["state"](u.outputs[0])
    if x.lifecycle == "pending":
        full_pass(e, replies=[(e.reply(u.outputs[0], agrees, None if x.base is None else False), [])])
    return x


def _waits(e, x):
    "The kinds of the open entries that put the pending revision before a human."
    assert x.lifecycle == "pending"
    return sorted(q.type for q in e.ns["entries"]() if e.ns["entry_open"](q) and e.ns["ref"](x) in q.targets)


def _accept_of(e, id):
    "The decision under which the item's current revision took force."
    return e.ns["current"](id).approved_by


def _settled(e):
    "A project of its own: the standard one with its model, every item reviewed."
    o = project(e.source)
    e.others.append(o)
    _modelled(o)
    _review_all(o)
    return o


_TWO_ADDRESSES = "The aggregate shall hold at least two addresses."
_SAYS = "When a user saves two addresses, the system shall confirm it."


def case_a_change_covers_the_rewrite_below_it_and_not_a_new_item(e):
    """D60: a requirement changes its meaning. The epic below it is rewritten and takes force under the accept of that
    change once a review agrees. A second epic of the same generation is new, and waits for a direct accept."""
    e = _settled(e)
    _accepted(e, e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts and notes."))
    use_pass(e)
    u, _ = e.generate("derive", "usm", [_now(e, "PRD-001")], [
        e.item("USM-001", "epic", ["PRD-001"], "Keeping contacts and notes."),
        e.item("USM-new", "epic", ["PRD-001"], "Keeping notes.")])
    c = full_pass(e, replies=[(e.reply(u.outputs[0], True, False), []), (e.reply(u.outputs[1], True), [])])
    old, new = map(e.ns["state"], u.outputs)
    assert c.promoted == [u.outputs[0]] and old.approved_by == _accept_of(e, "PRD-001")
    assert _waits(e, new) == ["approval"]


def case_a_rewrite_that_nothing_upstream_calls_for_waits(e):
    """D60: nothing changed above a story. An agent that rewrites it with another meaning, by a derivation from its epic,
    a repair or of its own accord, makes a proposal, also with an agreeing review and also where the tier
    is not human-decided."""
    for mode, task in [(m, t) for m in ("vibe", "pm") for t in ("derive", "repair", "agent")]:
        o = _settled(e)
        o.reconcile(mode=mode)
        x = _draft(o, task, ["USM-001" if task == "derive" else "USM-002"],
                   o.item("USM-002", "story", ["USM-001"], "A user saves a contact twice.", depends_on=["DOM-002"]))
        assert x.approved_by is None and _waits(o, x) == ["approval" if task == "derive" else "proposal"], (mode, task)


def case_a_rewrite_waits_whatever_new_item_it_relates_to(e):
    """D60: a human accepts an epic, an aggregate or a term that has nothing to do with a story. An agent that rewrites
    the story and relates it to that item takes no accept with it: nothing above the story as it stood changed."""
    for id, kind, parents, more, text, rest in (
            ("USM-005", "epic", ["PRD-002"], {}, "A user deletes every contact.", dict(parents=["USM-001", "USM-005"])),
            ("DOM-006", "aggregate", ["DOM-001"], {}, "A user deletes every contact.", dict(depends_on=["DOM-002", "DOM-006"])),
            ("INT-006", "term", [], dict(words=["erased"]), "A user has every contact erased.", {})):
        o = _settled(e)
        o.files[id] = o.item(id, kind, parents, "Accepted by itself.", **more)
        full_pass(o, decisions=[o.decision("accept", [id])])
        rest = {"parents": ["USM-001"], "depends_on": ["DOM-002"], **rest}
        x = _draft(o, "agent", ["USM-002", id], o.item("USM-002", "story", rest.pop("parents"), text, **rest))
        assert id in o.ns["inputs"](o.ns["revision_view"](x), o.ns["live_graph"]()), "the rewrite reads it"
        assert x.approved_by is None and _waits(o, x) == ["proposal"], id


def case_a_rewrite_that_follows_a_change_may_relate_to_something_new(e):
    """D60: the epic above a story changed its meaning, and a human accepted a new aggregate after that. A rewrite of the
    story that also depends on the new aggregate takes the accept of the epic's change, the only one above the
    story as it stood. Whether the new relation follows from it is for the review to judge."""
    o = _settled(e)
    accept = o.ns["state"](o.change("USM-001", "Keeping contacts and lists.")).approved_by
    o.add("DOM-006", "aggregate", ["DOM-001"], "A list of contacts.")
    x = _draft(o, "derive", ["USM-001", "DOM-006"], o.item("USM-002", "story", ["USM-001"], "A user saves a contact to a list.",
                                                         depends_on=["DOM-002", "DOM-006"]))
    assert x.lifecycle == "current" and x.approved_by == accept != _accept_of(o, "DOM-006")


def case_a_change_that_a_review_has_met_calls_for_nothing_more(e):
    """D60: an invariant changed its meaning. Once a review agrees with a criterion as it stands against the new rule, a
    rewrite of the criterion waits for a direct accept, also after the rule was reworded again. A review that
    dissents leaves the change open, and the rewrite takes its accept."""
    for agrees, reworded in ((True, False), (True, True), (False, False)):
        o = _settled(e)
        _accepted(o, o.item("DOM-003", "invariant", ["DOM-002"], _TWO_ADDRESSES))
        o.review(_now(o, "USM-003"), agrees, None)
        if reworded:
            o.change("DOM-003", "The aggregate shall hold two addresses or more.", editorial=True)
        x = _draft(o, "repair", ["USM-003"],
                   o.item("USM-003", "acceptance_criterion", ["USM-002"], _SAYS, depends_on=["DOM-003"]))
        if agrees:
            assert x.approved_by is None and _waits(o, x) == ["proposal"]
        else:
            assert x.lifecycle == "current" and x.approved_by == _accept_of(o, "DOM-003")


def case_a_new_rule_above_covers_a_rewrite_until_a_review_meets_it(e):
    """D60: a constraint that a human adds, or makes a mandate where it was a limit, changes what stands above a story. A
    rewrite of the story takes the accept of that change. Once the first review of the story, and the first of
    the project, agrees with it as it stands, a rewrite waits for a direct accept."""
    for change in (lambda o: o.add("INT-009", "constraint", text="Nothing leaves the device.", constraint_type="limit"),
                   lambda o: o.change("INT-003", "", constraint_type="mandate")):
        for met in (False, True):
            o = project(e.source)
            e.others.append(o)
            accept = o.ns["state"](change(o)).approved_by
            assert not o.ns["history"]("reviews")
            if met:
                o.review(_now(o, "USM-002"))
            x = _draft(o, "repair", ["USM-002"],
                       o.item("USM-002", "story", ["USM-001"], "A user saves a contact twice."))
            assert (x.lifecycle, x.approved_by) == (("pending", None) if met else ("current", accept)), met


def case_a_requirement_in_draft_covers_nothing(e):
    """D60: a human drafts a requirement and has not accepted it. An agent reads the draft and lets an existing component
    take it on. No accept covers that rewrite, and it waits. The accept of the requirement that comes later does
    not cover it either."""
    e.files["PRD-009"] = e.item("PRD-009", "functional_requirement", ["INT-002"], "The system shall print contacts.")
    e.reconcile("prd")
    draft = e.edit("PRD-009")
    u, _ = e.generate("agent", "system", [rev(e, "SYS-002"), draft], [e.item(
        "SYS-002", "component", ["SYS-001", "PRD-001", "PRD-009"], "Prints.", owns=["src/a"], depends_on=["SYS-004"])],
                      reason="the draft asks for it")
    x = e.ns["state"](u.outputs[0])
    assert u.outcome == "ok" and x.approved_by is None and not e.ns["cascade"](x)
    e.promote(draft, accept=True)
    e.review(u.outputs[0])
    assert e.ns["sources"](x) and not e.ns["cascade"](x)


def case_a_mere_rewording_above_covers_no_rewrite(e):
    """D60: an invariant is only reworded, which a review confirms. An agent that rewrites the criterion below it with
    another meaning waits for a direct accept, whether or not the criterion had a review of its own."""
    for reviewed in (True, False):
        o = _settled(e)
        if not reviewed:
            o.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves an address, the system shall confirm it.",
                  depends_on=["DOM-002", "DOM-003"])
            assert not o.ns["latest_review"](o.ns["current"]("USM-003"))
        o.change("DOM-003", "The aggregate shall hold one address or more.", editorial=True)
        assert o.ns["editorial"](o.ns["current"]("DOM-003"))
        x = _draft(o, "repair", ["USM-003"],
                   o.item("USM-003", "acceptance_criterion", ["USM-002"], _SAYS, depends_on=["DOM-003"]))
        assert x.approved_by is None and _waits(o, x) == ["proposal"], reviewed


def case_a_rewording_after_a_change_leaves_its_accept_in_place(e):
    """D60: an invariant changed its meaning and was then reworded twice, each time with a review that confirms the
    meaning. The rewrite that follows takes the accept of the change, not those of the rewordings. It keeps that
    accept when the invariant is reworded once more while the rewrite waits for its review."""
    o = _settled(e)
    changed = o.ns["state"](o.change("DOM-003", _TWO_ADDRESSES)).approved_by
    for text in ("The aggregate shall hold two addresses at least.", "The aggregate shall hold two addresses or more."):
        o.change("DOM-003", text, editorial=True)
    i = o.item("USM-003", "acceptance_criterion", ["USM-002"], _SAYS, depends_on=["DOM-003"])
    u, _ = o.generate("repair", "usm", [_now(o, "USM-003")], [i], reason="the rule changed")
    x = o.ns["state"](u.outputs[0])
    assert x.approved_by == changed != _accept_of(o, "DOM-003") and o.ns["cascade"](x)
    o.change("DOM-003", "The aggregate shall hold no fewer than two addresses.", editorial=True)
    assert x.approved_by == changed and o.ns["cascade"](x)


def case_a_rewrite_takes_the_accept_of_the_last_of_two_changes(e):
    """D60: two items above a criterion changed their meaning, the story it belongs to and the invariant it depends on.
    A rewrite of the criterion takes the accept of the later change, whichever of the two it is."""
    for order in (["DOM-003", "USM-002"], ["USM-002", "DOM-003"]):
        o = _settled(e)
        for k in order:
            o.change(k, _TWO_ADDRESSES if k == "DOM-003" else "A user saves a contact with two addresses.")
        u, _ = o.generate("repair", "usm", [_now(o, "USM-003")], [
            o.item("USM-003", "acceptance_criterion", ["USM-002"], _SAYS, depends_on=["DOM-003"])], reason="both changed")
        x = o.ns["state"](u.outputs[0])
        assert x.approved_by == _accept_of(o, order[1]) != _accept_of(o, order[0]) and o.ns["cascade"](x), order


def case_what_binds_an_item_or_is_covered_by_its_dependency_stands_above_it(e):
    """D60: directly upstream of a story is also a constraint, a term whose word it uses and an invariant of the aggregate
    it depends on. When one of them changes its meaning, a rewrite of the story takes the accept of that change.
    A capability two steps above is not directly upstream: its change covers no rewrite of the story."""
    text = {"INT-003": "Everything stays on the device.", "INT-006": "A person or a firm.", "DOM-003": _TWO_ADDRESSES,
            "INT-001": "A capability with another meaning."}
    for k, inherits in (("INT-003", True), ("INT-006", True), ("DOM-003", True), ("INT-001", False)):
        o = project(e.source)
        e.others.append(o)
        o.add("INT-006", "term", text="A person.", words=["contact"])
        _modelled(o)
        _review_all(o)
        accept = o.ns["state"](o.change(k, text[k])).approved_by
        x = _draft(o, "repair", ["USM-002"],
                   o.item("USM-002", "story", ["USM-001"], "A user saves a contact twice.", depends_on=["DOM-002"]))
        assert (x.lifecycle, x.approved_by) == (("current", accept) if inherits else ("pending", None)), k


def case_a_repair_drops_a_parent_that_was_removed(e):
    """D60: what the replaced revision related to stands above the rewrite too. An epic of two requirements loses one of
    them. A repair that drops the lost parent takes force under the accept of the removal."""
    o = project(e.source)
    e.others.append(o)
    o.add("USM-001", "epic", ["PRD-001", "PRD-002"], "Keeping and exporting contacts.")
    _review_all(o)
    gone = o.ns["state"](o.change("PRD-002", "", removed=True))
    x = _draft(o, "repair", ["USM-001"], o.item("USM-001", "epic", ["PRD-001"], "Keeping and exporting contacts."))
    assert x.lifecycle == "current" and x.approved_by == gone.approved_by


def case_a_derivation_removes_the_orphan_of_a_removed_item(e):
    """D60 (M6: "or removes its item"): a requirement is removed. A derivation from it removes the bounded context that
    hung from it alone, and takes force under the accept of the removal once a review agrees. Where two
    requirements went, a derivation from both removes what hung from the two, under the accept of the later."""
    o = project(e.source)
    e.others.append(o)
    o.add("DOM-009", "bounded_context", ["PRD-002"], "Exports.")
    _review_all(o)
    gone = o.ns["state"](o.change("PRD-002", "", removed=True))
    x = _draft(o, "derive", ["PRD-002"], o.item("DOM-009", "bounded_context", ["PRD-002"], "Exports.", removed=True))
    assert x.lifecycle == "current" and x.approved_by == gone.approved_by and "DOM-009" not in o.ns["live_graph"]()
    o = project(e.source)
    e.others.append(o)
    o.add("PRD-003", "functional_requirement", ["INT-002"], "The system shall print contacts.")
    o.add("DOM-009", "bounded_context", ["PRD-002", "PRD-003"], "Exports.")
    _review_all(o)
    o.change("PRD-002", "", removed=True)
    gone = o.ns["state"](o.change("PRD-003", "", removed=True))
    x = _draft(o, "derive", ["PRD-002", "PRD-003"],
               o.item("DOM-009", "bounded_context", ["PRD-002", "PRD-003"], "Exports.", removed=True))
    assert x.lifecycle == "current" and x.approved_by == gone.approved_by


def case_the_alternative_of_a_round_takes_the_accept_of_the_change(e):
    """D60: an invariant changed its meaning and a review finds the criterion below it wrong. The round offers an
    alternative, and a review agrees with it. The alternative takes force under the accept of the invariant's
    change, and the dispute closes without a human."""
    o = _settled(e)
    ns = o.ns
    _accepted(o, o.item("DOM-003", "invariant", ["DOM-002"], _TWO_ADDRESSES))
    use_pass(o)
    x = ns["current"]("USM-003")
    o.replies[:] = ["alternative"]
    full_pass(o, replies=[(o.reply(ns["ref"](x), False, None, note="one address no longer suffices"), [])])
    asked = [q.id for q in ns["outstanding"]() if q.kind == "repair" and q.subjects[0].ref == "USM-003"]
    waits = lambda: sorted(q.type for q in ns["entries"]() if ns["entry_open"](q))
    assert asked and waits() == ["dispute"]
    o.drafts.append(o.result([o.item("USM-003", "acceptance_criterion", ["USM-002"], _SAYS, depends_on=["DOM-003"])],
                             reason="follow the rule"))
    u = ns["generate"]("round", "usm", [ns["ref"](x)], asked)
    full_pass(o, replies=[(o.reply(u.outputs[0], True, False), [])])
    y = ns["state"](u.outputs[0])
    assert y.lifecycle == "current" and y.approved_by == _accept_of(o, "DOM-003") and not waits()


def case_a_rewording_takes_force_with_its_review(e):
    """D60: a human rewords an aggregate and accepts the edit. It waits until a review of it exists and is asked for
    that review alone. If the review confirms the meaning, it takes force as editorial and ends no other review.
    Otherwise it takes force as a change of meaning and the reviews that read it end. The order in which the
    accept and the review arrive makes no difference."""
    for same, first in [(s, f) for s in (True, False) for f in (True, False)]:
        o = _settled(e)
        ns = o.ns
        before = _reviewed(o)
        o.files["DOM-002"] = o.item("DOM-002", "aggregate", ["DOM-001"], "Changed as a single unit.")
        accept = [o.decision("accept", ["DOM-002"])]
        full_pass(o, decisions=[] if first else accept)
        t = o.edit("DOM-002")
        x = ns["state"](t)
        assert x.lifecycle == "pending"
        assert ("review", t.id, t.revision) in [(q.kind, u.ref, u.revision) for q in ns["outstanding"]() for u in q.subjects]
        assert first or not _waits(o, x), "the human has decided"
        full_pass(o, replies=[(o.reply(t, True, same), [])], decisions=accept if first else [])
        assert x.lifecycle == "current" and ns["editorial"](x) is same, (same, first)
        assert bool(before - _reviewed(o)) is not same, (same, first)
        assert not ns["approved"](x), "what is current waits for no promotion"


def case_an_accept_alone_is_enough_for_what_is_no_rewording(e):
    """D60: a new item, a removal and a change of an item's relations take force on the human's accept, without a
    review."""
    o = _settled(e)
    ns = o.ns
    for id, item in (("USM-005", o.item("USM-005", "epic", ["PRD-002"], "Exporting contacts.")),
                     ("USM-002", o.item("USM-002", "story", ["USM-001", "USM-005"], "A user saves a contact.",
                                        depends_on=["DOM-002"])),
                     ("DOM-004", None)):
        o.files[id] = item
        c = full_pass(o, decisions=[o.decision("accept", [id])])
        t, = c.promoted
        assert t.id == id and ns["latest_review"](ns["state"](t)) is None, id


_LATER = "Storage waits for the second release."


def _parked(e, id, reason=_LATER):
    "The human states why the item is not realized yet, or withdraws the reason, and a review confirms the meaning."
    old = e.ns["live_graph"]()[id]
    return e.change(id, old.text, editorial=True, unrealized_reason=reason)


def _owing(e):
    "The live items that a pass over everything leaves with another status than ok."
    full_pass(e, changed=set(e.ns["live_graph"]()))
    return {x.id for x in e.ns["active"]() if x.lifecycle == "current" and x.status != "ok"}


def case_a_parked_item_owes_nothing(e):
    """D60: a requirement states why it is not realized yet. Neither it nor anything that hangs from it alone owes a
    realization, a plan entry or a test. What hangs from it at any distance is told by its parents, and an item
    with a live parent that is not parked goes on owing. A blank reason is none."""
    o = _settled(e)
    o.add("USM-009", "epic", ["PRD-001", "PRD-002"], "Keeping and exporting.")
    o.add("DOM-009", "bounded_context", ["PRD-002"], "Exports.")
    _review_all(o)
    alone = {"PRD-001", "USM-002", "USM-003", "DOM-001", "DOM-002", "DOM-003", "DOM-004", "UX-001", "SYS-001",
             "SYS-002", "SYS-003", "SYS-004", "USM-001"}
    before = _owing(o)
    assert {"PRD-001", "PRD-002", "USM-002", "USM-003", "DOM-001", "DOM-003", "UX-001", "USM-009"} <= before
    _parked(o, "PRD-001", "  ")
    assert _owing(o) == before, "a blank reason is no reason"
    _parked(o, "PRD-001")
    assert o.ns["unrealized"](o.ns["live_graph"]()) == alone
    left = _owing(o)
    assert left == before - alone and {"PRD-002", "USM-009"} <= left, sorted(left)
    asked = {q.subjects[0].ref for q in o.ns["outstanding"]()}
    assert not asked & alone, sorted(asked & alone)
    o.change("PRD-002", "", removed=True)
    quiet = o.ns["unrealized"](o.ns["live_graph"]())
    assert "USM-009" in quiet, "the parent that is left is parked"
    assert "DOM-009" not in quiet, "no live parent parks it"
    o = bare(e, e.item("INT-001", "capability", unrealized_reason=_LATER), e.item("INT-002", "capability"),
             e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts."))
    g = o.ns["live_graph"]()
    assert next(iter(g)) == "INT-001" and o.ns["unrealized"](g) == {"INT-001", "PRD-001"}, "the first item of the graph too"


def case_a_pass_reaches_what_a_reason_parks_and_frees(e):
    """D60, M5 Propagation: a pass that takes in the reason a requirement states changes the status of everything the
    reason parks, at any distance and no other item's, and asks for nothing below it any more. When the reason is
    withdrawn, the pass takes each status back and asks again. A pass on an unrelated item in between reaches
    nothing that is parked."""
    o = _settled(e)
    ns = o.ns
    before = _owing(o)
    states = lambda: {x.id: x.status for x in ns["active"]() if x.lifecycle == "current"}
    asked = lambda: {(q.kind, q.subjects[0].ref) for q in ns["outstanding"]()}
    old, wants = states(), asked()

    def reword(reason):
        i = ns["live_graph"]()["PRD-001"]
        o.files["PRD-001"] = o.item("PRD-001", i.kind, i.derives_from, i.text, unrealized_reason=reason)
        full_pass(o)
        c = full_pass(o, replies=[(o.reply(o.edit("PRD-001"), True, True), [])], decisions=[o.decision("accept", ["PRD-001"])])
        assert c.promoted == [_now(o, "PRD-001")] and ns["editorial"](ns["current"]("PRD-001"))
        return set(ids(c.requirements))
    parked = {"PRD-001", "USM-001", "USM-002", "USM-003", "UX-001", "DOM-001", "DOM-002", "DOM-003", "DOM-004",
              "SYS-001", "SYS-002", "SYS-003", "SYS-004"}
    reached = reword(_LATER)
    assert parked <= reached and "PRD-002" not in reached and "INT-002" not in reached
    assert {k for k, v in states().items() if v != "ok"} == before - parked and before & parked - {"PRD-001"}
    assert asked() == {(kind, k) for kind, k in wants if k not in parked}
    assert not parked & set(ids(full_pass(o, ["PRD-002"]).requirements))
    reached = reword(None)
    assert parked <= reached and "PRD-002" not in reached
    assert states() == old and asked() == wants


def case_a_gap_of_a_parked_item_waits_until_it_is_freed(e):
    """D60: a review of a story below a parked requirement agrees with it and names a gap. A parked item owes no
    realization, so nothing is asked for and the story stays ok. Once the requirement is freed the same review
    counts, and the gap is owed."""
    o = _settled(e)
    ns = o.ns
    _parked(o, "PRD-001")
    _owing(o)
    full_pass(o, replies=[(o.reply(_now(o, "USM-002"), True, gap="nothing for two contacts"), [])])
    asked = lambda: ("realization", "USM-002") in {(q.kind, q.subjects[0].ref) for q in ns["outstanding"]()}
    story = ns["current"]("USM-002")
    assert ns["latest_review"](story).gap and not asked() and story.status == "ok"
    o.files["PRD-001"] = o.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts.")
    full_pass(o)
    full_pass(o, replies=[(o.reply(o.edit("PRD-001"), True, True), [])], decisions=[o.decision("accept", ["PRD-001"])])
    assert ns["latest_review"](story).gap and asked() and story.status == "unverified"


def case_a_gap_of_the_parent_of_a_parked_item_is_owed(e):
    """D60: a requirement is parked and the capability above it is not. A gap that the review of the capability names is
    owed, and the capability is unverified until it is closed."""
    o = _settled(e)
    ns = o.ns
    _parked(o, "PRD-001")
    _owing(o)
    above = ns["current"]("INT-001")
    assert above.status == "ok" and "INT-001" not in ns["unrealized"](ns["live_graph"]())
    full_pass(o, replies=[(o.reply(_now(o, "INT-001"), True, gap="nothing for the first release"), [])])
    assert ("realization", "INT-001") in {(q.kind, q.subjects[0].ref) for q in ns["outstanding"]()}
    assert above.status == "unverified"


def case_a_dissent_on_a_parked_item_counts(e):
    """D60: a reason puts off what realizes an item and not the judgment of the item. A review that finds a story below a
    parked requirement wrong opens a dispute, and the story is in drift."""
    o = _settled(e)
    ns = o.ns
    _parked(o, "PRD-001")
    _owing(o)
    story = ns["current"]("USM-002")
    full_pass(o, replies=[(o.reply(_now(o, "USM-002"), False, False, note="nobody saves a contact twice"), [])])
    assert [q.type for q in ns["entries"]() if ns["entry_open"](q)] == ["dispute"] and story.status == "drift"


def case_a_reason_is_wording(e):
    """D60: the reason why an item is not realized yet is no part of its structure. An edit that states it and is
    confirmed as the same in meaning is editorial and ends no review but those that a term in the reason binds."""
    o = _settled(e)
    o.add("INT-006", "term", text="The version after this one.", words=["second release"])
    before = _review_all(o)
    t = _parked(o, "PRD-001")
    assert o.ns["editorial"](o.ns["state"](t))
    g = o.ns["live_graph"]()
    assert o.ns["uses"](g["PRD-001"], g["INT-006"]) == ["second release"] and "INT-006" in o.ns["inputs"](g["PRD-001"], g)
    o = _settled(e)
    before = _review_all(o)
    _parked(o, "PRD-001")
    assert _reviewed(o) == before


def case_a_submission_owes_no_test_for_what_is_parked(e):
    """D60, for the story delivery: work under a handoff of the requirement is accepted without a test of it while the
    requirement is parked. The same work is refused while it is not, and again once the reason is withdrawn."""
    lib = "src/a/lib.rs"
    for reasons, verdict in (([], "reject"), ([_LATER], "accept"), ([_LATER, None], "reject")):
        o = project(e.source)
        e.others.append(o)
        for r in reasons:
            _parked(o, "PRD-001", r)
        s = o.submit({lib: "1"}, under=_hand(o, "PRD-001"), tests={}, expect=verdict)
        assert s.criteria == ["PRD-001"], reasons
        found = {(f.detail, u.ref) for f in o.log[-1].checks[0].findings for u in f.subjects}
        assert (("tests", "PRD-001") in found) is (verdict == "reject"), reasons


def case_no_upstream_accept_covers_a_reason(e):
    """D60: an agent's revision that states, changes or withdraws the reason why an item is not realized yet waits for a
    direct accept, although an accepted change above covers its other words. So does a new design item that states
    one. A rewrite that keeps the reason as it is takes the accept."""
    says = "A user saves a contact with its notes."
    for old, new, inherits in ((None, _LATER, False), (_LATER, "Nobody needs it now.", False), (_LATER, None, False),
                               (_LATER, _LATER, True), (None, None, True)):
        o = _settled(e)
        if old:
            _parked(o, "USM-002", old)
        accept = o.ns["state"](o.change("USM-001", "Keeping contacts and notes.")).approved_by
        x = _draft(o, "derive", ["USM-001"], o.item("USM-002", "story", ["USM-001"], says, depends_on=["DOM-002"],
                                                    unrealized_reason=new))
        assert x.approved_by == accept and (x.lifecycle == "current") is inherits, (old, new)
    for reason in (_LATER, None):
        o = _settled(e)
        x = _draft(o, "derive", ["SYS-002"], o.item("SYS-009", "interface", ["SYS-002"], "Prints.", unrealized_reason=reason))
        assert (x.lifecycle == "current") is (reason is None), reason


_LIB, _ONE, _TWO, _REQ = "src/b/lib.rs", "src/b/tests/one.rs", "src/b/tests/two.rs", "src/b/tests/req.rs"

_T_ONE = {_ONE: [("t_one", [_LIB], ["ears:USM-003"])]}

_T_TWO = {_TWO: [("t_two", [_LIB], ["ears:USM-005"])]}

def _two_stories(e, one=True, two=False):
    """Two stories of one epic, each with a criterion and a screen of its own, both served by the component in `src/b`.
    `one` and `two`: the story is delivered, alone, with a test of its criterion in a file of its own."""
    e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves a contact, the system shall show it.")
    e.add("USM-004", "story", ["USM-001"])
    e.add("USM-005", "acceptance_criterion", ["USM-004"], "When a user deletes a contact, the system shall ask once.")
    e.add("UX-002", "screen", ["USM-004"])
    e.change("SYS-004", "serves both stories", parents=["SYS-001", "UX-001", "UX-002"])
    if one:
        e.submit({_LIB: "one"}, under=_hand(e, "USM-002"), tests=_T_ONE)
    if two:
        e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO)


def _refused(e):
    "What blocked the last submission, without the findings that no submission can settle here."
    return sorted({f.detail if isinstance(f.detail, str) else f.detail[0]
                   for f in e.log[-1].checks[0].findings if f.disposition == "block"} - {"uncovered", "plan"})


def _evidence(e, id):
    "The tests whose runs count as evidence of the item."
    ns = e.ns
    g = ns["live_graph"]()
    return sorted({t.id for t in ns["linked"](g[id], g, ns["accepted"]())})


def _state_of(e, id):
    "The item's status once every live item has its review."
    _review_all(e)
    x = e.ns["current"](id)
    return e.ns["status"](x, e.ns["findings_about"](x))


def case_a_story_is_delivered_alone(e):
    """Story delivery: a handoff governed by a story alone answers for the story's criterion and not for the one of a
    story that shares its component. Its work is accepted, and both criteria keep their evidence."""
    _two_stories(e)
    h = _hand(e, "USM-004")
    assert h.criteria == ["USM-005"] and "USM-003" not in ids(h.slice.requirements)
    s = e.submit({_LIB: "two"}, under=h, tests=_T_TWO)
    assert s.criteria == ["USM-005"] and s.basis.requirements == h.slice.requirements
    assert _evidence(e, "USM-003") == ["t_one"] and _evidence(e, "USM-005") == ["t_two"]


def case_a_handoff_proves_what_realizes_its_items_and_what_that_depends_on(e):
    """Story delivery: the criteria of a handoff are the EARS items among its governing items, what realizes them in
    every part and at any depth, and every live rule that one of these depends on. The requirement of the component
    that serves the story's screen is not among the story's."""
    _modelled(e)
    e.add("DOM-005", "invariant", ["DOM-002"], "The aggregate shall have one owner.")
    e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves, the system shall confirm it at once.",
          depends_on=["DOM-003", "DOM-005"])
    e.add("SYS-005", "container", ["PRD-001"], container_layer="domain")
    e.add("SYS-006", "component", ["SYS-005", "DOM-001"], owns=["src/d"], depends_on=[])
    e.add("SYS-007", "system_requirement", ["SYS-006"], "The service shall log every write.")
    e.add("SYS-008", "system_requirement", ["SYS-004"], "The component shall answer within a second.")
    criteria = lambda id: _hand(e, id).criteria
    assert criteria("USM-003") == criteria("USM-002") == ["DOM-003", "DOM-005", "USM-003"]
    assert criteria("DOM-001") == ["DOM-003", "DOM-005", "SYS-007"], "its aggregate's rules and its component's requirement"
    e.change("DOM-005", "gone", removed=True)
    assert criteria("USM-002") == ["DOM-003", "USM-003"]


def case_an_accepted_test_on_changed_code_has_to_run_again(e):
    """Story delivery: a submission that changes code an accepted test runs on, and does not list that test, is
    refused. One that lists it is refused when it fails and accepted when it passes."""
    _two_stories(e)
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO, rerun=[], expect="reject")
    assert _refused(e) == ["not run"]
    assert [[u.ref for u in f.subjects] for f in e.log[-1].checks[0].findings if f.detail == "not run"] == [["t_one"]]
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO, failing=("t_one",), expect="reject")
    assert _refused(e) == ["test failed"]
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO, rerun=["t_one"])


def case_an_accepted_test_runs_again_where_its_component_depends_on_the_changed_one(e):
    """Story delivery: a test runs again when a component changes that its own component depends on, at any distance,
    though it names no file of it. It does not when a component changes that depends on its own."""
    a, b, c = "src/a/lib.rs", "src/b/lib.rs", "src/c/lib.rs"
    e.add("SYS-005", "component", ["SYS-001", "PRD-001"], owns=["src/c"], depends_on=["SYS-002"])
    e.submit({a: "1", b: "1", c: "1"}, tests={"src/a/tests/a.rs": [("t_a", [a], ["ears:PRD-001"])],
                                              "src/b/tests/b.rs": [("t_b", [b], ["ears:PRD-001"])],
                                              "src/c/tests/c.rs": [("t_c", [c], ["ears:PRD-001"])]})
    owed = lambda e: [u.ref for f in e.log[-1].checks[0].findings if f.detail == "not run" for u in f.subjects]
    for path, reached in ((b, ["t_a", "t_b", "t_c"]), (a, ["t_a", "t_c"]), (c, ["t_c"])):
        e.submit({path: "2"}, rerun=[], expect="reject")
        assert sorted(owed(e)) == reached and _refused(e) == ["not run"], path
        assert {f.check for f in e.log[-1].checks[0].findings if f.detail == "not run"} == {"run"}
    e.submit({b: "3"}, rerun=["t_a", "t_b"], expect="reject")
    assert owed(e) == ["t_c"]


def case_a_neighbours_rerun_gives_no_evidence(e):
    """The simulation thread's state, and the reason for the two lines of `linked`. A criterion changes its meaning,
    and the story next door is delivered first. Its code reaches the criterion's old test, so it runs that test again
    and the test passes. The criterion stays without evidence until it is delivered itself."""
    _two_stories(e)
    e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    s = e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO)
    assert [(r.test_id, r.outcome) for r in s.valid_runs] == [("t_two", "pass"), ("t_one", "pass")]
    assert _evidence(e, "USM-003") == [] and _evidence(e, "USM-005") == ["t_two"]
    e.submit({_LIB: "three"}, under=_hand(e, "USM-002"), tests={_ONE: [("t_first", [_LIB], ["ears:USM-003"])]})
    assert _evidence(e, "USM-003") == ["t_first"] and _evidence(e, "USM-005") == ["t_two"]


def case_evidence_outlives_code_and_ends_with_its_items_meaning(e):
    """Joined trial: a criterion keeps its evidence while neighbours change the code under its test, one after the
    other, and while the items around it change their meaning: its story, the epic, the requirement above, the
    component and the criterion next door. It ends when the criterion changes its own."""
    _two_stories(e, two=True)
    e.submit({_LIB: "three", "src/b/more.rs": "1"})
    assert _evidence(e, "USM-003") == ["t_one"]
    for id, text in (("USM-002", "A changed story"), ("USM-001", "A changed epic"), ("SYS-004", "a changed component"),
                     ("PRD-001", "The system shall store contacts for good."),
                     ("USM-005", "When a user deletes a contact, the system shall ask twice.")):
        e.change(id, text)
        assert _evidence(e, "USM-003") == ["t_one"], id
    e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    assert _evidence(e, "USM-003") == []


def case_a_test_file_is_rewritten_only_by_a_delivery_that_answers_for_its_items(e):
    """Story delivery: a delivery that rewrites the test file of an item it does not answer for is sent back for a
    refreshed handoff, whether the test changes, only the file's bytes do, or a test joins it. A delivery that answers
    for the item may."""
    _two_stories(e)
    two = _T_TWO[_TWO][0]
    for files, tests in (({_LIB: "two"}, {_ONE: [("t_one", [_LIB], ["ears:USM-005"])]}),
                         ({_LIB: "two", _ONE: "rewritten"}, {**_T_ONE, **_T_TWO}),
                         ({_LIB: "two"}, {_ONE: _T_ONE[_ONE] + [two]})):
        e.submit(files, under=_hand(e, "USM-004"), tests=tests, expect="reject")
        assert "refresh" in _refused(e), tests
    e.submit({_LIB: "two", _ONE: "rewritten"}, under=_hand(e, "USM-002"), tests=_T_ONE)
    both = ("t_both", [_LIB], ["ears:USM-005", "ears:USM-003"])
    for n, rows in enumerate(([two] + _T_ONE[_ONE], [both])):       # one file, or one test, that serves both stories
        e.submit({_LIB: f"three{n}"}, under=_hand(e, "USM-004", "USM-002"), tests={_ONE: rows})
        e.submit({_ONE: f"rewritten{n}"}, under=_hand(e, "USM-004"), tests={_ONE: rows}, expect="reject")
        assert _refused(e) == ["refresh"], rows


def case_an_accepted_test_is_deleted_only_by_a_delivery_that_answers_for_its_items(e):
    """Story delivery: deleting an accepted test, with its file or out of it, is a change to the tests of its items. A
    neighbour's delivery that does it is sent back. The item's own delivery has to leave it another test."""
    _two_stories(e)
    e.submit({_LIB: "two", _ONE: None}, under=_hand(e, "USM-004"), tests=_T_TWO, expect="reject")
    assert _refused(e) == ["refresh"]
    e.submit({_LIB: "two"}, under=_hand(e, "USM-002"), tests={_ONE: _T_ONE[_ONE] + [("t_more", [_LIB], ["ears:USM-003"])]})
    e.submit({_LIB: "three", _ONE: "two"}, under=_hand(e, "USM-004"), tests={_ONE: _T_ONE[_ONE], **_T_TWO}, expect="reject")
    assert "refresh" in _refused(e), "one of the two tests in the file is left out"
    e.submit({_ONE: None}, under=_hand(e, "USM-002"), expect="reject")
    assert _refused(e) == ["tests"]
    e.submit({_ONE: None}, under=_hand(e, "USM-002"), tests={_TWO: [("t_new", [_LIB], ["ears:USM-003"])]})
    assert _evidence(e, "USM-003") == ["t_new"]


def case_a_story_writes_tests_for_its_criteria_and_code_for_all_it_reads(e):
    """Story delivery: a story's delivery that tests the requirement above or a neighbour's criterion, in a file of its
    own, is sent back, though it reads the requirement. Its code may realize any structured item it reads, in its
    slice or beside it."""
    _two_stories(e)
    h = _hand(e, "USM-004")
    assert "PRD-001" in ids(h.slice.requirements)
    for id in ("PRD-001", "USM-003"):
        e.submit({_LIB: "two"}, under=_hand(e, "USM-004"),
                 tests={**_T_TWO, _REQ: [("t_req", [_LIB], ["ears:" + id])]}, expect="reject")
        assert _refused(e) == ["refresh"], id
    e.submit({_LIB: "three"}, under=_hand(e, "USM-004"), tests=_T_TWO,
             declared=[e.ns["sig"]("b::ask", _LIB, "pub fn ask()", ["UX-002"])])
    o = project(e.source)
    _modelled(o)
    h = _hand(o, "USM-002")
    assert "DOM-004" in ids(h.pack.near) and "DOM-004" not in ids(h.slice.requirements)
    o.submit({_LIB: "one"}, under=h, tests=verifies(_LIB, "USM-003", "DOM-003"),
             declared=[o.ns["sig"]("b::Entity", _LIB, "pub struct Entity", ["DOM-004"])])


def case_an_assertion_is_dropped_only_by_a_delivery_that_answers_for_its_item(e):
    """Story delivery: a delivery that drops an assertion naming another story's criterion is sent back, also when a
    second assertion of that criterion stays in the file. One that moves them within the file is accepted."""
    _two_stories(e, one=False)
    named = lambda *lines: {_LIB: [(n, "USM-003") for n in lines]}
    e.submit({_LIB: "one"}, under=_hand(e, "USM-002"), tests=_T_ONE, asserts=named(3, 9))
    for n, left in enumerate((named(), named(3), named(9))):
        e.submit({_LIB: f"two{n}"}, under=_hand(e, "USM-004"), tests=_T_TWO, asserts=left, expect="reject")
        assert _refused(e) == ["refresh"], left
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO, asserts=named(4, 12))


def case_a_requirement_is_delivered_once_everything_below_it_is_proven(e):
    """Story delivery: a handoff governed by a requirement answers for the requirement and for every criterion below
    it. A criterion below that has evidence needs no new test, one without refuses the work. No delivery of a story
    is evidence of the requirement."""
    _two_stories(e)
    req = {_REQ: [("t_req", [_LIB], ["ears:PRD-001"])]}
    h = _hand(e, "PRD-001")
    assert h.criteria == ["PRD-001", "USM-003", "USM-005"]
    e.submit({}, under=h, tests=req, expect="reject")
    assert [(f.detail, [u.ref for u in f.subjects]) for f in e.log[-1].checks[0].findings
            if f.detail == "tests"] == [("tests", ["USM-005"])]
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO)
    assert _evidence(e, "PRD-001") == []
    s = e.submit({}, under=_hand(e, "PRD-001"), tests=req)
    assert s.criteria == ["PRD-001", "USM-003", "USM-005"] and _evidence(e, "PRD-001") == ["t_req"]


def case_a_direct_fix_answers_for_the_tests_it_writes(e):
    """Joined trial: a direct fix answers for the EARS items named by the tests it writes, and rests on the slice of
    what it touched. The accepted tests it runs beside them, whether it has to or runs the whole suite, keep evidence
    and create none: a criterion that has changed its meaning stays open."""
    _two_stories(e, two=True)
    s = e.submit({_LIB: "three"}, tests={_REQ: [("t_req", [_LIB], ["ears:PRD-001"])]})
    assert s.criteria == ["PRD-001"] and {"PRD-001", "SYS-004"} <= set(ids(s.basis.requirements))
    e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    for files in ({"src/b/other.rs": "1"}, {"src/a/lib.rs": "1"}, {}):
        s = e.submit(files)
        assert ids(s.tests) == ["t_one", "t_req", "t_two"] and s.criteria == [], files
        assert _evidence(e, "USM-003") == [] and _evidence(e, "USM-005") == ["t_two"], files


def case_a_direct_fix_that_names_no_test_proves_nothing(e):
    """Story delivery: a direct fix with code and no test, where no accepted test runs on the code, is accepted and
    answers for nothing. An assertion it adds asks for a test of its item."""
    _two_stories(e, one=False)
    e.submit({_LIB: "one"}, asserts={_LIB: [(3, "USM-003")]}, expect="reject")
    assert _refused(e) == ["tests"]
    s = e.submit({_LIB: "two"})
    assert s.criteria == [] and _evidence(e, "USM-003") == []


def case_a_request_for_evidence_wants_a_delivery_that_answers_for_the_item(e):
    """Story delivery: a request for evidence of a requirement is not answered by the delivery of a story below it,
    though that delivery rests on the requirement and runs its test again. It is by one that answers for it."""
    ns = e.ns
    _two_stories(e, two=True)
    e.submit({}, under=_hand(e, "PRD-001"), tests={_REQ: [("t_req", [_LIB], ["ears:PRD-001"])]})
    e.change("PRD-001", "The system shall store contacts for good.")
    _review_all(e)
    full_pass(e, ["PRD-001"])
    q, = (q for q in ns["outstanding"]() if q.kind == "evidence" and q.subjects[0].ref == "PRD-001")
    s = e.submit({_LIB: "three"}, under=_hand(e, "USM-004"))
    assert "PRD-001" in ids(s.basis.requirements) and "t_req" in ids(s.tests) and not ns["matches"](q, s)
    e.submit({}, under=_hand(e, "USM-002"))
    assert ns["matches"](q, e.submit({}, under=_hand(e, "PRD-001")))


def case_a_failure_under_a_neighbours_handoff_is_the_items_own(e):
    """Repair 2: a test that fails on accepted code under the handoff of another story marks its own item, though the
    submission does not rest on it. It ends when that item changes its meaning."""
    _two_stories(e, two=True)
    s = e.submit({}, under=_hand(e, "USM-004"), failing=("t_one",), expect="reject")
    assert "USM-003" not in ids(s.basis.requirements)
    assert _state_of(e, "USM-003") == "drift" and _state_of(e, "USM-005") == "ok"
    e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    assert not e.ns["failures"](e.ns["current"]("USM-003")) and _state_of(e, "USM-003") == "unverified"


def case_a_failure_outlasts_an_answer_that_does_not_reach_it(e):
    """Repair 7, in the canon as well: a criterion is tested in two components, and one of the tests fails. Work under
    the story's handoff that changes the other component answers the request for a repair without running the failing
    test. The failure stays and the next pass asks again."""
    ns, far = e.ns, "src/d/lib.rs"
    _two_stories(e, one=False)
    e.add("SYS-005", "component", ["SYS-001", "UX-001"], owns=["src/d"], depends_on=[])
    both = {**_T_ONE, "src/d/tests/far.rs": [("t_far", [far], ["ears:USM-003"])]}
    e.submit({_LIB: "1", far: "1"}, under=_hand(e, "USM-002"), tests=both)
    f = e.submit({}, failing=("t_one",), expect="reject")
    asks = lambda: [q for q in ns["outstanding"]() if (q.kind, q.detail) == ("code", (f.change_id, "t_one"))]
    full_pass(e, ["USM-003"])
    q, = asks()
    s = e.submit({far: "2"}, under=_hand(e, "USM-002"), rerun=("t_far",), answers=[q.id])
    assert ids(s.tests) == ["t_far"] and not asks()
    assert _state_of(e, "USM-003") == "drift"
    full_pass(e, ["USM-003"])
    e.submit({_LIB: "2"}, under=_hand(e, "USM-002"), answers=[asks()[0].id])
    assert _state_of(e, "USM-003") == "ok" and not asks()


def case_a_refused_story_is_answered_by_a_handoff_of_the_story(e):
    """Repair 3: a story's work that a neighbour's test refuses asks for a new handoff, and one governed by the story
    alone answers. Work refused for a rewritten test of the neighbour is answered by one that governs the neighbour's
    criterion too."""
    ns = e.ns
    _two_stories(e)

    def answered(files, tests, failing, *roots):
        h = _hand(e, "USM-004")
        e.submit(files, under=h, tests=tests, failing=failing, expect="reject")
        q = next(q for q in ns["outstanding"]() if q.subjects[0].ref == h.work_id)
        e.drafts.append(ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
        assert ns["generate"]("handoff", "system", [_now(e, k) for k in roots], [q.id]).outcome == "ok"
        return q not in ns["outstanding"]()
    assert answered({_LIB: "two"}, _T_TWO, ("t_one",), "USM-004")
    rewritten = {_ONE: [("t_one", [_LIB], ["ears:USM-005"])]}
    assert not answered({_LIB: "three"}, rewritten, (), "USM-004")
    assert answered({_LIB: "three"}, rewritten, (), "USM-004", "USM-002")


def case_evidence_ends_where_a_new_dependency_reaches_code_that_changed(e):
    """Joined trial: code of a component changes and a test of another one does not run on it. Then the component under
    the test takes on a dependency on the first. The test has never run on the code it now reaches, so its item owes
    evidence again. Where that code has not changed since the test ran, the evidence stands."""
    for changed in (True, False):
        o = project(e.source)
        e.others.append(o)
        _two_stories(o)
        o.change("SYS-002", "alone", depends_on=[])
        if changed:
            assert o.submit({"src/a/lib.rs": "1"}, rerun=[]).tests == []
        assert _evidence(o, "USM-003") == ["t_one"]
        o.change("SYS-004", "relies on the other one", depends_on=["SYS-002"])
        assert _evidence(o, "USM-003") == ([] if changed else ["t_one"])


def case_a_test_that_is_only_kept_has_to_pass_whatever_became_of_its_tag(e):
    """Repair 5: a neighbour's test that a delivery only runs again counts although its tag no longer fits its item,
    and refuses the work when it fails. The same test is refused where the delivery answers for its item, and so is a
    new one that names no item."""
    _two_stories(e, one=False)
    e.change("USM-003", "If saving fails, then the system shall say so.")
    e.submit({_LIB: "one"}, under=_hand(e, "USM-002"), tests={
        _ONE: [("t_one", [_LIB], ["ears:USM-003", "negative:USM-003"])]})
    e.change("USM-003", "The system shall save.")
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO, failing=("t_one",), expect="reject")
    assert _refused(e) == ["test failed"]
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004", "USM-002"), tests=_T_TWO, expect="reject")
    assert "tags" in _refused(e), "its item has no unwanted condition any more"
    idle = {_TWO: _T_TWO[_TWO] + [("t_idle", [_LIB], [])]}
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=idle, expect="reject")
    assert _refused(e) == ["tags"]
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO)


def case_a_story_rewrites_no_code_that_its_own_family_tests(e):
    """M4 Independence: work by the model family that wrote a neighbour's test is invalid evidence once that test runs
    on its code, under a handoff and as a direct fix. Another family may do the work, and so may this one under a
    handoff of both stories that has a third family write the neighbour's test again."""
    claude = dict(by=("opus", "claude"), tester=("neon", "gemini"))
    _two_stories(e)
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO, expect="reject", **claude)
    assert _refused(e) == ["invalid_evidence"]
    e.submit({_LIB: "two"}, tests=_T_TWO, expect="reject", **claude)
    assert _refused(e) == ["invalid_evidence"], "a direct fix"
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004", "USM-002"), tests=_T_TWO, expect="reject", **claude)
    assert _refused(e) == ["invalid_evidence"], "governed, and the test is as it was"
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO)
    again = {**_T_TWO, _ONE: _T_ONE[_ONE] + [("t_more", [_LIB], ["ears:USM-003"])]}
    e.submit({_LIB: "three"}, under=_hand(e, "USM-004", "USM-002"), tests=again, **claude)


def case_two_families_change_sides_on_shared_code(e):
    """M4 Independence: one family writes the code of two stories and another their tests. The two change sides in one
    delivery of both stories, by a handoff or a direct fix, and story by story by way of a third family that writes the
    tests in between. The tests alone cannot move to the family of the code."""
    ns, both = e.ns, {**_T_ONE, **_T_TWO}
    gpt, claude, gemini = ("astra", "gpt"), ("opus", "claude"), ("neon", "gemini")

    def apart():
        a = ns["accepted"]()
        family = {v.ref: v.family for v in a.artifacts}
        assert all(family[t.artifact] != family[p] for t in a.tests for p in t.exercises)
        assert _state_of(e, "USM-003") == _state_of(e, "USM-005") == "ok"
        return family[_LIB], family[_ONE], family[_TWO]
    _two_stories(e, two=True)
    assert apart() == ("gpt", "claude", "claude")
    e.submit({}, under=_hand(e, "USM-002"), tests=_T_ONE, tester=gpt, expect="reject")
    assert _refused(e) == ["invalid_evidence"]
    e.submit({_LIB: "3"}, under=_hand(e, "USM-002", "USM-004"), tests=both, by=claude, tester=gpt)
    assert apart() == ("claude", "gpt", "gpt")
    e.submit({_LIB: "4"}, tests=both, by=gpt, tester=claude)
    assert apart() == ("gpt", "claude", "claude")
    for story, tests in (("USM-002", _T_ONE), ("USM-004", _T_TWO)):
        e.submit({}, under=_hand(e, story), tests=tests, tester=gemini)
        apart()
    e.submit({_LIB: "5"}, under=_hand(e, "USM-004"), by=claude)
    assert apart() == ("claude", "gemini", "gemini")
    for story, tests in (("USM-002", _T_ONE), ("USM-004", _T_TWO)):
        e.submit({}, under=_hand(e, story), tests=tests, tester=gpt)
    assert apart() == ("claude", "gpt", "gpt")


_SAID = {"USM-003": "t_criterion", "USM-006": "t_whole", "DOM-003": "t_rule", "UX-002": "t_screen", "SYS-005": "t_part",
         "SYS-006": "t_container", "PRD-001": "t_req"}

def _statements(e):
    """The standard project with a model and a test for each of seven statements, all delivered at once: a criterion
    that depends on the invariant, one that depends on the aggregate, the invariant, an interaction of a screen, a
    system requirement of a component and one of the container, and the product requirement."""
    _modelled(e)
    e.add("USM-006", "acceptance_criterion", ["USM-002"], "When a user opens the list, the system shall sort it.",
          depends_on=["DOM-002"])
    e.add("UX-002", "interaction", ["UX-001", "USM-002"], "When a user taps save, the screen shall close.")
    e.add("SYS-005", "system_requirement", ["SYS-004"], "The component shall answer within a second.")
    e.add("SYS-006", "system_requirement", ["SYS-001"], "The container shall start within a minute.")
    e.submit({_LIB: "1"}, tests={_REQ: [(t, [_LIB], [f"ears:{k}"]) for k, t in _SAID.items()]})
    assert _ended(e) == set()


def _ended(e):
    return {k for k, t in _SAID.items() if _evidence(e, k) != [t]}


def _after(e, *change, **kw):
    "The statements whose evidence a change ends, on a project of its own."
    o = project(e.source)
    e.others.append(o)
    _statements(o)
    o.change(*change, **kw)
    return _ended(o)


def case_what_a_statement_speaks_of_is_part_of_what_it_says(e):
    """Evidence rule: an invariant speaks of its aggregate, an interaction of its screen, a system requirement of its
    component or container. When that parent changes its meaning, the evidence of the statement ends, and that of
    the statements that do not speak of it stands."""
    assert _after(e, "UX-001", "The search screen") == {"UX-002"}
    assert _after(e, "SYS-004", "The search over all contacts") == {"SYS-005"}
    assert _after(e, "SYS-001", "A background job") == {"SYS-006"}
    assert "DOM-003" in _after(e, "DOM-002", "A household with its addresses.")


def case_what_a_statement_depends_on_is_part_of_what_it_says(e):
    """Evidence rule: a dependency is part of what a criterion says, and one that is a statement brings what it says in
    turn. So a change of the invariant ends its own evidence and that of the criterion that depends on it, and a
    change of the aggregate ends both of these and that of the criterion that depends on the aggregate."""
    assert _after(e, "DOM-003", "The aggregate shall hold two addresses.") == {"DOM-003", "USM-003"}
    assert _after(e, "DOM-002", "A household with its addresses.") == {"DOM-003", "USM-003", "USM-006"}


def case_the_reach_of_a_statement_stops_at_what_it_speaks_of(e):
    """Evidence rule: only a statement brings what it refers to. A screen that becomes a parent of the container ends
    the evidence of the container's requirement, and not that of a component in it. The story above a criterion, the
    context of an aggregate and the component a component depends on end nothing."""
    o = project(e.source)
    e.others.append(o)
    _statements(o)
    o.add("UX-003", "screen", ["USM-002"], "The list.")
    assert _ended(o) == set()
    o.change("SYS-001", "The program", parents=["PRD-001", "UX-003"])
    assert _ended(o) == {"SYS-006"}
    for id, text in (("USM-002", "Another story"), ("DOM-001", "Another context"), ("SYS-002", "Another component")):
        assert _after(e, id, text) == set(), id


def case_the_words_of_a_statement_and_of_what_it_speaks_of_are_part_of_it(e):
    """Evidence rule: a term is part of what an item says where the item uses its word, or the thing that the item
    speaks of does. A term that arrives for such a word, changes its meaning or goes ends the evidence. A term whose
    word stands elsewhere ends nothing."""
    unit = {"DOM-003", "USM-003", "USM-006"}                    # the aggregate is `changed as one unit`
    arrives, goes = project(e.source), project(e.source)
    e.others += [arrives, goes]
    _statements(arrives)
    arrives.add("INT-005", "term", text="Seven days.", words=["week"])
    assert _ended(arrives) == set()
    arrives.add("INT-004", "term", text="One kept together.", words=["unit"])
    assert _ended(arrives) == unit
    arrives.submit({}, under=_hand(arrives, "PRD-001", "DOM-001", "SYS-001"))
    assert _ended(arrives) == set()
    arrives.change("INT-004", "One written together.")
    assert _ended(arrives) == unit
    goes.add("INT-004", "term", text="One kept together.", words=["unit"])
    _statements(goes)
    goes.change("INT-004", "gone", removed=True)
    assert _ended(goes) == unit


def case_a_term_that_came_and_went_leaves_the_evidence_of_before(e):
    """Evidence rule: a term arrives for a word of the aggregate and is removed again. The statements that speak of
    the aggregate say again what they said when their tests passed, and no code has changed, so the evidence that the
    term ended stands again."""
    _statements(e)
    e.add("INT-004", "term", text="One kept together.", words=["unit"])
    assert _ended(e) == {"DOM-003", "USM-003", "USM-006"}
    e.change("INT-004", "gone", removed=True)
    assert _ended(e) == set()


def case_a_term_that_gains_a_word_asks_for_a_delivery_of_what_says_it(e):
    """Joined trial: a term gains a word that a requirement says, a confirmed rewording. The evidence of that
    requirement ends and no other. A direct fix that runs the test again does not renew it. Work under a handoff of
    the requirement does, with the old code and the old test."""
    ns = e.ns
    e.add("INT-004", "term", text="A person the user keeps details of.", words=["contact"])
    _statements(e)
    assert ns["uses"](ns["live_graph"]()["PRD-001"], ns["live_graph"]()["INT-004"]) == []
    t = e.change("INT-004", "A person the user keeps details of.", editorial=True, words=["contact", "contacts"])
    assert ns["editorial"](ns["state"](t)) and _ended(e) == {"PRD-001"}
    full_pass(e, sorted(_SAID))
    assert "PRD-001" in {q.subjects[0].ref for q in ns["outstanding"]() if q.kind == "evidence"}
    e.submit({})
    assert _ended(e) == {"PRD-001"}
    e.submit({}, under=_hand(e, "PRD-001"))
    assert _ended(e) == set()


def case_each_word_of_a_term_that_a_statement_uses_is_part_of_it(e):
    """Evidence rule: a requirement and an invariant use one word of a term and say another that the term does not hold
    yet. The term gains it, a confirmed rewording. Both now use the term twice, so their evidence ends, and with it
    that of the criterion that depends on the invariant."""
    e.add("INT-004", "term", text="A person the user keeps details of.", words=["contact"])
    e.change("PRD-001", "The system shall store contacts by the name of the contact.")
    _statements(e)
    e.change("DOM-003", "The aggregate shall hold contacts under the name of the contact.")
    e.submit({}, under=_hand(e, "USM-003"))
    assert _ended(e) == set()
    e.change("INT-004", "A person the user keeps details of.", editorial=True, words=["contact", "contacts"])
    assert _ended(e) == {"PRD-001", "DOM-003", "USM-003"}


def case_a_term_counts_where_it_is_the_first_item_of_the_project(e):
    """Evidence rule: the project begins with a term, which a requirement uses. A confirmed rewording of the term leaves
    the evidence of the requirement, and a new meaning ends it."""
    o = Engine(e.source)
    e.others.append(o)
    o.start()
    o.add("INT-001", "term", text="A person the user knows.", words=["contact"])
    o.add("INT-002", "capability")
    o.add("PRD-001", "functional_requirement", ["INT-002"], "The system shall store each contact.")
    o.add("SYS-001", "container", ["PRD-001"], container_layer="application")
    o.add("SYS-002", "component", ["SYS-001", "PRD-001"], owns=["src/a"])
    o.submit({"src/a/lib.rs": "1"}, tests=verifies("src/a/lib.rs", "PRD-001"))
    assert next(iter(o.ns["live_graph"]())) == "INT-001" and _evidence(o, "PRD-001") == ["t1"]
    o.change("INT-001", "Somebody the user knows.", editorial=True)
    assert _evidence(o, "PRD-001") == ["t1"]
    o.change("INT-001", "A person or a company.")
    assert _evidence(o, "PRD-001") == []


def case_evidence_ends_when_what_a_statement_speaks_of_is_gone(e):
    """Evidence rule: the aggregate that an invariant speaks of is removed, and the evidence of the invariant ends with
    it, though the invariant itself stands as it was."""
    _modelled(e)
    e.add("DOM-005", "invariant", ["DOM-002"], "The entry shall hold one number.")
    e.add("DOM-006", "aggregate", ["DOM-001"])
    e.change("DOM-005", "The entry shall hold one number.", parents=["DOM-006"])
    e.submit({_LIB: "1"}, tests={_REQ: [("t_rule", [_LIB], ["ears:DOM-005"])]})
    assert _evidence(e, "DOM-005") == ["t_rule"]
    e.change("DOM-006", "gone", removed=True)
    assert "DOM-005" in e.ns["live_graph"]() and _evidence(e, "DOM-005") == []


def case_a_rewording_leaves_evidence(e):
    """Evidence rule: a confirmed rewording of a statement, of what it speaks of or of what it depends on leaves its
    evidence, one after the other. A change of meaning after them ends it."""
    o = project(e.source)
    e.others.append(o)
    _statements(o)
    for id, text in (("USM-003", "When a user saves, the system shall say so."), ("DOM-002", "Changed as a unit."),
                     ("DOM-003", "The aggregate shall have at least one address."),
                     ("USM-003", "When a user saves, the system shall tell the user.")):
        o.change(id, text, editorial=True)
        assert _ended(o) == set(), id
    o.change("DOM-002", "A household with its addresses.")
    assert _ended(o) == {"DOM-003", "USM-003", "USM-006"}


def case_the_relations_of_a_statement_are_part_of_what_it_says(e):
    """Evidence rule: a criterion that takes on a dependency, or drops one, says something else, so its evidence ends,
    and that of the criterion beside it stands."""
    assert _after(e, "USM-006", "When a user opens the list, the system shall sort it.",
                  depends_on=["DOM-002", "DOM-004"]) == {"USM-006"}
    assert _after(e, "USM-003", "When a user saves, the system shall confirm it.", depends_on=[]) == {"USM-003"}


def case_evidence_is_what_passed_and_names_the_item(e):
    """Joined trial: a delivery gives evidence of an item by its tests that name the item. A test of another item in the
    same delivery is none of it, and a test that the delivery answers with a failure is refused with it."""
    _two_stories(e, one=False)
    h = _hand(e, "USM-001")
    both = {_ONE: [("t_one", [_LIB], ["ears:USM-003"]), ("t_too", [_LIB], ["ears:USM-003"])], **_T_TWO}
    e.submit({_LIB: "one"}, under=h, tests=both, failing=("t_too",), expect="reject")
    assert _evidence(e, "USM-003") == _evidence(e, "USM-005") == []
    e.submit({_LIB: "one"}, under=_hand(e, "USM-001"), tests=both)
    assert _evidence(e, "USM-003") == ["t_one", "t_too"] and _evidence(e, "USM-005") == ["t_two"]


def case_work_that_leaves_out_a_test_it_reaches_is_not_run(e):
    """Joined trial: work answers for a criterion that has evidence, changes the code under its test and leaves the test
    out. The criterion counts as covered by the old pass, and the work is refused all the same, since that test was
    not run. This holds for work under a handoff and for a direct fix."""
    _two_stories(e)
    e.submit({_LIB: "two"}, under=_hand(e, "USM-001"), tests=_T_TWO, rerun=[], expect="reject")
    assert _refused(e) == ["not run"] and e.work[-1].criteria == ["USM-003", "USM-005"]
    e.submit({_LIB: "three"}, asserts={_LIB: [(3, "USM-003")]}, rerun=[], expect="reject")
    assert _refused(e) == ["not run"] and e.work[-1].criteria == ["USM-003"]
    e.submit({_LIB: "three"}, asserts={_LIB: [(3, "USM-003")]})
    assert _evidence(e, "USM-003") == ["t_one"]


def case_the_test_of_a_removed_criterion_has_to_go_first(e):
    """Joined trial: a criterion is removed and its test stands. Every delivery is refused until the test is gone. The
    story next door may delete the test where it has the file to itself. Where the file also holds a test of a live
    criterion next door, that criterion's story or a direct fix rewrites the file."""
    six = ("t_six", [_LIB], ["ears:USM-006"])
    for shared in (False, True):
        o = project(e.source)
        e.others.append(o)
        _two_stories(o, one=False)
        o.add("USM-006", "acceptance_criterion", ["USM-002"], "When a user saves twice, the system shall keep one.")
        apart = {} if shared else {"src/b/tests/six.rs": [six]}
        o.submit({_LIB: "1"}, under=_hand(o, "USM-002"), tests={_ONE: _T_ONE[_ONE] + [six] * shared, **apart})
        o.change("USM-003", "gone", removed=True)
        o.submit({_LIB: "2"}, under=_hand(o, "USM-004"), tests=_T_TWO, expect="reject")
        assert _refused(o) == ["target"]
        o.submit({"src/a/lib.rs": "1"}, rerun=[], expect="reject")
        assert _refused(o) == ["target"]
        if shared:
            o.submit({_LIB: "2"}, under=_hand(o, "USM-004"), tests={_ONE: [six], **_T_TWO}, expect="reject")
            assert _refused(o) == ["refresh"]
            o.submit({}, tests={_ONE: [six]})
            o.submit({_LIB: "2"}, under=_hand(o, "USM-004"), tests=_T_TWO)
        else:
            o.submit({_LIB: "2", _ONE: None}, under=_hand(o, "USM-004"), tests=_T_TWO)
        assert _evidence(o, "USM-006") == ["t_six"] and _evidence(o, "USM-005") == ["t_two"]


def case_evidence_stands_while_a_later_delivery_lists_its_code_unchanged(e):
    """Joined trial: a delivery elsewhere tests its own code together with the code under a criterion's test, which it
    lists as it stands. It need not run the criterion's test again, and the evidence stands."""
    _two_stories(e)
    s = e.submit({"src/a/lib.rs": "1"}, rerun=[],
                 tests={"src/a/tests/a.rs": [("t_a", ["src/a/lib.rs", _LIB], ["ears:PRD-001"])]})
    assert _LIB in [v.ref for v in s.artifacts] and ids(s.tests) == ["t_a"] and _evidence(e, "USM-003") == ["t_one"]


def case_a_broken_criterion_holds_up_its_own_story_and_not_the_one_next_door(e):
    """Joined trial: a criterion loses the rule it depends on, so the graph check blocks it. The story next door, whose
    code reaches the criterion's test, runs that test again and is accepted. The criterion's own story and a direct fix
    to the code under its test are refused with the finding, and a direct fix elsewhere or a change of the plan is not."""
    broken = ("missing", "DOM-003")
    for tag, files, governing, refused in (("the story next door", {_LIB: "2"}, "USM-002", False),
                                           ("its own story", {_LIB: "2"}, "USM-004", True),
                                           ("its own story, with nothing changed", {}, "USM-004", True),
                                           ("a direct fix", {_LIB: "2"}, None, True),
                                           ("a direct fix elsewhere", {"src/a/lib.rs": "1"}, None, False),
                                           ("a change of the plan", {"plan.md": "1"}, None, False)):
        o = project(e.source)
        e.others.append(o)
        _two_stories(o, two=True)
        o.add("DOM-002", "aggregate", ["DOM-001"])
        o.add("DOM-003", "invariant", ["DOM-002"], "The aggregate shall hold one address.")
        o.change("USM-005", "When a user deletes a contact, the system shall ask once.", depends_on=["DOM-003"])
        o.change("DOM-003", "gone", removed=True)
        o.submit(files, under=governing and _hand(o, governing), rerun=[] if files and _LIB not in files else None,
                 plan={"plan.md": ["Deliver USM-001"]} if "plan.md" in files else None,
                 expect="reject" if refused else "accept")
        assert (broken in [f.detail for f in o.log[-1].checks[0].findings]) is refused, tag
    for listed, met in ((o.ns["requirement_rev"]("USM-999", 1), False), (_now(o, "USM-005"), True)):
        o.submit({"src/a/lib.rs": "2"}, input_revisions=[listed], expect="reject")
        found = [f.detail for f in o.log[-1].checks[0].findings]
        assert "governing revisions" in found and (broken in found) is met, "work meets it where it says it rests on it"


def case_a_broken_item_in_the_slice_holds_up_the_story(e):
    """I7 `submission_findings`, an older line: work is refused for a finding that stood before it, where the
    finding names an item the work rests on, though the work neither touches the item nor answers for it."""
    e.add("DOM-002", "aggregate", ["DOM-001"])
    e.change("USM-001", "An epic on the aggregate", depends_on=["DOM-002"])
    e.change("DOM-002", "gone", removed=True)
    e.submit({}, under=_hand(e, "USM-002"), expect="reject")
    assert ("missing", "DOM-002") in [f.detail for f in e.log[-1].checks[0].findings]
    e.submit({}, under=_hand(e, "DOM-001"))


def case_a_repair_is_answered_by_work_on_the_code_it_is_about(e):
    """D53, cut 11, for the joined trial: a ruling asks for a repair of the requirement's code. Work under a handoff of
    the requirement that changes another component alone answers for the requirement and passes its test, and the
    repair stays owed. The same work on the requirement's code answers it."""
    lib = "src/a/lib.rs"
    e.submit({lib: "1"}, tests=verifies(lib, "PRD-001"))
    t = rev(e, "PRD-001")
    dissent(e, t)
    _, entries = e.attend(t)
    e.decide(e.decision("accept", entry=entries["dispute"], redirect=[t.id]))
    c, _ = e.attend(t)
    q, = [q for q in c.requests if q.kind == "code"]
    s = e.submit({"src/b/x.rs": "1"}, under=_hand(e, "PRD-001"), answers=[q.id])
    assert s.criteria == ["PRD-001"] and ids(s.tests) == ["t1"]
    assert e.log[-1].answers == [] and q in e.ns["outstanding"]()
    e.submit({lib: "2"}, under=_hand(e, "PRD-001"), answers=[q.id])
    assert [a.id for a in e.log[-1].answers] == [q.id]


def case_a_supplement_gives_evidence_of_what_stood_when_it_came(e):
    """Joined trial: a delivery that waits for its runs gives no evidence. The supplement that brings them does, and the
    evidence holds for what the item said at the supplement."""
    _two_stories(e, one=False)
    h = _hand(e, "USM-002")
    s = e.submit({_LIB: "one"}, under=h, tests=_T_ONE, runs=None, runner_outcomes=[], expect=None)
    assert _evidence(e, "USM-003") == []
    e.supply(h.work_id, runs=[e.ns["run_outcome"]("t_one", "pass", "unit", e.ns["inputs_digest"](s))],
             runner_outcomes=[e.ns["runner_outcome"]("unit", "pass", e.ns["inputs_digest"](s))])
    assert _evidence(e, "USM-003") == ["t_one"]
    e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    assert _evidence(e, "USM-003") == []


def case_a_delivery_that_answers_for_a_changed_criterion_may_prove_it_with_the_old_test(e):
    """Build item 54, as ruled on 19 December: a delivery that has the changed criterion among its own may run the old
    test again, and that is evidence. The developer was asked for the criterion in its new wording, and the
    independent review is the gate. The handoff names the criterion, or the epic above it."""
    for roots in (("USM-004", "USM-003"), ("USM-001",)):
        o = project(e.source)
        e.others.append(o)
        _two_stories(o)
        o.change("USM-003", "When a user saves a contact, the system shall show it first.")
        s = o.submit({_LIB: "two"}, under=_hand(o, *roots), tests=_T_TWO)
        assert s.criteria == ["USM-003", "USM-005"] and _evidence(o, "USM-003") == ["t_one"], roots


def case_a_plan_that_says_nothing_is_refused(e):
    """I7 `scope`, an older line: a submission that changes the plan has to leave a plan with entries."""
    e.submit({"plan.md": "p"}, plan={"plan.md": []}, expect="reject")
    assert ("graph", "plan") in [(f.check, f.detail) for f in e.log[-1].checks[0].findings]
    e.submit({"plan.md": "q"}, plan={"plan.md": ["Deliver USM-002"]})


def case_an_accepted_file_keeps_its_role(e):
    """I7 `scope`, an older line: a path accepted as code cannot come back as a test file."""
    lib = "src/a/lib.rs"
    e.submit({lib: "1"}, tests=verifies(lib, "PRD-001"))
    row = e.ns["artifact"](lib, "2", "test", "opus", "claude")
    e.submit({lib: "2"}, artifacts=[row] + [v for v in e.code.artifacts if v.role == "test"], expect="reject")
    assert "changed role" in _refused(e)


def case_every_accepted_file_of_the_work_keeps_its_role(e):
    """I7 `scope`, an older line: work that lists two accepted files and changes the role of one is refused,
    whichever it is."""
    a, b = "src/a/lib.rs", "src/a/more.rs"
    e.submit({a: "1", b: "1"})
    row = lambda p, role: e.ns["artifact"](p, "2", role, "opus", "claude")
    for roles in (("test", "code"), ("code", "test")):
        e.submit({a: "2", b: "2"}, artifacts=[row(p, role) for p, role in zip((a, b), roles)], expect="reject")
        assert "changed role" in _refused(e), roles


def case_a_plan_counts_only_in_work_that_changes_it(e):
    """I7 `scope`, an older line: the plan cites a story that no component serves yet. Work on another story and
    a direct fix, which leave the plan as it stands, do not list that story among their governing items."""
    _two_stories(e, one=False)
    e.add("USM-006", "story", ["USM-001"])
    e.submit({"plan.md": "p"}, plan={"plan.md": ["Deliver USM-002", "Deliver USM-006"]})
    for work in (dict(under=_hand(e, "USM-002"), tests=_T_ONE), {}):
        s = e.submit({_LIB: "one" if work else "fix"}, **work)
        assert "USM-006" not in {k.id for k in s.input_revisions}


def case_a_plan_entry_lists_every_item_it_cites(e):
    """I7 `scope`, an older line: an entry cites two stories. Work under the handoff of the first cannot write it,
    and a direct fix that writes it lists both stories."""
    _two_stories(e, one=False)
    e.add("USM-006", "story", ["USM-001"])
    given = dict(plan={"plan.md": ["Deliver USM-002 and USM-006"]})
    e.submit({"plan.md": "p"}, under=_hand(e, "USM-002"), expect="reject", **given)
    assert "refresh" in _refused(e)
    s = e.submit({"plan.md": "p"}, **given)
    assert {"USM-002", "USM-006"} <= {k.id for k in s.input_revisions}


def case_what_is_wrong_with_the_work_as_such_blocks_as_a_fault_of_the_graph(e):
    """I7 `scope`, an older line: an empty plan, a file listed twice, a role that changed, a file outside the
    handoff, a second name for the work, an item that the handoff does not show and a false list of governing items
    are each a finding of the check `graph` that blocks."""
    lib = "src/a/lib.rs"
    _two_stories(e, one=False)
    e.submit({lib: "1"}, tests=verifies(lib, "PRD-001"))
    check, live = e.log[-1].checks[0], e.ns["live_graph"]()
    assert check.checks == ["graph", "ears-form", "coverage", "run", "signatures"]
    assert check.inputs == sorted(map(e.ns["ref"], live.values())) and len(live) > 2
    row = lambda role, rev="2": e.ns["artifact"](lib, rev, role, "astra", "gpt")
    for detail, files, work in (
            ("plan", {"plan.md": "p"}, dict(plan={"plan.md": []})),
            ("inventory", {}, dict(artifacts=[row("code"), row("code", None)])),
            ("changed role", {}, dict(artifacts=[row("test")])),
            (("write scope", lib), {lib: "2"}, dict(under=_hand(e, "UX-002"))),
            ("work identity", {lib: "2"}, dict(work=" ")),
            ("refresh", {_LIB: "2"}, dict(under=_hand(e, "USM-002"), tests=_T_TWO)),
            ("governing revisions", {lib: "2"}, dict(input_revisions=[])),
            ("governing revisions", {lib: "2"}, dict(input_revisions=[e.ns["requirement_rev"]("USM-999", 1)]))):
        e.submit(files, expect="reject", **work)
        found = {(f.check, f.disposition) for f in e.log[-1].checks[0].findings if f.detail == detail}
        assert found == {("graph", "block")}, (detail, found)


def case_an_aggregate_is_delivered_with_the_code_that_realizes_it(e):
    """Joined trial: work under the handoff of an aggregate realizes it in the component that serves it."""
    e.add("DOM-000", "aggregate", ["DOM-001"])
    e.change("SYS-002", "serves the aggregate", parents=["SYS-001", "PRD-001", "DOM-000"])
    h = _hand(e, "DOM-000")
    assert h.slice.requirements[0].id == "DOM-000" and "DOM-000" not in {k.id for k in h.pack.near}
    path = "src/a/entry.rs"
    e.submit({path: "1"}, under=h, declared=[e.ns["sig"]("a::Entry", path, "pub struct Entry", ["DOM-000"])])


def case_a_component_is_delivered_with_the_interface_it_exposes(e):
    """Joined trial: the handoff of a component holds its interface, and the work's signatures may realize it. The code of
    a story in another component, which does not depend on this one, may not, though the pack shows the whole design."""
    e.add("SYS-005", "interface", ["SYS-002"])
    path = "src/a/list.rs"
    h = _hand(e, "USM-002")
    assert "SYS-005" in {k.id for k in h.pack.common} - {k.id for k in h.slice.requirements}
    e.submit({_LIB: "1"}, under=h, expect="reject",
             declared=[e.ns["sig"]("b::list", _LIB, "pub fn list()", ["SYS-005"])])
    assert "refresh" in _refused(e)
    e.submit({path: "1"}, under=_hand(e, "SYS-002"),
             declared=[e.ns["sig"]("a::list", path, "pub fn list()", ["SYS-005"])])


def case_a_supplement_answers_the_request_of_its_work_among_others(e):
    """I7 `scope`, an older line: two works wait for their runs. The supplement of the later one names the request
    of its own work, which is not the first that is outstanding."""
    works = [e.submit({p: "1"}, runs=None, expect=None) for p in ("src/a/lib.rs", "src/b/lib.rs")]
    assert [q.subjects[0].ref for q in e.ns["outstanding"]()] == [s.work_id for s in works]
    e.supply(works[1].work_id, runs=[])


def case_a_direct_fix_answers_for_every_item_its_test_names(e):
    """Joined trial: a direct fix writes one test of two criteria and answers for both. So does one that rewrites the
    test under the same tags."""
    _two_stories(e, one=False)
    for n in "12":
        s = e.submit({_LIB: "1", _REQ: n}, tests={_REQ: [("t_both", [_LIB], ["ears:USM-003", "ears:USM-005"])]})
        assert s.criteria == ["USM-003", "USM-005"]


def case_a_submission_says_which_work_it_is(e):
    """I7 `scope`, an older line: work is a direct fix or has a handoff, and it names its work ID. A direct fix
    under the ID of a handoff, delegated work without one and a blank ID are each refused, and no request for a repair
    follows, whatever else is wrong with them."""
    lib = "src/a/lib.rs"
    h = _hand(e, "PRD-001")
    for work, over in ((None, dict(hotfix=False)), (" ", {}), (h.work_id, {})):
        e.submit({lib: "1"}, tests=verifies(lib, "PRD-001"), work=work, expect="reject", **over)
        assert "work identity" in _refused(e), (work, over)
        e.submit({lib: "1", "plan.md": "p"}, plan={"plan.md": []}, work=work, expect="reject", **{**over, "runs": None})
        assert e.log[-1].checks[0].findings[0].detail == "plan"
        assert not [q for c in e.log for q in c.requests if q.subjects[0].type == "submission"]
    e.submit({lib: "1"}, tests=verifies(lib, "PRD-001"))


def case_work_that_cannot_be_judged_rests_on_nothing(e):
    """I7 `scope`, an older line: work with a wrong ID, work under a handoff that is no longer current and work
    that names other revisions than it had to read are refused, and none of them has a basis. So a test that fails
    in them counts against nothing."""
    lib = "src/a/lib.rs"
    e.submit({lib: "1"}, tests=verifies(lib, "PRD-001"))
    h = _hand(e, "PRD-001")
    e.change("INT-003", "Nothing is stored for more than a year.")
    for found, over in (("work identity", dict(work=" ")), ("refresh", dict(under=h)),
                        ("governing revisions", dict(input_revisions=[])),
                        ("governing revisions", dict(under=_hand(e, "PRD-001"), input_revisions=[rev(e, "PRD-001")]))):
        s = e.submit({}, failing=("t1",), expect="reject", **over)
        assert found in _refused(e) and s.basis is None, found
        assert e.ns["failures"](e.ns["current"]("PRD-001")) == [], found
        assert bool(e.log[-1].requests) is (found != "work identity"), "work that nobody can name is asked for nothing"


_INVALID = ("block", "invalid_evidence")

_FAILED = ("block", "test failed")

def _but(row, **fields):
    "A copy of a record with other fields."
    out = copy.copy(row)
    vars(out).update(fields)
    return out


def _with(field, change):
    "A fault in one list of the work: `change` gives the new list."
    return lambda s: {field: change(getattr(s, field))}


def case_a_plan_that_cites_a_removed_item_holds_up_a_change_of_the_plan_alone(e):
    """I7 `submission_findings`, an older line: a story that the accepted plan cites is removed. Work on code is
    accepted all the same. A new plan that still cites the story is refused, and one that does not is accepted."""
    e.add("USM-004", "story", ["USM-001"])
    e.submit({"plan.md": "1"}, plan={"plan.md": ["Deliver USM-004"]})
    e.change("USM-004", "gone", removed=True)
    e.submit({"src/a/lib.rs": "1"})
    e.submit({"plan.md": "2"}, plan={"plan.md": ["Deliver USM-004", "Deliver USM-002"]}, expect="reject")
    assert "citation" in _refused(e)
    e.submit({"plan.md": "3"}, plan={"plan.md": ["Deliver USM-002"]})


def case_a_refused_direct_fix_is_answered_by_one_that_covers_it(e):
    """I8 `matches`, an older line: a direct fix is refused, and evidence is asked for the work. Work under a
    handoff does not answer that, nor does a direct fix that lists fewer files, nor one that rests on fewer items.
    A direct fix that lists the same files and rests on the same items does."""
    ns, more = e.ns, "src/b/more.rs"
    _two_stories(e)
    said = {_LIB: [(3, "USM-005")]}
    e.submit({_LIB: "2", more: "1"}, asserts=said, expect="reject")
    q, = e.log[-1].requests
    assert (q.kind, q.subjects[0].type) == ("evidence", "submission") and "USM-005" in ids(q.basis.requirements)
    for tag, files, over in (("fewer items", {_LIB: "3", more: "2"}, {}),
                             ("a handoff", {_LIB: "4", more: "3"}, dict(tests=_T_TWO, asserts=said)),
                             ("fewer files", {_LIB: "5"}, {})):
        over = dict(over, under=_hand(e, "USM-004")) if tag == "a handoff" else over
        assert not ns["matches"](q, e.submit(files, **over)), tag
    assert ns["matches"](q, e.submit({_LIB: "6", more: "4"}))


def case_a_stale_citation_is_repaired_by_the_plan(e):
    """I8 `matches`, an older line: the pass asks for a repair of a plan entry that cites a removed story. Work on
    code does not answer it, nor does a new plan that is refused or still cites the story. A new plan without the
    citation does."""
    ns = e.ns
    e.add("USM-004", "story", ["USM-001"])
    e.submit({"plan.md": "1"}, plan={"plan.md": ["Deliver USM-004"]})
    e.change("USM-004", "gone", removed=True)
    full_pass(e, ["USM-001"])
    q, = [q for q in ns["outstanding"]() if q.kind == "repair"]
    assert q.subjects[0].type == "plan_entry"
    for work in (dict(files={"src/a/lib.rs": "1"}),
                 dict(files={"plan.md": "2"}, plan={"plan.md": ["Deliver USM-004"]}, expect="reject"),
                 dict(files={"plan.md": "3"}, plan={"plan.md": ["Deliver USM-002"]}, input_revisions=[], expect="reject")):
        assert not ns["matches"](q, e.submit(**work)) and q in ns["outstanding"](), work
    s = e.submit({"plan.md": "4"}, plan={"plan.md": ["Deliver USM-002"]}, answers=[q.id])
    assert [a.id for a in e.log[-1].answers] == [q.id] and q not in ns["outstanding"](), s


def case_a_request_is_answered_by_accepted_work_and_by_the_review_it_names(e):
    """I8 `matches`, an older line: a request for evidence stays open after work that is refused, though that work
    answers for the item and tests it. A request for a review stays open after a review of another item."""
    ns, lib = e.ns, "src/a/lib.rs"
    use_pass(e)
    full_pass(e, ["PRD-001", "PRD-002"])
    asked = lambda kind: {q.subjects[0].ref: q for q in ns["outstanding"]() if q.kind == kind}
    q, tests = asked("evidence")["PRD-001"], verifies(lib, "PRD-001")
    s = e.submit({lib: "1"}, tests=tests, ci_evidence=False, answers=[q.id], expect="reject")
    assert "PRD-001" in s.criteria and e.log[-1].answers == [] and asked("evidence")["PRD-001"] == q
    e.submit({lib: "1"}, tests=tests, answers=[q.id])
    assert [a.id for a in e.log[-1].answers] == [q.id]
    q = asked("review")["PRD-001"]
    full_pass(e, replies=[(e.reply(rev(e, "PRD-002")), [q.id])])
    assert e.log[-1].answers == [] and asked("review")["PRD-001"] == q
    full_pass(e, replies=[(e.reply(rev(e, "PRD-001")), [q.id])])
    assert [a.id for a in e.log[-1].answers] == [q.id]


def case_a_plan_that_no_longer_counts_is_answered_by_a_new_plan(e):
    """I8 `matches`, an older line: the plan cites a story that stands and one that is removed, so it counts for
    neither, and the pass asks for the entry of the story that stands. Work on code leaves that open, though the plan
    still names the story. A plan without the removed story answers it."""
    ns = e.ns
    e.add("USM-004", "story", ["USM-001"])
    e.submit({"plan.md": "1"}, plan={"plan.md": ["Deliver USM-002", "Deliver USM-004"]})
    e.change("USM-004", "gone", removed=True)
    full_pass(e, ["USM-002"])
    q, = [q for q in ns["outstanding"]() if q.subjects[0].ref == "USM-002" and getattr(q.detail, "detail", "") == "plan"]
    accepted = ns["accepted"]
    for files, answers in (({"src/a/lib.rs": "1"}, False), ({"plan.md": "2"}, True)):
        before = accepted()
        s = e.submit(files, plan={"plan.md": ["Deliver USM-002"]} if answers else None)
        ns["accepted"] = lambda: before                     # an answer is judged before the work counts as accepted
        assert ns["matches"](q, s) is answers, files
        ns["accepted"] = accepted


def case_a_story_out_of_the_plan_is_answered_by_a_plan_that_names_it(e):
    """I8 `matches`, an older line: the pass asks for the plan entry of a story. A plan that names another story
    does not answer it, nor does the story's delivery, and a plan that names the story does."""
    ns = e.ns
    _two_stories(e, one=False)
    full_pass(e, ["USM-002", "USM-004"])
    q, = [q for q in ns["outstanding"]() if q.subjects[0].ref == "USM-004" and getattr(q.detail, "detail", "") == "plan"]
    assert not ns["matches"](q, e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO))
    for n, stories in enumerate((["USM-002"], ["USM-002", "USM-004"])):
        e.submit({"plan.md": str(n)}, plan={"plan.md": [f"Deliver {k}" for k in stories]}, answers=[q.id])
        assert [a.id for a in e.log[-1].answers] == [q.id] * n


def case_a_realization_is_answered_by_a_derivation_from_its_item(e):
    """I8 `matches`, an older line: a requirement asks for an epic. A derivation that writes an epic of it
    answers, whatever else it writes. A story of the requirement alone or an epic of another requirement does not, nor
    would the same draft if it had failed, had another governing item or had been a repair, nor work on code."""
    ns = e.ns
    e.add("PRD-005", "functional_requirement", ["INT-001"], "The system shall print contacts.")
    full_pass(e, ["PRD-005"])
    q, = [q for q in ns["outstanding"]() if q.subjects[0].ref == "PRD-005" and q.kind == "realization"]
    s = e.submit({"src/a/lib.rs": "1"})
    t, other = rev(e, "PRD-005"), rev(e, "PRD-001")
    epic = lambda parent: e.item("USM-new", "epic", [parent])
    story = e.item("USM-two", "story", ["USM-001", "PRD-005"], "A user prints a contact.")
    ran = lambda roots, *items: e.generate("derive", "usm", roots, items)[0]
    u = ran([t], epic("PRD-005"))
    for v, answers in ((u, True), (ran([t, other], epic("PRD-005"), story), True), (ran([t, other], story), False),
                       (ran([t, other], story, epic("PRD-005")), True), (ran([other, t], epic("PRD-001")), False)):
        assert v.outcome == "ok" and ns["matches"](q, v) is answers
    for v in (_but(u, outcome="failed"), _but(u, roots=[other]), _but(u, task="repair"), s):
        assert not ns["matches"](q, v)


def case_a_derivation_is_answered_by_one_that_writes_every_child_anew(e):
    """I8 `matches`, an older line: a capability changes its meaning, and a derivation of its requirements is
    asked for. A derivation from it into that tier that writes its child again, and nothing that the graph check
    refuses, answers. One that failed, leaves the child out, names the capability second or goes elsewhere does not."""
    ns = e.ns
    c = _accepted(e, e.item("INT-001", "capability", text="Store everything"))
    q, = [q for q in c.requests if q.kind == "derive" and q.detail == "prd"]
    t = _now(e, "INT-001")
    child = e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store everything.")
    more = e.item("PRD-new", "functional_requirement", ["INT-001"], "No EARS here.")
    u, _ = e.generate("derive", "prd", [t], [child])
    assert u.outcome == "ok" and ns["matches"](q, u)
    for tag, v in {"failed": _but(u, outcome="failed"), "nothing": _but(u, outputs=[]), "a repair": _but(u, task="repair"),
                   "another tier": _but(u, tier="usm"), "second": _but(u, roots=[rev(e, "INT-002"), t]),
                   "first of two": _but(u, roots=[t, rev(e, "INT-002")])}.items():
        assert ns["matches"](q, v) is (tag == "first of two"), tag
    v, _ = e.generate("derive", "prd", [t], [child, more])
    assert v.outcome == "ok" and len(v.outputs) == 2 and not ns["matches"](q, v), "one of them is no EARS statement"


def case_a_derivation_into_one_tier_owes_every_child_there_and_no_other(e):
    """I8 `matches`, an older line: a requirement with two epics, a context and components changes its meaning. The
    derivation of its epics is answered by one that writes both, and not by one that leaves out either."""
    ns = e.ns
    e.add("USM-004", "epic", ["PRD-001"])
    c = _accepted(e, e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store everything."))
    q, = [q for q in c.requests if q.kind == "derive" and q.detail == "usm"]
    epic = lambda id: e.item(id, "epic", ["PRD-001"], "Everything anew.")
    for written, answers in ((["USM-001"], False), (["USM-004"], False), (["USM-001", "USM-004"], True)):
        u, _ = e.generate("derive", "usm", [_now(e, "PRD-001")], [epic(k) for k in written])
        assert u.outcome == "ok" and ns["matches"](q, u) is answers, written


def case_a_refused_delivery_is_answered_by_a_new_handoff_that_governs_its_items(e):
    """I8 `matches`, an older line: the request that follows a refused delivery is answered by a new handoff that
    governs its story, alone or with others. The old handoff, one of a requirement above the story, one whose slice
    has changed since and work do not answer it. A change of the story's criterion ends the request."""
    ns = e.ns
    _two_stories(e, one=False)
    old = _hand(e, "USM-002")
    s = e.submit({_LIB: "1"}, under=old, tests=_T_ONE, failing=("t_one",), expect="reject")
    q, = e.log[-1].requests
    assert q.kind == "handoff" and q in ns["outstanding"]()
    other = e.submit({"src/a/lib.rs": "1"})
    new, both = _hand(e, "USM-002"), _hand(e, "USM-002", "USM-004")
    for v, answers in ((new, True), (both, True), (old, False), (_hand(e, "PRD-001"), False), (_hand(e, "USM-004"), False),
                       (s, False), (other, False)):
        assert ns["matches"](q, v) is answers
    e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    assert not ns["matches"](q, new) and ns["matches"](q, _hand(e, "USM-002")) and q not in ns["outstanding"]()


def case_missing_runs_are_answered_by_a_supplement_alone(e):
    """I8 `matches`, an older line: the request for the runs of a waiting delivery is not answered by a handoff or
    by another work."""
    ns = e.ns
    _two_stories(e, one=False)
    e.submit({_LIB: "1"}, under=_hand(e, "USM-002"), tests=_T_ONE, runs=None, expect=None)
    q, = e.log[-1].requests
    assert not ns["matches"](q, _hand(e, "USM-002")) and not ns["matches"](q, e.submit({"src/a/lib.rs": "1"}))


def case_a_refused_direct_fix_is_answered_by_another_that_covers_it(e):
    """I8 `matches`, an older line: the request that follows a refused direct fix is answered by an accepted direct
    fix, another work, that rests on the same items and lists the same files. Nothing less answers."""
    ns, lib = e.ns, "src/a/lib.rs"
    given = dict(tests=verifies(lib, "PRD-001"))
    old = e.submit({lib: "1"}, failing=("t1",), expect="reject", **given)
    q, = e.log[-1].requests
    s = e.submit({lib: "2"}, **given)
    assert q.kind == "evidence" and ns["matches"](q, s)
    fewer = _but(s.basis, requirements=[k for k in s.basis.requirements if k.id != "PRD-001"])
    for tag, fields in {"under a handoff": dict(hotfix=False), "refused": dict(verdict="reject"),
                        "waiting": dict(verdict=None), "the same work": dict(work_id=old.work_id),
                        "fewer files": dict(artifacts=s.artifacts[1:]), "fewer items": dict(basis=fewer)}.items():
        assert not ns["matches"](q, _but(s, **fields)), tag


def case_a_request_for_code_is_answered_by_work_that_rests_on_the_item(e):
    """I8 `matches`, an older line: code is asked for an aggregate. The work that first realizes it answers. After
    that, a story's work that changes the file and does not rest on the aggregate leaves such a request open, and a
    direct fix to the file answers it. No work answers a request for a review."""
    ns = e.ns
    _two_stories(e, one=False)
    e.add("DOM-002", "aggregate", ["DOM-001"])
    line = e.line()
    for kind, detail in (("code", "asked for"), ("review", "independent judgment")):
        ns["need"](line, ns["current"]("DOM-002"), kind, detail)
    code, review = line.requests
    accepted = ns["accepted"]
    for n, work, answers in (("1", dict(declared=[ns["sig"]("b::Entry", _LIB, "pub struct Entry", ["DOM-002"])]), True),
                             ("2", dict(tests=_T_ONE), False), ("3", {}, True)):
        before = accepted()
        s = e.submit({_LIB: n}, under=None if answers else _hand(e, "USM-002"), **work)
        ns["accepted"] = lambda: before                     # an answer is judged before the work counts as accepted
        assert ("DOM-002" in {k.id for k in s.basis.requirements}) is answers
        assert bool(ns["matches"](code, s)) is answers and not ns["matches"](review, s)
        ns["accepted"] = accepted


def case_a_request_for_code_is_answered_by_work_that_runs_the_items_tests(e):
    """I8 `matches`, an older line: a requirement has an assertion in one component and its test in another. Work
    under its handoff that changes the asserting code without that test is accepted, since the test stands, and leaves a
    request for the requirement's code open. The same work with the test answers it."""
    ns, a = e.ns, "src/a/lib.rs"
    given = dict(asserts={a: [(3, "PRD-001")]})
    e.submit({a: "1", _LIB: "1"}, tests=verifies(_LIB, "PRD-001"), **given)
    line = e.line()
    ns["need"](line, ns["current"]("PRD-001"), "code", "asked again")
    q, = line.requests
    accepted = ns["accepted"]
    for n, rerun in (("2", []), ("3", ["t1"])):
        before = accepted()
        s = e.submit({a: n}, under=_hand(e, "PRD-001"), rerun=rerun, **given)
        ns["accepted"] = lambda: before                     # an answer is judged before the work counts as accepted
        assert s.criteria == ["PRD-001"] and bool(ns["matches"](q, s)) is bool(rerun)
        ns["accepted"] = accepted


def case_a_replacement_is_answered_by_a_repair_that_writes_the_item(e):
    """I8 `matches`, an older line: a human turns a requirement down and asks for it anew. A repair that writes
    the requirement answers. One that writes another item, or a derivation that writes the requirement, does not."""
    ns = e.ns
    use_pass(e)
    t = rev(e, "PRD-002")
    e.replies[:] = [e.reply(t, False, note="still wrong") for _ in range(3)]
    full_pass(e, replies=[(e.reply(t, False, note="wrong"), [])])
    d, = [q for q in ns["entries"]() if ns["entry_open"](q) and q.type == "dispute"]
    full_pass(e, decisions=[e.decision("reject", entry=d.id, redirect=[t.id], reason="write it anew")])
    q, = [q for q in ns["outstanding"]() if q.subjects[0].ref == t.id and q.kind == "repair"]
    e.drafts.append(e.result([e.item("PRD-002", "functional_requirement", ["INT-002"], "The system shall export names.")],
                             reason="written anew"))
    u = ns["generate"]("repair", "prd", [t])
    assert u.outcome == "ok" and ns["matches"](q, u)
    for v in (_but(u, outputs=[]), _but(u, outputs=[rev(e, "PRD-001")]), _but(u, task="derive"), _but(u, task="round")):
        assert not ns["matches"](q, v)
    alternative = _but(q, detail="reviewed alternative")
    assert ns["matches"](alternative, _but(u, task="round")) and not ns["matches"](alternative, u), "that is a round's"


def case_the_runs_of_work_that_does_not_say_what_it_is_count_for_nothing(e):
    """I7 `run`, an older line: work with a false list of governing items or a file listed twice is refused, and
    none of its runs is valid. A test whose tags name no item has no valid run either. So none of them fails a test."""
    more = "src/a/more.rs"
    listed = lambda s: dict(input_revisions=[])
    twice = _with("artifacts", lambda vs: [_but(v, rev=None) for v in vs if v.ref == more] + vs)
    untold = _with("tests", lambda ts: [ts[0], _but(ts[1], tags=[])])
    for spoil, runs, found, left in ((lambda s: {}, "accept", set(), ["t1", "t2"]), (listed, "reject", set(), []),
                                     (twice, "reject", {_INVALID}, []), (untold, "reject", set(), ["t1"])):
        assert _spoiled(e, spoil, runs, more=(more,)) == found
        assert [r.test_id for r in e.others[-1].work[-1].valid_runs] == left
        fails = {_FAILED} if runs == "accept" else set()
        assert _spoiled(e, spoil, failing=("t2",), more=(more,)) == found | fails


def case_a_kept_test_has_to_pass_though_its_tags_no_longer_fit(e):
    """Joined trial: a criterion loses its unwanted condition, which its test still names. The story next door has to run
    the test again: it is refused while the test fails and accepted when it passes."""
    _two_stories(e, one=False)
    e.change("USM-003", "If saving fails, then the system shall say so.")
    e.submit({_LIB: "one"}, under=_hand(e, "USM-002"), tests={
        _ONE: [("t_one", [_LIB], ["ears:USM-003", "negative:USM-003"])]})
    e.change("USM-003", "The system shall save.")
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO, failing=("t_one",), expect="reject")
    assert _refused(e) == ["test failed"]
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO)


def case_outcomes_rest_on_what_the_submission_check_read(e):
    """Joined trial and D58: the pass that follows a submission may bring a rewording into force, and its line then also
    holds the check of that review, which read the few items the review rests on. The evidence of an accepted
    delivery and the failure of a refused one stand on what the submission check read."""
    ns = e.ns
    _two_stories(e)
    lines, now = ns["lines"], lambda: (_evidence(e, "USM-003"), len(ns["failures"](ns["current"]("USM-003"))))
    later = ns["evaluation"]("review", rev(e, "INT-001"), ["reviews/0"], [rev(e, "INT-001")], ["review"], [])
    ns["lines"] = lambda: [_but(c, checks=c.checks + [later]) if c.entry_tier == "code" else c for c in lines()]
    assert len(ns["lines"]()[-1].checks) == 2 and now() == (["t_one"], 0)
    ns["lines"] = lines
    e.submit({}, failing=("t_one",), expect="reject")
    before = now()
    ns["lines"] = lambda: [_but(c, checks=c.checks + [later]) if c.entry_tier == "code" else c for c in lines()]
    assert before[1] == 1 and now() == before


def case_a_failure_counts_for_the_first_item_of_the_project(e):
    """D58: the invariant with the lowest ID of the project fails its test in work that changes
    nothing, and the failure counts."""
    ns = e.ns
    e.add("DOM-002", "aggregate", ["DOM-001"])
    e.add("DOM-000", "invariant", ["DOM-002"], "The aggregate shall hold one address.")
    e.submit({_LIB: "1"}, tests={_REQ: [("t_rule", [_LIB], ["ears:DOM-000"])]})
    e.submit({}, failing=("t_rule",), expect="reject")
    assert e.log[-1].checks[0].inputs[0].id == "DOM-000" and len(ns["failures"](ns["current"]("DOM-000"))) == 1


def case_a_criterion_written_after_a_delivery_begins_without_evidence(e):
    """Joined trial: a test cannot name a criterion that is not written yet, whoever delivers it. Once it is written, the
    earlier deliveries say nothing of it, and its evidence begins with a delivery of its own."""
    _two_stories(e)
    early = {_REQ: [("t_early", [_LIB], ["ears:USM-007"])]}
    for under in (None, _hand(e, "USM-004")):
        e.submit({_LIB: "two"}, under=under, tests={**early, **_T_TWO}, expect="reject")
        assert {"tags", "target"} <= set(_refused(e))
    e.submit({_LIB: "two"}, under=_hand(e, "USM-004"), tests=_T_TWO)
    e.add("USM-007", "acceptance_criterion", ["USM-004"], "When a user closes a contact, the system shall keep it.")
    assert _evidence(e, "USM-007") == [] and _evidence(e, "USM-005") == ["t_two"]
    e.submit({_LIB: "three"}, under=_hand(e, "USM-004"), tests=early)
    assert _evidence(e, "USM-007") == ["t_early"]


def case_every_test_of_an_item_is_its_evidence(e):
    """Joined trial: a criterion has two tests. A later delivery that reaches neither leaves both as its evidence, and
    so does one that runs both again."""
    _two_stories(e, one=False)
    both = _T_ONE[_ONE] + [("t_more", [_LIB], ["ears:USM-003"])]
    e.submit({_LIB: "one"}, under=_hand(e, "USM-002"), tests={_ONE: both})
    assert e.log[-1].requests == [], "accepted work is asked for nothing"
    for files, rerun in (({"src/a/lib.rs": "1"}, []), ({_LIB: "two"}, ["t_one", "t_more"])):
        e.submit(files, rerun=rerun)
        assert _evidence(e, "USM-003") == ["t_more", "t_one"], files


def case_refused_work_is_asked_for_a_handoff_of_what_it_governed_wrote_and_changed(e):
    """Joined trial: work under the handoff of a story that no component serves changes the code of a component and writes
    a neighbour's test in another, which does not depend on the first. The request for a new handoff names the story,
    the neighbour's criterion and both components."""
    _two_stories(e, one=False)
    e.add("USM-006", "story", ["USM-001"])
    e.add("SYS-005", "component", ["SYS-001", "PRD-001"], owns=["src/c"])
    e.submit({_LIB: "1"}, under=_hand(e, "USM-006"), tests={"src/c/tests/two.rs": _T_TWO[_TWO]}, expect="reject")
    q, = e.log[-1].requests
    assert q.kind == "handoff" and {"USM-006", "USM-005", "SYS-004", "SYS-005"} <= {k.id for k in q.basis.requirements}


def case_work_that_waits_is_asked_on_all_it_rests_on(e):
    """I8 `check_submission`, an older line: the request for the missing runs of a delivery rests on the slice of
    its handoff, also on a criterion that no test can cover, and that of a changed plan on the items the plan cites, also
    on a story that no component serves."""
    _two_stories(e, one=False)
    e.add("USM-007", "acceptance_criterion", ["USM-002"], "The system shall please.", untestable_reason="taste")
    e.add("USM-006", "story", ["USM-001"])
    waits = dict(runs=None, runner_outcomes=[], expect=None)
    works = [e.submit({_LIB: "one"}, under=_hand(e, "USM-002"), tests=_T_ONE, **waits),
             e.submit({"src/a/lib.rs": "1", "plan.md": "1"}, plan={"plan.md": ["Deliver USM-006"]}, **waits)]
    for s, c in zip(works, e.log[-2:]):
        q, = c.requests
        assert q.basis.requirements == s.basis.requirements and c.entry_tier == "code"
    assert "USM-007" in {k.id for k in works[0].basis.requirements} and "USM-006" in {k.id for k in works[1].basis.requirements}


def case_a_failed_runner_marks_what_its_work_rests_on(e):
    """I7 `submission_findings`, an older line: work that changes nothing runs a check that fails. The pass looks
    at every item the work rests on, so the component is in drift at once. Work that changes nothing and only waits
    for its build has the pass look at none, and work that rests on nothing marks nothing."""
    o, work = _linted(e, "lint")
    use_pass(o)
    good = work("SYS-002", "src/a/x.rs", None, lint="pass")
    assert o.log[-1].requirements == [] and "SYS-002" in ids(good.basis.requirements)
    bad = work("SYS-002", "src/a/x.rs", "reject", lint="fail")
    assert {f.detail for f in o.log[-1].checks[0].findings} == {"runner failed", "build"}
    assert set(ids(bad.basis.requirements)) <= set(ids(o.log[-1].requirements)) and o.ns["current"]("SYS-002").status == "drift"
    worse = work("SYS-002", "src/a/x.rs", "reject", other="pass", lint="fail")
    assert [f.detail for f in o.log[-1].checks[0].findings][:2] == ["invalid_evidence", "runner failed"]
    assert set(ids(worse.basis.requirements)) <= set(ids(o.log[-1].requirements)), "whatever else is wrong with it"
    named = dict(artifacts=bad.artifacts, input_revisions=bad.input_revisions)
    digest = o.ns["inputs_digest"](o.ns["submission"]("0.4.0", " ", True, **named))
    s = o.submit({}, work=" ", expect="reject", **named, runner_outcomes=[
        o.ns["runner_outcome"](k, v, digest) for k, v in (("lint", "fail"), ("unit", "pass"))])
    assert s.basis is None and {"runner failed", "work identity"} <= {f.detail for f in o.log[-1].checks[0].findings}
    assert o.log[-1].requirements == []


def case_a_changed_plan_has_the_pass_look_at_the_stories_it_names_or_drops(e):
    """I7 `submission_findings`, an older line: a plan that takes a story in or leaves one out has the pass look
    at that story, and at no story that stays in or out. A plan that is refused has it look at none."""
    e.add("USM-004", "story", ["USM-001"])
    e.add("USM-005", "story", ["USM-001"])
    use_pass(e)

    def looked(n, *entries, **over):
        e.submit({"plan.md": str(n)}, plan={"plan.md": [f"Deliver {k}" for k in entries]}, **over)
        return {k for k in ids(e.log[-1].requirements) if k in ("USM-002", "USM-004", "USM-005")}
    assert looked(1, "USM-002", "USM-004") == {"USM-002", "USM-004"}
    assert looked(2, "USM-004", "USM-002") == set()
    assert looked(3, "USM-005", "USM-002", "PRD-999", expect="reject") == set()
    assert looked(4, "USM-005", "USM-002") == {"USM-004", "USM-005"}


def _spoiled(e, spoil=lambda s: {}, verdict="reject", lint=False, more=(), **work):
    """What the submission check says of the run of a direct fix with one fault, as pairs of disposition and detail.
    `spoil` gives the fields of the finished work that are at fault, and the runs that named what went in name it as
    it is with them. The first test also runs the files in `more`. `lint` adds a runner, of that family where it names one."""
    o = project(e.source)
    e.others.append(o)
    ns, lib = o.ns, "src/a/lib.rs"
    if lint:
        ns["config"] = type(ns["config"])("0.4.0", runners=[
            ns["runner"]("lint", "lint" if lint is True else lint, "src"), ns["runner"]("unit", "tests", "workspace")])
    check = ns["check_submission"]

    def judged(s):
        bad = _but(s, **spoil(s))
        then, now = ns["inputs_digest"](s), ns["inputs_digest"](bad)
        renewed = lambda rows: rows and [_but(r, inputs=now) if r.inputs == then else r for r in rows]
        return check(_but(bad, runs=renewed(bad.runs), runner_outcomes=renewed(bad.runner_outcomes)))
    ns["check_submission"] = judged
    given = dict(tests={"src/a/tests/lib.rs": [("t1", [lib, *more], ["ears:PRD-001"]), ("t2", [lib], ["ears:PRD-001"])]})
    o.submit({p: "1" for p in (lib, *more)}, expect=verdict, **{**given, **work})
    return {(f.disposition, f.detail) for f in o.log[-1].checks[0].findings if f.check == "run"}


def case_a_runner_reports_once_on_what_was_submitted(e):
    """I7 `run`, an older line: each configured runner in scope reports one outcome, pass or fail, on exactly
    what was submitted, and the tests' runner says what its tests say. Anything else is invalid evidence, a report
    that is missing is waited for, and a runner of another kind that fails refuses the work."""
    reports = lambda change: _with("runner_outcomes", change)
    assert _spoiled(e, verdict="accept") == _spoiled(e, verdict="accept", lint=True) == set()
    assert _spoiled(e, failing=("t2",)) == {_FAILED}
    assert _spoiled(e, reports(lambda rs: []), None) == {("incomplete", "runner")}
    assert _spoiled(e, reports(lambda rs: rs[1:]), None, lint=True) == {("incomplete", "runner")}
    for tag, change in {
            "a runner that nobody configured": lambda rs: rs + [_but(rs[0], runner="other")],
            "such a runner before the others": lambda rs: [_but(rs[0], runner="other")] + rs,
            "two reports of one runner": lambda rs: rs + rs,
            "two reports, the second on something else": lambda rs: rs + [_but(rs[0], inputs="0")],
            "a report on something else": lambda rs: [_but(rs[0], inputs="0")],
            "neither pass nor fail": lambda rs: [_but(rs[0], outcome="skipped")],
            "it fails and no test does": lambda rs: [_but(rs[0], outcome="fail")]}.items():
        assert _spoiled(e, reports(change)) == {_INVALID}, tag
    assert _spoiled(e, reports(lambda rs: [_but(rs[0], outcome="pass")]), failing=("t2",)) == {_INVALID}
    second = reports(lambda rs: [rs[0], _but(rs[1], outcome="pass")])
    assert _spoiled(e, second, failing=("t2",), lint="tests") == {_FAILED}, "each of two test runners says what its own do"
    first = lambda **fields: reports(lambda rs: [_but(rs[0], **fields)] + rs[1:])
    assert _spoiled(e, first(outcome="fail"), lint=True) == {("block", "runner failed")}
    assert _spoiled(e, first(outcome="skipped"), lint=True) == {_INVALID}
    assert _spoiled(e, first(outcome="fail", inputs="0"), lint=True) == {_INVALID}


def case_a_run_belongs_to_a_test_and_to_what_was_submitted(e):
    """I7 `run`, an older line: a run names a submitted test, what was submitted and the tests' runner, and it
    passed or failed. Every submitted test has one run. Anything else is invalid evidence, and work without runs
    waits for them, unless it changes a plan alone."""
    runs = lambda change: _with("runs", change)
    for tag, change in {
            "a test that was not submitted": lambda rs: rs + [_but(rs[0], test_id="t9")],
            "a run of something else": lambda rs: [_but(rs[0], inputs="0"), rs[1]],
            "neither pass nor fail": lambda rs: [rs[0], _but(rs[1], outcome="skipped")],
            "a runner that nobody configured": lambda rs: [_but(rs[0], runner="other"), rs[1]],
            "a test without a run": lambda rs: rs[:1],
            "a test with two": lambda rs: rs + rs[:1]}.items():
        assert _spoiled(e, runs(change)) == {_INVALID}, tag
    assert _spoiled(e, runs(lambda rs: [_but(rs[0], runner="lint"), rs[1]]), lint=True) == {_INVALID}
    waiting = {("incomplete", "runs")}
    assert _spoiled(e, runs(lambda rs: None), None) == _spoiled(e, runs(lambda rs: None), None, tests={}) == waiting
    bare = lambda s: dict(artifacts=[], runs=None)
    assert _spoiled(e, bare) == {_INVALID} | waiting, "tests alone wait for their runs, and name files that are not there"
    e.submit({"plan.md": "p"}, plan={"plan.md": ["Deliver USM-002"]}, runs=None)
    e.submit({"plan.md": "q", "src/a/lib.rs": "1"}, plan={"plan.md": ["Deliver USM-002 first"]}, runs=None, expect=None)


def case_a_test_names_itself_its_file_and_the_code_it_runs(e):
    """I7 `run`, an older line: a test has an ID of its own, a file submitted as a test and at least one file
    submitted as code that it runs, written by another model family. Anything else is invalid evidence."""
    lib, at = "src/a/lib.rs", "src/a/tests/lib.rs"

    def tests(**fields):
        return _with("tests", lambda ts: [_but(ts[0], **fields)] + ts[1:])

    def rows(role=None, drop=None):
        return _with("artifacts", lambda vs: [_but(v, role=role[1]) if role and v.ref == role[0] else v
                                              for v in vs if v.ref != drop])
    for tag, spoil in {
            "a test without code": tests(exercises=[]),
            "code that was not submitted": tests(exercises=[lib, "src/a/more.rs"]),
            "code that was not submitted, named first": tests(exercises=["src/a/more.rs", lib]),
            "a test that runs a test file": tests(exercises=[lib, at]),
            "a test file that was not submitted": tests(artifact="src/a/tests/more.rs"),
            "a test file submitted as code": rows(role=(at, "code"))}.items():
        assert _INVALID in _spoiled(e, spoil), tag

    more = "src/a/tests/more.rs"
    other = _with("artifacts", lambda vs: [_but(v, model="astra", family="gpt") if v.ref == more else v for v in vs])
    assert _spoiled(e, other, more=(more,)) == {_INVALID}, "a test that runs a test file of another family"

    def named(id):
        return lambda s: dict(tests=[_but(s.tests[0], id=id), s.tests[1]], runs=[_but(s.runs[0], test_id=id), s.runs[1]])
    assert _spoiled(e, named(" ")) == _spoiled(e, named("t2")) == {_INVALID}
    twice = lambda s: {**named("t2")(s), "runs": None}
    assert _spoiled(e, twice) == {_INVALID, ("incomplete", "runs")}, "also before they have run"
    assert _spoiled(e, tester=("astra", "gpt")) == {_INVALID}
    assert _spoiled(e, tester=("astra", "claude"), verdict="accept") == set()
    other = "src/a/more.rs"
    same = _with("artifacts", lambda vs: [_but(v, family="claude") if v.ref == other else v for v in vs])
    assert _spoiled(e, verdict="accept", more=[other]) == set()
    assert _spoiled(e, same, more=[other]) == {_INVALID}, "one file of two by the family that wrote the test"


def case_work_by_an_unknown_author_waits_for_the_name(e):
    """I7 `run`, an older line: work waits for the model and family of each file's author, and a test for those
    of its own file and of the code it runs."""
    names, authors = ("incomplete", "attribution"), ("incomplete", "authorship")
    assert _spoiled(e, verdict=None, tests={}, by=(None, "gpt")) == {names}
    assert _spoiled(e, verdict=None, by=("astra", None)) == {names, authors}
    assert _spoiled(e, verdict=None, tester=("opus", " ")) == {names, authors}


def case_code_waits_for_its_build(e):
    """I7 `run`, an older line: work that lists code of a component needs a build that ran the assertions. Without
    the report it waits, and a build that left them out refuses it. A file that is deleted, a test file and a plan need
    none."""
    lib, build = "src/a/lib.rs", ("incomplete", "build")
    assert _spoiled(e, verdict=None, ci_evidence=None) == _spoiled(e, verdict=None, tests={}, ci_evidence=None) == {build}
    assert _spoiled(e, ci_evidence=False) == {("block", "inactive assertions")}
    e.submit({lib: "1"}, tests={})
    e.submit({"src/a/notes.txt": "1", lib: "2"}, ci_evidence=None, expect=None)
    e.submit({lib: None}, ci_evidence=None)
    e.submit({"src/a/tests/lib.rs": "1"}, ci_evidence=None)
    e.submit({"plan.md": "p"}, plan={"plan.md": ["Deliver USM-002"]}, ci_evidence=None)


def case_a_changed_build_file_waits_for_a_build_of_the_code_beside_it(e):
    """I7 `run`, an older line: work that changes a build file, alone or with another file, waits for a build
    where the accepted work holds code of the binding, whatever else it holds. Where it holds none, no build is asked.
    A build file that goes is a change like one that comes."""
    for n, (held, waits) in enumerate(((["src/a/lib.rs"], True), (["src/a/lib.rs", "src/a/notes.txt"], True),
                        (["src/a/notes.txt", "src/a/lib.rs"], True), (["src/a/notes.txt"], False),
                        (["src/a/tests/lib.rs"], False))):
        for more in ({}, {f"src/a/{k}-{n}.txt": "1" for k in "ABCxyz"}):
            o = project(e.source)
            e.others.append(o)
            o.submit({p: "1" for p in held})
            o.submit({"src/a/Cargo.toml": "1", **more}, ci_evidence=None, expect=None if waits else "accept")
            assert ("build" in [f.detail for f in o.log[-1].checks[0].findings]) is waits, (held, more)
    e.submit({"src/a/lib.rs": "1"})
    for name in ("Cargo.toml", "Cargo.lock", ".cargo/config.toml", "build.rs"):
        e.submit({f"src/a/{name}": "1"}, ci_evidence=None, expect=None)
        e.submit({f"src/a/{name}": "1"}, ci_evidence=True)
        e.submit({f"src/a/{name}": None}, ci_evidence=None, expect=None)


def case_a_component_lets_go_of_an_interface_that_moved(e):
    """I7 `scope`: an interface moves to another component. The one that had it still has the code. Its own handoff and
    that of its story may give the signature to another interface or delete the file."""
    other, path, sig = "src/b/add.rs", "src/b/list.rs", e.ns["sig"]
    listed = lambda k: [sig("b::add", other, "pub fn add()", ["SYS-006"]), sig("b::list", path, "pub fn list()", [k])]
    work = [("SYS-004", {path: "2"}, listed("SYS-006")), ("USM-002", {path: "2"}, listed("SYS-006")),
            ("SYS-004", {path: None}, listed("SYS-006")[:1])]
    for root, files, declared in work:
        o = project(e.source)
        e.others.append(o)
        o.add("SYS-005", "interface", ["SYS-004"])
        o.add("SYS-006", "interface", ["SYS-004"])
        o.submit({other: "1", path: "1"}, under=_hand(o, "SYS-004"), declared=listed("SYS-005"))
        o.change("SYS-005", "Served by the other component.", parents=["SYS-002"])
        h = _hand(o, root)
        ids = lambda items: {t.id for t in items}
        assert "SYS-005" in ids(h.pack.common) - ids(h.pack.near) - ids(h.slice.requirements)
        assert [d.realizes for d in h.signatures] == [["SYS-006"], ["SYS-005"]]
        o.submit({other: "1", **files}, under=h, declared=declared)


def case_a_component_lets_go_of_an_interface_of_another_one(e):
    """I7 `scope`: nothing moved. A handoff of two components, or a direct fix, had one of them realize an interface of
    the other. The handoff of that one alone may give the signature to an interface of its own."""
    path = "src/b/list.rs"
    listed = lambda o, k: [o.ns["sig"]("b::list", path, "pub fn list()", [k])]
    for fix in (False, True):
        o = project(e.source)
        e.others.append(o)
        o.add("SYS-006", "interface", ["SYS-004"])
        o.submit({path: "1"}, under=None if fix else _hand(o, "SYS-002", "SYS-004"), declared=listed(o, "SYS-003"))
        o.submit({path: "2"}, under=_hand(o, "SYS-004"), declared=listed(o, "SYS-006"))


def case_a_moved_interface_that_changes_again_needs_a_new_handoff(e):
    """I7 `scope`: the interface that a component's code still realizes changes after the handoff was drawn. The work
    read it as it was and is refused, and a new handoff takes the work."""
    path, sig = "src/b/list.rs", e.ns["sig"]
    e.add("SYS-005", "interface", ["SYS-004"])
    e.submit({path: "1"}, under=_hand(e, "SYS-004"), declared=[sig("b::list", path, "pub fn list()", ["SYS-005"])])
    e.change("SYS-005", "Served by the other component.", parents=["SYS-002"])
    h = _hand(e, "SYS-004")
    e.change("SYS-005", "Served by the other component, page by page.")
    e.submit({path: None}, under=h, declared=[], expect="reject")
    assert _refused(e) == ["refresh"]
    e.submit({path: None}, under=_hand(e, "SYS-004"), declared=[])


# ---------------------------------------------------------------- D66, contradictions

def _families(e, *families, mode=None):
    "The families configured and the mode, on this project alone."
    c = e.ns["config"]
    e.ns["config"] = type(c)("0.4.0", runners=c.runners, families=list(families), mode=mode or c.mode)


def _reading(e, family="claude", seen=(), solved=(), **over):
    "One family's reading of the requirements as they stand: what it sees, and what the solver will find in its translation."
    ns = e.ns
    name = f"{family} {len(e.solutions)}"
    e.solutions[name] = list(solved)
    return _but(ns["reading"](ns["stated"](), f"{family}-model", family, [ns["contradiction"](list(i), s) for i, s in seen],
                         ns["translation"](name, [], {k: None for k in ns["statements"](ns["drafted"]())})), **over)


def _take(e, *readings, decisions=()):
    "A whole pass that takes in the readings, each as the answer to its family's request where one is open."
    asked = {q.detail: q.id for q in e.ns["outstanding"]() if q.kind == "reading"}
    return full_pass(e, decisions=decisions, replies=[(r, [asked[r.family]] if r.family in asked else []) for r in readings])


def _opposed(e):
    return [q for q in e.ns["entries"]() if q.type == "contradiction" and e.ns["entry_open"](q)]


def _shop(e, rule=False):
    """Two stories under epics of their own about one aggregate. A cancellation is paid back in full by the one and
    in half by the other. Every revision here has its review."""
    e.add("DOM-002", "aggregate", ["DOM-001"])
    e.add("USM-003", "story", ["USM-001"], "A customer cancels a booking.", depends_on=["DOM-002"])
    e.add("USM-004", "acceptance_criterion", ["USM-003"],
          "When a customer cancels a booking, the system shall pay back the full price.", depends_on=["DOM-002"])
    e.add("USM-005", "epic", ["PRD-002"])
    e.add("USM-006", "story", ["USM-005"], "A customer calls a booking off.", depends_on=["DOM-002"])
    e.add("USM-007", "acceptance_criterion", ["USM-006"],
          "When a customer cancels a booking, the system shall pay back half the price.", depends_on=["DOM-002"],
          untestable_reason="a case without tests")
    e.change("USM-004", "When a customer cancels a booking, the system shall pay back the full price.",
             untestable_reason="a case without tests")
    for k in ("USM-004", "USM-007"):
        e.review(e.ns["ref"](e.ns["current"](k)))


_CLASH = (["USM-004", "USM-007"], "A booking of 100 is cancelled. USM-004 pays back 100, USM-007 pays back 50.")


def _status(e, k):
    x = e.ns["current"](k)
    return e.ns["status"](x, [f for f in e.ns["findings_about"](x)])


def _owed(e, k):
    return [(q.kind, q.detail) for q in e.ns["outstanding"]() if q.subjects[0].ref == k and q.kind in ("repair", "realization")]


def case_two_families_read_and_a_change_of_meaning_asks_again(e):
    """D66. Each of the first two families configured owes a reading of what all EARS requirements say. A rewording
    with the same meaning, accepted code and a change of a requirement no statement speaks of leave both readings
    standing. A change of meaning asks both families again."""
    ns = e.ns
    def due(): return [q.detail for q in ns["outstanding"]() if q.kind == "reading"]
    _families(e, "claude", "gpt", "gemini")
    full_pass(e)
    assert ns["drafted"]() == ns["live_graph"](), "with nothing pending"
    assert due() == ["claude", "gpt"] == ns["unread"]() and ns["recommend_next"]([]) == "reconcile"
    full_pass(e)
    assert len([q for q in ns["history"]("requests") if q.kind == "reading"]) == 2, "an open request is not repeated"
    c = _take(e, _reading(e))
    assert len(c.readings) == 1 and [a.id for a in c.answers] and due() == ["gpt"]
    _take(e, _reading(e, "gpt"))
    assert due() == [] == ns["unread"]() and ns["recommend_next"]([]) is None
    e.submit({"src/a/lib.rs": "1"})
    e.change("USM-002", "Another story.")
    e.change("PRD-001", "The system shall keep contacts.", editorial=True)
    full_pass(e)
    assert due() == []
    e.change("PRD-001", "The system shall drop contacts.")
    full_pass(e)
    assert due() == ["claude", "gpt"]


def case_a_reading_rests_on_what_the_statements_say(e):
    """D66. A reading reads the EARS requirements, what they refer to and the terms all these use, with the decision
    records about them. A new term, a changed aggregate and a new record each ask for it again."""
    ns = e.ns
    _shop(e)
    read = set(ids(ns["stated"]().requirements))
    assert read == {"PRD-001", "PRD-002", "USM-004", "USM-007", "DOM-002"}
    _take(e, _reading(e))
    assert ns["unread"]() == []
    for step in (lambda: e.add("INT-004", "term", [], "A reservation.", words=["booking"]),
                 lambda: e.change("DOM-002", "A hold on a room."),
                 lambda: e.record("PDR-001", ["USM-007"], "why half")):
        step()
        assert ns["unread"]() == [None]
        _take(e, _reading(e))
        assert ns["unread"]() == []
    assert "INT-004" in ids(ns["stated"]().requirements) and ns["stated"]().code == []
    p = ns["reading_pack"](None)
    assert (p.task, p.tier, p.targets, p.records) == ("reading", None, ns["stated"]().requirements, ["PDR-001"])
    assert p.review == ns["key"](ns["history"]("readings")[-1])


def case_a_pack_names_the_last_reading_of_its_family(e):
    "D66. A reading starts from the last translation of its own family, and the first has none."
    ns = e.ns
    _families(e, "claude", "gpt")
    assert ns["reading_pack"]("gpt").review is None
    _take(e, _reading(e))
    _take(e, _reading(e, "gpt"))
    assert ns["reading_pack"]("claude").review == ns["key"](ns["history"]("readings")[0])
    assert ns["reading_pack"]("gpt").review == ns["key"](ns["history"]("readings")[1])


def case_one_statement_is_not_read(e):
    "D66. A graph with fewer than two EARS requirements owes no reading."
    o = bare(e, e.item("INT-001", "capability"), e.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall store contacts."))
    assert o.ns["unread"]() == []
    o.write(o.item("PRD-002", "functional_requirement", ["INT-001"], "The system shall sort contacts."))
    assert o.ns["unread"]() == [None]


def case_the_first_requirement_and_the_first_decision_count(e):
    """D66. The lowest ID may be an EARS requirement, where an invariant is written before its aggregate, and the
    first decision of a project may be the one that rejects a contradiction. Both count like any other."""
    o = bare(e)
    ns = o.ns
    for x in (o.item("INT-001", "capability"),
              o.item("PRD-001", "functional_requirement", ["INT-001"], "The system shall let a customer hold three rooms."),
              o.item("DOM-003", "bounded_context", ["PRD-001"]), o.item("DOM-002", "aggregate", ["DOM-003"]),
              o.item("DOM-001", "invariant", ["DOM-002"], "The customer shall hold at most two rooms.")):
        o.files[x.id] = x
    full_pass(o)
    t, r = o.edit("DOM-001"), o.edit("PRD-001")
    assert ns["statements"](ns["drafted"]()) == {"DOM-001", "PRD-001"} and ns["unread"]() == [None]
    _take(o, _reading(o, seen=[(["DOM-001", "PRD-001"], "A customer with two rooms asks for a third.")]))
    q, = _opposed(o)
    assert set(q.targets) == {t, r} and not ns["history"]("decisions")
    full_pass(o, decisions=[o.decision("reject", entry=q.id, redirect=["DOM-001"])])
    assert len(ns["history"]("decisions")) == 1 and not _opposed(o) and not o.refusals
    assert ns["ruled_out"](ns["state"](t)) and ns["state"](t).lifecycle == "retired" and ns["state"](r).lifecycle == "pending"


def case_a_contradiction_between_unrelated_requirements_goes_to_a_human(e):
    """D66. Two criteria under epics of their own contradict each other. No review shows the one to the other. The
    reading names both with the case, both lose `ok`, and one entry asks the human."""
    ns = e.ns
    _shop(e)
    assert (_status(e, "USM-004"), _status(e, "USM-007")) == ("ok", "ok")
    for a, b in (("USM-004", "USM-007"), ("USM-007", "USM-004")):
        p = ns["review_pack"](ns["current"](a))
        assert b not in ids(p.near + p.common + p.targets), "no review reads both"
    c = _take(e, _reading(e, seen=[_CLASH]))
    q, = _opposed(e)
    assert ids(q.targets) == ["USM-004", "USM-007"] and q.reasons == [_CLASH[1]] and q.options == ["accept", "reject", "defer"]
    assert (_status(e, "USM-004"), _status(e, "USM-007"), _status(e, "DOM-002") == "drift") == ("unverified", "unverified", False)
    assert {x.id: x.status for x in c.requirements}["USM-004"] == "unverified", "the pass that takes it in says so"
    assert ns["recommend_next"]([ns["current"]("USM-004")]) == "query attention" and q.id.startswith("ATT-")
    assert ns["opposed"](ns["current"]("USM-004")) and not ns["opposed"](ns["current"]("PRD-001"))
    other = (_CLASH[0], "A booking of 30 is cancelled. 30 against 15.")
    e.change("PRD-002", "The system shall export names.")
    _take(e, _reading(e, seen=[_CLASH, other]))
    q, = _opposed(e)
    assert q.reasons == [_CLASH[1], other[1]], "the same requirements keep one entry, which gathers the cases"
    e.change("PRD-002", "The system shall export nothing.")
    _take(e, _reading(e))
    assert len(_opposed(e)) == 1, "a later reading that misses it does not close it"


def case_each_set_of_requirements_has_an_entry_of_its_own(e):
    "D66. Sets that share requirements are matters of their own, and each found again gathers its cases in its entry."
    ns = e.ns
    _families(e, "claude", "gpt")
    _shop(e)
    pair, triple = (["USM-004", "USM-007"], "a pair"), (["PRD-001", "USM-004", "USM-007"], "a triple")
    first, last = (["PRD-001", "USM-004"], "the first two"), (["PRD-001", "USM-007"], "the outer two")
    _take(e, _reading(e, seen=[pair, triple]))
    _take(e, _reading(e, "gpt", seen=[first, last, (triple[0][::-1], "a triple again"), (pair[0], "a pair again")]))
    assert sorted((tuple(ids(q.targets)), tuple(q.reasons)) for q in _opposed(e)) == [
        (("PRD-001", "USM-004"), ("the first two",)), (("PRD-001", "USM-004", "USM-007"), ("a triple", "a triple again")),
        (("PRD-001", "USM-007"), ("the outer two",)), (("USM-004", "USM-007"), ("a pair", "a pair again"))]


def case_an_accept_rules_that_the_requirements_hold_together(e):
    """D66. The human accepts: the two hold together. Both are `ok` again, and a later reading that names them again
    asks nothing, until one of them changes its meaning."""
    ns = e.ns
    _shop(e)
    _take(e, _reading(e, seen=[_CLASH]))
    d = e.decision("accept", entry=_opposed(e)[0].id)
    full_pass(e, decisions=[d])
    assert not _opposed(e) and (_status(e, "USM-004"), _status(e, "USM-007")) == ("ok", "ok")
    assert not _owed(e, "USM-004") and not _owed(e, "USM-007")
    e.change("USM-007", "When a customer cancels a booking, the system shall pay back half of the price.", editorial=True)
    e.change("PRD-002", "The system shall export names.")
    _take(e, _reading(e, seen=[_CLASH, (_CLASH[0], "another case of the same")]))
    assert not _opposed(e), "ruled, and an editorial revision is no new matter"
    assert [q.reasons for q in ns["entries"]() if q.type == "contradiction"] == [[_CLASH[1]]]
    e.change("USM-007", "When a customer cancels a booking, the system shall pay back a third.")
    _take(e, _reading(e, seen=[_CLASH]))
    q, = _opposed(e)
    assert ns["ref"](ns["current"]("USM-007")) in q.targets


def case_a_reject_replaces_one_and_writes_the_rule_above(e):
    """D66. The human rules for the full price: USM-007 is to be replaced and the aggregate is to gain the rule. The
    first is `drift` until its replacement is in force, the other criterion is `ok`, and both requests name the
    decision. A repair and a new invariant answer them, and both families of statements are read anew."""
    ns = e.ns
    _shop(e)
    _take(e, _reading(e, seen=[_CLASH]))
    q, = _opposed(e)
    d = e.decision("reject", entry=q.id, redirect=["USM-007", "DOM-002"], reason="A cancelled booking is paid back in full.")
    full_pass(e, decisions=[d])
    assert not _opposed(e) and (_status(e, "USM-004"), _status(e, "USM-007"), _status(e, "DOM-002")) == ("ok", "drift", "unverified")
    assert _owed(e, "USM-007") == [("repair", d.id)] and ("realization", d.id) in _owed(e, "DOM-002") and not _owed(e, "USM-004")
    full_pass(e, ["DOM-002", "USM-007"])
    assert ("realization", d.id) in _owed(e, "DOM-002") and _owed(e, "USM-007") == [("repair", d.id)], "a later pass still asks"
    use_pass(e)
    asked = {(r.subjects[0].ref, r.kind): r.id for r in ns["outstanding"]() if r.detail == d.id}
    e.drafts.append(e.result([e.item("DOM-rule", "invariant", ["DOM-002"], "If a booking is cancelled, then the booking shall owe the customer its full price.")]))
    u = ns["generate"]("derive", "domain", [ns["ref"](ns["current"]("DOM-002"))], [asked["DOM-002", "realization"]])
    assert u.outcome == "ok" and ("realization", d.id) not in _owed(e, "DOM-002") and ns["current"]("DOM-002").rounds == 0
    i = ns["revision_view"](ns["current"]("USM-007"))
    e.drafts.append(e.result([e.item("USM-007", "acceptance_criterion", ["USM-006"],
                                     "When a customer cancels a booking, the system shall pay back the full price at once.",
                                     depends_on=["DOM-002"], untestable_reason=i.untestable_reason)], reason="the ruling"))
    u = ns["generate"]("repair", "usm", [ns["ref"](ns["current"]("USM-007"))], [asked["USM-007", "repair"]])
    assert u.outcome == "ok" and not _owed(e, "USM-007") and _status(e, "USM-007") == "drift", "until it is in force"
    assert ns["unread"]() == [None], "the drafts are read before they are accepted"
    _take(e, _reading(e))
    t, = u.outputs
    full_pass(e, decisions=[e.decision("accept", [t])], replies=[(e.reply(t, True, False), [])])
    assert ns["current"]("USM-007").revision == t.revision and ns["unread"]() == [], "the promotion asks for no new reading"
    assert _status(e, "USM-007") == "ok"


def case_a_replacement_with_the_same_meaning_settles_nothing(e):
    "D66. A rewording that means the same leaves the ruling unanswered."
    _shop(e)
    _take(e, _reading(e, seen=[_CLASH]))
    d = e.decision("reject", entry=_opposed(e)[0].id, redirect=["USM-007"])
    full_pass(e, decisions=[d])
    e.change("USM-007", "When a customer cancels a booking, the system shall pay back half of the price.", editorial=True)
    full_pass(e, ["USM-007"])
    assert _status(e, "USM-007") == "drift" and _owed(e, "USM-007") == [("repair", d.id)] and not _opposed(e)
    e.change("USM-007", "When a customer cancels a booking, the system shall pay back the full price.")
    assert _status(e, "USM-007") != "drift"


def case_a_reject_names_a_requirement_of_the_contradiction(e):
    "D66. A reject that names only other requirements would leave the contradiction with nobody. It is refused."
    ns = e.ns
    _shop(e)
    _take(e, _reading(e, seen=[_CLASH]))
    q, = _opposed(e)
    for redirect in ([], ["DOM-002"]):
        full_pass(e, decisions=[e.decision("reject", entry=q.id, redirect=redirect)])
    full_pass(e, decisions=[e.decision("accept", entry=q.id, redirect=["USM-007"])])
    assert len(e.refusals) == 3 and len(_opposed(e)) == 1


def case_a_deferral_keeps_the_question_and_holds_nothing(e):
    """D66. A deferred contradiction stays open. A pending revision it names is not deferred by it, and one batch may
    settle the contradiction and decide the revision."""
    ns = e.ns
    _shop(e)
    e.files["USM-007"] = e.item("USM-007", "acceptance_criterion", ["USM-006"],
                                "When a customer cancels a booking, the system shall pay back a third.", depends_on=["DOM-002"])
    full_pass(e)
    t = e.edit("USM-007")
    _take(e, _reading(e, seen=[_CLASH]))
    q, = _opposed(e)
    assert t in q.targets
    full_pass(e, decisions=[e.decision("defer", entry=q.id, redirect=["USM-004"])])
    assert not ns["replacing"](ns["current"]("USM-004")) and not _owed(e, "USM-004")
    assert len(_opposed(e)) == 1 and not ns["deferral"](ns["state"](t)) and not ns["holds"](ns["state"](t))
    full_pass(e, decisions=[e.decision("accept", entry=q.id), e.decision("accept", [t])], replies=[(e.reply(t, True, False), [])])
    assert not e.refusals and not _opposed(e) and ns["current"]("USM-007").revision == t.revision


def case_what_the_solver_finds_counts_when_both_translations_show_it(e):
    """D66. The engine runs the solver on each translation. A contradiction that follows from one translation alone is
    a translator's error until the other shows it. What a model sees by reading needs no second witness."""
    ns = e.ns
    _families(e, "claude", "gpt")
    _shop(e)
    alone = (["PRD-001", "USM-004"], "only in one translation")
    also = (["PRD-001", "USM-007"], "in both as well")
    c = _take(e, _reading(e, solved=[alone, _CLASH, also]))
    assert [set(p.ids) for p in c.readings[0].solved] == [set(alone[0]), set(_CLASH[0]), set(also[0])] and not _opposed(e), "the second is still to come"
    _take(e, _reading(e, "gpt", solved=[also, (["PRD-002", "USM-007"], "only in the other"), (_CLASH[0][::-1], "the same two, in other words")]))
    assert sorted((tuple(ids(q.targets)), q.reasons) for q in _opposed(e)) == [
        (("PRD-001", "USM-007"), [also[1]]), (("USM-004", "USM-007"), [_CLASH[1]])]
    e.change("PRD-002", "The system shall export names.")
    _take(e, _reading(e, "gpt", seen=[alone]))
    assert sorted(tuple(ids(q.targets)) for q in _opposed(e)) == [
        ("PRD-001", "USM-004"), ("PRD-001", "USM-007"), ("USM-004", "USM-007")]


def case_one_family_is_enough_where_no_other_is_configured(e):
    "D66. With one family, or none named, one translation has to do."
    for families in ((), ("claude",)):
        o = project(e.source)
        e.others.append(o)
        _families(o, *families)
        _shop(o)
        _take(o, _reading(o, solved=[_CLASH]))
        assert len(_opposed(o)) == 1 and o.ns["unread"]() == []
        assert not o.ns["valid_reading"](_reading(o)), "it has been read"


def case_a_draft_is_read_before_it_counts(e):
    """D66. A reading takes in the pending revisions as if they were in force. A draft that contradicts a requirement in
    force costs that requirement nothing, and goes to a human where the accept of its parent would have let it
    through. Rejected, it is gone, and the earlier reading stands again."""
    ns = e.ns
    _families(e, mode="vibe")
    _shop(e)
    use_pass(e)
    _take(e, _reading(e))
    story = ns["ref"](ns["current"]("USM-003"))
    e.drafts.append(e.result([e.item("USM-half", "acceptance_criterion", ["USM-003"],
        "When a customer cancels a booking, the system shall pay back half the price.", depends_on=["DOM-002"])]))
    u = ns["generate"]("derive", "usm", [story])
    t, = u.outputs
    x = ns["state"](t)
    assert ns["unread"]() == [None] and ns["cascade"](x), "the accept of the story covers it"
    _take(e, _reading(e, seen=[(["USM-004", t.id], "100 against 50")]))
    assert ns["opposed"](x) and not ns["cascade"](x) and not ns["opposed"](ns["current"]("USM-004"))
    full_pass(e, [t.id], replies=[(e.reply(t), [])])
    assert x.lifecycle == "pending" and _status(e, "USM-004") == "ok"
    assert {q.type for q in ns["entries"]() if t in q.targets and ns["entry_open"](q)} == {"contradiction", "approval"}
    q, = _opposed(e)
    full_pass(e, decisions=[e.decision("reject", entry=q.id, redirect=[t.id])])
    assert x.lifecycle == "retired" and not _opposed(e) and ns["unread"]() == []
    assert ns["current"]("USM-004") and not _owed(e, "USM-004")


def case_a_ruled_draft_stays_where_the_other_is_replaced(e):
    "D66. A reject that names the requirement in force leaves the draft as it was, and its accept approves no draft."
    ns = e.ns
    for action, redirect in (("reject", ["USM-004"]), ("accept", [])):
        o = project(e.source)
        e.others.append(o)
        _shop(o)
        o.files["USM-007"] = o.item("USM-007", "acceptance_criterion", ["USM-006"],
                                    "When a customer cancels a booking, the system shall pay back a third.", depends_on=["DOM-002"])
        full_pass(o)
        t = o.edit("USM-007")
        _take(o, _reading(o, seen=[_CLASH]))
        q, = _opposed(o)
        full_pass(o, decisions=[o.decision(action, entry=q.id, redirect=redirect)])
        x = o.ns["state"](t)
        assert x.lifecycle == "pending" and x.approved_by is None
        assert _status(o, "USM-004") == ("drift" if redirect else "ok")


def case_a_removal_in_draft_is_read_as_gone(e):
    "D66. A pending removal takes its requirement out of the reading."
    ns = e.ns
    _shop(e)
    e.files["USM-007"] = None
    full_pass(e)
    assert "USM-007" not in ids(ns["stated"]().requirements) and "USM-004" in ids(ns["stated"]().requirements)


def case_an_unfit_reading_is_refused(e):
    """D66. A reading holds a formula, or None, for every statement, names requirements that are statements, two or more
    and each once, with a case, comes from a family that is asked and rests on the graph as it stands. Its translation is
    one the solver can read."""
    ns = e.ns
    _families(e, "claude", "gpt")
    _shop(e)
    old = _reading(e)
    e.change("PRD-002", "The system shall export names.")
    con, tr = ns["contradiction"], ns["translation"]
    bad = [old, _reading(e, "gemini"), _reading(e, model=" "),
           _reading(e, translation=tr("claude 0", [], {k: None for k in ("PRD-001", "PRD-002", "USM-004")})),
           _reading(e, translation=tr("what no solver can read", [], {k: None for k in ("PRD-001", "PRD-002", "USM-004", "USM-007")})),
           _reading(e, seen=[_CLASH, (["USM-004"], "alone")]),
           _reading(e, seen=[(["USM-004"], "alone")]), _reading(e, seen=[(["USM-004", "USM-004"], "twice")]),
           _reading(e, seen=[(["USM-004", "DOM-002"], "a thing")]), _reading(e, seen=[(["USM-004", "USM-999"], "nobody")]),
           _reading(e, seen=[(_CLASH[0], " ")])]
    for r in bad:
        assert not ns["valid_reading"](r)
    c = _take(e, *bad)
    assert c.readings == [] and not _opposed(e)
    assert ns["valid_reading"](_reading(e, seen=[_CLASH])) and ns["valid_reading"](
        _reading(e, translation=tr("claude 0", [], {k: None for k in ("PRD-001", "PRD-002", "USM-004", "USM-007")})))
    full_pass(e)
    wrong = {q.detail: q.id for q in ns["outstanding"]() if q.kind == "reading"}["gpt"]
    c = full_pass(e, replies=[(_reading(e), [wrong])])
    assert c.readings == [], "one family's reading is no answer to the other's request"


def run(source, stop=False, limit=0):
    """Run every case on the implementation text: [(name, error or None)].

    `limit` is the seconds one case may take, 0 for no limit. It holds for each case by itself: a limit on the
    whole run counts an edit that every case passes as a failure once the cases together take longer."""
    out = []
    for name, case in list(globals().items()):
        if name.startswith(("case_", "known_")):
            signal.alarm(limit)
            try:
                e = project(source)
                case(e)
                lawful(e)
                out.append((name, None))
            except Exception as err:  # an assertion, or a case that strays outside the harness
                out.append((name, f"{type(err).__name__}: {err}"))
                if stop:
                    break
            finally:
                signal.alarm(0)
    return out


# ------------------------------------------------------------- mutations

# label -> (text in the implementation file, replacement)
NAMED = {
    "D66: only current requirements are read": (
        "    for x in sorted(active(),key=lambda y:(y.id,y.revision)):\n",
        "    for x in sorted((y for y in active() if y.lifecycle == \"current\"),key=lambda y:(y.id,y.revision)):\n"),
    "D66: a reading rests on the statements alone": (
        "capture({j.id for k in statements(g) for j,_ in says(g[k],g)},g,", "capture(statements(g),g,"),
    "D66: a reading rests on the whole basis of the statements": (
        "code_snapshot([],[],[],[]),closed=True)", "code_snapshot([],[],[],[]))"),
    "D66: one family reads": ("config.families[:2] if f not in read", "config.families[:1] if f not in read"),
    "D66: what one translation shows is enough": (
        "both = [] if unread() else [p for p in rs[0].solved if all(", "both = [] if unread() else [p for p in rs[0].solved if any("),
    "D66: what one translation shows counts before the other is in": (
        "both = [] if unread() else [", "both = ["),
    "D66: what a model sees needs the solver": (
        "return [p for r in rs for p in r.seen] + both", "return both"),
    "D66: a translation no solver can read counts": (
        " == ids and solve(r.translation) is not None\n", " == ids\n"),
    "D66: a contradiction already ruled on is asked again": (
        "    q = next((e for e in entries() if about(e)),None) or attention_entry(\n",
        "    q = next((e for e in entries() if about(e) and entry_open(e)),None) or attention_entry(\n"),
    "D66: an editorial revision reopens a ruling": (
        "all(equivalent(a,b) for a,b in zip(q.targets,ts))", "all(a == b for a,b in zip(q.targets,ts))"),
    "D66: a draft costs the requirement in force its status": (
        "               and (x.lifecycle == \"pending\" or in_force(q.targets)) for q in entries())",
        "               for q in entries())"),
    "D66: an upstream accept lets a contradiction through": (
        "len(pending(x.id)) != 1 or opposed(x) or", "len(pending(x.id)) != 1 or"),
    "D66: a contradiction leaves the status alone": (
        "unresolved(r,\"gap\") or opposed(x) or requests_for(x)", "unresolved(r,\"gap\") or requests_for(x)"),
    "D66: a reject may leave both as they are": (
        "    if d.action == \"reject\" and on_contradiction(d) and not set(d.redirect) & ids_of(d.targets): return False\n", ""),
    "D66: an accept of a contradiction approves the draft in it": (
        "                    set_lifecycle(x,\"retired\")\n                continue\n", "                    set_lifecycle(x,\"retired\")\n"),
    "D66: a ruled requirement is no drift": (
        "return bool(ruled_out(x)) or any(", "return any("),
    "D66: the rule above is not asked for": (
        "            and x.id in d.redirect and x.id not in ids_of(d.targets)\n", "            and False\n"),
    "D66: nothing recommends the reading that is due": (
        "return \"reconcile\" if unread() or any(", "return \"reconcile\" if any("),
    "D66: the requirement with the lowest ID is not read": (
        "return {k for k in g if is_ears(g[k])}", "return {k for k in list(g)[1:] if is_ears(g[k])}"),
    "D66: the first decision of a project rules nothing out": (
        "return [d for d in history(\"decisions\") if on_contradiction(d) and d.action == \"reject\"",
        "return [d for d in history(\"decisions\")[1:] if on_contradiction(d) and d.action == \"reject\""),
    "D61: a story may realize what its slice holds and not what its pack shows": (
        "for t in expected + h.pack.near + own if in_force([t])", "for t in expected + own if in_force([t])"),
    "D61: a component cannot let go of an interface that moved": (
        "for t in expected + h.pack.near + own if in_force([t])", "for t in expected + h.pack.near if in_force([t])"),
    "D61: a story may realize every interface that its pack shows": (
        "for t in h.pack.common if any(t.id in d.realizes for d in h.signatures)]", "for t in h.pack.common]"),
    "joined trial: a direct fix answers for every test it runs": (
        "{k for k in mine if is_ears(g[k])}", "{k for t in s.tests for k in tags(t,\"ears\") if k in g}"),
    "joined trial: work under a handoff answers for what it writes as well": (
        "    need = set(h.criteria) & g.keys() if h else {k for k in mine if is_ears(g[k])}\n",
        "    need = {k for k in mine if is_ears(g[k])} | (set(h.criteria) & g.keys() if h else set())\n"),
    "joined trial: a handoff proves its governing items alone": (
        "    below = closure(ids,realizing)\n", "    below = set(ids)\n"),
    "joined trial: a handoff proves one step down": (
        "    below = closure(ids,realizing)\n", "    below = set(ids)\n    below |= {j for k in below for j in realizing(k)}\n"),
    "joined trial: a test that the work reaches may stay away": (
        "            emit(\"run\",\"block\",\"not run\",t)\n", "            emit(\"run\",\"incomplete\",\"not run\",t)\n"),
    "joined trial: every accepted test has to run again": (
        "        if t not in s.tests and reaches(changed(a,b),t,g):\n", "        if t not in s.tests:\n"),
    "joined trial: any run of a test is evidence": (
        "[t for t in mine if i.id in s.criteria or t in stood]", "mine"),
    "joined trial: a run by another ends the evidence": (
        "[t for t in mine if i.id in s.criteria or t in stood]", "[t for t in mine if i.id in s.criteria]"),
    "joined trial: evidence begins with a test that stood": (
        "if i.id in s.criteria or t in stood]", "if t in stood]"),
    "joined trial: a run by another renews evidence whatever the item says now": (
        "        if mine and shown(s,i,g):\n", "        if mine:\n"),
    "joined trial: evidence outlives the code it ran on": (
        "[t for t in held if not reaches(changed(code,b),t,g)]", "list(held)"),
    "joined trial: evidence holds for a test that is gone": (
        "    return [t for t in held if t in a.tests]\n", "    return held\n"),
    "joined trial: a statement says its own words alone": (
        "    m = closure({i.id},lambda k: [p.id for p in g.values() if uses(g[k],p) or (\n",
        "    m = closure({i.id},lambda k: [p.id for p in g.values() if False and (\n"),
    "joined trial: a statement brings every parent": (
        "p.id in g[k].derives_from\n                           and p.kind in (\"aggregate\",\"screen\",\"container\",\"component\"))",
        "p.id in g[k].derives_from)"),
    "joined trial: whatever a statement refers to brings its own in turn": (
        "        is_ears(g[k]) and (p.id in", "        (p.id in"),
    "joined trial: a statement leaves out what it depends on": (
        "p.id in g[k].depends_on or p.id in g[k].derives_from\n", "p.id in g[k].derives_from\n"),
    "joined trial: a statement leaves out what it speaks of": (
        "p.id in g[k].depends_on or p.id in g[k].derives_from\n", "p.id in g[k].depends_on and p.id in g[k].depends_on\n"),
    "joined trial: a word that no term defines any more goes unseen": (
        "all(equivalent(ref(a),ref(b)) and u == v for", "all(equivalent(ref(a),ref(b)) for"),
    "story delivery: a handoff stores reasons and invariants swapped": (
        "z.goal,z.reasons,sorted(criteria(ids_of(roots),g)),scope,z.invariants",
        "z.goal,z.invariants,sorted(criteria(ids_of(roots),g)),scope,z.reasons"),
    "story delivery: a handoff keeps one criterion (V33.1)": (
        "sorted(criteria(ids_of(roots),g)),scope", "sorted(criteria(ids_of(roots),g))[:1],scope"),
    "story delivery: a handoff keeps product and design criteria alone (G29.1)": (
        "sorted(criteria(ids_of(roots),g)),scope",
        "sorted(k for k in criteria(ids_of(roots),g) if tier(k) in (\"prd\",\"system\")),scope"),
    "story delivery: a handoff's criteria keep no order": (
        "sorted(criteria(ids_of(roots),g)),scope", "sorted(criteria(ids_of(roots),g),reverse=True),scope"),
    "story delivery: a handoff pack shows product criteria alone (G29.2)": (
        "around |= proves(ids_of(roots),g) | ", "around |= {k for k in proves(ids_of(roots),g) if tier(k) == \"prd\"} | "),
    "story delivery: a handoff's pack leaves out what it proves": (
        "around |= proves(ids_of(roots),g) | ", "around |= "),
    "story delivery: a handoff's slice leaves out what it proves": (
        "    if task == \"handoff\":\n        ids |= proves(ids_of(roots),g)\n", ""),
    "story delivery: every generation's basis holds what lies below its roots": (
        "    if task == \"handoff\":\n        ids |= proves(ids_of(roots),g)\n", "    ids |= proves(ids_of(roots),g)\n"),
    "story delivery: every child realizes its parent": (
        "for j in children(g[k],g) if j.kind in kinds or is_ears(j)]", "for j in children(g[k],g)]"),
    "story delivery: only an EARS child realizes its parent": (
        "for j in children(g[k],g) if j.kind in kinds or is_ears(j)]", "for j in children(g[k],g) if is_ears(j)]"),
    "story delivery: only a child of a kind that M3 names realizes its parent": (
        "for j in children(g[k],g) if j.kind in kinds or is_ears(j)]", "for j in children(g[k],g) if j.kind in kinds]"),
    "story delivery: a handoff does not prove the rules that its items depend on": (
        "    return below | {d for k in below for d in g[k].depends_on if d in g}\n", "    return below\n"),
    "story delivery: a handoff proves the rules that its governing items depend on alone": (
        "    return below | {d for k in below for d in g[k].depends_on if d in g}\n",
        "    return below | {d for k in set(ids) & g.keys() for d in g[k].depends_on if d in g}\n"),
    "story delivery: what lies below a dependency is proven too": (
        "    return below | {d for k in below for d in g[k].depends_on if d in g}\n",
        "    return below | closure({d for k in below for d in g[k].depends_on if d in g},realizing)\n"),
    "story delivery: a handoff's criteria hold items that are no EARS statement": (
        "    return {k for k in proves(ids,g) if is_ears(g[k])}\n", "    return proves(ids,g)\n"),
    "story delivery: a handoff's criteria are those of its slice, as today": (
        "    return {k for k in proves(ids,g) if is_ears(g[k])}\n",
        "    return {k for k in basis(proves(ids,g),g) if is_ears(g[k])}\n"),
    "story delivery: rewriting a test file writes no test": (
        "        k for t in b.tests if t.artifact in paths for k in tags(t,\"ears\")}\n",
        "        k for t in () for k in tags(t,\"ears\")}\n"),
    "story delivery: every accepted test counts as written": (
        "        k for t in b.tests if t.artifact in paths for k in tags(t,\"ears\")}\n",
        "        k for t in b.tests for k in tags(t,\"ears\")}\n"),
    "story delivery: a dropped assertion goes unseen while another stays": (
        "if before.count(z) != after.count(z)}", "if (z in before) != (z in after)}"),
    "story delivery: a dropped link goes unseen": (
        "for z in before + after if before.count(z) != after.count(z)}", "for z in after if before.count(z) != after.count(z)}"),
    "story delivery: a new link goes unseen": (
        "for z in before + after if before.count(z) != after.count(z)}", "for z in before if before.count(z) != after.count(z)}"),
    "story delivery: a test reaches the files it names alone": (
        "    return bool(paths.intersection([t.artifact] + t.exercises)\n"
        "                or hit & basis({c.id for p in t.exercises for c in owners(p,g)},g))\n",
        "    return bool(paths.intersection([t.artifact] + t.exercises))\n"),
    "story delivery: a test reaches its own component and none that this depends on": (
        "                or hit & basis({c.id for p in t.exercises for c in owners(p,g)},g))\n",
        "                or hit & {c.id for p in t.exercises for c in owners(p,g)})\n"),
    "story delivery: a test does not reach its own file": (
        "paths.intersection([t.artifact] + t.exercises)", "paths.intersection(t.exercises)"),
    "story delivery: a test that is only kept may share the family of the code": (
        "        elif any(v.family == c.family for c in code) or (",
        "        elif (any(v.family == c.family for c in code) and not guard(t,s,a)) or ("),
    "story delivery: a story may write a neighbour's tests": (
        " or not mine <= allowed:\n", ":\n"),
    "story delivery: a story may write the tests of all it reads": (
        "if in_force([t]) and not is_ears(g[t.id])}", "if in_force([t])}"),
    "story delivery: a story may link its code to its criteria alone": (
        "        allowed = need | {", "        allowed = need or {"),
    "story delivery: a delivery rests on all it touched, as today": (
        "    return ids,need,capture(ids_of(expected),g,b)\n",
        "    return ids,need,capture(ids_of(expected) | (basis(ids,g) & g.keys()),g,b)\n"),
    "story delivery: the record of a delivery's criteria keeps no order": (
        "    s.criteria = sorted(need)\n", "    s.criteria = sorted(need,reverse=True)\n"),
    "story delivery: a rerun answers a request for evidence": (
        "(t.id in v.criteria and covered(i,v.tests))", "covered(i,v.tests)"),
    "story delivery, repair 1: a removed criterion is looked up": (
        "    need = set(h.criteria) & g.keys() if h else", "    need = set(h.criteria) if h else"),
    "story delivery, repair 2: a failure marks only items in the submission's basis": (
        "                    t.id == r.test_id and x.id in tags(t,\"ears\") for t in s.tests)]\n",
        "                    t.id == r.test_id and x.id in tags(t,\"ears\") for t in s.tests) and x.id in ids_of(s.basis.requirements)]\n"),
    "story delivery, repair 7: an answered request ends the failure it was about, as today": (
        "    return [k for p,k in failed]\n", "    return [k for p,k in failed if not fulfilled(x,\"code\",k)]\n"),
    "story delivery, repair 3: a refused story's request holds the neighbours it ran, as today": (
        "                 ids_of(h.governing) | wrote(a,b) | {i.id for p in changed(a,b) for i in owners(p,g)})\n",
        "                 impact(s,a,b,g))\n"),
    "story delivery, repair 3: a refused story's request leaves out what it wrote": (
        "                 ids_of(h.governing) | wrote(a,b) | {", "                 ids_of(h.governing) | {"),
    "story delivery, repair 5: every test is held to the checks of a proof": (
        "    return not s.hotfix and t in a.tests and not tags(t,\"ears\").intersection(s.criteria)\n",
        "    return False\n"),
    "story delivery, repair 5: a test of a criterion is let off as well": (
        "    return not s.hotfix and t in a.tests and not tags(t,\"ears\").intersection(s.criteria)\n",
        "    return not s.hotfix and t in a.tests\n"),
    "story delivery, repair 5: a new test is let off as well": (
        "    return not s.hotfix and t in a.tests and not", "    return not s.hotfix and not"),
    "story delivery, repair 5: a direct fix is let off as well": (
        "    return not s.hotfix and t in a.tests and not", "    return t in a.tests and not"),
    'D60: a new item takes the accept of its parent in every tier': (
        '(x.base is None and human_decided(tier(x.id)))',
        'False'),
    'D60: a new item waits for a human in every tier': (
        '(x.base is None and human_decided(tier(x.id)))',
        'x.base is None'),
    'D60: a new item waits in the contract tiers alone (V18.1, re-aimed by D60)': (
        '(x.base is None and human_decided(tier(x.id)))',
        '(x.base is None and tier(x.id) != "system")'),
    'D60: every revision in a human-decided tier waits for a human': (
        '(x.base is None and human_decided(tier(x.id)))',
        'human_decided(tier(x.id))'),
    'D60: whatever decision a draft names covers it': (
        'or x.approved_by not in [s.approved_by for s in sources(x)]',
        'or not sources(x)'),
    'D60: a draft names the first of several changes above it': (
        'sources(x)[-1].approved_by',
        'sources(x)[0].approved_by'),
    'D60: a new item names the decision its parent has now, not the one it was derived under': (
        '[state(u.roots[0])] if x.origin == "downward" else []',
        '[current(u.roots[0].id)] if x.origin == "downward" else []'),
    'D60: a new item takes the accept of any item it was written from': (
        '[state(u.roots[0])] if x.origin == "downward" else []',
        '[state(u.roots[0])]'),
    'D60: an upward proposal takes an upstream accept': (
        'if x.origin not in ("downward","agent"):',
        'if x.origin not in ("downward","agent","upward"):'),
    "D60: an agent's proposal takes no upstream accept": (
        'if x.origin not in ("downward","agent"):',
        'if x.origin != "downward":'),
    'D60: whatever stands above a rewrite covers it, changed or not': (
        's and at[ref(meant(s))] > at[old]',
        's'),
    'D60: a rewording above a rewrite counts as a change': (
        'return sorted((meant(s) for s in ups if s and at[ref(meant(s))] > at[old]',
        'return sorted((s for s in ups if s and at[ref(s)] > at[old]'),
    'D60: a rewrite names the accept of a rewording': (
        'return sorted((meant(s) for s in ups',
        'return sorted((s for s in ups'),
    'D60: only the last rewording is looked through': (
        '    while editorial(x):\n        x = state(requirement_rev(x.id,x.base))\n    return x',
        '    if editorial(x):\n        x = state(requirement_rev(x.id,x.base))\n    return x'),
    'D60: a change that a review has met still covers a rewrite': (
        '                   and not any(equivalent(k,ref(s)) for k in seen)),key',
        '                   ),key'),
    'D60: a review that dissents meets the change it read': (
        'if r.target == old and r.agrees for k in r.basis.requirements',
        'if r.target == old for k in r.basis.requirements'),
    'D60: a review of any item meets the change it read': (
        'if r.target == old and r.agrees for k in r.basis.requirements',
        'if r.agrees for k in r.basis.requirements'),
    'D60: a review that read a revision and not its rewording has not met it': (
        'any(equivalent(k,ref(s)) for k in seen)',
        'ref(s) in seen'),
    'D60: what a rewrite newly relates to covers it in every tier': (
        '[revision_view(old)] + ([] if human_decided(tier(x.id)) else [i])',
        '[revision_view(old),i]'),
    'D60: what a rewrite newly relates to covers it in no tier': (
        '[revision_view(old)] + ([] if human_decided(tier(x.id)) else [i])',
        '[revision_view(old)]'),
    'D60: what the replaced revision related to is forgotten': (
        '[revision_view(old)] + ([] if human_decided(tier(x.id)) else [i])',
        '[i]'),
    'D60: what binds an item does not stand above it': (
        'set(relatives(v)) | binders(tier(x.id),g,v) | exposed(v,g)',
        'set(relatives(v)) | exposed(v,g)'),
    'D60: what a dependency covers does not stand above an item': (
        'set(relatives(v)) | binders(tier(x.id),g,v) | exposed(v,g)',
        'set(relatives(v)) | binders(tier(x.id),g,v)'),
    'D60: a parent does not stand above an item': (
        'set(relatives(v)) | binders(tier(x.id),g,v) | exposed(v,g)',
        'binders(tier(x.id),g,v) | exposed(v,g)'),
    "D60: whatever an item's basis holds stands above it": (
        'set(relatives(v)) | binders(tier(x.id),g,v) | exposed(v,g)',
        'basis({x.id},g)'),
    'D60: a removed root is missing from the inputs a removal is compared on': (
        'g | {k.id:revision_view(k) for k in roots},a))',
        'g,a))'),
    'D60: an upstream accept covers a reason': (
        'i.unrealized_reason != (revision_view(requirement_rev(x.id,x.base)).unrealized_reason if x.base else None)',
        'False'),
    'D60: an upstream accept covers the withdrawal of a reason': (
        'i.unrealized_reason != (revision_view(requirement_rev(x.id,x.base)).unrealized_reason if x.base else None)',
        'i.unrealized_reason and i.unrealized_reason != (revision_view(requirement_rev(x.id,x.base)).unrealized_reason if x.base else None)'),
    'D60: no upstream accept covers an item that states a reason': (
        'i.unrealized_reason != (revision_view(requirement_rev(x.id,x.base)).unrealized_reason if x.base else None)',
        'i.unrealized_reason'),
    'D60: a rewording takes force on its accept alone': (
        'and (latest_review(x) is not None or not rewording(x))',
        ''),
    'D60: every revision waits for its review': (
        'and (latest_review(x) is not None or not rewording(x))',
        'and latest_review(x) is not None'),
    'D60: a removal and a change of relations wait for a review': (
        'return bool(old and fields(revision_view(old)) == fields(revision_view(x)))',
        'return bool(old)'),
    'D60: a rewording waits only until its reviewer agrees': (
        '(latest_review(x) is not None or not rewording(x))',
        '((latest_review(x) and latest_review(x).agrees) or not rewording(x))'),
    'D60: a blank reason parks an item': (
        'if nonblank(i.unrealized_reason)}',
        'if i.unrealized_reason}'),
    'D60: an item with one parked parent is parked': (
        'set(i.derives_from) & g.keys() <= out}',
        'set(i.derives_from) & out}'),
    'D60: a parent that is gone keeps an item from being parked': (
        'set(i.derives_from) & g.keys() <= out}',
        'set(i.derives_from) <= out}'),
    'D60: a reason parks the children alone': (
        '        if not more: return out\n        out |= more',
        '        return out | more'),
    'D60: a reason parks its own item alone': (
        '    out = {i.id for i in g.values() if nonblank(i.unrealized_reason)}\n    while True:',
        '    return {i.id for i in g.values() if nonblank(i.unrealized_reason)}\n    while True:'),
    'D60: a parked item owes its realization': (
        'or i.id in quiet: continue',
        ': continue'),
    'D60: a gap of a parked item is owed': (
        '    if k == "gap" and r.target.id in unrealized(live_graph()): return False\n',
        ''),
    'D60: a gap is owed by nobody while anything is parked': (
        'r.target.id in unrealized(live_graph()): return False',
        'unrealized(live_graph()): return False'),
    'D60: a submission owes the tests of what is parked': (
        'for k in need - unrealized(g):',
        'for k in need:'),
    'D60: a pass misses what a reason parks or frees': (
        ' | (set().union(*quiet) - set.intersection(*quiet))',
        ''),
    'D60: a pass reaches everything parked whatever changed': (
        ' | (set().union(*quiet) - set.intersection(*quiet))',
        ' | set().union(*quiet)'),
    'D60: a pass reaches what a reason parks and not what it frees': (
        ' | (set().union(*quiet) - set.intersection(*quiet))',
        ' | (quiet[0] - quiet[-1])'),
    'D60: a pass reaches what a reason frees and not what it parks': (
        ' | (set().union(*quiet) - set.intersection(*quiet))',
        ' | (quiet[-1] - quiet[0])'),
    "direct review: a review rests on the whole basis of what it reads": (
        "    members = set(ids) if target or closed else basis(ids,g)\n",
        "    members = set(ids) if closed else basis(ids,g)\n"),
    "direct review: a generation rests on its roots alone": (
        "    members = set(ids) if target or closed else basis(ids,g)\n", "    members = set(ids)\n"),
    "direct review: a review reads nothing its item relates to": (
        "    near = {i.id} | inputs(i,g)\n", "    near = {i.id}\n"),
    "direct review: a review reads its item's relations and not what binds it": (
        "    near = {i.id} | inputs(i,g)\n", "    near = {i.id} | (set(relatives(i)) & g.keys())\n"),
    "direct review: a review reads what binds its item and not its relations": (
        "    near = {i.id} | inputs(i,g)\n", "    near = {i.id} | binders(tier(i.id),g,i)\n"),
    "direct review: a review covers no child of a dependency": (
        "    read = near | exposed(i,g) | {", "    read = near | {"),
    "direct review: a review reads no child": (
        "if i.id in j.derives_from + j.separates} | {", "if i.id in j.separates} | {"),
    "direct review: a review reads no boundary": (
        "if i.id in j.derives_from + j.separates} | {", "if i.id in j.derives_from} | {"),
    "direct review: a review leaves out children at other tiers (V9.1)": (
        "if i.id in j.derives_from + j.separates} | {",
        "if (i.id in j.derives_from and tier(i.id) == tier(j.id)) or i.id in j.separates} | {"),
    "direct review: a boundary is read with the first container it separates alone (G7.1)": (
        "if i.id in j.derives_from + j.separates} | {", "if i.id in j.derives_from + j.separates[:1]} | {"),
    "direct review: no design item brings its interfaces and system requirements": (
        '        j.id for k in near if tier(k) == "system" for j in children(g[k],g)\n',
        '        j.id for k in near if tier(k) == "none" for j in children(g[k],g)\n'),
    "direct review: every item brings the interfaces and system requirements below it": (
        '        j.id for k in near if tier(k) == "system" for j in children(g[k],g)\n',
        '        j.id for k in near for j in children(g[k],g)\n'),
    "direct review: a design item brings its interfaces alone": (
        '        if j.kind in ("interface","system_requirement")}\n    return closure(read,',
        '        if j.kind in ("interface",)}\n    return closure(read,'),
    "direct review: a design item brings its system requirements alone": (
        '        if j.kind in ("interface","system_requirement")}\n    return closure(read,',
        '        if j.kind in ("system_requirement",)}\n    return closure(read,'),
    "direct review: a design item brings every child": (
        '        if j.kind in ("interface","system_requirement")}\n    return closure(read,',
        '        }\n    return closure(read,'),
    "direct review: only the reviewed item brings its terms (the first form)": (
        "    return closure(read,lambda k: [p.id for p in g.values() if p.kind == \"term\" and uses(g[k],p)])\n",
        "    return read\n"),
    "direct review: a child or a covered item brings no term (the second form)": (
        "    return closure(read,lambda k:", "    return read | closure(near,lambda k:"),
    "direct review: a term behind a term is not read": (
        "    return closure(read,lambda k: [p.id for p in g.values() if p.kind == \"term\" and uses(g[k],p)])\n",
        "    return read | {p.id for k in read for p in g.values() if p.kind == \"term\" and uses(g[k],p)}\n"),
    "direct review: every item read brings what it relates to": (
        "    return closure(read,lambda k: [p.id for p in g.values() if p.kind == \"term\" and uses(g[k],p)])\n",
        "    return closure(read,lambda k: inputs(g[k],g))\n"),
    "direct review: a pass reaches what a change sits above and not what reads it": (
        "        out.update(i.id for i in g.values() if rests(i,g) & ids)\n",
        "        out.update(i.id for i in g.values() if inputs(i,g) & ids)\n"),
    "direct review: a pass reaches the whole cone below a change": (
        "        out.update(i.id for i in g.values() if rests(i,g) & ids)\n",
        "        out.update(i.id for i in g.values() if (rests(i,g) | basis({i.id},g)) & ids)\n"),
    "direct review: a pass misses the other parents of a changed item's children": (
        "        out.update(k for i in g.values() if ids.intersection(i.derives_from) for k in i.derives_from)\n", ""),
    "direct review: a pass reaches the parents of all it reaches": (
        "        out.update(k for i in g.values() if ids.intersection(i.derives_from) for k in i.derives_from)\n",
        "        out.update(k for i in g.values() if rests(i,g) & ids for k in i.derives_from)\n"),
    'D57: a contract item brings the system requirements below it': (
        'return up | {j.id for k in up if tier(k) == "system" for j in children(g[k],g)\n',
        'return up | {j.id for k in up for j in children(g[k],g)\n'),
    'D57: the basis goes on through a child requirement': (
        '    up = closure(set(ids) & g.keys(),lambda k: inputs(g[k],g))\n'
        '    return up | {j.id for k in up if tier(k) == "system" for j in children(g[k],g)\n'
        '                 if j.kind in ("interface","system_requirement")}\n',
        '    return closure(set(ids) & g.keys(),lambda k: inputs(g[k],g) | {\n'
        '        j.id for j in children(g[k],g) if tier(k) == "system" and j.kind in ("interface","system_requirement")})\n'),
    'D57: a design item brings no child with it': (
        '    return up | {j.id for k in up if tier(k) == "system" for j in children(g[k],g)\n'
        '                 if j.kind in ("interface","system_requirement")}\n',
        '    return up\n'),
    'D57: a design item brings every child with it': (
        ' for j in children(g[k],g)\n                 if j.kind in ("interface","system_requirement")}\n',
        ' for j in children(g[k],g)}\n'),
    'D57: a design item brings its interfaces alone': (
        '                 if j.kind in ("interface","system_requirement")}\n',
        '                 if j.kind in ("interface",)}\n'),
    'D57: a design item brings its system requirements alone': (
        '                 if j.kind in ("interface","system_requirement")}\n',
        '                 if j.kind in ("system_requirement",)}\n'),
    'D56: what a generation wrote ends its own accept again': (
        'g,a = unwritten(u,live_graph()),accepted()',
        'g,a = live_graph(),accepted()'),
    'D56: an own revision in force leaves the graph and its base stays out': (
        '            if state(k).base is not None:\n                g[k.id] = revision_view(requirement_rev(k.id,state(k).base))\n',
        ''),
    'D56: a later rewrite of an own revision is taken back too': (
        '        if in_force([k]):\n            g = {j:v',
        '        if True:\n            g = {j:v'),
    'D56: a dissented design derivation is offered an accept': (
        'barred = k == "held" or (k == "dispute" and x.lifecycle == "pending"\n'
        '                                 and x.origin == "downward" and tier(x.id) == "system")',
        'barred = k == "held"'),
    'D56: no dispute on a pending design revision offers an accept': (
        'and x.origin == "downward" and tier(x.id) == "system")\n        options',
        'and tier(x.id) == "system")\n        options'),
    'D56: no dispute on a pending downward revision offers an accept': (
        'and x.origin == "downward" and tier(x.id) == "system")\n        options',
        'and x.origin == "downward")\n        options'),
    'D56: a dispute on current downward design offers no accept': (
        'barred = k == "held" or (k == "dispute" and x.lifecycle == "pending"\n'
        '                                 and x.origin',
        'barred = k == "held" or (k == "dispute"\n'
        '                                 and x.origin'),
    'D56: the count starts again while no review is current': (
        '    if r and ((r.agrees and not r.gap) or (',
        '    if not r or ((r.agrees and not r.gap) or ('),
    'D56: a gap on changed inputs starts the count again': (
        'x.rounds and not r.agrees and not same(review_at(x.round_start).basis,r.basis)',
        'x.rounds and not same(review_at(x.round_start).basis,r.basis)'),
    'D56: a repair is asked again beside its draft': (
        '            if not pending(x.id):\n                out.append(("repair",f))',
        '            out.append(("repair",f))'),
    'D56: a missing part is asked again beside its draft': (
        '        elif not waiting(x,"gap") and not pending_below(x,f.detail[1]):',
        '        elif not waiting(x,"gap"):'),
    'D56: any draft below stands in for a missing part': (
        'pending_below(x,f.detail[1])',
        'pending_below(x)'),
    'D56: a gap is asked again beside its answer': (
        '    elif unresolved(r,"gap") and not waiting(x,"gap") and not pending_below(x):\n        out.append',
        '    elif unresolved(r,"gap") and not waiting(x,"gap"):\n        out.append'),
    'D56: a removal in draft stands in for a realization': (
        ' and not i.removed and (kinds is None',
        ' and (kinds is None'),
    'D56: the gap goes to a human while its last answer is in draft': (
        '    elif (unresolved(r,"gap") and not waiting(x,"gap") and not pending_below(x)\n'
        '          and x.rounds >= config.max_rounds):',
        '    elif (unresolved(r,"gap") and not waiting(x,"gap")\n'
        '          and x.rounds >= config.max_rounds):'),
    'D56: a generation is matched to its requests after its drafts stand in for them': (
        'match_answers(c,answer_ids,u,qs)',
        'match_answers(c,answer_ids,u)'),
    'D56: an item whose answer is in draft fails the pass': (
        '        require(x.status == "ok" or waiting(x) or opposed(x) or requests_for(x) or approved(x)\n'
        '                or (x.lifecycle == "current" and (pending(x.id) or pending_below(x))))',
        '        require(x.status == "ok" or waiting(x) or opposed(x) or requests_for(x) or approved(x))'),
    'D56: a lost relation voids the place again': (
        ' and f.detail[:1] != ("missing",) for f in blocks)',
        ' for f in blocks)'),
    'D56: no violation voids a place': (
        '        return not any(names(f,c) and f.detail[:1] != ("missing",) for f in blocks)',
        '        return True'),
    'D56: an import candidate is held to its parents alone': (
        '            and in_force([intended[p] for p in earlier])\n',
        ''),
    'D56: an import candidate waits for every item it depends on': (
        'earlier = [k for k in revision_view(x).depends_on if rank[tier(k)] < rank[tier(x.id)]]',
        'earlier = list(revision_view(x).depends_on)'),
    'D55: a dependency exposes no interface': (
        'if (j.kind == "interface" or tier(j.id) == "domain")\n',
        'if tier(j.id) == "domain"\n'),
    'D55: a dependency covers no domain child': (
        'if (j.kind == "interface" or tier(j.id) == "domain")\n',
        'if j.kind == "interface"\n'),
    "D55: a dependency covers its target's children of every tier": (
        'if (j.kind == "interface" or tier(j.id) == "domain")\n            and set(',
        'if set('),
    'D55: a dependency that is gone still exposes the children it left': (
        '.intersection(i.depends_on) & g.keys()}',
        '.intersection(i.depends_on)}'),
    'D55: an item is exposed to the children of its parents too': (
        '.intersection(i.depends_on) & g.keys()}',
        '.intersection(i.depends_on + i.derives_from) & g.keys()}'),
    'D55: a task reads no child of a dependency': (
        'out.update(inputs(i,g) | exposed(i,g))',
        'out.update(inputs(i,g))'),
    'D55: story-map work reads no context in common': (
        'or (t in ("usm","ux","system") and i.kind == "bounded_context")',
        'or (t in ("ux","system") and i.kind == "bounded_context")'),
    'D55: UX work reads no context in common': (
        'or (t in ("usm","ux","system") and i.kind == "bounded_context")',
        'or (t in ("usm","system") and i.kind == "bounded_context")'),
    'D55: system-design work reads no context in common': (
        'or (t in ("usm","ux","system") and i.kind == "bounded_context")',
        'or (t in ("usm","ux") and i.kind == "bounded_context")'),
    'D55: work at every tier reads the contexts in common (D54, re-aimed)': (
        'or (t in ("usm","ux","system") and i.kind == "bounded_context")',
        'or i.kind == "bounded_context"'),
    'D55: domain work reads the contexts in common (D54, re-aimed)': (
        'or (t in ("usm","ux","system") and i.kind == "bounded_context")',
        'or (t in ("domain","usm","ux","system") and i.kind == "bounded_context")'),
    'D55: story-map work reads the whole model in common (D54, re-aimed)': (
        'or (t in ("usm","ux","system") and i.kind == "bounded_context")',
        'or (t == "usm" and tier(i.id) == "domain")\n              or (t in ("usm","ux","system") and i.kind == "bounded_context")'),
    'D55: story-map work reads the invariants in common (D54, re-aimed)': (
        'or (t in ("usm","ux","system") and i.kind == "bounded_context")',
        'or (t == "usm" and i.kind == "invariant")\n              or (t in ("usm","ux","system") and i.kind == "bounded_context")'),
    'D55: contract work reads the signatures of every near item': (
        'targets | {\n        k for k in around if task == "handoff" or t == "system" or tier(k) == t}',
        'targets | around'),
    'D55: a handoff reads the signatures of its tier alone': (
        'k for k in around if task == "handoff" or t == "system" or tier(k) == t}',
        'k for k in around if t == "system" or tier(k) == t}'),
    'D55: design work reads the signatures of its tier alone': (
        'k for k in around if task == "handoff" or t == "system" or tier(k) == t}',
        'k for k in around if task == "handoff" or tier(k) == t}'),
    'D55: contract work reads the signatures of its targets alone': (
        'k for k in around if task == "handoff" or t == "system" or tier(k) == t}',
        'k for k in around if task == "handoff" or t == "system"}'),
    'a pack shows the signatures of every common item (V34.1, re-aimed by D55)': (
        'k for k in around if task == "handoff" or t == "system" or tier(k) == t}',
        'k for k in around if task == "handoff" or t == "system" or tier(k) == t} | common'),
    'D55: a story-map or UX item may depend on any live item': (
        'if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")\n                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):',
        'if not (True if tier(i.id) in ("usm","ux")\n                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):'),
    'D55: a story-map or UX item may depend on an external system': (
        'if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")\n                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):',
        'if not ((tier(k) == "domain" or g[k].kind == "external_system") if tier(i.id) in ("usm","ux")\n                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):'),
    'D55: a story-map or UX item may depend on its own tier': (
        'if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")\n                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):',
        'if not (tier(k) in ("domain",tier(i.id)) if tier(i.id) in ("usm","ux")\n                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):'),
    'D55: a story-map item is held to the rule for components': (
        'if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")\n                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):',
        'if not (tier(k) == "domain" if tier(i.id) in ("ux",)\n                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):'),
    'D55: a UX item is held to the rule for components': (
        'if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")\n                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):',
        'if not (tier(k) == "domain" if tier(i.id) in ("usm",)\n                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):'),
    'D55: a component may depend on a domain item': (
        'if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")\n                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):',
        'if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")\n                    else tier(k) == "domain" or g[k].kind == "external_system" or i.kind == g[k].kind == "component"):'),
    'D55: a component may not depend on an external system': (
        'if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")\n                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):',
        'if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")\n                    else i.kind == g[k].kind == "component"):'),
    'D55: a component may not depend on a component': (
        'if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")\n                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):',
        'if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")\n                    else g[k].kind == "external_system"):'),
    'D55: a container may depend on a component': (
        'if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")\n                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):',
        'if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")\n                    else g[k].kind == "external_system" or g[k].kind == "component"):'),
    'D55: an imported product candidate comes with the intent ones': (
        'rank = dict(intent=0,prd=1,domain=2,usm=3,ux=4,system=5)',
        'rank = dict(intent=0,prd=0,domain=2,usm=3,ux=4,system=5)'),
    'D55: an imported domain candidate comes with the product ones': (
        'rank = dict(intent=0,prd=1,domain=2,usm=3,ux=4,system=5)',
        'rank = dict(intent=0,prd=1,domain=1,usm=3,ux=4,system=5)'),
    'D55: an imported story-map candidate comes with the domain ones (D54, re-aimed)': (
        'rank = dict(intent=0,prd=1,domain=2,usm=3,ux=4,system=5)',
        'rank = dict(intent=0,prd=1,domain=2,usm=2,ux=4,system=5)'),
    'D55: an imported domain candidate waits for the story map (D54, re-aimed)': (
        'rank = dict(intent=0,prd=1,domain=2,usm=3,ux=4,system=5)',
        'rank = dict(intent=0,prd=1,domain=3,usm=2,ux=4,system=5)'),
    'D55: an imported UX candidate comes with the story-map ones (D54, re-aimed)': (
        'rank = dict(intent=0,prd=1,domain=2,usm=3,ux=4,system=5)',
        'rank = dict(intent=0,prd=1,domain=2,usm=3,ux=3,system=5)'),
    'design candidates come with UX ones (V29.1, re-aimed by D55)': (
        'rank = dict(intent=0,prd=1,domain=2,usm=3,ux=4,system=5)',
        'rank = dict(intent=0,prd=1,domain=2,usm=3,ux=4,system=4)'),
    'story-map candidates come with product ones (G25.1, re-aimed by D55)': (
        'rank = dict(intent=0,prd=1,domain=2,usm=3,ux=4,system=5)',
        'rank = dict(intent=0,prd=1,domain=2,usm=1,ux=4,system=5)'),
    'D54: a term binds every item, used or not': (
        'if p.kind == "term" and (not i or uses(i,p)):',
        'if p.kind == "term":'),
    'D54: a term binds itself': (
        'for w in p.words if p.id != i.id and any(',
        'for w in p.words if any('),
    'D54: a term binds by its first word alone': (
        'return sorted(fold(w) for w in p.words if',
        'return sorted(fold(w) for w in p.words[:1] if'),
    'D54: the uses of a word left out when two snapshots are compared': (
        'old.code == new.code and old.uses == new.uses and',
        'old.code == new.code and'),
    'D54: a snapshot holds the uses of its target alone': (
        'for k in sorted(members) for p in sorted(members) if g[p].kind == "term"',
        'for k in sorted(focus) for p in sorted(members) if g[p].kind == "term"'),
    'D54: a snapshot holds no use': (
        ',fingerprints(a,paths),said)',
        ',fingerprints(a,paths),[])'),
    'D54: a snapshot holds the uses in the order the term lists its words': (
        'return sorted(fold(w) for w in p.words if',
        'return list(fold(w) for w in p.words if'),
    'D54: a snapshot holds each use as the term writes the word': (
        'return sorted(fold(w) for w in p.words if',
        'return sorted(w for w in p.words if'),
    'D54: any two terms clash': (
        'if p.id < q.id and {fold(w) for w in p.words} & {fold(w) for w in q.words}:',
        'if p.id < q.id:'),
    'D54: a term clashes with itself': (
        'if p.id < q.id and {fold(w)',
        'if p.id <= q.id and {fold(w)'),
    'D54: words clash only as written': (
        '{fold(w) for w in p.words} & {fold(w) for w in q.words}',
        'set(p.words) & set(q.words)'),
    'D54: a term binds by its text alone': (
        'said = (i.title,i.text,i.untestable_reason,i.unrealized_reason)',
        'said = (i.text,)'),
    'D54: a term binds by its title alone': (
        'said = (i.title,i.text,i.untestable_reason,i.unrealized_reason)',
        'said = (i.title,)'),
    'D54: a reason for being untestable is read for no term': (
        'said = (i.title,i.text,i.untestable_reason,i.unrealized_reason)',
        'said = (i.title,i.text,i.unrealized_reason)'),
    'D60: a reason for not being realized yet is read for no term': (
        'said = (i.title,i.text,i.untestable_reason,i.unrealized_reason)',
        'said = (i.title,i.text,i.untestable_reason)'),
    'D54: a clash of words blocks nothing': (
        'emit("graph","block","word",p,q)',
        'emit("graph","incomplete","word",p,q)'),
    'D54: a clash of words names one term': (
        'emit("graph","block","word",p,q)',
        'emit("graph","block","word",q)'),
    'import ID check removed': (
        'or own & known_ids()',
        ''),
    "every revision records the first one's relatives": (
        'revision_basis(i,ids_of(requirements),view,a)',
        'revision_basis(requirements[0],ids_of(requirements),view,a)'),
    "separates dropped from relatives": (
        "    return i.derives_from + i.depends_on + list(i.departs_from) + i.separates",
        "    return i.derives_from + i.depends_on + list(i.departs_from)"),
    "design closure over a revision's relatives": (
        'return capture(set(relatives(i)) - own,g,a)',
        'return capture(design(set(relatives(i)) - own,g),g,a)'),
    'design limited to one hop': (
        'reached = closure(set(ids) & g.keys(),lambda k: [\n        j.id for j in children(g[k],g) if through'
        ' or tier(j.id) == "system"])',
        'reached = {j.id for k in set(ids) & g.keys() for j in children(g[k],g) if through or tier(j.id) =='
        ' "system"}'),
    'roots sorted in place': (
        'targets = ids_of(roots)',
        'roots.sort()\n    targets = ids_of(roots)'),
    'pack near dropped from read set': (
        'read = ids_of(p.targets + p.common + p.near)',
        'read = ids_of(p.targets + p.common)'),
    'any existing parent allowed': (
        'not set(i.derives_from) <= read or not set(relatives(i)) <= eligible:',
        'not set(i.derives_from) <= read | g.keys() or not set(relatives(i)) - set(i.derives_from) <= eligible:'),
    'repair, round, upward exempt': (
        'if tier(i.id) != u.tier or not set(i.derives_from) <= read or not set(relatives(i)) <= eligible:',
        'if tier(i.id) != u.tier or u.task not in ("repair","round","upward") and (not set(i.derives_from) <= read'
        ' or not set(relatives(i)) <= eligible):'),
    'drafted for every task': (
        'eligible = read | own if scan else read',
        'eligible = read | own'),
    'earlier instead of drafted': (
        'eligible = read | own if scan else read',
        'eligible = read'),
    "evidence map merely nonempty": (
        "            if not z.evidence.get(i.id):",
        "            if not z.evidence:"),
    'any root as trigger in admissible': (
        'u.roots[0].id not in (\n                i.derives_from + (g[i.id].derives_from if i.id in g else []))',
        'not ids_of(u.roots).intersection(i.derives_from + (g[i.id].derives_from if i.id in g else []))'),
    'removal returns early in cascade': (
        '    g,a = unwritten(u,live_graph()),accepted()\n    roots = [ref(current(k.id))',
        '    if i.removed: return True\n    g,a = unwritten(u,live_graph()),accepted()\n    roots = [ref(current(k.id))'),
    "a revision's own inputs not compared in cascade": (
        'and same(x.sources,revision_basis(i,ids_of(writes),g | {k.id:revision_view(k) for k in roots},a))',
        ''),
    "the generation's slice not compared in cascade": (
        'and same(u.inputs,generation_basis(u.task,u.tier,roots,g,a,writes))',
        ''),
    'revisions written together are inputs of one another': (
        'return capture(set(relatives(i)) - own,g,a)',
        'return capture(set(relatives(i)),g,a)'),
    'a co-written relative need not be in force': (
        'in_force([k for k in u.outputs if k.id in relatives(i)])',
        'True'),
    'every co-written revision must be in force': (
        'in_force([k for k in u.outputs if k.id in relatives(i)])',
        'in_force([k for k in u.outputs if k.id != i.id])'),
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
    'a handoff draft is taken unchecked': (
        'return not z.requirements and nonblank(z.goal)',
        'return True or not z.requirements and nonblank(z.goal)'),
    "roots not projected into a revision's inputs": (
        'view = g | {k.id:revision_view(k) for k in roots}',
        'view = g'),
    # the edits Codex proposed in its diff check of 535dbf5 (rows E12-E22, V1-V19, V30)
    'inherited approval waits only for the parents written with it': (
        'in_force([k for k in u.outputs if k.id in relatives(i)])',
        'in_force([k for k in u.outputs if k.id in i.derives_from])'),
    "only the generation's first revision is waited for": (
        'in_force([k for k in u.outputs if k.id in relatives(i)])',
        'in_force([k for k in u.outputs[:1] if k.id in relatives(i)])'),
    'sources leave out only the items written earlier': (
        'revision_basis(i,ids_of(requirements),view,a)',
        'revision_basis(i,ids_of(requirements[:len(u.outputs)+1]),view,a)'),
    'one editorial revision at most': (
        'while b.id == a.id',
        'if b.id == a.id'),
    "in force by the latest revision's editorial flag": (
        'equivalent(k,ref(current(k.id)))',
        '(k == ref(current(k.id)) or (current(k.id).revision > k.revision and editorial(current(k.id))))'),
    'import_ready checks the first parent only': (
        'for p in revision_view(x).derives_from]))',
        'for p in revision_view(x).derives_from[:1]]))'),
    'any current revision of a co-imported parent will do': (
        'and in_force([intended[p] for p in revision_view(x).derives_from]))',
        'and all(in_force([intended[p]]) or (intended[p] in generation_of(x).outputs and current(p))'
        ' for p in revision_view(x).derives_from))'),
    "secondary roots left out of the generation's slice": (
        'design(ids_of(roots),g,task',
        'design(ids_of(roots[:1]),g,task'),
    "every root added to a revision's sources": (
        'revision_basis(i,ids_of(requirements),view,a)',
        'capture((set(relatives(i)) | ids_of(roots)) - ids_of(requirements),view,a)'),
    'the slice compared only for a removal': (
        'same(u.inputs,generation_basis(u.task,u.tier,roots,g,a,writes))',
        '(not i.removed or same(u.inputs,generation_basis(u.task,u.tier,roots,g,a,writes)))'),
    'the slice compared by its items alone': (
        'same(u.inputs,generation_basis(u.task,u.tier,roots,g,a,writes))',
        'same(snapshot(u.inputs.requirements,[],[]),snapshot(generation_basis(u.task,u.tier,roots,g,a,writes).requirements,[]'
        ',[]))'),
    "design descendants left out of a derivation's slice": (
        'ids = design(ids_of(roots),g,task == "handoff")',
        'ids = ids_of(roots) if task == "derive" else design(ids_of(roots),g,task == "handoff")'),
    'a pending root projected only where no revision is live': (
        'view = g | {k.id:revision_view(k) for k in roots}',
        'view = {k.id:revision_view(k) for k in roots} | g'),
    'repair, upward and round revisions record the whole slice': (
        'revision_basis(i,ids_of(requirements),view,a)',
        'u.inputs if task in ("repair","upward","round") else revision_basis(i,ids_of(requirements),view,a)'),
    "departures left out of a revision's sources": (
        'return capture(set(relatives(i)) - own,g,a)',
        'return capture(set(relatives(i)) - set(i.departs_from) - own,g,a)'),
    "a revision's sources recorded in reverse": (
        'return capture(set(relatives(i)) - own,g,a)',
        'b = capture(set(relatives(i)) - own,g,a)\n    return snapshot(b.requirements[::-1],b.records,b.code)'),
    'a human edit recorded with empty sources': (
        '"human",None,None,None)',
        '"human",None,[],None)'),
    'separates not checked at admission': (
        'set(relatives(i)) <= eligible',
        'set(relatives(i)) - set(i.separates) <= eligible'),
    'repair, round and upward may relate to any live item': (
        '    eligible = read | own if scan else read',
        '    if u.task in ("repair","round","upward"): read |= g.keys()\n    eligible = read | own if scan else read'),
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
    'a handoff draft may leave its invariants empty': (
        'xs and all(nonblank(v) for v in xs) for xs in (z.reasons,z.invariants)',
        'xs and all(nonblank(v) for v in xs) for xs in (z.reasons,)) and z.invariants is not None and'
        ' all(nonblank(v) for v in z.invariants'),
    'a failed handoff draft is published': (
        'if not z.ok or not known(z):',
        'if (not z.ok and u.task != "handoff") or not known(z):'),
    'import evidence dropped at creation': (
        'z.evidence[drafted.id] if scan_task else None',
        'None'),
    "lineage compares the author's model alone": (
        '            and x.author == model_ref(u.model,u.family))',
        '            and x.author.model == u.model)'),
    "lineage compares the author's family alone": (
        '            and x.author == model_ref(u.model,u.family))',
        '            and x.author.family == u.family)'),
    'a rootless import may reuse an ID': (
        'or own & known_ids()',
        'or (u.roots and own & known_ids())'),
    # further edits of the same kind
    'a handoff stores no signatures': (
        '[d for d in a.declared if inside(d.artifact,scope)]',
        '[]'),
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
        'own and u.task != "derive" and not nonblank(z.reason)',
        'own and u.task not in ("derive","import") and not nonblank(z.reason)'),
    'only a derivation is held to its tier': (
        'if tier(i.id) != u.tier or not set(i.derives_from)',
        'if (u.task == "derive" and tier(i.id) != u.tier) or not set(i.derives_from)'),
    'a rewritten child counts by its old parents alone': (
        'i.derives_from + (g[i.id].derives_from if i.id in g else [])',
        'g[i.id].derives_from if i.id in g else i.derives_from'),
    'a handoff sorts its governing items': (
        'handoff(c.schema,u.work_id,roots',
        'handoff(c.schema,u.work_id,sorted(roots)'),
    'evidence may be listed and empty': (
        '            if not z.evidence.get(i.id):',
        '            if i.id not in z.evidence:'),
    'a draft need not name its model': (
        'if not z.ok or not known(z):',
        'if not z.ok:'),
    'a handoff of a pending revision': (
        '    if task in ("derive","handoff"):',
        '    if task in ("derive",):'),
    'a revision does not wait for a default written with it (check 3, E44)': (
        'in_force([k for k in u.outputs if k.id in relatives(i)])',
        'in_force([k for k in u.outputs if k.id in i.derives_from + i.depends_on + i.separates])'),
    # the 43 edits of the second Codex diff check, by their rows in its file
    'an accept of the gap answers the dissent (V1.1)': (
        '        require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))',
        '        r = latest_review(state(roots[0])) if len(roots) == 1 else None\n'
        '        require(r and not r.agrees and not any(d.cites == key(r) and d.action == "accept" for d in '
        'history("decisions")))'),
    'a directly accepted revision takes no round (V2.1)': (
        '        require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))',
        '        require(len(roots) == 1 and not direct(state(roots[0])) and '
        'unresolved(latest_review(state(roots[0])),"dispute"))'),
    'a ruling answers every review of its targets (V3.1)': (
        'd.cites == key(r) for d in rulings(k)',
        'r.target in d.targets for d in rulings(k)'),
    'a ruling answers the review at the same place of any line (V4.1)': (
        'd.cites == key(r) for d in rulings(k)',
        'd.cites.split("/")[2] == key(r).split("/")[2] for d in rulings(k)'),
    'only the last ruling counts (V4.2)': (
        'for d in rulings(k))',
        'for d in rulings(k)[-1:])'),
    'a review of any revision of the item is its latest (V5.1)': (
        'if r.target == ref(x) and same(r.basis,context(x)):',
        'if r.target.id == x.id and same(r.basis,context(x)):'),
    'the latest review is sought on the last line that holds reviews (V6.1)': (
        'for r in reversed(history("reviews")):',
        'for r in reversed(next((c.reviews for c in reversed(lines()) if c.reviews),[])):'),
    'a review stands on identical inputs alone (V7.1)': (
        'and same(r.basis,context(x)):',
        'and r.basis == context(x):'),
    'a review stands whatever its records and code (V8.1)': (
        'and same(r.basis,context(x)):',
        'and r.basis.requirements == context(x).requirements:'),
    "a review's context takes test links alone (V10.1)": (
        'paths.update(z.path for z in links(a) if z.target in focus)',
        'paths.update(z.path for z in links(a) if z.target in focus and (not target or z.source == "test"))'),
    'a round is recorded as a repair (V11.1)': (
        '    u = generation(task,t,roots,b,[],z.model,z.family,"failed",z.reason,None,z.summary)',
        '    u = generation("repair" if task == "round" else '
        'task,t,roots,b,[],z.model,z.family,"failed",z.reason,None,z.summary)'),
    'a slice takes the design one hop down (V12.1)': (
        'return capture(design(ids,g),g,a)',
        'return capture(set(ids) | {j.id for k in ids if k in g for j in children(g[k],g) if tier(j.id) =='
        ' "system"},g,a)'),
    'a revision waits for the last co-written relative alone (V13.1)': (
        'in_force([k for k in u.outputs if k.id in relatives(i)])',
        'in_force([k for k in u.outputs if k.id in relatives(i)][-1:])'),
    'any confirming review makes a revision editorial (V14.1)': (
        'if r and r.agrees and r.same_meaning and fields',
        'if any(v.target == ref(x) and v.agrees and v.same_meaning for v in history("reviews")) and r and fields'),
    'equivalence walks revision numbers, not bases (V15.1)': (
        'b = requirement_rev(b.id,state(b).base)',
        'b = requirement_rev(b.id,b.revision - 1)'),
    'a review pack names the revision before, not the base (V16.1)': (
        'requirement_rev(x.id,x.base) for x in map(state,roots)',
        'requirement_rev(x.id,x.revision - 1 if task == "review" else x.base) for x in map(state,roots)'),
    'records are compared by count (V17.1)': (
        'and old.records == new.records)',
        'and len(old.records) == len(new.records))'),
    'two revisions of one item as roots (V19.1)': (
        'len(ids_of(roots)) == len(roots)',
        'unique(roots)'),
    'a root that never existed is skipped (V20.1)': (
        'all(lookup(k) in active() for k in roots)',
        'all(lookup(k) in active() for k in roots if lookup(k))'),
    'drafted items are unique by content, not by ID (V21.1)': (
        'len(own) != len(z.requirements)',
        'not unique(z.requirements)'),
    'a blank reason counts as a reason (V22.1)': (
        'and not nonblank(z.reason)',
        'and not z.reason'),
    'a round needs no reason (V22.2)': (
        'own and u.task != "derive" and not nonblank(z.reason)',
        'own and u.task not in ("derive","round") and not nonblank(z.reason)'),
    'a rewritten item needs no tie to the trigger (V23.1)': (
        'u.roots[0].id not in (\n                i.derives_from + (g[i.id].derives_from if i.id in g else []))',
        'i.id not in g and u.roots[0].id not in (\n                i.derives_from + (g[i.id].derives_from if'
        ' i.id in g else []))'),
    'a failed draft leaves no generation on its line (V24.1)': (
        '    c.generations.append(u)',
        '    if z.ok: c.generations.append(u)'),
    "only an import's first parent comes earlier (V25.1)": (
        'set(i.derives_from) <= read',
        'set(i.derives_from[:1] if scan else i.derives_from) <= read'),
    'a scan may count fewer candidates than drafted (V26.1)': (
        'z.summary.candidates != len(own)',
        'z.summary.candidates > len(own)'),
    'an empty import drops its scan (V27.1)': (
        '    u = generation(task,t,roots,b,[],z.model,z.family,"failed",z.reason,None,z.summary)',
        '    u = generation(task,t,roots,b,[],z.model,z.family,"failed",z.reason,None,z.summary if z.requirements '
        'else None)'),
    'an empty import fails (V27.2)': (
        'if admissible(u,z,g,p):',
        'if (not scan_task or z.requirements) and admissible(u,z,g,p):'),
    'an empty import needs no scan (V27.3)': (
        'if scan and (not z.summary',
        'if scan and own and (not z.summary'),
    'import evidence is taken by position (V28.1)': (
        'z.evidence[drafted.id] if scan_task else None',
        'list(z.evidence.values())[len(u.outputs)] if scan_task else None'),
    'a promoted candidate still holds later ones back (V30.1, re-aimed by D53, cut 7)': (
        'y.origin == "import" and y.lifecycle == "pending" and rank',
        'y.origin == "import" and rank'),
    'a handoff may omit its goal (V31.1)': (
        'not z.requirements and nonblank(z.goal)',
        'not z.requirements and (z.goal is None or nonblank(z.goal))'),
    "a handoff lists the pack's signatures as its own (V32.1)": (
        '[d for d in a.declared if inside(d.artifact,scope)]',
        'p.signatures'),
    "pack targets keep the roots' order (V35.1)": (
        'sorted(ref(g[k]) for k in targets)',
        'roots + sorted(ref(g[k]) for k in targets - ids_of(roots))'),
    "near items are taken at the root's own tier (V36.1)": (
        'tier(j.id) == t and ps.intersection',
        'tier(j.id) == tier(i.id) and ps.intersection'),
    'a review pack names no tier (V37.1)': (
        '    return pack_for("review",tier(x.id),[ref(x)],context(x),live_graph(),accepted())',
        '    return pack_for("review",None,[ref(x)],context(x),live_graph(),accepted())'),
    'a review pack takes the bases of current targets alone (V37.2)': (
        'task == "review" or x.lifecycle == "pending"',
        'x.lifecycle == ("current" if task == "review" else "pending")'),
    'a gap ruling on a current revision answers its dissent (G2.1)': (
        '        require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))',
        '        require(len(roots) == 1 and not (current(roots[0].id) == state(roots[0]) and any(d.action '
        '== "accept" and d.cites == key(latest_review(state(roots[0]))) for d in history("decisions") if '
        'd.cites and latest_review(state(roots[0])))) and '
        'unresolved(latest_review(state(roots[0])),"dispute"))'),
    'a direct accept that cites a review answers every later dissent (G3.1)': (
        '        require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))',
        '        require(len(roots) == 1 and not (direct(state(roots[0])) and '
        'decision_for(state(roots[0])).cites) and unresolved(latest_review(state(roots[0])),"dispute"))'),
    'rulings are read from the last line that holds decisions (G4.1)': (
        'for d in history("decisions") if d.cites and entry',
        'for d in next((c.decisions for c in reversed(lines()) if c.decisions),[]) if d.cites and entry'),
    "a review's context leaves out the file that declares its item (G5.1)": (
        'paths.update(z.path for z in links(a) if z.target in focus)',
        'paths.update(z.path for z in links(a) if z.target in focus and (not target or z.source != "signature"))'),
    'a review skips a record that justified any revision of its item (G6.1)': (
        'why = [k for k in why if k != own]',
        'why = [k for k in why if not any(p.id == k and p.justifies and p.justifies.id == target.id for p in'
        ' records())]'),
    'an editorial revision is compared with the revision before, not its base (G8.1)': (
        'r.same_meaning and fields(revision_view(old)) == fields(revision_view(x))',
        'r.same_meaning and fields(revision_view(requirement_rev(x.id,x.revision-1))) == fields(revision_view(x))'),
    'records are compared by count and first entry (G9.1)': (
        'and old.records == new.records)',
        'and len(old.records) == len(new.records) and old.records[:1] == new.records[:1])'),
    "a departure needs no record (D53, cut 17)": (
        '            if p not in record_ids([i.id]):',
        '            if False:'),
    "any record about the item explains a departure (D53, cut 17)": (
        '            if p not in record_ids([i.id]):',
        '            if not record_ids([i.id]):'),
    "a record about any item explains a departure (D53, cut 17)": (
        '            if p not in record_ids([i.id]):',
        '            if p not in record_ids(g.keys()):'),
    "a departure may name what is no default (D53, cut 17)": (
        'if k in g and (g[k].kind != "constraint" or g[k].constraint_type != "default"):',
        'if False:'),
    "a failed runner counts against every item of the basis (D53, cut 18)": (
        'r.id == f.subjects[-1].ref and covers(r,revision_view(x).owns)',
        'r.id == f.subjects[-1].ref'),
    'a revision waits for the first and last outputs alone (G12.1)': (
        'in_force([k for k in u.outputs if k.id in relatives(i)])',
        'in_force([k for k in u.outputs[:1] + u.outputs[-1:] if k.id in relatives(i)])'),
    'a retired revision is a root (G13.1)': (
        'all(lookup(k) in active() for k in roots)',
        'all(lookup(k) and lookup(k).lifecycle != "superseded" for k in roots)'),
    'a retired revision with no current one beside it is a root (G13.2)': (
        'all(lookup(k) in active() for k in roots)',
        'all(lookup(k) in active() or current(k.id) is None and lookup(k) is not None for k in roots)'),
    'roots are distinct from their neighbours alone (G14.1)': (
        'len(ids_of(roots)) == len(roots)',
        'all(a.id != b.id for a,b in zip(roots,roots[1:]))'),
    'drafted IDs are distinct from their neighbours alone (G15.1)': (
        'len(own) != len(z.requirements)',
        'any(a.id == b.id for a,b in zip(z.requirements,z.requirements[1:]))'),
    'a repair or a proposal needs no reason (G16.1)': (
        'own and u.task != "derive" and not nonblank(z.reason)',
        'own and u.task not in ("derive","repair","upward") and not nonblank(z.reason)'),
    'a derivation rewrites a child of any root (G17.1)': (
        'u.roots[0].id not in (\n                i.derives_from + (g[i.id].derives_from if i.id in g else []))',
        'u.roots[0].id not in (\n                i.derives_from + (g[i.id].derives_from if i.id in g else []))'
        ' and not (i.id in g and ids_of(u.roots).intersection(g[i.id].derives_from))'),
    'a failed draft drops its scan (G18.1)': (
        '    u = generation(task,t,roots,b,[],z.model,z.family,"failed",z.reason,None,z.summary)',
        '    u = generation(task,t,roots,b,[],z.model,z.family,"failed",z.reason,None,z.summary if z.ok else '
        'None)'),
    'a failed draft drops its reason (G18.2)': (
        '    u = generation(task,t,roots,b,[],z.model,z.family,"failed",z.reason,None,z.summary)',
        '    u = generation(task,t,roots,b,[],z.model,z.family,"failed",z.reason if z.ok else '
        'None,None,z.summary)'),
    'a failed draft drops its author (G18.3)': (
        '    u = generation(task,t,roots,b,[],z.model,z.family,"failed",z.reason,None,z.summary)',
        '    u = generation(task,t,roots,b,[],z.model if z.ok else None,z.family if z.ok else '
        'None,"failed",z.reason,None,z.summary)'),
    'a repair is recorded as an agent task (G19.1)': (
        '    u = generation(task,t,roots,b,[],z.model,z.family,"failed",z.reason,None,z.summary)',
        '    u = generation("agent" if task == "repair" else '
        'task,t,roots,b,[],z.model,z.family,"failed",z.reason,None,z.summary)'),
    "a round's pack names the task agent (G20.1)": (
        'return pack(task,t,roots,',
        'return pack("agent" if task == "round" else task,t,roots,'),
    "a round's change line names no tier (G20.2)": (
        '    c = open_change(entry_tier=None if task == "handoff" else t)',
        '    c = open_change(entry_tier=None if task in ("handoff","round") else t)'),
    "an import's draft is given no paths (G21.1)": (
        'draft(task,t,roots,p,seed,paths,qs)',
        'draft(task,t,roots,p,seed,[],qs)'),
    "only an import's last parent comes earlier (G22.1)": (
        'set(i.derives_from) <= read',
        'set(i.derives_from[-1:] if scan else i.derives_from) <= read'),
    'an empty import may count candidates (G23.1)': (
        'z.summary.candidates != len(own)',
        '(own and z.summary.candidates != len(own))'),
    'an empty import owes a reason (G23.2)': (
        'own and u.task != "derive" and not nonblank(z.reason)',
        '(own or u.task == "import") and u.task != "derive" and not nonblank(z.reason)'),
    'import evidence is taken in sorted order (G24.1)': (
        'z.evidence[drafted.id] if scan_task else None',
        'z.evidence[sorted(z.evidence)[len(u.outputs)]] if scan_task else None'),
    'evidence of zero confidence is none (G24.2)': (
        '            if not z.evidence.get(i.id):',
        '            if not z.evidence.get(i.id) or not z.evidence[i.id].confidence:'),
    'a candidate waits only for the earlier tiers of its own draft (G25.2, re-aimed by D53, cut 7)': (
        '                    for y in active())',
        '                    for y in map(state,generation_of(x).outputs))'),
    'a retired parent candidate counts as in force (G26.1)': (
        'and in_force([intended[p] for p in revision_view(x).derives_from]))',
        'and all(state(intended[p]).lifecycle == "retired" or in_force([intended[p]])'
        ' for p in revision_view(x).derives_from))'),
    'a handoff may leave its model blank (G27.1)': (
        'if not z.ok or not known(z):',
        'if not z.ok or not (nonblank(z.family) if u.task == "handoff" else known(z)):'),
    "a handoff's reasons and invariants pair up (G28.1)": (
        'return not z.requirements and nonblank(z.goal)',
        'return (not z.reasons or not z.invariants or len(z.reasons) == len(z.invariants)) and not z.requirements and'
        ' nonblank(z.goal)'),
    'a handoff says nothing twice (G28.2)': (
        'xs and all(nonblank(v) for v in xs)',
        'xs and unique(xs) and all(nonblank(v) for v in xs)'),
    'a pack shows a declaration by its first target alone (G30.1)': (
        'linked.intersection(d.realizes)',
        'linked.intersection(d.realizes[:1])'),
    'a pack lists common and near items in reverse (G31.1)': (
        'sorted(ref(live[k]) for k in common),\n                sorted(ref(g[k]) for k in around - targets -'
        ' common),',
        'sorted((ref(live[k]) for k in common),reverse=True),\n                sorted((ref(g[k]) for k in'
        ' around - targets - common),reverse=True),'),
    "a pack lists bases in the roots' order (G32.1)": (
        'sorted(bases),sorted(ref(g[k]) for k in targets)',
        'bases,sorted(ref(g[k]) for k in targets)'),
    "siblings are shown only at the root's own tier (G33.1)": (
        'tier(j.id) == t and ps.intersection',
        'tier(i.id) == t and tier(j.id) == t and ps.intersection'),
    'a pack names the tier of its first root (G33.2)': (
        'return pack(task,t,roots,',
        'return pack(task,tier(roots[0].id) if roots else t,roots,'),
    'a slice skips external systems and trust boundaries (G34.1)': (
        'if through or tier(j.id) == "system"',
        'if through or (tier(j.id) == "system" and j.kind not in ("external_system","trust_boundary"))'),
    'a slice skips trust boundaries (beside G34)': (
        'if through or tier(j.id) == "system"',
        'if through or (tier(j.id) == "system" and j.kind != "trust_boundary")'),
    'a review reads one linked file of its item (E45)': (
        'paths.update(z.path for z in links(a) if z.target in focus)',
        'paths.update(sorted(z.path for z in links(a) if z.target in focus)[:1 if target else None])'),
    # Former harness primitives now implemented by I6 to I9.
    'paths_for takes every owned path': (
        'for k in focus for p in g[k].owns',
        'for k in g for p in g[k].owns'),
    'paths_for counts plan artifacts': (
        'v.role != "plan" and inside(v.ref,owned)',
        'inside(v.ref,owned)'),
    'paths_for skips links': (
        'paths.update(z.path for z in links(a) if z.target in focus)',
        'pass'),
    'paths_for skips the tests of a path': (
        'for p in [t.artifact] + t.exercises',
        'for p in t.exercises'),
    'paths_for skips what a test exercises': (
        'for p in [t.artifact] + t.exercises',
        'for p in [t.artifact]'),
    'every EARS statement is about the system': (
        'and ears(p)[0].casefold() == "the system"',
        ''),
    'a file is compared with the current content, not the open edit': (
        'shown = revision_view(old) if old else live',
        'shown = live'),
    'a file that says what is current is a new edit': (
        'if want != now:',
        'if want is not None or now is not None:'),
    'a deleted section is no edit': (
        'if want != now:',
        'if want is not None and want != now:'),
    "an agent's pending revision counts as the open edit": (
        'next((p for p in pending(k) if p.origin == "human"),None)',
        'next(iter(pending(k)),None)'),
    'a bare ID means any pending revision': (
        '[x for x in pending(k) if x.origin == "human"]',
        'pending(k)'),
    'a decision on an entry may name other targets': (
        '(given and given != q.targets)',
        'False'),
    'a deleted file stays in the accepted code': (
        'rows.pop(v.ref,None)',
        'pass'),
    'the tests of a resubmitted file are kept beside the new': (
        'tests = [t for t in a.tests if t.artifact not in given]',
        'tests = list(a.tests)'),
    'the assertions of a resubmitted file are kept': (
        '[z for z in a.links if z.path not in given]+zs',
        'list(a.links)+zs'),
    'Codex 5, E1 taken back: an automatic record is told by sharing a line with its promotion': (
        '    written = {p.id for p in records() if p.automatic}\n',
        '    written = {p.id for p in records() if p.justifies\n'
        '               and any(p.id in c.records and p.justifies in c.promoted for c in lines())}\n'),
    'R1 taken back: the record a promotion writes is an input': (
        '    why = [k for k in record_ids(members) if k not in written]\n',
        '    why = record_ids(members)\n'),
    'R1: every record that justifies a revision is provenance': (
        '    written = {p.id for p in records() if p.automatic}\n',
        '    written = {p.id for p in records() if p.justifies}\n'),
    'R7 taken back: any record may carry the mark': (
        '\n                or (p.automatic and (not p.justifies or state(p.justifies).origin == "human"))):\n',
        '):\n'),
    'R7: the mark may stand on a record that justifies nothing': (
        '(p.automatic and (not p.justifies or state(p.justifies).origin == "human"))',
        '(p.automatic and p.justifies and state(p.justifies).origin == "human")'),
    "R7: the mark may stand on the justification of a human's revision": (
        '(p.automatic and (not p.justifies or state(p.justifies).origin == "human"))',
        '(p.automatic and not p.justifies)'),
    'R7: a graph check on a projection confirms its meaning': (
        'return any(e.kind == "review" and e.target == ref(x) for e in history("checks"))',
        'return any(e.target == ref(x) for e in history("checks"))'),
    'R7: a confirmation of any revision confirms this one': (
        'return any(e.kind == "review" and e.target == ref(x) for e in history("checks"))',
        'return any(e.kind == "review" for e in history("checks"))'),
    'R8 taken back: a test file listed again at its accepted bytes may drop its tests': (
        'return {p for p in paths if fingerprints(a,[p]) != fingerprints(b,[p])}',
        'return {p for p in paths if [v for v in a.artifacts if v.ref == p] != [v for v in b.artifacts if v.ref == p]}'),
    'a new item keeps the label its draft gave it (D53, cut 4)': (
        'names = {i.id:new_id(prefix(i.id)) for i in z.requirements if i.id not in known_ids()}', 'names = {}'),
    'the relations of a draft keep its labels (D53, cut 4)': (
        'requirements = [renamed(i,names) for i in z.requirements]', 'requirements = [renamed(i,{i.id:names.get(i.id,i.id)}) for i in z.requirements]'),
    'a new item takes the number of its prefix in the pack (D53, cut 4)': (
        'names = {i.id:new_id(prefix(i.id)) for i in z.requirements if i.id not in known_ids()}',
        'names = {i.id:new_id(prefix(p.targets[0].id) if p.targets else prefix(i.id)) for i in z.requirements if i.id not in known_ids()}'),
    'a known ID that no live item holds may be drafted again (D53, cut 4)': (
        'elif i.id in known_ids() and i.id not in read:', 'elif i.id in g and i.id not in read:'),
    'an import candidate may sit at any tier (D53, cut 7)': (
        'if tier(i.id) != u.tier or not set(i.derives_from) <= read',
        'if (not scan and tier(i.id) != u.tier) or not set(i.derives_from) <= read'),
    'an import reads a pack of no tier (D53, cut 7)': (
        'return pack(task,t,roots,', 'return pack(task,None if task == "import" else t,roots,'),
    "an import's change line names no tier (D53, cut 7)": (
        '    c = open_change(entry_tier=None if task == "handoff" else t)',
        '    c = open_change(entry_tier=None if task in ("handoff","import") else t)'),
    'a candidate waits for pending work of any origin at an earlier tier (D53, cut 7)': (
        'not any(y.origin == "import" and y.lifecycle == "pending"', 'not any(y.lifecycle == "pending"'),
    'a candidate waits for the candidates of its own tier (D53, cut 7)': (
        'rank[tier(y.id)] < rank[tier(x.id)]', 'rank[tier(y.id)] <= rank[tier(x.id)] and y is not x'),
    'a relation may name an item that stands in the slice alone (D53, cut 3)': (
        'read = ids_of(p.targets + p.common + p.near)', 'read = ids_of(p.targets + p.common + p.near + u.inputs.requirements)'),
    'a submission says itself which attempt it follows (D53, cut 10)': (
        's.change_id,s.follows = c.id,p.change_id if p else None',
        's.change_id,s.follows = c.id,p.change_id if p else s.follows'),
    'the write scope is held against the paths inside it (D53, cut 11)': (
        'if h and not inside(p,h.write_scope):', 'if h and inside(p,h.write_scope):'),
    'no path is held to a write scope (D53, cut 11)': (
        'if h and not inside(p,h.write_scope):', 'if False:'),
    'a hot-fix has a write scope too (D53, cut 11)': (
        'if h and not inside(p,h.write_scope):', 'if not h or not inside(p,h.write_scope):'),
    'a declaration may stand in a file the submission does not list (D53, cut 11)': (
        'if not v or v.role != "code" or not bound_path(d.artifact,g):',
        'if v and (v.role != "code" or not bound_path(d.artifact,g)):'),
    'a declaration may stand in a test file (D53, cut 11)': (
        'if not v or v.role != "code" or not bound_path(d.artifact,g):', 'if not v or not bound_path(d.artifact,g):'),
    'a declaration may stand outside the binding (D53, cut 11)': (
        'if not v or v.role != "code" or not bound_path(d.artifact,g):', 'if not v or v.role != "code":'),
    'any accepted work on the item answers a request for its code (D53, cut 11)': (
        '(k != "code" or changed(a,b) & (code_paths(a,t.id) | code_paths(b,t.id)))',
        '(k != "code" or code_paths(a,t.id) | code_paths(b,t.id))'),
    'a manifest edit asks for no build observations (D53, cut 11)': (
        'for p in changed(a,b))', 'for p in set())'),
    'an accepted manifest asks every later submission for build observations (D53, cut 11)': (
        'for p in changed(a,b))', 'for p in {v.ref for v in b.artifacts})'),
    'bound code listed again as it stands replaces its component\'s declarations (D53, cut 11)': (
        '             and v not in a.artifacts}', '             }'),
    'Codex 5, E2 taken back: a derivation is owed only by the revision that was asked': (
        '    chain = [x]\n'
        '    while editorial(chain[-1]):\n'
        '        chain.append(state(requirement_rev(x.id,chain[-1].base)))\n',
        '    chain = [x]\n'),
    'a request outlives its subject (D53, cut 9)': (
        'return x in active() and same(q.basis,context(x)) and (k,d) in owes(x,findings_about(x))',
        'return same(q.basis,context(x)) and (k,d) in owes(x,findings_about(x))'),
    'a request outlives a change of its inputs (D53, cut 9)': (
        'return x in active() and same(q.basis,context(x)) and (k,d) in owes(x,findings_about(x))',
        'return x in active() and (k,d) in owes(x,findings_about(x))'),
    'a request stays outstanding whatever its subject owes now (D53, cut 9)': (
        'return x in active() and same(q.basis,context(x)) and (k,d) in owes(x,findings_about(x))',
        'return x in active() and same(q.basis,context(x))'),
    'the pass asks for what the revision owed before it ran (D53, cut 9)': (
        '    for k,d in owes(x,fs,c):\n        need(c,x,k,d)\n',
        '    for k,d in owes(x,fs):\n        need(c,x,k,d)\n'),
    'Codex 5, E4 taken back: artifacts are sorted by path and hash': (
        '                      sorted(((a.ref,a.rev) for a in s.artifacts),key=lambda pair: pair[0])])\n',
        '                      sorted((a.ref,a.rev) for a in s.artifacts)])\n'),
    "Codex 5, E5 taken back: a failed runner's basis is not revisited": (
        '    out = reached | tests\n'
        '    for s in work().values():\n'
        '        if s.basis and ids_of(s.basis.requirements) & reached and any(\n'
        '                o.outcome == "fail" for o in s.runner_outcomes):\n'
        '            out.update(ids_of(s.basis.requirements))\n',
        '    out = reached | tests\n'),
    'Codex 5, E6 taken back: every redirect of a deferral brings its entry back': (
        '        redirects = set(d.redirect or []) if d else set()\n',
        '        redirects = {k for z in history("decisions") if z.action == "defer"\n'
        '                     and set(z.targets) & set(q.targets) for k in z.redirect}\n'),
    "the redirect of a deferral brings nothing back (D53, cut 14)": (
        '        redirects = set(d.redirect or []) if d else set()\n',
        '        redirects = set()\n'),
    "a deferred revision that inherits asks nothing (D53, cut 14)": (
        'None if cascade(x) and not fs and not deferral(x) else k',
        'None if cascade(x) and not fs else k'),
    "a deferral is no hold (D53, cut 14)": (
        '    if deferral(x):\n        reasons.append("deferred")',
        '    if False:\n        reasons.append("deferred")'),
    "a deferral approves (D53, cut 14)": (
        '            elif d.action == "accept":\n                x.approved_by = d.id',
        '            else:\n                x.approved_by = d.id'),
    "a report closes by itself (D53, cut 13)": (
        '    if q.type == "report": return True\n',
        '    if q.type == "report": return False\n'),
    "an unsubmitted change asks for no look (D53, cut 13)": (
        'if (unsubmitted() or any(f.detail == "record"',
        'if (any(f.detail == "record"'),
    "an invalid record asks an agent for a repair (D53, cut 15)": (
        'not any(u.type in ("requirement","record") for u in f.subjects)',
        'not any(u.type == "requirement" for u in f.subjects)'),
    "an invalid record asks for no look (D53, cut 15)": (
        'if (unsubmitted() or any(f.detail == "record" for f in structural(live_graph(),accepted()))\n            or any(',
        'if (unsubmitted()\n            or any('),
    "a superseded record is still held to the rules (D53, cut 15)": (
        '        if p.id not in replaced and (',
        '        if ('),
    "every report is one entry (D53, cut 13)": (
        'and (ts or (refs == e.refs and reasons == e.reasons))),None)',
        'and (ts or refs == e.refs)),None)'),
    'Codex 5, C1 taken back: any outstanding request may be named to a draft': (
        '    def addressed(u):\n'
        '        h = handoff_for(u.ref)\n'
        '        return ids_of(h.governing) <= ids_of(roots) if h else requirement_rev(u.ref,u.revision) in roots\n'
        '    require(all(addressed(u) for q in qs for u in q.subjects))\n'
        '    z = draft(task,t,roots,p,seed,paths,qs)\n',
        '    z = draft(task,t,roots,p,seed,paths,qs)\n'),
    'Codex 5, V1: init leaves no origin': (
        '    c.continues = [c.id]\n'
        '    commit(c)\n'
        '```',
        '    commit(c)\n'
        '```'),
    'Codex 5, V3: a continued line names the earlier line, not its origins': (
        '            out.update(p.continues)\n',
        '            out.add(p.id)\n'),
    'Codex 5, V4: an accepted submission runs no pass': (
        '    reconcile_pass(c,ids,False)\n',
        '    pass\n'),
    'Codex 5, V5: reconcile is recommended while an entry is open': (
        '        return "query attention"\n',
        '        return "reconcile"\n'),
    "Codex 5, V6: a review may come from the author's family": (
        '(r.family != a.family or set(config.families) <= {a.family})',
        '(True)'),
    'Codex 5, V7: a mode change revisits no pending revision': (
        '        ids.update(x.id for x in active() if x.lifecycle == "pending")\n',
        '        pass\n'),
    'Codex 5, V8: one batch may accept two revisions of an item': (
        '            or not unique([k.id for d in ds if d.action == "accept" and not on_contradiction(d) for k in d.targets])):',
        '            ):'),
    'Codex 5, V9: evidence is signed without the input revisions': (
        'sorted(s.input_revisions),',
        '[],'),
    'Codex 5, V10: a run is sound whatever inputs it names': (
        '        return r.inputs == digest and r.outcome in ("pass","fail")\n',
        '        return r.outcome in ("pass","fail")\n'),
    'Codex 5, V11: extraction is not compared with the declaration': (
        '    elif not missing and normalized(actual) != normalized(b.declared):',
        '    elif False:'),
    'Codex 5, V12: a decision record clears a confirmed failure': (
        '        if any(equivalent(i,ref(x)) for i in c.checks[0].inputs):\n',
        '        if applicable(s,g,a):\n'),
    'D58: a failed run counts whatever its submission changed': (
        '            failed += [(s,k) for k in seen if not touches(paths,s,k,g)]\n',
        '            failed += [(s,k) for k in seen]\n'),
    'D58: a failure outlives a change of its own item': (
        '        if any(equivalent(i,ref(x)) for i in c.checks[0].inputs):\n',
        '        if True:\n'),
    'D59: an answered repair ends a failure that nothing repaired': (
        '    return [k for p,k in failed]\n',
        '    return [k for p,k in failed if not fulfilled(x,"code",k)]\n'),
    'D58: a failure ends with any accepted change of code': (
        '            failed = [(p,k) for p,k in failed if not touches(paths,p,k,g)]\n',
        '            failed = [(p,k) for p,k in failed if not paths]\n'),
    'D58: a failure outlives a change of what was run': (
        '            failed = [(p,k) for p,k in failed if not touches(paths,p,k,g)]\n',
        '            failed = list(failed)\n'),
    'D58: a failed test rests on the paths it names alone': (
        '                or hit & basis({c.id for p in t.exercises for c in owners(p,g)},g))\n',
        '                )\n'),
    'D58: a failed test does not rest on its own file': (
        '    return bool(paths.intersection([t.artifact] + t.exercises)\n',
        '    return bool(paths.intersection(t.exercises)\n'),
    'D58: a runner failure outlives a change of the code under it': (
        '    return any(covers(r,[p]) and ids_of(owners(p,g)) & ids_of(s.basis.requirements)\n'
        '               for r in config.runners if r.id == k[2] for p in paths)\n',
        '    return False\n'),
    'Codex 5, V13: a store may hold a revision twice': (
        'require(unique(keys) and set(keys)',
        'require(set(keys)'),
    'Codex 5, V14: a digest repeats its cutoff line': (
        'int(c.id[4:]) > int(since_change_id[4:])',
        'int(c.id[4:]) >= int(since_change_id[4:])'),
    'Codex 5, V14: a digest lists direct promotions': (
        'for k in c.promoted if not direct(state(k))]',
        'for k in c.promoted]'),
}
# (line, changed line) -> why no case here can tell them apart
EXCUSED = {
    ('key(latest_review(state(roots[0]))) if task == "round" else None)',
     'key(latest_review(state(roots[-1]))) if task == "round" else None)'):
        "a round has one root",
    ('require(len(roots) == 1 and unresolved(latest_review(state(roots[0])),"dispute"))',
     'require(len(roots) == 1 and unresolved(latest_review(state(roots[-1])),"dispute"))'):
        "a round has one root",
}

# (function, node edit) -> why no case here can tell them apart
# (function, start of the edited line, label) -> why no case can tell the edit from the original
EXCUSED_NODES = {
    ("rests", "return closure(read,", "without `p.kind == 'term'`"):
        "only a term carries words, so `uses` finds none in another item",
    ("sources", "at = {k:n for n,c in enumerate(lines())", "only the rest of `enumerate(lines())`"):
        "the first line of a log is its init line, which promotes nothing",
    ("owes", "and x.id in (d.redirect or [])", "without `[]`"):
        "an I3 decision that redirects nowhere holds an empty list",
    ("lineage", "return (u is not None", "without `u.outcome == 'ok'`"):
        "a failed generation has no outputs, so no revision finds it",
    ("capture", "said = [use(k,p,w)", "without the filter `g[p].kind == 'term'`"):
        "only a term carries words, so `uses` finds none in another item",
}

# (line, changed line) -> what a case would need to tell them apart, and none here has
UNPINNED = {
}

# label -> (text of this harness above the mutations section, replacement): each must make a case fail
HARNESS = {
    "the reason why an item is not realized yet counts as structure (D60)": (
        '"aliases", "words", "unrealized_reason")}', '"aliases", "words")}'),
    "a human's rewording is promoted without a review (D60)": (
        'rs = [self.reply(self.edit(k), *r) for k, r in given.items()]', 'rs = []'),
    "the harness folds a word without normalizing it (D54)": (
        'return " ".join(unicodedata.normalize("NFC", unicodedata.normalize("NFD", s).casefold()).split())',
        'return " ".join(s.casefold().split())'),
    "the harness folds a word in form C before the case and not after (D54)": (
        'return " ".join(unicodedata.normalize("NFC", unicodedata.normalize("NFD", s).casefold()).split())',
        'return " ".join(unicodedata.normalize("NFC", s).casefold().split())'),
    "the harness reads a word that a combining mark continues (D54)": (
        'unicodedata.category(c)[:1] in ("L", "M", "N")', 'unicodedata.category(c)[:1] in ("L", "N")'),
    "the harness reads a word that an underscore continues (D54)": (
        'return c == "_" or unicodedata.category(c)', 'return unicodedata.category(c)'),
    "the harness takes a word of punctuation alone (D54)": (
        'or not all(any(c.isalnum() for c in w) for w in folded)):',
        'or "" in folded):'),
    "the harness lets a term carry no words (D54)": (
        'if ((i.kind == "term") != bool(i.words) or folded is None',
        'if ((i.kind != "term" and bool(i.words)) or folded is None'),
    "the harness reads a word inside a longer word (D54)": (
        '        if not _wordly(before) and not _wordly(after):\n',
        '        if True:\n'),
    "the harness counts a term's words as structure (D54)": (
        'if whole or f not in ("title", "text", "aliases", "words", "unrealized_reason")}',
        'if whole or f not in ("title", "text", "aliases", "unrealized_reason")}'),
    "the harness lets a capability stand above a term (D54)": (
        '"term": ([], set()),', '"term": ([], {"capability"}),'),
    "the harness lets a story stand above a bounded context (D54)": (
        '    "bounded_context": ([(1, None, _REQUIREMENT)], set()),',
        '    "bounded_context": ([(1, None, {"story"} | _REQUIREMENT)], set()),'),
    "the harness lets a story stand above an aggregate (D54)": (
        '    "aggregate": ([(1, 1, {"bounded_context"})], set()),',
        '    "aggregate": ([(1, 1, {"bounded_context"})], {"story"}),'),
    "the harness lets a story stand above an entity (D54)": (
        '    "entity": ([(1, 1, {"aggregate"})], set()),',
        '    "entity": ([(1, 1, {"aggregate"})], {"story"}),'),
    "the harness lets a story stand above an invariant (D54)": (
        '    "invariant": ([(1, 1, {"aggregate"})], _REQUIREMENT),',
        '    "invariant": ([(1, 1, {"aggregate"})], {"story"} | _REQUIREMENT),'),
    "the harness places a term in the domain tier (D54)": (
        '    "intent": "term capability trait constraint scenario",',
        '    "intent": "capability trait constraint scenario",'),
    "the helper imports at the intent tier whatever it drafts (D53, cut 7)": (
        '            tier = self.ns["tier"](items[0].id) if items else "intent"\n',
        '            tier = "intent"\n'),
    "the import helper keeps the earlier candidates from the next draft (D53, cut 7)": (
        'list(roots) + [made[k] for k in made], group,', 'list(roots), group,'),
    "the import helper drafts the later tiers first (D53, cut 7)": (
        '    for t in order:\n', '    for t in reversed(order):\n'),
    "the import helper leaves the labels of earlier candidates in place (D53, cut 7)": (
        'group = [ns["renamed"](i, names) for i in items if ns["tier"](i.id) == t]',
        'group = [i for i in items if ns["tier"](i.id) == t]'),
    "links leaves out test tags": (
        '            found = [link("test", t.artifact, n, k, sorted(ns["EARS_KINDS"]))\n'
        '                     for n, t in enumerate(a.tests) for k in sorted(tags(t, "ears"))]\n',
        "            found = []\n"),
    "links leaves out signature targets": (
        '            found += [link("signature", d.artifact, n, k, sorted(ns["REALIZABLE"]))\n'
        "                      for n, d in enumerate(a.declared) for k in d.realizes]\n", ""),
    "links leaves out assertions": (
        'return found + [z for z in a.links if z.source == "assertion"]', "return found"),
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
    "renamed keeps the label of the item": ('j.id = names.get(i.id, i.id)', 'j.id = i.id'),
    "renamed leaves the parents": ('for f in ("derives_from", "depends_on", "separates"):', 'for f in ("depends_on", "separates"):'),
    "renamed leaves the dependencies": ('for f in ("derives_from", "depends_on", "separates"):', 'for f in ("derives_from", "separates"):'),
    "renamed leaves what an item separates": ('for f in ("derives_from", "depends_on", "separates"):', 'for f in ("derives_from", "depends_on"):'),
    "renamed leaves the defaults an item departs from": (
        'j.departs_from = {names.get(k, k): v for k, v in i.departs_from.items()}', 'j.departs_from = dict(i.departs_from)'),
    "renamed writes into the draft": ('j = copy.deepcopy(i)\n            j.id = names', 'j = i\n            j.id = names'),
    "a generated revision has no base": (
        "base = current(i.id).revision if current(i.id) else None", "base = None"),
    "known takes a blank model": (
        "for v in (a.model, a.family)),", "for v in (a.family,)),"),
    "known takes a blank family": (
        "for v in (a.model, a.family)),", "for v in (a.model,)),"),
    "an omitted optional array is None": (
        'default = (dict if is_list == "{}" else list) if is_list and not (optional and field in absent) else None',
        'default = (dict if is_list == "{}" else list) if is_list and not optional else None'),
    "a map defaults to a list (D53)": (
        'default = (dict if is_list == "{}" else list) if is_list and not (optional and field in absent) else None',
        'default = list if is_list and not (optional and field in absent) else None'),
    "EARS takes any whitespace": (
        'spaced = any(c.isspace() and c != " " for c in v)', "spaced = False"),
    "record_ids keeps superseded records": (
        "if p.id not in superseded and set(p.about) & set(ids)]", "if set(p.about) & set(ids)]"),
    "the live graph keeps removed items": (
        "return {k: v for k, v in g.items() if not v.removed}", "return g"),
    "an EARS response may hold two sentences": (
        'field(m.group(2), r"\\.$|[.!?] ")', 'field(m.group(2), r"\\.$")'),
    "an EARS condition may hold two sentences": (
        'phrase_bad = r",|\\.$|[.!?] "', 'phrase_bad = r",|\\.$"'),
    "any kind may be a parent": (
        "odd = [k for k in kinds if k not in allowed]", "odd = []"),
    'every text parses as EARS': (
        'ears=lambda i: _ears(i.text),',
        'ears=lambda i: _ears(i.text) or ("unknown", False),'),
    "a component takes the layer of any container": (
        'return parents[0].container_layer if i.kind == "component" and len(parents) == 1 else None',
        'return parents[0].container_layer if i.kind == "component" and parents else None'),
    "an ID may carry any prefix": ('return bool(m) and m.group(1) in tiers', 'return bool(m)'),
    "an ID may have fewer than three digits": ('re.compile(r"([A-Z]+)-[0-9]{3,}")', 're.compile(r"([A-Z]+)-[0-9]+")'),
    "an ID is matched from its start only": (
        'm = _ITEM_ID.fullmatch(k) if isinstance(k, str) else None',
        'm = _ITEM_ID.match(k) if isinstance(k, str) else None'),
    "a kind may sit at any tier": ('if tiers[i.id.split("-")[0]] != KIND_TIER[i.kind]:', 'if False:'),
    "a relation may name an item twice": (
        'if not all(well_formed(k) for k in ks) or len(set(ks)) != len(ks):',
        'if not all(well_formed(k) for k in ks):'),
    "a relation may name what is no item ID": (
        'if not all(well_formed(k) for k in ks) or len(set(ks)) != len(ks):',
        'if len(set(ks)) != len(ks):'),
    "an untestable reason may be blank": (
        'not (i.kind in ears and i.untestable_reason.strip()):',
        'not (i.kind in ears):'),
    "an untestable reason may sit on any kind": (
        'not (i.kind in ears and i.untestable_reason.strip()):',
        'not (i.untestable_reason.strip()):'),
    "an intent constraint may be untyped": (
        'i.constraint_type not in ("limit", "default", "mandate"):',
        'i.constraint_type not in ("limit", "default", "mandate", None):'),
    "an intent constraint may be of any type": (
        'if i.kind == "constraint" and i.constraint_type not in',
        'if i.kind == "constraint" and i.constraint_type is None and 1 not in'),
    "a container may leave out its layer": (
        '        if i.kind == "container":\n'
        '            return f"{i.id}: a container names its container layer"\n',
        '        if False:\n'
        '            return f"{i.id}: a container names its container layer"\n'),
    "a container layer may be any word": (
        'elif i.container_layer not in LAYERS or i.kind not in ("container", "product_constraint"):',
        'elif i.kind not in ("container", "product_constraint"):'),
    "any kind may carry a container layer": (
        'elif i.container_layer not in LAYERS or i.kind not in ("container", "product_constraint"):',
        'elif i.container_layer not in LAYERS:'),
    "a product constraint may carry no layer": (
        'elif i.container_layer not in LAYERS or i.kind not in ("container", "product_constraint"):',
        'elif i.container_layer not in LAYERS or i.kind not in ("container",):'),
    "a trust boundary may separate nothing": ('if i.kind == "trust_boundary" and not i.separates:', 'if False:'),
    "any kind may own code": ('if (i.owns and i.kind != "component" or', 'if (False or'),
    "any kind may separate containers": ('i.separates and i.kind != "trust_boundary"', 'False'),
    "any kind may depend": ('or i.depends_on and not (i.kind == "component" or hosted or below)):', 'or False):'),
    "no story-map or UX item may depend (D55)": (
        'or i.depends_on and not (i.kind == "component" or hosted or below)):',
        'or i.depends_on and not (i.kind == "component" or hosted)):'),
    "no UX item may depend (D55)": ('below = KIND_TIER[i.kind] in ("usm", "ux")', 'below = KIND_TIER[i.kind] == "usm"'),
    "no story-map item may depend (D55)": ('below = KIND_TIER[i.kind] in ("usm", "ux")', 'below = KIND_TIER[i.kind] == "ux"'),
    "a domain item may depend (D55)": (
        'below = KIND_TIER[i.kind] in ("usm", "ux")', 'below = KIND_TIER[i.kind] in ("domain", "usm", "ux")'),
    "any container may depend": (
        'hosted = i.kind == "container" and i.container_layer == "infrastructure"',
        'hosted = i.kind == "container"'),
    "no container may depend": (
        'hosted = i.kind == "container" and i.container_layer == "infrastructure"',
        'hosted = False'),
    "a part of the parents may be missing": (
        'if (whole and n < least) or (most is not None and n > most):',
        'if most is not None and n > most:'),
    "a part of the parents may exceed its count": (
        'if (whole and n < least) or (most is not None and n > most):',
        'if whole and n < least:'),
    "a parent that is not live is a fault of the shape": (
        'if (whole and n < least) or (most is not None and n > most):',
        'if n < least or (most is not None and n > most):'),
    "a component may derive from its container alone (check 3, G43)": (
        '"component": ([(1, 1, {"container"}), (1, None, _BELOW)], set()),',
        '"component": ([(1, 1, {"container"}), (0, None, _BELOW)], set()),'),
    "an interaction derives from stories only (check 3, G44)": (
        '(1, None, {"story", "acceptance_criterion"})], set()),',
        '(1, None, {"story"})], set()),'),
    'every shape is valid (check 3, G56)': (
        'valid_shape=lambda i: shape_fault(i, {}, ns["TIERS"], ns["EARS_KINDS"]) is None,',
        'valid_shape=lambda i: True,'),
    "a revision may be current without a promotion": (
        's.lifecycle not in ("current", "superseded") or t in promoted, \\',
        'True, \\'),
    "pending revisions are held to no shape": (
        'fault = id in g and shape_fault(g[id], g, ns["TIERS"], ns["EARS_KINDS"])',
        'fault = None'),
    "the graph check is not run on a fixture": (
        'assert what in STANDING, f"fixture: the graph check finds',
        'assert True, f"fixture: the graph check finds'),
    "a further project of a case is not checked": (
        '    for other in e.others:\n'
        '        lawful(other)\n',
        ''),
    "accepted code may be written by hand": (
        'assert _freeze(e.folded[1]) == e.folded[2], "fixture: accepted code changes only by a submission"',
        'pass'),
    "accepted code is folded once and kept": (
        'assert _freeze(fold()) == e.folded[2], (',
        'assert True, ('),
    'an item ID has exactly three digits (Codex 4, G21)': (
        're.compile(r"([A-Z]+)-[0-9]{3,}")',
        're.compile(r"([A-Z]+)-[0-9]{3}")'),
    'an item ID takes any decimal digit (Codex 4, G21)': (
        're.compile(r"([A-Z]+)-[0-9]{3,}")',
        're.compile(r"([A-Z]+)-\\d{3,}")'),
    'only the first two relations are held to item IDs (Codex 4, G22)': (
        '    for field in RELATIONS:\n        ks = getattr(i, field)',
        '    for field in RELATIONS[:2]:\n        ks = getattr(i, field)'),
    'only parents are held to be distinct (Codex 4, G22)': (
        'or len(set(ks)) != len(ks):',
        'or (field == "derives_from" and len(set(ks)) != len(ks)):'),
    'an intent constraint is no mandate (Codex 4, G23)': (
        'not in ("limit", "default", "mandate")',
        'not in ("limit", "default")'),
    'a superseded revision needs no promotion (Codex 4, G24)': (
        'assert s.lifecycle not in ("current", "superseded") or t in promoted',
        'assert s.lifecycle not in ("current",) or t in promoted'),
    'only the first further project is checked (Codex 4, G24)': (
        '    for other in e.others:\n        lawful(other)',
        '    for other in e.others[:1]:\n        lawful(other)'),
    'the scanner does not know the fields of a change line (Codex 4, G25)': (
        'shapes = ("requirement_state", "change", "code_snapshot"',
        'shapes = ("requirement_state", "code_snapshot"'),
    'the scanner passes a deletion (Codex 4, G25)': (
        'targets = node.targets if isinstance(node, (ast.Assign, ast.Delete)) else [node.target]',
        "targets = node.targets if isinstance(node, ast.Assign) else [getattr(node, 'target', None)]"),
    'the scanner passes an assignment to a tuple (Codex 4, G25)': (
        '(target.elts if isinstance(target, ast.Tuple) else [target])]',
        '[target]]'),
    'the scanner knows three mutating calls (Codex 4, G25)': (
        'f.attr in _MUTATORS and field(f.value)',
        'f.attr in ("append", "clear", "update") and field(f.value)'),
    'an entry put twice is on its line twice (Codex 4, G26)': (
        'c.attention[:] = [v for v in c.attention if v.id != q.id] + [q]',
        'c.attention.append(q)'),
    '`entries` hands out the stored entries (Codex 4, G27)': (
        'entries=lambda: [copy.deepcopy(q) for q in rows().values()],',
        'entries=lambda: [q for q in rows().values()],'),
    'a submission subject has no change line (Codex 4, G28)': (
        '"submission": lambda: subject("submission", x.work_id, x.change_id),',
        '"submission": lambda: subject("submission", x.work_id, None),'),
    'a finding names every revision of its item (Codex 4, G29)': (
        'return ns["subject"]("requirement", x.id, x.revision) in f.subjects',
        'return any(u.ref == x.id for u in f.subjects)'),
    'a record is about its first item alone (Codex 4, G30)': (
        'self.ns["decision_record"](id, list(about), list(supersedes)',
        'self.ns["decision_record"](id, list(about[:1]), list(supersedes)'),
    '`promote` takes any earlier review of the revision (Codex 4, G31)': (
        'rs = [] if ns["latest_review"](x) else [self.reply(t)]',
        'rs = [] if any(r.target == t for r in ns["history"]("reviews")) else [self.reply(t)]'),
    '`promote` accepts an import by itself (Codex 4, G32)': (
        'ds = [self.decision("accept", [ns["ref"](x)])] if accept else []',
        'ds = [self.decision("accept", [ns["ref"](x)])] if accept or x.origin == "import" else []'),
    '`attend` hands on every graph finding (Codex 4, G33)': (
        'f for f in ns["structural"](ns["live_graph"](), ns["accepted"]()) if ns["names"](f, x)]',
        'f for f in ns["structural"](ns["live_graph"](), ns["accepted"]())]'),
    '`write` promotes in the order given (Codex 4, G34)': (
        'order = sorted(pool, key=lambda x: (x.id, -int(x.approved_by[4:])))',
        'order = list(pool)'),
    'every Rust file is bound (Codex 4, G35)': (
        'return p.endswith(".rs") and bool(ns["owners"](p, g))',
        'return p.endswith(".rs")'),
    'accepted code is read on the graph of today (Codex 4, G36)': (
        'return e.horizon.get(id(s), live_graph()), links',
        'return live_graph(), links'),
    'signatures compare with their spacing (Codex 4, G37)': (
        '(x.artifact, " ".join(x.sig.split()))',
        '(x.artifact, x.sig)'),
    'one hash may hold two contents (Codex 4, G38)': (
        'assert held == mine or not given, f',
        'assert True, f'),
    'extraction repeats the declaration (Codex 4, G39)': (
        'found += [ns["extracted_sig"](path, v.ref, sig) for path, sig in held(v)["signatures"]]',
        'found += [ns["extracted_sig"](d.path, v.ref, d.sig) for d in a.declared if d.artifact == v.ref]'),
    "the stub pass leaves its line without items (D53)": (
        'lambda c, ids, allow_promotion: self.seal(c)',
        'lambda c, ids, allow_promotion: None'),
    "a line keeps the states of before the helper's promotions (D53)": (
        '            pool.remove(x)\n        self.seal(c)\n',
        '            pool.remove(x)\n'),
    "a line keeps the state of before the helper's promotion (D53)": (
        '        ns["promote"](x, c)\n        self.seal(c)\n        return ns["ref"](x)',
        '        ns["promote"](x, c)\n        return ns["ref"](x)'),
    "a line keeps the states of before the helper attends (D53)": (
        '        ns["continue_work"](c, x, fs)\n        self.seal(c)\n',
        '        ns["continue_work"](c, x, fs)\n'),
    "a refused review is no fault of the fixture": (
        'assert all(any(r is v for v in c.reviews) for r in reviews), "fixture: I6 `valid_review` refuses a review"',
        'pass'),
    "a refused batch is no fault of the fixture": (
        '        assert len(self.refusals) == refused, "fixture: I9 `decide` refuses the batch"\n'
        '        return c',
        '        return c'),
    "a pass promotes what the canon does not approve": (
        '        assert ns["approved"](x), (f"fixture: I9 `approved` refuses {x.id} revision {x.revision}: "\n'
        '                                   f"{ns[\'holds\'](x) or \'no accept covers it\'}")\n',
        ''),
    "a human's items are promoted unapproved": (
        'x = next((x for x in order if ns["approved"](x)), None)',
        'x = order[0]'),
    "a submission may get any verdict": (
        '        assert verdict == expect, (f"fixture: I8 `check_submission` gives {verdict}, not {expect}: "\n'
        '                                   f"{[(f.check, f.detail) for f in self.log[-1].checks[-1].findings]}")\n',
        ''),
    "unanswered rounds are no fault of the fixture": (
        'assert not self.replies, "fixture: the pass asked for fewer rounds than the case scripts"',
        'pass'),
    "a refused operation leaves its change line": (
        'del self.log[lines:], self.records[records:], self.work[work:]',
        'del self.records[records:], self.work[work:]'),
    "a refused operation uses up a change ID": (
        'lines, self.counter, self.issued, records, work, states = saved',
        'lines, _, self.issued, records, work, states = saved'),
    "a failed require aborts nothing": ('                raise Abort("require failed")', '                pass'),
    "an inner evaluation shares the outer's findings": (
        '            self.stack.append([])\n'
        '            if fn.__name__',
        '            if fn.__name__'),
    "a result may hold a finding twice": (
        '                if f not in found:\n'
        '                    found.append(f)',
        '                found.append(f)'),
    "a finding names no revision": (
        '            if isinstance(x, View) or kind in ("requirement_state", "requirement_rev"):\n'
        '                return subject("requirement", x.id, x.revision)',
        '            if isinstance(x, View) or kind in ("requirement_state", "requirement_rev"):\n'
        '                return subject("requirement", x.id)'),
    "an artifact subject leaves out the hash": (
        'subject("artifact", f"{x.ref}#{x.rev or \'\'}")',
        'subject("artifact", x.ref)'),
    "a code reference is keyed without its target": (
        'subject("relation", f"{x.path}#{x.position}#{x.source}#{x.target or \'\'}")',
        'subject("relation", f"{x.path}#{x.position}#{x.source}")'),
    "a plan entry is keyed by its path alone": (
        'subject("plan_entry", f"{x.path}#{x.position}")',
        'subject("plan_entry", x.path)'),
    "an ID handed out is handed out again": ('n = 1 + max([e.issued.get(p, 0)] +', 'n = 1 + max([0] +'),
    "a new revision reuses a number": (
        'revision = 1 + max([r for (k, r) in e.store if k == i.id], default=0)',
        "revision = 1 + len([r for (k, r) in e.store if k == i.id and e.store[(k, r)][1].lifecycle != 'retired'])"),
    "a promotion leaves the human's file open": (
        'if lifecycle == "current" or (lifecycle == "retired" and x.origin == "human"',
        'if (lifecycle == "retired" and x.origin == "human"'),
    "a rejected edit stays in the human's file": (
        'if lifecycle == "current" or (lifecycle == "retired" and x.origin == "human"',
        'if lifecycle == "current" or (False and x.origin == "human"'),
    "an attention entry is read as first put": (
        '                latest[q.id] = q\n',
        '                latest.setdefault(q.id, q)\n'),
    "an attention entry is handed out, not a copy": (
        'entry=lambda id: copy.deepcopy(rows().get(id)),',
        'entry=lambda id: rows().get(id),'),
    "the reviewer's replies come last first": (
        'return e.replies.pop(0) if e.replies else "timeout"',
        'return e.replies.pop() if e.replies else "timeout"'),
    "a request is not sent": (
        'round_reply=round_reply, send=e.sent.append,',
        'round_reply=round_reply, send=lambda q: None,'),
    "the record of a promotion is about nothing": (
        'ns["decision_record"](new_id("ADR"), [x.id], [], x.approved_by, ref(x), True, text)',
        'ns["decision_record"](new_id("ADR"), [], [], x.approved_by, ref(x), True, text)'),
    "the record of a promotion names no decision": (
        'ns["decision_record"](new_id("ADR"), [x.id], [], x.approved_by, ref(x), True, text)',
        'ns["decision_record"](new_id("ADR"), [x.id], [], None, ref(x), True, text)'),
    "the record of a promotion justifies nothing": (
        'ns["decision_record"](new_id("ADR"), [x.id], [], x.approved_by, ref(x), True, text)',
        'ns["decision_record"](new_id("ADR"), [x.id], [], x.approved_by, None, True, text)'),
    "the record of a promotion carries no mark (R7)": (
        'ns["decision_record"](new_id("ADR"), [x.id], [], x.approved_by, ref(x), True, text)',
        'ns["decision_record"](new_id("ADR"), [x.id], [], x.approved_by, ref(x), None, text)'),
    "a tag that only starts like one counts (check 3, E36)": (
        'found = (re.fullmatch(rf"{k}:([A-Z]+-[0-9]{{3,}})", v) for v in t.tags)',
        'found = (re.match(rf"{k}:([A-Z]+-[0-9]{{3,}})", v) for v in t.tags)'),
    "every work ID is the first": (
        'return next(f"W-{n}" for n in range(1, len(used) + 2) if f"W-{n}" not in used)',
        'return "W-1"'),
    "a work ID counts the rows of the work history (check 3, G52)": (
        'return next(f"W-{n}" for n in range(1, len(used) + 2) if f"W-{n}" not in used)',
        'return f"W-{1 + len(e.work)}"'),
    "every ID is known": (
        'known_ids=lambda: {k for k, _ in e.store},',
        "known_ids=lambda: {k for k, _ in e.store} | {'INT-099', 'SYS-404'},"),
    "only live items are known (check 3, G51)": (
        'known_ids=lambda: {k for k, _ in e.store},',
        'known_ids=lambda: set(live_graph()),'),
    "a rejected submission changes the accepted code": (
        'done = [s for s in submissions() if s.verdict == "accept"]',
        'done = submissions()'),
    "a plan cites nothing": (
        'return re.findall(rf"(?<![A-Za-z0-9_-])(?:{ids})-[0-9]{{3,}}(?![A-Za-z0-9_-])", entry.text)',
        'return []'),
    "the closing check reads the first finding only (check 3, G35)": (
        'for f in ns["structural"](ns["live_graph"](), ns["accepted"]()):\n'
        '        what =',
        'for f in ns["structural"](ns["live_graph"](), ns["accepted"]())[:1]:\n'
        '        what ='),
    "a pending rewrite is held to no shape (check 3, G36)": (
        '        if s.lifecycle == "pending":\n'
        '            g = ns["live_graph"](s)',
        '        if s.lifecycle == "pending" and s.base is None:\n'
        '            g = ns["live_graph"](s)'),
    "a pending revision is checked as the live one (check 3, G37)": (
        'g = ns["live_graph"](s)\n'
        '            fault',
        'g = ns["live_graph"]()\n'
        '            fault'),
    "links keeps one EARS tag of a test (check 3, G45)": (
        'for n, t in enumerate(a.tests) for k in sorted(tags(t, "ears"))]',
        'for n, t in enumerate(a.tests) for k in sorted(tags(t, "ears"))[:1]]'),
    "links keeps one target of a declaration (check 3, G46)": (
        'for n, d in enumerate(a.declared) for k in d.realizes]',
        'for n, d in enumerate(a.declared) for k in d.realizes[:1]]'),
    "links keeps one stored assertion (check 3, G47)": (
        'return found + [z for z in a.links if z.source == "assertion"]',
        'return found + [z for z in a.links[:1] if z.source == "assertion"]'),
    'one file is taken in per pass (check 3, G49)': (
        'return dict(sorted(e.files.items()))',
        'return dict(sorted(e.files.items())[:1])'),
    'a text that says shall parses (check 3, G53)': (
        'ears=lambda i: _ears(i.text),',
        'ears=lambda i: _ears(i.text) or (("unknown", False) if "shall" in i.text.lower() else None),'),
    "an EARS response ends only at a full stop (check 3, G54)": (
        'field(m.group(2), r"\\.$|[.!?] ")',
        'field(m.group(2), r"\\.$|[.] ")'),
    "an EARS response ends only before a capital (check 3, G54)": (
        'field(m.group(2), r"\\.$|[.!?] ")',
        'field(m.group(2), r"\\.$|[.!?] +[A-Z]")'),
    "an EARS condition ends only at a full stop (check 3, G54)": (
        'phrase_bad = r",|\\.$|[.!?] "',
        'phrase_bad = r",|\\.$|[.] "'),
    "an EARS condition ends only before a capital (check 3, G54)": (
        'phrase_bad = r",|\\.$|[.!?] "',
        'phrase_bad = r",|\\.$|[.!?] +[A-Z]"'),
    "a declaration realizes a screen or an interface only (check 3, G57)": (
        'link("signature", d.artifact, n, k, sorted(ns["REALIZABLE"]))',
        'link("signature", d.artifact, n, k, ["interface", "screen"])'),
}

SWEPT = ("says", "shown", "scope", "run", "submission_findings", "matches", "check_submission", "proves", "criteria", "wrote", "kept", "guard", "editorial", "equivalent", "same", "children", "uses", "binders", "relatives", "inputs", "basis",
         "capture", "design", "slice", "context", "rests", "near", "pack_for", "review_pack", "latest_review",
         "generation_basis", "revision_basis", "generate", "admissible", "lineage", "in_force", "import_ready",
         "meant", "sources", "cascade", "rewording", "unrealized", "eligibility", "approved", "rulings", "unresolved", "promote", "replacing",
         "covers", "runners", "deferral", "changed", "impact",
         "supplements", "check_supplement", "asked", "fulfilled", "owes", "continue_work", "exposed", "walk",
         "unwritten", "pending_below", "realization", "raise_entry",
         "slice_current", "applicable", "linked", "reaches", "touches", "failures",
         "drafted", "statements", "stated", "made", "unread", "reading_pack", "valid_reading", "contradictions",
         "on_contradiction", "ruled_out", "oppose", "opposed", "entry_open", "valid", "decide", "status", "recommend_next")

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
            for flag in ("True", "False"):
                if body != f"{word} {flag}:":
                    yield name, n + 1, line, f"{indent}{word} {flag}:"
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
    fixed to one branch, a string replaced, and a statement, condition or return that spans lines."""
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
        elif isinstance(node, ast.Return) and node.value is not None and node.end_lineno > node.lineno:
            yield n, f"`return {ast.unparse(node.value)[:50]}` returning nothing", lambda c: ast.Return(None)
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


def node_sweep(source):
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


LIMIT = 30      # seconds one case may take on an edited text. The slowest takes about 5 on the text as written


def outcome(source):
    """How the cases meet an edited text: `invalid`, `survives`, `assertion`, `crash` or `timeout`.

    `assertion` means the first failing case failed one of its assertions or an engine `require`.
    `crash` means the first failing case raised anything else, and `timeout` that it ran past LIMIT.
    A later case may still fail an assertion, so `crash` counts the edits not shown to be pinned, and may
    overstate them."""
    try:
        _compiled(source)
    except SyntaxError:
        return "invalid"
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("an edit that never ends")))
    errors = [err for _, err in run(source, stop=True, limit=LIMIT) if err]
    return ("survives" if not errors else "assertion" if errors[0].startswith(("AssertionError", "Abort"))
            else "timeout" if errors[0].startswith("TimeoutError") else "crash")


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
    assert outcome(source) == "survives", "the text as written does not pass its own cases in a sweep"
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
    tally, left = {"assertion": 0, "crash": 0, "timeout": 0, "excused": 0}, []
    for name, n, label, changed in node_sweep(source):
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
          f"{tally['crash']} raise an error in their first failing case, {tally['timeout']} never end, "
          f"{tally['excused']} are excused, "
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
