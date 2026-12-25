"""D57 trials: the defects found in the story delivery and in the canon under it, as states and as repairs.

    python3 -B v04/archive/2026-12-25-d57-story-delivery-repairs.py write {implementation.md} {trials folder} {out}
    python3 -B v04/archive/2026-12-25-d57-story-delivery-repairs.py states {text.md} ...

`write` applies CANON to the implementation of 79c3870 and TRIAL to `story-delivery.md` and to
`direct-review-and-story-delivery.md`, as `2026-12-25-d57-trials.py` writes them at 957103b into the trials folder,
and leaves `canon-repaired.md`, `story-delivery-repaired.md` and `direct-review-and-story-delivery-repaired.md` in
{out}. `states` builds each state on the texts given and prints what the text makes of it beside what it should. The
two states `another_family_takes_over` and `tags_that_no_longer_fit` are asked of the trial alone: under the canon the
handoff governs the neighbour's criterion, so it may write that test again. The harness is
`2026-12-25-d54-fixtures.py`, given one more argument for `submit`: `rerun` names the accepted tests that a submission
runs again.
"""
import copy
import pathlib
import sys
import types

HERE = pathlib.Path(__file__).parent

FAILURES = '''def failures(x):
    g,a = live_graph(x),code_snapshot([],[],[],[])
    failed = []
    for s in work().values():
        if s.verdict == "accept":
            a = overlay(a,s)
            failed = [(p,k) for p,k in failed if applicable(p,g,a,True)]
        elif applicable(s,g,a,True):
            for r in s.valid_runs:
                if r.outcome == "fail" and any(
                        t.id == r.test_id and x.id in tags(t,"ears") for t in s.tests):
                    failed.append((s,(s.change_id,r.test_id)))
            if x.id in ids_of(s.basis.items):
                c = next(c for c in lines() if c.id == s.change_id)
                failed.extend((s,(c.id,"runner",f.subjects[-1].ref))
                              for f in c.checks[0].findings if f.detail == "runner failed"
                              and any(r.id == f.subjects[-1].ref and covers(r,revision_view(x).owns)
                                      for r in config.runners))
    return [k for p,k in failed if not fulfilled(x,"code",k)]
'''

REACHES = '''def reaches(paths,t,g):
    hit = {c.id for p in paths for c in owners(p,g)}
    return bool(paths.intersection([t.artifact] + t.exercises)
                or hit & basis({c.id for p in t.exercises for c in owners(p,g)},g))

'''

FAILURES_KEPT = '''def failures(x):
    g,a,failed = live_graph(x),code_snapshot([],[],[],[]),[]
    for s in work().values():
        b,c = overlay(a,s),next(c for c in lines() if c.id == s.change_id)
        paths = changed(a,b)
        def again(p,t,r):
            return reaches(paths,t,g) if t else any(
                covers(r,[q]) and ids_of(owners(q,g)) & ids_of(p.basis.items) for q in paths)
        if s.verdict == "accept":
            failed = [(p,t,r,k) for p,t,r,k in failed if not again(p,t,r)]
            a = b
        elif s.basis and any(equivalent(i,ref(x)) for i in c.checks[0].inputs if i.id == x.id):
            failed.extend((s,t,None,(c.id,t.id)) for r in s.valid_runs if r.outcome == "fail"
                          for t in s.tests if t.id == r.test_id and x.id in tags(t,"ears") and not again(s,t,None))
            failed.extend((s,None,r,(c.id,"runner",r.id)) for f in c.checks[0].findings if f.detail == "runner failed"
                          for r in config.runners if r.id == f.subjects[-1].ref and x.id in ids_of(s.basis.items)
                          and covers(r,revision_view(x).owns) and not again(s,None,r))
    return [k for p,t,r,k in failed if not fulfilled(x,"code",k)]
'''

CANON = [(
    # a criterion removed after the handoff was drawn is not looked up
    "        need |= set(h.criteria)\n",
    "        need |= set(h.criteria) & g.keys()\n",
), (
    # a failure rests on its item and on what was run, not on the whole submission
    '''def applicable(s,g,a,failure=False):
    if not s.basis or not ids_of(s.basis.items) <= g.keys(): return False
    b = capture(ids_of(s.basis.items),g,a)
    if failure:
        b.records = s.basis.records
    return same(s.basis,b)
''',
    '''def applicable(s,g,a):
    if not s.basis or not ids_of(s.basis.items) <= g.keys(): return False
    return same(s.basis,capture(ids_of(s.basis.items),g,a))
''',
), (FAILURES, REACHES + FAILURES_KEPT)]

TRIAL = [(
    "    need = set(h.criteria) if h else",
    "    need = set(h.criteria) & g.keys() if h else",
), (
    '''def applicable(s,g,a,failure=False):
    if not s.basis or not ids_of(s.basis.items) <= g.keys(): return False
    b = capture(ids_of(s.basis.items),g,a)
    if failure:
        b.records = s.basis.records
    else:
        b.code = s.basis.code
    return same(s.basis,b)
''',
    '''def applicable(s,g,a):
    if not s.basis or not ids_of(s.basis.items) <= g.keys(): return False
    b = capture(ids_of(s.basis.items),g,a)
    b.code = s.basis.code
    return same(s.basis,b)
''',
), (FAILURES, FAILURES_KEPT), (
    "def kept(a,b,g):\n",
    REACHES + "def kept(a,b,g):\n",
), (
    '''    paths = changed(a,b)
    hit = {c.id for p in paths for c in owners(p,g)}
    return [t for t in b.tests if t.artifact not in paths and (paths.intersection(t.exercises)
            or hit & basis({c.id for p in t.exercises for c in owners(p,g)},g))]
''',
    '''    paths = changed(a,b)
    return [t for t in b.tests if t.artifact not in paths and reaches(paths,t,g)]
''',
), (
    # evidence stands for the test file its delivery listed
    "            for t in s.tests if i.id in tags(t,\"ears\") and t in a.tests\n",
    "            for t in s.tests if i.id in tags(t,\"ears\") and t in a.tests\n"
    "            and live_artifact(s,t.artifact) in a.artifacts\n",
), (
    # a refused story asks for a handoff that the story alone can answer
    "        roots = ids_of(s.input_revisions) if s.verdict is None else impact(s,a,overlay(a,s),g)\n        ask(",
    '''        b,h = overlay(a,s),handoff_for(s.work_id)
        roots = (ids_of(s.input_revisions) if s.verdict is None else impact(s,a,b,g) if s.hotfix else
                 ids_of(h.governing) | wrote(a,b) | {i.id for p in changed(a,b) for i in owners(p,g)})
        ask(''',
), (
    # a test that work under a handoff only keeps has to pass, whoever wrote it and whatever became of its item. A
    # direct fix may write any test again, so it is held to every check as today
    "def supplements(q,s):\n",
    '''def guard(t,s,a,b):
    return (not s.hotfix and t in a.tests and t.artifact not in changed(a,b)
            and not tags(t,"ears").intersection(s.criteria))

def supplements(q,s):
''',
), (
    "        if not tagged(t,g):\n            emit(\"coverage\",\"block\",\"tags\",t)\n",
    "        if not guard(t,s,a,b) and not tagged(t,g):\n            emit(\"coverage\",\"block\",\"tags\",t)\n",
), (
    "        elif any(v.family == c.family for c in code) or (s.runs is not None and len(rs) != 1):\n",
    "        elif ((any(v.family == c.family for c in code) and not guard(t,s,a,b))\n"
    "              or (s.runs is not None and len(rs) != 1)):\n",
), (
    "              and unique([v.ref for v in s.artifacts]) and tagged(t,g)):\n",
    "              and unique([v.ref for v in s.artifacts]) and (guard(t,s,a,b) or tagged(t,g))):\n",
), (
    # one of two assertions of the same item in a file is a link too. A test that came or went is a link as well, so
    # of the tests in a changed file those that are there now are enough
    """    before,after = ({(z.source,z.path,z.target) for z in links(code)} for code in (a,b))
    return {z[2] for z in before ^ after} | {
        k for code in (a,b) for t in code.tests if t.artifact in paths for k in tags(t,"ears")}
""",
    """    before,after = ([(z.source,z.path,z.target) for z in links(code)] for code in (a,b))
    return {z[2] for z in before + after if before.count(z) != after.count(z)} | {
        k for t in b.tests if t.artifact in paths for k in tags(t,"ears")}
""",
), (
    # a direct fix answers for what it wrote and for what it runs of its own accord, not for what it has to run
    "    told = mine | {k for t in s.tests for k in tags(t,\"ears\") if k in g}\n",
    "    told = mine | {k for t in s.tests if t not in kept(a,b,g) for k in tags(t,\"ears\") if k in g}\n",
), (
    # the record is a list
    "    ids,s.criteria,s.basis = scope(s,h,a,b,g,replan)\n    need = s.criteria\n",
    "    ids,need,s.basis = scope(s,h,a,b,g,replan)\n    s.criteria = sorted(need)\n",
)]


def apply(text, pairs):
    for old, new in pairs:
        assert text.count(old) == 1, (text.count(old), old)
        text = text.replace(old, new)
    return text


def write(implementation, trials, out):
    out, trials = pathlib.Path(out), pathlib.Path(trials)
    out.mkdir(parents=True, exist_ok=True)
    for source, pairs, name in (
            (pathlib.Path(implementation), CANON, "canon-repaired.md"),
            (trials / "story-delivery.md", TRIAL, "story-delivery-repaired.md"),
            (trials / "direct-review-and-story-delivery.md", TRIAL, "direct-review-and-story-delivery-repaired.md")):
        (out / name).write_text(apply(source.read_text(encoding="utf-8"), pairs), encoding="utf-8")


# ------------------------------------------------------------------ the states

LIB, ONE, TWO, REQ = "src/b/lib.rs", "src/b/tests/one.rs", "src/b/tests/two.rs", "src/b/tests/req.rs"
T1, T2 = {ONE: [("t_one", [LIB], ["ears:USM-003"])]}, {TWO: [("t_two", [LIB], ["ears:USM-005"])]}
ASK_TWICE = "When a user deletes a contact, the system shall ask twice."


def harness():
    text = (HERE / "2026-12-25-d54-fixtures.py").read_text(encoding="utf-8")
    text = apply(text, [("failing=(), work=None, under=None, **over):", "failing=(), work=None, under=None,\n"
                         "               rerun=None, **over):"),
                        ("        suite += [t for t in a.tests if t.artifact not in files]\n",
                         "        suite += [t for t in a.tests if t.artifact not in files and (rerun is None or t.id in rerun)]\n")])
    module = types.ModuleType("fixtures")
    exec(compile(text, "fixtures", "exec"), module.__dict__)
    return module


class Shop:
    "Two stories of one epic, each with a criterion. They share the component in `src/b`, or `apart` have one each."

    def __init__(self, h, source, apart=False):
        self.h, self.e, self.trial = h, h.project(source), "def proves(" in source
        e = self.e
        e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves a contact, the system shall show it.")
        e.add("USM-004", "story", ["USM-001"])
        e.add("USM-005", "acceptance_criterion", ["USM-004"], "When a user deletes a contact, the system shall ask once.")
        e.add("UX-002", "screen", ["USM-004"])
        if apart:
            e.add("SYS-005", "component", ["SYS-001", "UX-002"], owns=["src/d"], depends_on=[])
        else:
            e.change("SYS-004", "serves both stories", parents=["SYS-001", "UX-001", "UX-002"])

    def hand(self, *roots):
        "A handoff of the stories alone under the trial. The canon wants the criteria that are touched as well."
        more = {"USM-002": ["USM-003"], "USM-004": ["USM-005", "USM-003"]}
        roots = list(roots) if self.trial else list(dict.fromkeys(k for r in roots for k in [r] + more.get(r, [])))
        return self.h._hand(self.e, *roots)

    def deliver(self, files, tests=None, **kw):
        "accept, reject or None, and what was found"
        tests = dict(tests or {})
        if not self.trial and kw.pop("req", False):
            tests[REQ] = [("t_req", [LIB], ["ears:PRD-001"])]
        kw.pop("req", None)
        try:
            self.e.submit(files, tests=tests, **kw)
            return "accept"
        except AssertionError as err:
            if "fixture: I8" not in str(err):
                raise
            details = [f.detail if isinstance(f.detail, str) else f.detail[0]
                       for f in self.e.log[-1].checks[-1].findings if f.disposition == "block"]
            return "refused: " + ", ".join(sorted(set(details) - {"uncovered", "plan"}))

    def status(self, k):
        self.h._review_all(self.e)
        x = self.e.ns["current"](k)
        return self.e.ns["status"](x, self.e.ns["findings_about"](x))


def removed_criterion(h, text):
    "refused: refresh"
    p = Shop(h, text)
    w = p.hand("USM-002")
    p.e.change("USM-003", "gone", removed=True)
    return p.deliver({LIB: "h1"}, under=w, req=True)


def forgotten_failure(h, text):
    "drift"
    p = Shop(h, text, apart=True)
    p.deliver({LIB: "h1"}, T1, under=p.hand("USM-002"), req=True)
    p.deliver({"src/d/lib.rs": "d1"}, {"src/d/tests/two.rs": [("t_two", ["src/d/lib.rs"], ["ears:USM-005"])]}, rerun=["t_req"])
    p.deliver({}, failing=("t_one",))
    p.e.change("USM-005", ASK_TWICE)
    return p.status("USM-003")


def failure_in_a_dependency(h, text):
    "ok"
    p, a = Shop(h, text), "src/a/lib.rs"
    p.deliver({a: "a1", LIB: "b1"}, {"src/a/tests/a.rs": [("t_a", [a], ["ears:PRD-001"])], **T1, **T2})
    p.deliver({}, failing=("t_a",))
    p.deliver({LIB: "b2"})                      # the component that `src/a` depends on is repaired, and t_a passes
    return p.status("PRD-001")


def failure_under_a_neighbour(h, text):
    "drift, then unverified"
    p = Shop(h, text)
    p.deliver({LIB: "h1"}, T1, under=p.hand("USM-002"), req=True)
    p.deliver({LIB: "h2"}, T2, under=p.hand("USM-004"))
    p.deliver({}, under=p.hand("USM-004"), failing=("t_one",))
    before = p.status("USM-003")
    p.e.change("USM-003", "When a user saves a contact, the system shall show it first.")      # its own criterion
    return f"{before}, then {p.status('USM-003')}"


def request_of_a_refused_story(h, text):
    "answered"
    p = Shop(h, text)
    p.deliver({LIB: "h1"}, T1, under=p.hand("USM-002"), req=True)
    w = p.hand("USM-004")
    p.deliver({LIB: "h2"}, T2, under=w, failing=("t_one",))
    q = next(q for q in p.e.ns["outstanding"]() if q.subjects[0].type == "submission")
    p.e.drafts.append(p.e.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    p.e.ns["generate"]("handoff", "system", w.governing, [q.id])
    return "answered" if q not in p.e.ns["outstanding"]() else "still open"


def evidence_for_a_file_that_is_gone(h, text):
    "no evidence"
    p = Shop(h, text)
    p.deliver({LIB: "h1"}, T1, under=p.hand("USM-002"), req=True)
    p.e.add("SYS-005", "system_requirement", ["SYS-004"], "The service shall log every write.")
    p.deliver({LIB: "h2", ONE: "rewritten"}, {**T1, "src/b/tests/sys.rs": [("t_sys", [LIB], ["ears:SYS-005"])]},
              under=p.hand("USM-002", "SYS-004"))
    p.e.change("SYS-005", "gone", removed=True)
    ns = p.e.ns
    g = ns["live_graph"]()
    return "evidence stands" if ns["linked"](g["USM-003"], g, ns["accepted"]()) else "no evidence"


def another_family_takes_over(h, text):
    "accept"
    p = Shop(h, text)
    p.deliver({LIB: "h1"}, T1, under=p.hand("USM-002"), req=True)
    return p.deliver({LIB: "h2"}, T2, under=p.hand("USM-004"), by=("opus", "claude"), tester=("neon", "gemini"))


def tags_that_no_longer_fit(h, text):
    "accept"
    p = Shop(h, text)
    p.e.change("USM-003", "If saving fails, then the system shall say so.")
    p.deliver({LIB: "h1"}, {ONE: [("t_one", [LIB], ["ears:USM-003", "negative:USM-003"])]}, under=p.hand("USM-002"), req=True)
    p.e.change("USM-003", "The system shall save.")
    return p.deliver({LIB: "h2"}, T2, under=p.hand("USM-004"))


def direct_fix_beside_a_changed_criterion(h, text):
    "no evidence"
    p = Shop(h, text)
    p.deliver({LIB: "h1"}, T1, under=p.hand("USM-002"), req=True)
    p.e.change("USM-003", "When a user saves a contact, the system shall show it first.")
    p.deliver({"src/b/other.rs": "1"}, rerun=["t_one"] if p.trial else ["t_req"])  # the least that each text accepts
    ns = p.e.ns
    g = ns["live_graph"]()
    return "evidence stands" if ns["linked"](g["USM-003"], g, ns["accepted"]()) else "no evidence"


def one_of_two_assertions(h, text):
    "refused: refresh"
    p = Shop(h, text)
    p.deliver({LIB: "h1"}, T1, under=p.hand("USM-002"), req=True, asserts={LIB: [(0, "USM-003"), (1, "USM-003")]})
    w = p.h._hand(p.e, "USM-004") if p.trial else p.h._hand(p.e, "USM-004", "USM-005")
    return p.deliver({LIB: "h2"}, T2, under=w, asserts={LIB: [(0, "USM-003")]})


STATES = (removed_criterion, forgotten_failure, failure_in_a_dependency, failure_under_a_neighbour,
          request_of_a_refused_story, evidence_for_a_file_that_is_gone, another_family_takes_over,
          tags_that_no_longer_fit, direct_fix_beside_a_changed_criterion, one_of_two_assertions)


def states(names):
    h = harness()
    for name in names:
        text = pathlib.Path(name).read_text(encoding="utf-8")
        print(pathlib.Path(name).name)
        for state in STATES:
            try:
                got = state(h, text)
            except KeyError as err:
                got = f"raises KeyError {err}"
            print(f"  {'as it should' if got == state.__doc__ else 'NOT':13}{state.__name__}: {got}"
                  + ("" if got == state.__doc__ else f"  (should: {state.__doc__})"))


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] == "write":
        write(*sys.argv[2:])
    elif len(sys.argv) > 2 and sys.argv[1] == "states":
        states(sys.argv[2:])
    else:
        raise SystemExit(__doc__)
