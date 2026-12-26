"""One delivery: the work of the developer and the tester under one handoff, up to a submission.

The developer (one family) declares the public signatures and writes the code. The tester (another family) writes the tests
from the handoff and the declarations and never sees the code. They work in a copy of the project. The copy is built and
tested, and the specification says what it would find (`judge`). Its findings go back to whoever wrote the file at fault,
up to the configured number of times, before the submission is made. The developer sees the names and the output of failing
tests and not their source, and may dispute a test, which its tester then answers."""
import json, pathlib, re

import crate, forms
from engine import Malformed

DECLARE = """# Answer

You are the developer. Before any code or test exists, declare the public surface of every component whose code this work changes or creates: the complete list of its `pub` items after the work, unchanged ones included. The tests are written from your declarations by somebody who never sees the code, so the declarations must let a test drive and observe everything the completion criteria ask for.

Answer with one JSON array and nothing else:

[{"path": "module::name", "artifact": "src/module/mod.rs", "sig": "pub fn name(folder: &Path) -> Result<Vec<Entry>, StudioError>", "realizes": ["SYS-003"]}]

- `path` is the module path of the defining file and the name, for a method `module::Type::method`.
- `sig` is one Rust signature without body: `pub fn ...`, `pub struct Name`, `pub enum Name`, `pub trait Name`, `pub type`, `pub const`. Public fields and variants that a test needs are described in `doc`.
- `realizes` names at least one item of this message of the kinds %(kinds)s.
- `doc` (optional) says in one to three sentences what the element does, with its fields or variants and its errors.
- `pub mod` lines are no signatures. The crate root and a binary need no entry unless they define public items."""

TESTS = """# Answer

You are the tester. Write the tests of this work from the handoff and the declared signatures. You do not see the code. Each completion criterion needs at least one test that fails when the criterion is violated, and each criterion with an `If` clause also a negative test. Assert what the criterion states and nothing that no item states.

Answer with the complete text of every test file you add or change:

=== FILE src/module/tests/prd_001.rs
(the file)
=== END

A file you write replaces the one that stands. Leave out every file whose tests still hold: it stays as it is, and so do the reviews that rest on it. The line `=== DELETE path` removes a file. Keep the `mod` lines of `mod.rs` in step with the files. Write test files inside the write scope only (`<folder>/tests/`), and nothing outside the file blocks."""

CODE = """# Answer

You are the developer. Write the code of this work: it realizes the governing items, satisfies every completion criterion and has exactly the public surface declared above. Anything else stays private or `pub(crate)`. Put code contracts on the functions where they can enforce an item. Tests are written by somebody else.

Answer with the complete text of every file you add or change:

=== FILE src/module/mod.rs
(the file)
=== END

A file you write replaces the one that stands, and the line `=== DELETE path` removes one. Write files inside the write scope only, no test files and no `Cargo.lock`, and nothing outside the file blocks."""

AGAIN = """# Result of the last attempt

%(what)s

Answer in the same form with the complete text of every file you change now.%(dispute)s
"""

DISPUTE = """ If a failing test asserts what no item states or contradicts one, do not bend the code to it. Write one line for it instead, outside any file block:

=== DISPUTE module::tests::name: the reason, naming the item"""


class Delivery:
    def __init__(self, loop, key, roots, owed, fails):
        self.loop, self.pj, self.caller = loop, loop.pj, loop.caller
        self.key, self.roots, self.owed, self.fails = key, roots, owed, fails
        self.calls, self.log = [], []

    def ask(self, role, prompt, what, read):
        got, calls = self.caller.ask_until(role, prompt, f"{what} {self.h.work_id}", read)
        self.calls += calls
        return got

    def run(self):
        pj, ns = self.pj, self.pj.ns
        made = self.handoff()
        if not made:
            return f"no handoff for {' '.join(self.owed)}"
        self.h = ns["handoff_for"](made)
        self.work = pj.dir / "work" / self.h.work_id
        crate.copy_tree(pj.root, self.work)
        self.base = "\n".join([forms.handoff_text(pj, self.h), crate.CONVENTIONS + "\n"])
        try:
            self.plan()
            self.declared = self.declare()
            shown = "# Declared signatures\n\n" + "\n".join(
                f"- `{d['path']}` in `{d['artifact']}`: `{d['shown']}`, realizes {', '.join(d['realizes'])}. {d.get('doc') or ''}".rstrip()
                for d in self.declared) + "\n"
            self.tests_prompt = "\n".join([self.base, shown, self.existing("Existing tests", True), self.stale(), TESTS + "\n"])
            self.code_prompt = "\n".join([self.base, shown, self.existing("Existing code", False), CODE + "\n"])
            self.caller.ahead([("tester", self.tests_prompt, f"tests {self.h.work_id}"), ("developer", self.code_prompt, f"code {self.h.work_id}")])
            self.write(self.ask("tester", self.tests_prompt, "tests", self.read_tests)[0])
            self.write(self.ask("developer", self.code_prompt, "code", self.read_code)[0])
            ev = self.settle()
        except Malformed as ex:
            pj.do({"t": "note", "for": self.key, "under": self.h.work_id, "log": self.log + [f"an answer could not be decoded: {ex}"],
                   "calls": self.calls + getattr(ex, "calls", [])})
            return f"no submission under {self.h.work_id}: an answer could not be decoded: {ex}"
        ev |= {"answers": pj.answers_for(ev), "log": self.log, "calls": self.calls, "for": self.key}
        out = pj.do(ev)
        if out["verdict"] == "accept":
            crate.bring_back(self.work, pj.root)
        return f"submission {out['work']}: {out['verdict'] or 'awaits evidence'} after {len(self.log)} repair(s); {'; '.join(out['findings'])[:400]}"

    def target(self):
        return self.pj.dir / "target"

    # -- the handoff
    def handoff(self):
        "A handoff that is current and has no submission is taken up again, else a new one is generated."
        pj, ns = self.pj, self.pj.ns
        for w in reversed(pj.e.work):
            if w._name == "handoff" and [pj.name(t) for t in w.governing] == self.roots and not ns["attempts"](w.work_id) \
                    and ns["slice_current"](w, ns["live_graph"](), ns["accepted"]()):
                return w.work_id
        again = [q.id for q in ns["outstanding"]() if q.kind == "handoff" and q.subjects[0].type == "submission"
                 and ns["handoff_for"](q.subjects[0].ref) and {t.id for t in ns["handoff_for"](q.subjects[0].ref).governing}
                 <= {r.split("@")[0] for r in self.roots}]
        brief = "Deliver " + ", ".join(self.owed) + " as tested code."
        if self.fails:
            brief += " An earlier submission was rejected: " + "; ".join(self.fails[-1].get("log", [])[-1:])[:600]
        for _ in range(2):
            out = pj.do({"t": "generate", "task": "handoff", "tier": "system", "roots": self.roots, "answers": again, "brief": brief})
            if out["ok"]:
                return out["work"]
        return None

    # -- the plan, which the product owner orders
    def plan(self):
        ns = self.pj.ns
        g, a = ns["live_graph"](), ns["accepted"]()
        cited = {k for e in ns["plan"](a) for k in ns["citations"](e)}
        slice_ = {t.id for t in self.h.slice.items}
        new = [k for k in sorted(g) if g[k].kind == "story" and k in slice_ and k not in ns["planned"](g, a, [])]
        if not new:
            return
        old = (self.pj.root / crate.PLAN)
        prompt = "\n".join([forms.handoff_text(self.pj, self.h), ("# Existing plan\n\n" + old.read_text(encoding="utf-8")) if old.is_file() else "",
                            "# Answer\n\nYou are the product owner. Write the plan: one Markdown ordered list, one entry per story in the order of "
                            f"delivery, each entry one line that cites its story by ID and says why it comes there. It must cite {', '.join(new)}"
                            + (f" and keep the entries for {', '.join(sorted(cited))}" if cited else "")
                            + ". Cite no other story and no item of the system design. Answer with the list alone.\n"])

        def read(text):
            rows = crate.plan_entries(text)
            ids = {k for r in rows for k in re.findall(r"(?<![\w-])[A-Z]+-\d{3,}(?![\w-])", r)}
            if not rows or not set(new) <= ids:
                raise Malformed(f"the list must cite {', '.join(new)}")
            bad = sorted(k for k in ids if k not in slice_ or ns["tier"](k) == "system")
            if bad or any(not re.search(r"[A-Z]+-\d{3,}", r) for r in rows):
                raise Malformed(f"every entry cites a contract item of this handoff, and {', '.join(bad) or 'one entry cites nothing'}")
            return "\n".join(f"{n}. {r}" for n, r in enumerate(rows, 1)) + "\n"
        text = self.ask("author", prompt, "plan", read)
        (self.work / crate.PLAN).parent.mkdir(parents=True, exist_ok=True)
        (self.work / crate.PLAN).write_text(text, encoding="utf-8")

    # -- the declarations
    def declare(self):
        pj, ns = self.pj, self.pj.ns
        g, scope = ns["live_graph"](), self.h.write_scope
        kinds = sorted(ns["REALIZABLE"])
        seen = {t.id for part in (self.h.pack.targets, self.h.pack.near, self.h.pack.common) for t in part}

        def read(text):
            m = re.search(r"\[.*\]", text, re.S)
            try:
                rows = json.loads(m.group(0)) if m else None
            except ValueError as ex:
                raise Malformed(f"the answer is no JSON array: {ex}")
            if not isinstance(rows, list) or not rows:
                raise Malformed("the answer is no JSON array of declarations")
            faults = []
            for d in rows:
                if not isinstance(d, dict) or not all(isinstance(d.get(k), str) for k in ("path", "artifact", "sig")) or not isinstance(d.get("realizes"), list):
                    raise Malformed(f"a declaration lacks `path`, `artifact`, `sig` or `realizes`: {str(d)[:120]}")
            for d, sig in zip(rows, crate.normal_signatures([d["sig"] for d in rows])):
                d["shown"], d["sig"] = d["sig"], sig
                home = crate.module_of(d["artifact"])
                if sig is None:
                    faults.append(f"`{d['shown']}` is no Rust signature of a public item")
                if not ns["inside"](d["artifact"], scope) or not d["artifact"].endswith(".rs") or "/tests/" in d["artifact"]:
                    faults.append(f"{d['artifact']} is no code file inside the write scope")
                if home and not d["path"].startswith(home + "::"):
                    faults.append(f"the path {d['path']} does not start with the module of {d['artifact']}, which is {home}")
                bad = [k for k in d["realizes"] if k not in seen or k not in g or g[k].kind not in ns["REALIZABLE"]]
                if bad or not d["realizes"]:
                    faults.append(f"{d['path']} must realize items of the kinds {', '.join(kinds)}" + (f", and {', '.join(bad)} is none" if bad else ""))
            if len({d["path"] for d in rows}) != len(rows):
                faults.append("two declarations share a path")
            if faults:
                raise Malformed("\n".join(dict.fromkeys(faults)))
            return rows
        prompt = "\n".join([self.base, self.existing("Existing code", False), DECLARE % {"kinds": ", ".join(kinds)} + "\n"])
        return self.ask("developer", prompt, "declare", read)

    # -- files
    def existing(self, title, tests):
        files = {p.relative_to(self.work).as_posix(): p.read_text(encoding="utf-8") for p in sorted(self.work.rglob("*"))
                 if p.is_file() and p.name != "Cargo.lock"}
        mine = {p: t for p, t in files.items() if self.pj.ns["inside"](p, self.h.write_scope) and ("/tests/" in p) == tests}
        return forms.in_place(title, mine)

    def stale(self):
        "Existing tests that name an item which has left the contract. Their author is told, because the handoff no longer shows it."
        g, rows = self.pj.ns["live_graph"](), []
        kept = {p: t for p, t in self.disk().items() if "/tests/" in p and self.pj.ns["inside"](p, self.h.write_scope)}
        for p, x in self.extracted(kept).items():
            for name, lead in x["tests"]:
                gone = sorted({k for _, k in self.tags(lead) if k not in g})
                if gone:
                    rows.append(f"- `{name.split('::')[-1]}` in `{p}` names {', '.join(gone)}")
        return "# Tests of removed items\n\nThese items have left the contract. Remove the tests, or the tags where a test still serves another item.\n\n" + \
            "\n".join(rows) + "\n" if rows else ""

    def extracted(self, files):
        return crate.extract({p: {"module": crate.module_of(p), "text": t} for p, t in files.items()})["files"] if files else {}

    def tags(self, lead):
        return crate.TAG.findall("\n".join(l[l.index("//"):] for l in lead if "//" in l))

    def read_tests(self, text):
        files, _ = forms.read_files(text, lambda p: self.pj.ns["inside"](p, self.h.write_scope) and "/tests/" in p and p.endswith(".rs"))
        got = self.extracted({p: t for p, t in files.items() if t is not None})
        faults = [f"{p} does not parse: {x['error']}" for p, x in got.items() if x["error"]]
        for p, x in got.items():
            for name, lead in x["tests"]:
                homes = sorted({k.lower().replace("-", "_") + ".rs" for _, k in self.tags(lead)})
                if homes and pathlib.PurePosixPath(p).name not in homes:
                    faults.append(f"the test {name} stands in {p}, and its place is {' or '.join(homes)}")
        if faults:
            raise Malformed("\n".join(faults))
        self.missing(files)
        return files, []

    def missing(self, files):
        "Completion criteria that no test would name once these files are in place."
        ns, g = self.pj.ns, self.pj.ns["live_graph"]()
        rows = {}
        kept = {p: t for p, t in ({p: t for p, t in self.disk().items() if "/tests/" in p} | files).items() if t is not None}
        for folder in sorted({p.split("/tests/")[0] + "/tests/" for p in kept}):
            there = {p[len(folder):-3] for p in kept if p.startswith(folder) and p.count("/") == folder.count("/")} - {"mod"}
            said = set(re.findall(r"(?m)^\s*(?:pub(?:\([^)]*\))?\s+)?mod\s+(\w+)\s*;", kept.get(folder + "mod.rs", "")))
            if there != said:
                raise Malformed(f"`{folder}mod.rs` must declare the files that stand beside it: " + "; ".join(
                    ([f"not declared: {', '.join(sorted(there - said))}"] if there - said else []) + ([f"declared and missing: {', '.join(sorted(said - there))}"] if said - there else [])))
        for p, x in self.extracted(kept).items():
            for name, lead in x["tests"]:
                tags = self.tags(lead)
                for kind, k in tags:
                    rows.setdefault(kind, set()).add(k)
                if not ns["inside"](p, self.h.write_scope):         # not the tester's to change: the engine judges it
                    continue
                if not tags:
                    raise Malformed(f"the test {name} names no item in the comment lines directly above it")
                wrong = [k for _, k in tags if k not in g or not ns["is_ears"](g[k])]
                if wrong:
                    raise Malformed(f"the test {name} names {', '.join(wrong)}, which is no EARS item of the contract")
        faults = [f"no test may name `negative:{k}`: {k} has no `If` clause" for k in sorted(rows.get("negative", set()) & set(self.h.criteria)) if not (ns["ears"](g[k]) or ("", False))[1]]
        for k in self.h.criteria:
            if g[k].untestable_reason:
                continue
            if k not in rows.get("ears", set()):
                faults.append(f"no test names {k} with `ears:{k}`")
            elif (ns["ears"](g[k]) or ("", False))[1] and k not in rows.get("negative", set()):
                faults.append(f"{k} has an `If` clause and no test names it with `ears:{k} negative:{k}`")
        if faults:
            raise Malformed("\n".join(faults))

    def disk(self):
        return {p.relative_to(self.work).as_posix(): p.read_text(encoding="utf-8") for p in (self.work / "src").rglob("*.rs")} if (self.work / "src").is_dir() else {}

    def read_code(self, text):
        files, disputes = forms.read_files(text, lambda p: self.pj.ns["inside"](p, self.h.write_scope) and "/tests/" not in p and p != "Cargo.lock")
        if "Cargo.toml" in files:
            if files["Cargo.toml"] is None:
                raise Malformed("the manifest cannot be deleted")
            deps = re.findall(r"(?m)^\s*([A-Za-z0-9_-]+)\s*=", "\n".join(re.findall(r"(?ms)^\[(?:dev-|build-)?dependencies\]\n(.*?)(?=^\[|\Z)", files["Cargo.toml"])))
            bad = sorted(set(deps) - set(crate.CRATES))
            if bad:
                raise Malformed(f"the manifest names crates that are not available: {', '.join(bad)}")
        return files, disputes

    def write(self, files):
        for p, t in files.items():
            if t is None:
                (self.work / p).unlink(missing_ok=True)
                continue
            (self.work / p).parent.mkdir(parents=True, exist_ok=True)
            (self.work / p).write_text(t, encoding="utf-8")

    def event(self, scan):
        r = self.loop.cfg["roles"]
        who = lambda k: [r[k]["model"], r[k]["family"]]
        return {"t": "submit", "under": self.h.work_id, "by": who("developer"), "tester": who("tester"), "planner": who("author"),
                "declared": [{k: d[k] for k in ("path", "artifact", "sig", "realizes")} for d in getattr(self, "declared", [])] or None,
                "scan": {k: scan[k] for k in ("files", "tests", "extracted", "plans", "results", "ci_evidence")}}

    # -- runs and repairs before the submission
    def settle(self):
        for turn in range(self.loop.cfg.get("repairs", 4) + 1):
            scan = crate.report(self.work, self.target())
            ev = self.event(scan)
            s, found = self.pj.judge(ev)
            if s.verdict == "accept" and scan["built"] and not scan["faults"]:
                return ev
            if turn == self.loop.cfg.get("repairs", 4):
                self.log.append("the repairs allowed are used up: " + self.words(scan, found)[:800])
                return ev
            self.repair(scan, found)
        return ev

    def words(self, scan, found):
        rows = [f"- {f}" for f in scan["faults"]]
        if scan["built"]:
            rows += [f"- `{f.check}` finds {self.pj.plain(f.detail)} at {', '.join(s.ref for s in f.subjects) or 'the submission'}" for f in found]
        return "\n".join(rows) + (f"\n\nOutput:\n\n````\n{scan['output'].strip()}\n````" if (scan["output"] or "").strip() else "")

    def repair(self, scan, found):
        "Send a failure to the one who can put it right, and take their files."
        at = re.findall(r"--> (src/\S+?):\d+", scan["output"] or "") if not scan["built"] else []
        tests_only = bool(at) and all("/tests/" in p for p in at)
        lacking = scan["built"] and any(f.check == "coverage" and f.detail in ("tests", "tags") for f in found)
        said = self.words(scan, found)
        if scan["built"]:
            want = {d["path"]: d["sig"] for d in self.declared}
            have = {p: s for x in scan["extracted"].values() for p, s in x["signatures"] or []}
            off = [f"- declared and missing or different: `{p}`: `{want[p]}`, found `{have.get(p, 'nothing')}`" for p in want if have.get(p) != want[p]]
            off += [f"- public and not declared: `{p}`: `{have[p]}`" for p in have if p not in want and any(
                self.pj.ns["inside"](a, self.h.write_scope) for a, x in scan["extracted"].items() if [p, have[p]] in [list(r) for r in x["signatures"] or []])]
            said += ("\n\nThe public surface:\n" + "\n".join(off)) if off else ""
        if tests_only or lacking:
            self.log.append(f"to the tester: {'the tests do not compile' if tests_only else 'coverage'}")
            prompt = self.again(self.tests_prompt, True, "Your tests, built against the code, give this:\n\n" + said, "")
            self.write(self.ask("tester", prompt, f"tests, repair {len(self.log)}", self.read_tests)[0])
            return
        self.log.append("to the developer: " + ("the code does not compile" if not scan["built"] else ", ".join(
            sorted({f"{f.check} {self.pj.plain(f.detail)}" for f in found}))[:300]))
        prompt = self.again(self.code_prompt, False, "Your code gives this:\n\n" + said, DISPUTE if scan["built"] else "")
        files, disputes = self.ask("developer", prompt, f"code, repair {len(self.log)}", self.read_code)
        self.write(files)
        if disputes:
            self.log.append("the developer disputes: " + " | ".join(disputes)[:600])
            what = ("The developer disputes these tests:\n\n" + "\n".join(f"- {d}" for d in disputes) + "\n\nWhere an item supports the test, keep it "
                    "and answer with the file unchanged. Where none does, change the test.")
            self.write(self.ask("tester", self.again(self.tests_prompt, True, what, ""), f"tests, dispute {len(self.log)}", self.read_tests)[0])

    def again(self, prompt, tests, what, dispute):
        now = {p: t for p, t in self.disk().items() if self.pj.ns["inside"](p, self.h.write_scope) and ("/tests/" in p) == tests}
        if not tests and (self.work / "Cargo.toml").is_file():
            now["Cargo.toml"] = (self.work / "Cargo.toml").read_text(encoding="utf-8")
        head, form = prompt.rsplit("# Answer\n", 1)
        return "\n".join([head, forms.in_place("Your files as they stand", now), AGAIN % {"what": what, "dispute": dispute}, "# Answer\n" + form])
