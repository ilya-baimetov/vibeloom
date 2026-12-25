"""The canon at one commit: its three files, its harness, and the `# Method` text of a pack.

The run pins a commit. The files are read from git, so the text a run used can always be read again."""
import collections, contextlib, functools, importlib.util, pathlib, re, subprocess, unicodedata

HERE = pathlib.Path(__file__).resolve().parent
TIER_NAME = {"intent": "Intent", "prd": "Product", "usm": "Story map", "domain": "Domain", "ux": "UX",
             "system": "System design"}
ITEM_TASKS = ("derive", "agent", "upward", "repair", "round", "import")


class Canon:
    def __init__(self, commit, harness, trial=None):
        self.commit, self.harness_path = commit, harness
        self.codae = self.show("v04/cod\u00e6.md")
        self.methodology = self.show("v04/vibeloom-methodology.md")
        self.implementation = trial or self.show("v04/vibeloom-implementation.md")

    def show(self, path):
        cached = HERE / ".canon" / self.commit / pathlib.Path(path).name
        if not cached.exists():
            out = subprocess.run(["git", "show", f"{self.commit}:{path}"], cwd=HERE, capture_output=True)
            if out.returncode:
                raise SystemExit(f"the canon commit {self.commit} has no {path}: {out.stderr.decode().strip()}")
            cached.parent.mkdir(parents=True, exist_ok=True)
            cached.write_bytes(out.stdout)
        return cached.read_text(encoding="utf-8")

    def harness(self, strict=False):
        "The harness as a module. Without `strict` two of its read paths are made faster (`quicken`)."
        self.show(self.harness_path)
        path = HERE / ".canon" / self.commit / pathlib.Path(self.harness_path).name
        spec = importlib.util.spec_from_file_location("fx", path)
        fx = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(fx)
        return fx if strict else quicken(fx)

    # ------------------------------------------------------------ parts of the canon, by name
    def section(self, text, head):
        "The body of a `## ` section."
        m = re.search(rf"^## {re.escape(head)}[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
        if not m:
            raise SystemExit(f"the canon has no section {head}")
        return m.group(1).strip()

    def paragraph(self, text, bold, optional=False):
        "The paragraph that opens with a bold name."
        m = re.search(rf"^\*\*{re.escape(bold)}\.?\*\*.*$", text, re.M)
        if not m and not optional:
            raise SystemExit(f"the canon has no paragraph {bold}")
        return m.group(0).strip() if m else ""

    @staticmethod
    def tables(text):
        "Every Markdown table of a text: (header cells, rows), a row being (cells, line)."
        out, lines, i = [], text.split("\n"), 0
        while i < len(lines):
            if lines[i].startswith("|") and i + 1 < len(lines) and re.match(r"^\|[-| :]+\|$", lines[i + 1]):
                head, rows, j = lines[i], [], i + 2
                while j < len(lines) and lines[j].startswith("|"):
                    rows.append(([c.strip() for c in lines[j].strip().strip("|").split("|")], lines[j]))
                    j += 1
                out.append(([c.strip() for c in head.strip().strip("|").split("|")], head + "\n" + lines[i + 1], rows))
                i = j
            else:
                i += 1
        return out

    def table(self, text, first, keep=None):
        "The rows that `keep` takes, from every table whose header opens with `first`, under one header."
        found = [(head, line) for cells, head, rows in self.tables(text) if cells[0] == first
                 for r, line in rows if keep is None or keep(r)]
        if not found:
            raise SystemExit(f"the canon has no table {first} with the rows asked for")
        return "\n".join([found[0][0]] + [line for _, line in found])

    def shape(self, name):
        "One record shape of I3, as written."
        for block in re.findall(r"```text\n(.*?)```", self.section(self.implementation, "I3"), re.S):
            m = re.search(rf"(?<!\w){name}\(", block)
            if m:
                depth, j = 1, m.end()
                while depth:
                    depth += {"(": 1, ")": -1}.get(block[j], 0)
                    j += 1
                return block[m.start():j]
        raise SystemExit(f"I3 has no shape {name}")

    def pseudo(self, name):
        "One function of the pseudo-code, as written."
        m = re.search(rf"^def {name}\(.*?(?=^\S|\Z)", "\n".join(
            re.findall(r"```pseudo\n(.*?)```", self.implementation, re.S)), re.S | re.M)
        return m.group(0).rstrip()

    def definitions(self):
        "The concepts codæ §2 and M2 define: name to (order, line). A later row refines an earlier one."
        out = {}
        for text in (self.section(self.codae, "\u00a72"), self.section(self.methodology, "M2")):
            for cells, _, rows in self.tables(text):
                if len(cells) == 2 and cells[0] in ("Term", "Concept", "Lifecycle state", "Revision origin", "Operation"):
                    for r, line in rows:
                        out.setdefault(r[0], []).append(line)
        return out

    def defined_in(self, text):
        "The definitions a text needs, transitively: each concept whose name the text or a definition uses."
        defs = self.definitions()
        use = {k: re.compile(rf"(?i)(?<!\w){re.escape(k)}(?:s|es)?(?!\w)") for k in defs}
        found, todo = set(), [text]
        while todo:
            t = todo.pop()
            for k in defs:
                if k not in found and use[k].search(t):
                    found.add(k)
                    todo.extend(defs[k])
        return "| Term | Definition |\n|---|---|\n" + "\n".join(line for k in defs if k in found for line in defs[k])

    @functools.lru_cache(maxsize=None)
    def method_text(self, task, tier, runners=()):
        """`# Method` by the I6 table "Method text", in source order: codæ, the methodology, the
        implementation. The definitions are the transitive ones of what the text uses."""
        m3, m4 = self.section(self.methodology, "M3"), self.section(self.methodology, "M4")
        i3 = self.section(self.implementation, "I3")
        i4, principles = self.section(self.implementation, "I4"), self.table(self.section(self.codae, "\u00a73"), "Principle")
        def fields(*names):
            return self.table(i3, "Fields", lambda r: r[0].strip("`") in names)
        head = f"This text states what VibeLoom requires of the task `{task}`" + (
            f" at the tier `{tier}`." if task != "handoff" else ".")
        body = []
        if task == "handoff":
            body += ["## Delegation (M7)", self.section(self.methodology, "M7"),
                     "## The rule `verified` and its checks (M4)",
                     self.table(m4, "Rule", lambda r: r[0] == "`verified`"),
                     self.table(m4, "Check", lambda r: r[0] in ("`coverage`", "`run`", "`signatures`", "`review`"))]
            shapes = [self.shape("draft_result"), self.shape("problem_report")]
            rows = fields("draft_result", "problem_report", "Handoff", "Tests", "Runs", "Signatures")
            tail = [self.paragraph(i4, "Test tags"),
                    "The binding of Rust:\n\n" + self.table(self.section(self.implementation, "I7"), "Part"),
                    "The configured runners, as ID, family and scope:\n\n" + "\n".join(f"- `{r}`" for r in runners),
                    "```pseudo\n" + self.pseudo("inputs_digest") + "\n```"]
        elif task in ITEM_TASKS + ("review",):
            name = TIER_NAME[tier]
            kinds = self.table(m3, "Tier", lambda r: r[0] == name)
            body += [f"## The kinds of the tier (M3)", self.paragraph(m3, "Kinds"), kinds]
            body += [p for p in re.findall(r"^Every EARS subject belongs.*$", m3, re.M)]
            body += [self.paragraph(m3, "Language", optional=True)]
            if tier in ("usm", "domain", "ux"):
                body += [self.paragraph(m3, "Model and story map", optional=True)]
            if tier == "intent":
                body += [self.paragraph(m3, "Intent by patterns")]
            if tier == "system":
                body += [self.paragraph(m3, "Container layers"), self.table(m3, "Container layer")]
            body += ["## Relations (M3)", self.table(m3, "Relation")]
            if task == "review":
                body += ["## Review criteria (M4)", self.paragraph(m4, "Review criteria"), self.table(m4, "Criterion")]
            shapes = [self.shape("item")] + ([self.shape("review")] if task == "review" else [self.shape("draft_result")])
            shapes += [self.shape("problem_report")]
            rows = fields("Item data", "Kind fields", "problem_report", *(("reviews",) if task == "review" else ("draft_result",)))
            tail = [self.table(self.section(self.implementation, "I2"), "Prefix", lambda r: r[-1].strip("`") == tier),
                    self.paragraph(i4, "Item files")]
            if "EARS" in kinds:
                tail.append(i4[i4.index("**EARS grammar**"):i4.index("**Packs.**")].strip())
            if tier == "system":
                tail.append(self.paragraph(i4, "Decision records"))
        else:
            raise SystemExit(f"no method text for the task {task}")
        rest = "\n\n".join(p for p in ["## Shapes (I3)", "```text\n" + "\n".join(shapes) + "\n```", rows,
                                       "## Formats (I2, I4)"] + tail if p)
        core = "\n\n".join(p for p in body if p)
        defs = self.defined_in("\n\n".join([principles, core, rest]))
        return "\n\n".join([head, "## Principles (cod\u00e6 \u00a73)", principles,
                            "## Definitions (cod\u00e6 \u00a72, M2)", defs, core, rest])


def quicken(fx):
    """Read paths of the harness, faster and with the same results. A view holds the fields of its item. Plain values are
    frozen at once. The folded key of a text and the search of a word in a text are kept. `accepted` skips the harness's own
    test that folding the submissions twice gives the same code, which it repeats on every read. A strict replay runs the
    harness as it is and compares (`verify`)."""
    def join(self, item, state):                # an item never changes, so a view may hold its fields itself
        self.__dict__.update(item.__dict__, _item=item, _state=state)
    fx.View.__init__ = join
    fx.View.__getattr__ = lambda self, name: getattr(self.__dict__["_state"], name)

    atoms, slow_freeze, fields = (str, int, bool), fx._freeze, {}

    def freeze(v):
        return v if type(v) in atoms else tuple([freeze(x) for x in v]) if type(v) in (list, tuple) else slow_freeze(v)
    fx._freeze = freeze                         # `slow_freeze` calls the module's name and so this one

    def key(self):
        names = fields.get(type(self))
        if names is None:
            names = fields[type(self)] = tuple(f for f, _ in self._spec)
        return tuple([freeze(getattr(self, f)) for f in names])
    fx.Rec._key = key
    fx._fold = functools.lru_cache(maxsize=None)(fx._fold)
    fx._whole = functools.lru_cache(maxsize=None)(fx._whole)

    primitives = fx.Engine.primitives

    def faster(self):
        out, held = primitives(self), [None, None]
        read_code = out["accepted"]

        def accepted():
            mark = tuple(id(s) for s in self.work if s._name == "submission" and s.verdict == "accept")
            if held[0] != mark:
                held[:] = [mark, read_code()]
            return held[1]
        return out | {"accepted": accepted}
    fx.Engine.primitives = faster

    plain = (*atoms, type(None))

    def equal(a, b):                            # field by field, so that records with different IDs differ at once
        if a is b or type(a) is not type(b):
            return a is b
        for f, _ in a._spec:
            v, w = getattr(a, f), getattr(b, f)
            if v is not w and (type(v) in plain and type(w) in plain and v != w or freeze(v) != freeze(w)):
                return False
        return True
    by_key = fx.Rec.__hash__
    fx.Rec.__eq__ = equal
    fx.Rec.__hash__ = by_key                    # a class that sets __eq__ alone would lose its hash
    return fx


def hold_reads(e, ns):
    """Within `still()`, `live_graph()`, `context(x)`, `latest_review(x)` and `findings_about(x)` are computed once per
    argument. The caller promises that nothing changes meanwhile. `outstanding` runs so by itself, and keeps for every
    request whether it still matches until something changes that I8 `matches` reads: the lines of the log, the states of the
    revisions, the records, the work, or the requests about the same item."""
    kept, depth, known, last = {}, [0], {}, [None, 0]

    @contextlib.contextmanager
    def still():
        depth[0] += 1
        try:
            yield
        finally:
            depth[0] -= 1
            if not depth[0]:
                kept.clear()

    def once(name, slow):
        def fast(*args):
            if not depth[0] or len(args) > 1 or (name == "live_graph" and args and args[0] is not None):
                return slow(*args)
            key = (name, args[0].id, args[0].revision) if args and args[0] is not None else (name,)
            if key not in kept:
                kept[key] = slow(*args)
            return kept[key]
        return fast
    for name in ("live_graph", "context", "latest_review", "findings_about"):
        ns[name] = once(name, ns[name])
    lists = ("answers", "reviews", "decisions", "items", "promoted", "checks")

    def mark():
        c = e.log[-1]
        return (len(e.log), ns["config"].mode, len(e.records), tuple(sorted(e.files)), [id(i) for i in e.files.values()],
                [len(getattr(c, n)) for n in lists], [(g.outcome, len(g.outputs), g.work_id) for g in c.generations],
                [(q.id, len(q.reasons)) for q in c.attention], [(id(w), getattr(w, "verdict", None)) for w in e.work],
                [(x.lifecycle, x.rounds, x.round_start, x.approved_by) for _, x in e.store.values()])

    def outstanding():
        now = mark() if e.log else None
        if now != last[0]:
            last[:] = [now, last[1] + 1]
        done, asked = {a.id for a in ns["history"]("answers")}, ns["history"]("requests")
        about = collections.Counter(u.ref for q in asked for u in q.subjects)
        with still():
            for q in asked:
                state = (last[1], sum(about[u.ref] for u in q.subjects))
                if q.id not in done and known.get(q.id, (None,))[0] != state:
                    known[q.id] = (state, ns["matches"](q))
        return [q for q in asked if q.id not in done and known[q.id][1]]
    ns["outstanding"] = outstanding
    return still


def fold(s):
    "I5 `fold`, for the checks a decoder makes before the engine sees a draft."
    return " ".join(unicodedata.normalize("NFC", unicodedata.normalize("NFD", s).casefold()).split())
