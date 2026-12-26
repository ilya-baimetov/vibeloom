"""The executable specification, run on a project folder from an append-only log of inputs.

The engine is not built. Its specification (`vibeloom-implementation.md`) runs through the harness that runs its
cases. `Project` feeds it what people and tools say: human edits of the item files, decisions, reviews, drafts,
submissions. Every status, finding, request, verdict and attention entry comes from the specification's functions.

The log holds inputs alone. Two I5 primitives ask a model while an operation runs: `draft` and `round_reply`.
Live, they call the `oracle` and the answer is kept in the event. In a replay the kept answer is given again, so the
same log on the same canon always gives the same trace (`verify` runs the harness as it is and compares)."""
import contextlib, copy, datetime, hashlib, json, os, pathlib, re, sys

from canon import Canon, hold_reads

FILES = {"INT": "intent.md", "PRD": "prd.md", "USM": "usm.md", "DOM": "domain.md", "UX": "ux.md", "SYS": "system.md"}
CORE = ("kind", "derives_from", "aliases")
REQUIRED = {"container": ("container_layer",), "component": ("owns", "depends_on"), "term": ("words",),
            "constraint": ("constraint_type",), "trust_boundary": ("separates",)}
HEAD = re.compile(r"^## (\S+)(?: \u2014 (.*))?\s*$")


def pinned():
    """Start the process again with a fixed hash seed, unless it has one. The specification goes through sets in places (the
    findings of one graph check, for example), and their order in the trace would otherwise differ from run to run."""
    if os.environ.get("PYTHONHASHSEED") != "0":
        os.execve(sys.executable, [sys.executable] + sys.argv, os.environ | {"PYTHONHASHSEED": "0"})


class Refused(Exception):
    "The specification refused the operation. The project is as it was, and nothing was logged."


class Malformed(Exception):
    "A text that cannot be read as what it should be, with the reason in words."


# ---------------------------------------------------------------- item files (I4 "Item files")
def parse_sections(text, optional, where="the text"):
    "The item sections of a Markdown text, as plain dicts keyed by ID or label."
    import yaml
    out, lines, i = {}, text.split("\n"), 0
    while i < len(lines):
        m = HEAD.match(lines[i])
        i += 1
        if not m:
            continue
        id, title = m.group(1), m.group(2)
        if id in out:
            raise Malformed(f"{where}: {id} has two sections")
        while i < len(lines) and not lines[i].startswith("```"):
            if HEAD.match(lines[i]):
                raise Malformed(f"{where}: {id} has no yaml block")
            i += 1
        j = i + 1
        while j < len(lines) and not lines[j].startswith("```"):
            j += 1
        try:
            fields = yaml.safe_load("\n".join(lines[i + 1:j])) or {}
        except yaml.YAMLError as ex:
            raise Malformed(f"{where}: the yaml block of {id} cannot be read: {str(ex).splitlines()[0]}")
        if not isinstance(fields, dict):
            raise Malformed(f"{where}: the yaml block of {id} is no map")
        fields.pop("revision", None)                 # a pack shows it, an item file does not hold it
        i = j + 1
        while i < len(lines) and not lines[i].strip():
            i += 1
        body = []
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("## ", "# ", "```")):
            body.append(lines[i].strip())
            i += 1
        out[id] = check_fields({"id": id, "title": title, "text": " ".join(body), **fields}, optional, where)
    return out


def check_fields(d, optional, where):
    "The types of one section's fields, so that a wrong one is a decoding error and no crash of the engine."
    id, unknown = d["id"], set(d) - {"id", "title", "text"} - set(CORE) - set(optional)
    if unknown or not isinstance(d.get("kind"), str):
        raise Malformed(f"{where}: {id} has unknown keys {sorted(unknown)}" if unknown else f"{where}: {id} has no kind")
    for k in ("derives_from", "aliases", "provenance", "owns", "depends_on", "words", "separates"):
        v = d.get(k)
        if v is not None and not (isinstance(v, list) and all(isinstance(x, str) for x in v)):
            raise Malformed(f"{where}: `{k}` of {id} must be a list of strings")
    v = d.get("departs_from")
    if v is not None and not (isinstance(v, dict) and all(isinstance(x, str) for p in v.items() for x in p)):
        raise Malformed(f"{where}: `departs_from` of {id} must map item IDs to decision record IDs")
    for k in ("container_layer", "constraint_type", "untestable_reason", "unrealized_reason"):
        if d.get(k) is not None and not isinstance(d[k], str):
            raise Malformed(f"{where}: `{k}` of {id} must be a string")
    if d.get("removed") not in (None, True, False):
        raise Malformed(f"{where}: `removed` of {id} must be true or false")
    return norm(d, optional)


def norm(d, optional):
    "One spelling per item: defaults dropped, so that a file section and an engine item compare equal."
    keep = {"id": d["id"], "kind": d["kind"], "text": d.get("text") or "", "derives_from": list(d.get("derives_from") or [])}
    for k in ("title", "aliases") + tuple(optional):
        if d.get(k) not in (None, [], {}, False, ""):
            keep[k] = copy.deepcopy(d[k])
    return keep


def flow(v):
    if isinstance(v, (list, tuple)):
        return "[" + ", ".join(flow(x) for x in v) + "]"
    if isinstance(v, dict):
        return "{" + ", ".join(f"{k}: {flow(x)}" for k, x in v.items()) + "}"
    if isinstance(v, bool):
        return "true" if v else "false"
    v = str(v)
    plain = re.fullmatch(r"[A-Za-z_][A-Za-z0-9_./@-]*", v) and v.lower() not in ("true", "false", "null", "yes", "no", "on", "off")
    return v if plain else json.dumps(v, ensure_ascii=False)


def section(d, optional, revision=None):
    "One item as its I4 section: yaml keys in I3 field order, defaults omitted unless the kind requires them."
    head = f"## {d['id']}" + (f" \u2014 {d['title']}" if d.get("title") else "")
    needed = REQUIRED.get(d["kind"], ())
    body = [f"{k}: {flow(d.get(k, [] if k != 'container_layer' else ''))}" for k in CORE + tuple(optional)
            if k in ("kind", "derives_from") or k in d or k in needed]
    if revision is not None:
        body.append(f"revision: {revision}")
    return f"{head}\n\n```yaml\n" + "\n".join(body) + f"\n```\n\n{d['text']}\n"


def record_section(p):
    "One decision record as its I4 section."
    body = [f"about: {flow(p.about)}"] + ([f"supersedes: {flow(p.supersedes)}"] if p.supersedes else [])
    if p.decision_id:
        body.append(f"decision_id: {p.decision_id}")
    if p.justifies:
        body.append(f"justifies: {p.justifies.id}@{p.justifies.revision}")
    if p.automatic:
        body.append("automatic: true")
    return f"## {p.id}\n\n```yaml\n" + "\n".join(body) + f"\n```\n\n{p.text}\n"


# ---------------------------------------------------------------- the project
class Project:
    def __init__(self, root, oracle=None, strict=False):
        if os.environ.get("PYTHONHASHSEED") != "0":
            raise SystemExit("the driver runs with PYTHONHASHSEED=0 (`engine.pinned`)")
        self.root = pathlib.Path(root)
        self.dir = self.root / ".run"
        self.cfg = json.loads((self.dir / "config.json").read_text(encoding="utf-8"))
        trial = self.dir / "implementation.md"      # a text on trial, for experiments: it takes the place of the commit's
        self.trial = trial.read_text(encoding="utf-8") if trial.exists() else None
        self.canon = Canon(self.cfg["canon"], self.cfg["harness"], self.trial)
        self.oracle, self.strict = oracle, strict
        self.events = [json.loads(l) for l in (self.dir / "events.jsonl").read_text(encoding="utf-8").splitlines() if l]
        self.replay()

    @staticmethod
    def init(root, config, seed_text, seed_paths=(), trial=None):
        """Start a project. `config`: canon, harness, mode, max_rounds, families, runners [[id, family, scope]],
        roles and the build order the loop reads."""
        d = pathlib.Path(root) / ".run"
        if (d / "events.jsonl").exists():
            raise SystemExit(f"{root} is a project already")
        d.mkdir(parents=True, exist_ok=True)
        (d / "config.json").write_text(json.dumps(config | {"seed": seed_text, "seed_paths": list(seed_paths)},
                                                  indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        if trial:
            (d / "implementation.md").write_text(trial, encoding="utf-8")
        (d / "events.jsonl").write_text("", encoding="utf-8")
        return Project(root)

    def replay(self):
        "A fresh engine, initialized (I5 `init`) and brought to the end of the log."
        self.fx = fx = self.canon.harness(self.strict)
        self.e = e = fx.Engine(self.canon.implementation)
        self.ns = ns = e.ns
        c = self.cfg
        ns["config"] = type(ns["config"])("0.4.0", mode=c.get("mode", "pm"), max_rounds=c.get("max_rounds", 3),
                                          families=list(c.get("families", [])),
                                          runners=[ns["runner"](*r) for r in c.get("runners", [["unit", "tests", "workspace"]])])
        spec = [f for f, _ in ns["item"]._spec]
        self.optional = tuple(f for f in spec if f not in ("id", "title", "text") + CORE)
        self.spec = spec
        self.live, self.event, self.notes = False, None, []
        ns["draft"], ns["round_reply"] = self.draft, self.round_reply
        fx.use_pass(e)                      # the real I9 pass, in place of the harness's stub
        self.still = contextlib.nullcontext
        if not self.strict:
            self.still = hold_reads(e, ns)
            hold_reads(e, ns["reconcile_pass"].__globals__)     # `use_pass` runs the pass in a namespace of its own
        ns["init"](ns["config"], ns["seed"](c.get("seed", ""), list(c.get("seed_paths", []))))
        self.spans = [(0, 1)]               # the change lines each event wrote: spans[n + 1] for event n
        for n, ev in enumerate(self.events):
            self.step(ev, n)

    # ------------------------------------------------------------ taking an event in
    def do(self, ev):
        "Apply one new event and log it with the answers the models gave while it ran."
        ev = {"t": ev["t"], "at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")} | ev
        self.live = True
        try:
            out = self.step(ev, len(self.events))
        except BaseException as ex:         # the engine may hold half an operation: rebuild it from the log
            self.live = False
            self.replay()
            if isinstance(ex, self.fx.Abort) or type(ex).__name__ == "Abort":
                raise Refused(str(ex)) from ex
            raise
        self.live = False
        self.events.append(ev)
        with (self.dir / "events.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps(ev, ensure_ascii=False) + "\n")
        self.write_files()
        return out

    def step(self, ev, n):
        self.event, self.given = ev, {"drafts": 0, "rounds": 0}
        before = len(self.e.log)
        out = {"pass": self.take_pass, "generate": self.take_generate, "submit": self.take_submission,
               "supplement": self.take_supplement, "note": lambda ev, n: None}[ev["t"]](ev, n)
        self.spans.append((before, len(self.e.log)))
        return out

    def answer(self, kind, ask):
        "The next answer of a model: the kept one in a replay, else a new one, which the event keeps."
        kept, n = self.event.setdefault(kind, []), self.given[kind]
        self.given[kind] += 1
        if n < len(kept):
            return kept[n]
        if not self.live:
            raise SystemExit(f"the log lacks an answer the specification asks for ({kind} {n}): another canon or harness?")
        if self.oracle is None:
            raise Refused(f"the specification asks a model ({kind}), and none is connected")
        kept.append(ask())
        return kept[n]

    # -- the two I5 primitives that ask a model
    def draft(self, task, tier, roots, p, seed, paths, requests):
        self.e.packs.append(p)
        d = self.answer("drafts", lambda: self.oracle.draft(self, task, tier, roots, p, seed, paths, requests))
        ns = self.ns
        return ns["draft_result"](d["ok"], d["model"], d["family"], [self.item(i) for i in d.get("items", [])], {},
                                  d.get("reason"), None, d.get("goal"), d.get("reasons"), d.get("invariants"))

    def round_reply(self, x, b):
        d = self.answer("rounds", lambda: self.oracle.round(self, x, b))
        return self.review_of(x, d) if d["kind"] == "review" else d["kind"]      # "alternative" or "timeout"

    # -- the event types
    def take_pass(self, ev, n):
        e, ns = self.e, self.ns
        for id, d in ev.get("edits", {}).items():
            e.files[id] = None if d is None else self.item(d)
        for r in ev.get("records", []):
            e.record(r["id"], r["about"], r["text"], r.get("supersedes", ()), decision_id=r.get("decision_id"))
        replies = [(self.review_of(self.state(r["target"]), r), list(r.get("answers", []))) for r in ev.get("reviews", [])]
        decisions = [ns["decision"](None, d.get("by", "human"), d["action"], [self.decided(t) for t in d.get("targets", [])],
                                    d.get("entry"), list(d.get("redirect", [])), d.get("reason", "as written"))
                     for d in ev.get("decisions", [])]
        reports = [ns["problem_report"](r["reason"], list(r.get("refs", []))) for r in ev.get("reports", [])]
        refused = len(e.refusals)
        ns["reconcile"](set(), ev.get("tier"), ev.get("mode"), replies, reports, decisions)
        c = e.log[-1]
        lost = [r.target.id for r, _ in replies if not any(r is v for v in c.reviews)]
        if lost:
            self.note(n, f"the specification refused the reviews of {' '.join(lost)}")
        if len(e.refusals) > refused:
            self.note(n, "the specification refused the decision batch")
        return {"line": c.id, "refused_reviews": lost, "refused_decisions": len(e.refusals) > refused,
                "promoted": [self.name(t) for t in c.promoted]}

    def take_generate(self, ev, n):
        ns = self.ns
        roots = [ns["ref"](self.state(t)) for t in ev["roots"]]
        u = ns["generate"](ev["task"], ev["tier"], roots, answer_ids=list(ev.get("answers", [])), paths=list(ev.get("paths", [])))
        ok = u.outcome == "ok"
        h = self.e.work[-1] if ev["task"] == "handoff" and ok else None
        self.note(n, f"{ev['task']} {ev['tier']} from {' '.join(ev['roots']) or 'the seed'}: " + (
            f"{u.outcome} ({u.reason})" if not ok else f"handoff {h.work_id}, scope {h.write_scope}" if h else
            f"wrote {' '.join(map(self.name, u.outputs)) or 'nothing'}"))
        return {"ok": ok, "reason": u.reason, "outputs": [self.name(t) for t in u.outputs], "work": h.work_id if h else None}

    def submission(self, ev):
        """A developer's submission (I3) from what their tools report about the code as it stands: the hash of every
        file, the tests with their tags and the paths they exercise, the extracted signatures and assertions, the test
        results, the runner outcomes and the build evidence. Added here, as the harness adds it for its own cases:
        one artifact row per changed or relied-on path, the item revisions the work was done against and the
        runner's input digest."""
        ns, e, sc = self.ns, self.e, ev["scan"]
        a, g = ns["accepted"](), ns["live_graph"]()
        have = {v.ref: v for v in a.artifacts}

        def role(p):
            return "test" if "/tests/" in p else "plan" if p.endswith(".md") else "code"
        files = {p: h for p, h in sc["files"].items() if p not in have or have[p].rev != h}
        files.update({p: None for p in have if p not in sc["files"]})
        suite = [ns["test"](id, p, list(code), list(tags)) for p, ts in sc["tests"].items() for id, code, tags in ts]
        relied = {p for t in suite for p in [t.artifact] + t.exercises} - set(files)
        rows = [ns["artifact"](p, h, role(p), *(ev["tester"] if role(p) == "test" else ev["planner"] if role(p) == "plan"
                                                else ev["by"])) for p, h in sorted(files.items())]
        rows += [v for v in a.artifacts if v.ref in relied]
        declared = (None if ev.get("declared") is None else
                    [ns["sig"](d["path"], d["artifact"], d["sig"], list(d["realizes"])) for d in ev["declared"]])
        for p, h in sc["files"].items():               # what these bytes hold
            x = sc["extracted"].get(p)
            if x or p in sc.get("plans", {}):
                sigs = (x or {}).get("signatures", [])
                e.content[(p, h)] = {"signatures": None if sigs is None else sorted(tuple(r) for r in sigs),
                                     "assertions": [tuple(r) for r in x["assertions"]] if x else [],
                                     "plan": sc.get("plans", {}).get(p)}
        h = ns["handoff_for"](ev["under"]) if ev.get("under") else None
        if ev.get("under") and h is None:
            raise Refused(f"no handoff has the work ID {ev['under']}")
        s = ns["submission"]("0.4.0", h.work_id if h else ev.get("work") or ns["fresh_work_id"](), h is None,
                             None, list(ev.get("answers", [])), [], rows, declared, suite)
        b = ns["overlay"](a, s)
        cited = {k for entry in ns["plan"](b) for k in ns["citations"](entry)} if ns["plan_changed"](s, a) else set()
        s.input_revisions = h.slice.items if h else ns["slice"](ns["impact"](s, a, b, g) | cited, g, a).items
        digest, scoped, results = ns["inputs_digest"](s), ns["runners"](s), sc.get("results")
        if results is not None:
            word = {"ok": "pass", "FAILED": "fail", "ignored": "skipped"}
            of = {t.id: self.runner_of(t.artifact, scoped) for t in suite}
            s.runs = [ns["run_outcome"](t.id, word[results[t.id]], of[t.id], digest) for t in suite if t.id in results]
            for r in scoped:
                if r.family == "tests":
                    fail = any(o.runner == r.id and o.outcome == "fail" for o in s.runs)
                    s.runner_outcomes.append(ns["runner_outcome"](r.id, "fail" if fail else "pass", digest))
                elif r.id in sc.get("runners", {}):
                    s.runner_outcomes.append(ns["runner_outcome"](r.id, sc["runners"][r.id], digest))
        s.ci_evidence = sc.get("ci_evidence")
        return s, len(files)

    @staticmethod
    def runner_of(path, scoped):
        "The test runner whose scope covers a test file most closely."
        mine = [r for r in scoped if r.family == "tests" and (r.scope == "workspace" or path.startswith(r.scope.rstrip("/") + "/"))]
        return max(mine, key=lambda r: 0 if r.scope == "workspace" else len(r.scope)).id if mine else None

    def judge(self, ev):
        "What the specification would say of a submission. Nothing is recorded: I7 `submission_findings` alone runs."
        s, _ = self.submission(ev)
        found, _ = self.ns["submission_findings"](s)
        s.verdict = ("reject" if any(f.disposition == "block" for f in found.findings) else None if found.findings else "accept")
        return s, found.findings

    def answers_for(self, ev):
        "The open requests a submission fulfils, by the specification's own `matches`."
        ns = self.ns
        s, _ = self.judge(ev)
        if s.verdict != "accept":
            return []
        out = []
        for q in ns["outstanding"]():
            if q.kind in ("code", "evidence", "repair"):
                try:
                    if ns["matches"](q, s):
                        out.append(q.id)
                except Exception:           # `matches` reads what only an evaluated submission has
                    pass
        return out

    def take_submission(self, ev, n):
        s, changed = self.submission(ev)
        verdict = self.ns["check_submission"](s)
        return self.judged(s, verdict, n, f"{changed} changed path(s), {len(s.tests)} test(s)")

    def judged(self, s, verdict, n, what):
        line = next(c for c in self.e.log if c.id == s.change_id)
        found = sorted({f"{f.check}:{f.disposition}:{self.plain(f.detail)}" + (f" {f.subjects[-1].ref}" if f.subjects else "")
                        for f in line.checks[0].findings})
        self.note(n, f"submission {s.work_id} ({'hot-fix' if s.hotfix else 'under a handoff'}, {what}): "
                     f"{verdict or 'awaits evidence'}" + (f"; {'; '.join(found)}" if found else ""))
        return {"work": s.work_id, "verdict": verdict, "findings": found, "line": s.change_id}

    def take_supplement(self, ev, n):
        "Observations for the latest attempt under a work ID while it awaits evidence (I8 `check_supplement`)."
        ns = self.ns
        p = (ns["attempts"](ev["work"]) or [None])[-1]
        if p is None:
            raise Refused(f"no attempt has the work ID {ev['work']}")
        digest = ns["inputs_digest"](p)
        runs = ev.get("runs")
        verdict = ns["check_supplement"](ns["supplement"](
            ev["work"], list(ev.get("answers") or [q.id for q in ns["outstanding"]() if q.kind == "evidence"
                                                   and q.subjects[0].ref == ev["work"]]),
            None if runs is None else [ns["run_outcome"](t, o, r, digest) for t, o, r in runs],
            [ns["runner_outcome"](r, o, digest) for r, o in ev.get("runner_outcomes", [])],
            ev.get("ci_evidence"), [ns["artifact"](*v) for v in ev.get("authors", [])]))
        return self.judged(self.e.work[-1], verdict, n, "a supplement")

    # ------------------------------------------------------------ helpers
    def note(self, n, text):
        self.notes.append(f"event {n}: {text}")

    @staticmethod
    def name(t):
        return f"{t.id}@{t.revision}"

    @staticmethod
    def plain(d):
        "A finding's detail in words, with sets in a fixed order."
        if isinstance(d, tuple) and len(d) == 2 and isinstance(d[1], (set, frozenset)):
            return f"{d[0]} {' or '.join(sorted(d[1]))}"
        return " ".join(str(x) for x in d) if isinstance(d, tuple) else str(d)

    def item(self, d):
        kw = {k: copy.deepcopy(d[k]) for k in self.optional if k in d}
        return self.ns["item"](d["id"], list(d.get("aliases", [])), d["kind"], d.get("title"), d["text"],
                               list(d["derives_from"]), **kw)

    def as_dict(self, i):
        return norm({f: getattr(i, f) for f in self.spec}, self.optional)

    def item_of(self, t):
        return self.e.store[(t.id, t.revision)][0]

    def state(self, target):
        "A revision named ID@REV, or for a bare ID its newest pending revision, else its current one."
        ns = self.ns
        if "@" in target:
            id, rev = target.split("@")
            x = ns["lookup"](ns["item_rev"](id, int(rev)))
        else:
            pend = ns["pending"](target)
            x = pend[-1] if pend else ns["current"](target)
        if x is None:
            raise Refused(f"no revision {target} is known")
        return x

    def decided(self, t):
        "What a decision names: ID@REV that revision, a bare ID the human's own open edit of the item (I9 `valid`)."
        return self.ns["ref"](self.state(t)) if "@" in t else t

    def review_of(self, x, r):
        ns = self.ns
        same = r.get("same_meaning") if x.base is not None else None
        return ns["review"](ns["ref"](x), ns["context"](x), r["model"], r["family"], r["agrees"], same, r.get("note"), r.get("gap"))

    def read_code_file(self, path):
        "An accepted file as it stands in the project folder."
        f = self.root / path
        return f.read_text(encoding="utf-8") if f.is_file() else "(the file is missing)"

    # ------------------------------------------------------------ files
    def files_view(self):
        "What the item files hold (I4): the current items, with the human's open edits over them."
        ns, view = self.ns, {}
        for k, i in ns["live_graph"]().items():
            view[k] = self.as_dict(self.item_of(ns["current"](k)))
        for k, i in self.e.files.items():
            if i is None:
                view.pop(k, None)
            else:
                view[k] = self.as_dict(i)
        return view

    def write_files(self):
        spec, view = self.root / "spec", self.files_view()
        spec.mkdir(parents=True, exist_ok=True)
        for prefix, name in FILES.items():
            mine = [section(d, self.optional) for k, d in sorted(view.items()) if k.split("-")[0] == prefix]
            if mine or (spec / name).exists():
                (spec / name).write_text("\n".join(mine), encoding="utf-8")
        if self.e.records:
            (spec / "decisions.md").write_text("\n".join(record_section(p) for p in self.e.records), encoding="utf-8")

    def read_edits(self):
        "The human's edits: what the item files say against what the engine holds. An absent section is a removal."
        on_disk = {}
        for prefix, name in FILES.items():
            path = self.root / "spec" / name
            if path.exists():
                got = parse_sections(path.read_text(encoding="utf-8"), self.optional, name)
                wrong = [k for k in got if k.split("-")[0] != prefix]
                if wrong:
                    raise Malformed(f"{name}: {' '.join(wrong)} belongs in another tier file")
                on_disk.update(got)
        held = self.files_view()
        return {k: d for k, d in on_disk.items() if held.get(k) != d} | {k: None for k in held if k not in on_disk}

    # ------------------------------------------------------------ what the specification says now
    def board(self):
        ns, rows = self.ns, []
        for (id, rev), (item, x) in sorted(self.e.store.items()):
            if x.lifecycle not in ("current", "pending"):
                continue
            fs = ns["findings_about"](x)
            rows.append({"id": id, "rev": rev, "kind": item.kind, "tier": ns["tier"](id), "lifecycle": x.lifecycle,
                         "status": ns["status"](x, fs), "origin": x.origin, "approved_by": x.approved_by,
                         "removed": bool(item.removed),
                         "findings": sorted({f"{f.check}:{f.disposition}:{self.plain(f.detail)}" for f in fs})})
        requests = [{"id": q.id, "kind": q.kind, "subjects": [f"{s.ref}@{s.revision}" if s.type == "item" else s.ref for s in q.subjects],
                     "detail": self.detail(q.detail)} for q in ns["outstanding"]()]
        work = [{"work": w.work_id, "record": w._name} | (
                {"write_scope": w.write_scope, "criteria": list(w.criteria), "governing": [self.name(t) for t in w.governing]}
                if w._name == "handoff" else {"hotfix": w.hotfix, "verdict": w.verdict or "awaits evidence"}) for w in self.e.work]
        code = ns["accepted"]()
        return {"events": len(self.events), "lines": len(self.e.log), "items": rows, "requests": requests,
                "entries": self.open_entries(), "work": work,
                "code": {"artifacts": sorted(f"{v.ref}@{v.rev}" for v in code.artifacts), "tests": sorted(t.id for t in code.tests),
                         "declared": sorted(d.path for d in code.declared)},
                "records": [p.id for p in self.e.records], "notes": self.notes}

    def detail(self, d):
        if getattr(d, "_name", None) == "finding":
            return f"{d.check}:{self.plain(d.detail)}"
        if isinstance(d, list):
            return "; ".join(self.detail(x) for x in d)
        return self.plain(d)

    def open_entries(self):
        ns = self.ns
        return [{"id": q.id, "type": q.type, "targets": [self.name(t) for t in q.targets], "refs": list(q.refs),
                 "reasons": list(q.reasons), "options": list(q.options)} for q in ns["entries"]() if ns["entry_open"](q)]

    def trace_hash(self):
        "One hash over the whole trace: every change line, item revision, record and piece of work."
        fz = self.fx._freeze
        body = [fz(c) for c in self.e.log] + sorted((k, fz(i), fz(s)) for k, (i, s) in self.e.store.items())
        body += [fz(p) for p in self.e.records] + [fz(w) for w in self.e.work]
        return hashlib.sha256(repr(body).encode()).hexdigest()


def verify(root):
    "Replay the log twice, on the harness as it is and on the faster one, and compare the traces."
    a, b = Project(root, strict=True), Project(root)
    return a.trace_hash() == b.trace_hash(), a.trace_hash(), len(a.events)
