"""Story-by-story delivery, measured: what a story's delivery governs, answers for, reads and leaves proven.

Usage, from the repository root. TEXT is an implementation text: the canon, or a trial text written by
`2026-12-25-d57-trials.py` (`story-delivery.md`).

    TEXT={text} python3 -B v04/archive/2026-12-25-d57-story-delivery-measure.py stories {layout} {out.json} [close] [rerun] [reach] [reach-end] [sample] [{n}]
    TEXT={text} python3 -B v04/archive/2026-12-25-d57-story-delivery-measure.py two
    TEXT={trial text} python3 -B v04/archive/2026-12-25-d57-story-delivery-measure.py tight {out.json}
    python3 v04/archive/2026-12-25-d57-story-delivery-measure.py figure {today, shared}.json {today, own}.json {trial}.json {out.svg}
    python3 v04/archive/2026-12-25-d57-story-delivery-measure.py collect {out.json} {tight.json} {label}={run.json} ...

`stories` delivers the thirteen stories of the test project (121 items: the D55 simulation project with the five
system requirements of the D56 measurements) one after another, or the first {n}. layout `shared`: every component
holds one code file, and a story's tests exercise the file of every component the story touches. layout `own`: a
story writes a file of its own in every component it touches, and its tests exercise those files alone. Both keep
one test file per item. Under the canon the handoff of a story governs what the canon asks for: the search starts
from the story with its criteria and interactions and adds what I7 `scope` finds missing. Under the trial it
governs the story alone. `close` then governs each product requirement still without evidence alone; what is left
comes in one direct submission. `rerun` adds, after every story, one direct submission that runs every accepted test
again and changes no file. `reach` changes the meaning of each item in turn after the stories and counts the
items whose evidence ends; `reach-end` counts the same once everything is proven, and `sample` takes every tenth item in
place of all. On the canon one full count takes a quarter of an hour and more, on the trial text a minute to eight.

`two` builds two stories that share one component on the standard project of the harness and prints what each
rule accepts. `tight` counts, on the graph alone, what a story's handoff would read if it stopped one step out.
`figure` draws the three runs. `collect` writes the results file from the runs named: every delivery as measured,
the closing deliveries and the reach in summary. The harness plays the developer's tools throughout."""
import copy, importlib.util, json, os, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
MODE = sys.argv[1] if len(sys.argv) > 1 else ""
if MODE not in ("stories", "two", "tight", "figure", "collect"):
    raise SystemExit(__doc__)


def load():
    "The test project, built and reviewed, on the text in TEXT."
    argv, sys.argv = sys.argv, [sys.argv[0]]
    try:
        name = os.path.join(HERE, "2026-12-25-d56-trials-measure.py")
        source = open(name, encoding="utf-8").read()
        space = {"__name__": "measure", "__file__": name}
        exec(compile(source[:source.rindex('{"design": design')], "measure", "exec"), space)
        ex = space["extra"]()
        ex["ITEMS"][:] = list(ex["ITEMS"]) + space["SYSTEM"]
        sim = ex["Sim"]([n for n in ex["VARIANTS"] if n.startswith("D55")][0])
        e = ex["built"](sim)
    finally:
        sys.argv = argv
    return ex, sim, e


def size(e, p):
    "The items of a pack and the bytes of their text."
    g = e.ns["live_graph"]()
    refs = {r.id for r in list(p.targets) + list(p.near)}
    common = {r.id for r in p.common}
    text = lambda k: len(getattr(g[k], "title", None) or "") + len(g[k].text) + 60 if k in g else 60
    return dict(targets=len(p.targets), near=len(refs - common - {r.id for r in p.targets}), common=len(common),
                all=len(refs | common), bytes=sum(text(k) for k in refs | common))


def harness():
    "The harness of the canon on the text in TEXT, for the standard project."
    path, text = os.path.join(HERE, "2026-12-25-d54-fixtures.py"), os.environ["TEXT"]
    spec = importlib.util.spec_from_file_location("fixtures", path)
    h = importlib.util.module_from_spec(spec)
    argv, sys.argv = sys.argv, [path, text]
    try:
        spec.loader.exec_module(h)
    finally:
        sys.argv = argv
    return h, open(text, encoding="utf-8").read()


def stories():
    T0 = time.time()
    LAYOUT, OUT = sys.argv[2], sys.argv[3]
    LIMIT = next((int(x) for x in sys.argv[4:] if x.isdigit()), 99)
    ex, sim, e = load(); ns = e.ns
    SOURCE = open(os.environ["TEXT"], encoding="utf-8").read()
    TRIAL = "def proves(" in SOURCE
    g = ns["live_graph"]()
    kids = lambda p: sorted(k for k, i in g.items() if p in i.derives_from)
    OF = {"DOM-00": "src/ordering", "DOM-01": "src/ordering", "DOM-02": "src/catalog", "DOM-03": "src/billing"}
    STORIES = sorted(k for k, i in g.items() if i.kind == "story")[:LIMIT]
    EARS = sorted(k for k, i in g.items() if ns["is_ears"](i))
    ids = lambda refs: [r.id for r in refs]
    tagged = lambda t: set(ns["tags"](t, "ears"))

    def own(s):
        "The story, its criteria and the interactions that name it or one of them."
        crit = [k for k in kids(s) if g[k].kind == "acceptance_criterion"]
        return [s] + crit + sorted({k for p in [s] + crit for k in kids(p) if g[k].kind == "interaction"})

    def touched(s):
        "The components a story's slice changes: the user interface of its screens, the API and the models it uses."
        paths = {p for k in kids(s) if g[k].kind == "screen" for c in kids(k) if g[c].kind == "component" for p in g[c].owns}
        paths |= {OF[d[:6]] for k in own(s) for d in g[k].depends_on if d[:6] in OF} | {"src/api"}
        return sorted(paths)

    def code(path, s):
        return f"{path}/lib.rs" if LAYOUT == "shared" else f"{path}/{s.lower().replace('-', '_')}.rs"

    def home(k):
        "The component whose tests hold the test of an item."
        if g[k].kind == "invariant":
            return OF[k[:6]]
        for p in g[k].derives_from:
            if p in g and g[p].kind == "component":
                return g[p].owns[0]
        return "src/api"

    def test_of(k, s):
        "One test of the item, in a file of its own, written within the delivery of story `s`."
        exercised = [code(p, s) for p in touched(s)] if g[s].kind == "story" and k in own(s) else [code(home(k), s)]
        return f"{home(k)}/tests/{k.lower()}.rs", (f"t_{k}", exercised, [f"ears:{k}"] + [f"negative:{k}"] * bool(ns["ears"](g[k])[1]))

    def submission(o, h, files, tests, relist):
        "A submission under the handoff that lists its own tests and the accepted tests named, each with a fresh run."
        n = o.ns
        a = n["accepted"]()
        suite = [n["test"](id, p, list(c), list(tg)) for p, ts in tests.items() for id, c, tg in ts]
        files = dict(files)
        for p, ts in tests.items(): files.setdefault(p, "t" + n["hash_json"](ts)[:7])
        suite += [t for t in a.tests if t.id in relist and t.artifact not in files]
        relied = {p for t in suite for p in [t.artifact] + t.exercises} - set(files)
        role = lambda p: "test" if "/tests/" in p else "code"
        rows = [n["artifact"](p, hsh, role(p), *(("opus", "claude") if role(p) == "test" else ("astra", "gpt"))) for p, hsh in files.items()]
        rows += [v for v in a.artifacts if v.ref in relied]
        for v in rows:
            before = next((o.content[(u.ref, u.rev)] for u in a.artifacts if u.ref == v.ref), None)
            o.content.setdefault((v.ref, v.rev), before or {"signatures": [], "assertions": [], "plan": None})
        s = n["submission"]("0.4.0", h.work_id, False, None, [], [], rows, [], suite)
        s.input_revisions = h.slice.items
        digest, scoped = n["inputs_digest"](s), n["runners"](s)
        unit = next((r.id for r in scoped if r.family == "tests"), None)
        s.runs = [n["run_outcome"](t.id, "pass", unit, digest) for t in suite]
        s.runner_outcomes = [n["runner_outcome"](r.id, "pass", digest) for r in scoped]
        s.ci_evidence = True
        return s

    def hand(o, roots):
        o.drafts.append(o.ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
        u = o.ns["generate"]("handoff", "system", [o.ns["ref"](o.ns["current"](k)) for k in roots])
        assert u.outcome == "ok", (roots, u.outcome)
        return o.work[-1], o.packs[-1]

    def snapshot(o):
        return copy.deepcopy(o.dump())

    def restore(o, state):
        o.__dict__.update(copy.deepcopy(state))

    def deliver(o, s, n):
        """Deliver story `s` as delivery `n`. Under today's rules the handoff governs what the rules ask for: the
        search starts from the story with its criteria and interactions and adds what `scope` finds missing."""
        nn = o.ns
        a = nn["accepted"]()
        have = {k for t in a.tests for k in tagged(t)}
        base = {code(p, s): f"h{n}" for p in touched(s)} if g[s].kind == "story" else {}
        known = {v.ref for v in a.artifacts}
        state = snapshot(o)
        roots, need_more = ([s], set()) if TRIAL else (own(s), set())
        for attempt in range(8):
            restore(o, state)
            h, pack = hand(o, roots)
            crit = set(h.criteria) | need_more
            new = sorted(k for k in crit if k not in have)
            tests = dict(test_of(k, s) for k in new)
            tests = {p: [t] for p, t in tests.items()}
            # a test needs code to run on: an item whose component the story leaves alone forces a file there
            forced = {c for ts in tests.values() for t in ts for c in t[1]} - set(base) - known
            files = base | {c: f"h{n}" for c in forced}
            if TRIAL:
                sub = submission(o, h, files, tests, ())
                b = nn["overlay"](a, sub)
                relist = {t.id for t in nn["kept"](a, b, nn["live_graph"]())} | {t.id for t in a.tests if tagged(t) & crit}
            else:
                relist = {t.id for t in a.tests if tagged(t) & crit}
                for _ in range(40):                                  # what `impact` reaches grows with what is listed
                    sub = submission(o, h, files, tests, relist)
                    b = nn["overlay"](a, sub)
                    actual = nn["basis"](nn["impact"](sub, a, b, nn["live_graph"]()), nn["live_graph"]())
                    more = {t.id for t in a.tests if tagged(t) & actual} - relist
                    if not more: break
                    relist |= more
                need = {k for k in actual if nn["is_ears"](g[k])} | set(h.criteria)
                inside = nn["basis"](set(ids(h.slice.items)), nn["live_graph"]())
                missing = actual - inside
                above = {m: nn["basis"]({m}, nn["live_graph"]()) for m in missing}
                rank = lambda k: (nn["is_ears"](g[k]), k)          # of two items that hold each other, the one with the test
                lowest = {m for m in missing if not any(m in above[x] and (x not in above[m] or rank(x) > rank(m)) for x in missing - {m})}
                if lowest - set(roots) or need - crit:
                    roots = sorted(set(roots) | lowest); need_more |= need
                    continue
            sub = submission(o, h, files, tests, relist)
            verdict = nn["check_submission"](sub)
            if verdict == "accept":
                break
            found = [(f.check, f.detail if isinstance(f.detail, str) else f.detail[0], [u.ref for u in f.subjects][:3]) for f in o.log[-1].checks[-1].findings]
            print("   refused", attempt, found[:6], flush=True)
            if not TRIAL and any(d == "refresh" for c, d, subj in found):
                gg = nn["live_graph"](); b2 = nn["overlay"](a, sub)
                act = nn["basis"](nn["impact"](sub, a, b2, gg), gg)
                print("     current", nn["slice_current"](h, gg, a), "| outside", sorted(act - nn["basis"](set(ids(h.slice.items)), gg))[:12], flush=True)
            asked = {r for c, d, subj in found if c == "coverage" for r in subj if r in g}
            if not asked - need_more: raise SystemExit(f"{s}: no way found: {found}")
            need_more |= asked
            if not TRIAL: roots = sorted(set(roots) | asked)
        else:
            raise SystemExit(f"{s}: not accepted in eight attempts")
        done = o.work[-1]
        ended = sorted(sim.unreviewed(o))
        o.reconcile(reviews=[o.reply(nn["ref"](x)) for x in nn["active"]() if x.lifecycle == "current" and not nn["latest_review"](x)])
        answers = sorted(getattr(done, "criteria", None) or crit) if TRIAL else sorted(need)
        row = dict(story=s, governed=len(roots), governed_beyond_the_story=sorted(set(roots) - set(own(s))),
                   slice=len(h.slice.items), criteria=len(h.criteria), answers_for=len(answers), answers=answers,
                   own=len([k for k in own(s) if nn["is_ears"](g[k])]), tests_written=len(new), written=new,
                   tests_run_again=len(relist), files_changed=len(files), files_forced=sorted(forced), write_scope=sorted(h.write_scope),
                   pack=size(o, pack), reviews_ended=len(ended), attempts=attempt + 1, with_evidence=len(evidence(o)))
        return row

    def evidence(o):
        nn = o.ns; gg, a = nn["live_graph"](), nn["accepted"]()
        return sorted(k for k in EARS if k in gg and nn["linked"](gg[k], gg, a))

    def reach(o):
        "For each item in turn: the items whose evidence ends when its meaning changes."
        state, before, out = snapshot(o), set(evidence(o)), {}
        for k in sorted(g)[::10 if "sample" in sys.argv else 1]:
            restore(o, state)
            text = g[k].text
            try:
                o.change(k, (text[:-1] if text.endswith(".") else text) + " at once.")
            except AssertionError as x:
                out[k] = None; continue
            out[k] = sorted(before - set(evidence(o)) - {k})
            if len(out) % 20 == 0 or "sample" in sys.argv:
                print(f"   {len(out)} items changed, the last one {k}: {len(out[k]) if out[k] is not None else 'refused'}", flush=True)
        restore(o, state)
        return out


    rows = []
    print(f"{os.path.basename(os.environ['TEXT'])} | layout {LAYOUT} | {'trial' if TRIAL else 'today'} | loaded in {time.time() - T0:.0f} s", flush=True)
    def again(o):
        "The developer's tool after a delivery: one direct submission that runs every accepted test again and changes no file."
        state = snapshot(o)
        try:
            o.submit({})
        except (AssertionError, SystemExit) as x:
            why = [(f.check, f.detail if isinstance(f.detail, str) else f.detail[0], [u.ref for u in f.subjects][:3]) for f in o.log[-1].checks[0].findings]
            restore(o, state)
            return dict(accepted=False, why=why)
        ended = sorted(sim.unreviewed(o))
        o.reconcile(reviews=[o.reply(ns["ref"](x)) for x in ns["active"]() if x.lifecycle == "current" and not ns["latest_review"](x)])
        return dict(accepted=True, tests=len(ns["accepted"]().tests), reviews_ended=len(ended), with_evidence=len(evidence(o)))

    for n, s in enumerate(STORIES, 1):
        t = time.time()
        r = deliver(e, s, n); rows.append(r)
        print(f"{n:2} {s}: governs {r['governed']:2} | slice {r['slice']:3} | answers for {r['answers_for']:2} (own {r['own']}) | writes {r['tests_written']:2} tests | runs again {r['tests_run_again']:2} | "
              f"forced files {len(r['files_forced'])} | pack {r['pack']['all']:3} items {r['pack']['bytes']:5} bytes | reviews ended {r['reviews_ended']} | {time.time() - t:.0f} s", flush=True)
        if "rerun" in sys.argv:
            r["rerun"] = again(e)
            print("   every test again:", r["rerun"], flush=True)
    proven = evidence(e)
    after_stories = dict(with_evidence=proven, without_evidence=sorted(set(EARS) - set(proven)))
    print("after the stories: items with evidence", len(proven), "of", len(EARS), "| without", after_stories["without_evidence"], flush=True)
    def spread(o, label):
        t = time.time()
        got = reach(o)
        n = [len(v) for v in got.values() if v is not None]
        print(f"{label}: one changed item ends the evidence of: mean {sum(n) / len(n):.1f}, most {max(n)}, of {len(evidence(o))} proven | {time.time() - t:.0f} s", flush=True)
        return got

    after_stories["reach"] = None
    after = snapshot(e)
    closing = []
    skipped = set()
    if "close" in sys.argv:                 # each product requirement still without evidence is then governed alone
        while True:
            left = [k for k in sorted(set(EARS) - set(evidence(e))) if k.startswith("PRD") and k not in skipped]
            if not left: break
            t = time.time(); n += 1
            state = snapshot(e)
            try:
                r = deliver(e, left[0], n); closing.append(r)
            except SystemExit as x:
                restore(e, state); skipped.add(left[0]); print("  ", str(x)[:160], flush=True); continue
            print(f"{n:2} {left[0]}: governs {r['governed']:2} | slice {r['slice']:3} | answers for {r['answers_for']:2} | writes {r['tests_written']:2} tests | runs again {r['tests_run_again']:2} | "
                  f"forced files {len(r['files_forced'])} | pack {r['pack']['all']:3} items {r['pack']['bytes']:5} bytes | reviews ended {r['reviews_ended']} | {time.time() - t:.0f} s", flush=True)
    left = sorted(set(EARS) - set(evidence(e)))
    if left:                                # what is left then comes in one direct submission by the developer
        tests, tested = {}, {k for t in ns["accepted"]().tests for k in tagged(t)}
        for k in left:
            if k not in tested:
                path, t = test_of(k, k); tests[path] = [t]
        known = {v.ref for v in ns["accepted"]().artifacts}
        files = {c: "hd" for ts in tests.values() for t in ts for c in t[1] if c not in known}
        e.submit(files, tests=tests)
        ended = sorted(sim.unreviewed(e))
        e.reconcile(reviews=[e.reply(ns["ref"](x)) for x in ns["active"]() if x.lifecycle == "current" and not ns["latest_review"](x)])
        closing.append(dict(story="direct", governed=0, answers_for=len(getattr(e.work[-1], "criteria", None) or []), tests_written=len(tests), written=sorted(set(left) - tested),
                            tests_run_again=len(ns["accepted"]().tests) - len(tests), files_forced=sorted(files), pack=dict(all=0, bytes=0), reviews_ended=len(ended)))
        print(f"direct: answers for {closing[-1]['answers_for']} | writes {len(tests)} tests | runs again {closing[-1]['tests_run_again']} | reviews ended {len(ended)}", flush=True)
    proven = evidence(e)
    out = dict(text=os.path.basename(os.environ["TEXT"]), layout=LAYOUT, trial=TRIAL, deliveries=rows, closing=closing, after_stories=after_stories, ears=len(EARS),
               with_evidence=proven, without_evidence=sorted(set(EARS) - set(proven)), reach_at_the_end=None)

    def save():
        out["seconds"] = round(time.time() - T0)
        json.dump(out, open(OUT, "w"), indent=1)

    save()                                  # the deliveries first: a reach count is long on the canon
    if "reach" in sys.argv:
        end = snapshot(e)
        restore(e, after)
        after_stories["reach"] = spread(e, "after the stories")
        restore(e, end)
        save()
    if "reach-end" in sys.argv:
        out["reach_at_the_end"] = spread(e, "at the end")
        save()
    print(f"done in {time.time() - T0:.0f} s", flush=True)


def two():
    h, source = harness()
    TRIAL = "def proves(" in source
    lib, t1f, t2f, t0f = "src/b/lib.rs", "src/b/tests/one.rs", "src/b/tests/two.rs", "src/b/tests/req.rs"
    one = {t1f: [("t_one", [lib], ["ears:USM-003"])]}
    two = {t2f: [("t_two", [lib], ["ears:USM-005"])]}
    req = {t0f: [("t_req", [lib], ["ears:PRD-001"])]}

    def shop():
        e = h.project(source)
        e.add("USM-003", "acceptance_criterion", ["USM-002"], "When a user saves a contact, the system shall show it in the list.")
        e.add("USM-004", "story", ["USM-001"])
        e.add("USM-005", "acceptance_criterion", ["USM-004"], "When a user deletes a contact, the system shall ask once.")
        e.add("UX-002", "screen", ["USM-004"])
        e.files["SYS-004"] = e.item("SYS-004", "component", ["SYS-001", "UX-001", "UX-002"], owns=["src/b"], depends_on=[])
        h.full_pass(e, decisions=[e.decision("accept", ["SYS-004"])])
        return e

    def found(e):
        return [(f.check, f.detail if isinstance(f.detail, str) else f.detail[0], [u.ref for u in f.subjects][:2]) for f in e.log[-1].checks[0].findings]

    def attempt(e, label, *a, **k):
        try:
            e.submit(*a, **k); print(f"   {label}: accepted"); return True
        except AssertionError as x:
            print(f"   {label}: refused {found(e)}"); return False

    def status(e, k):
        return e.ns["status"](e.ns["current"](k), e.ns["findings_about"](e.ns["current"](k)))

    def evidence(e, k):
        ns = e.ns
        return sorted(t.id for t in ns["linked"](ns["live_graph"]()[k], ns["live_graph"](), ns["accepted"]()))

    def raw(e, hh, files, tests, relist):
        """A submission under handoff `hh` that lists only the accepted tests `relist` beside its own."""
        ns = e.ns
        a = ns["accepted"]()
        suite = [ns["test"](id, p, list(code), list(tags)) for p, ts in tests.items() for id, code, tags in ts]
        files = dict(files)
        for p, ts in tests.items(): files.setdefault(p, "t" + ns["hash_json"](ts)[:7])
        suite += [t for t in a.tests if t.id in relist]
        relied = {p for t in suite for p in [t.artifact] + t.exercises} - set(files)
        role = lambda p: "test" if "/tests/" in p else "code"
        rows = [ns["artifact"](p, hsh, role(p), *(("opus", "claude") if role(p) == "test" else ("astra", "gpt"))) for p, hsh in files.items()]
        rows += [v for v in a.artifacts if v.ref in relied]
        for v in rows:
            before = next((e.content[(u.ref, u.rev)] for u in a.artifacts if u.ref == v.ref), None)
            e.content.setdefault((v.ref, v.rev), before or {"signatures": [], "assertions": [], "plan": None})
        s = ns["submission"]("0.4.0", hh.work_id, False, None, [], [], rows, None, suite)
        s.input_revisions = hh.slice.items
        digest = ns["inputs_digest"](s)
        s.runs = [ns["run_outcome"](t.id, "pass", "unit", digest) for t in suite]
        s.runner_outcomes = [ns["runner_outcome"](r.id, "pass", digest) for r in ns["runners"](s)]
        s.ci_evidence = True
        return ns["check_submission"](s)

    print("TEXT:", os.path.basename(os.environ["TEXT"]), "(trial)" if TRIAL else "(canon)")
    e = shop(); ns = e.ns
    print("1. The handoff of story one, governed by the story alone")
    h1 = h._hand(e, "USM-002")
    print("   criteria", h1.criteria, "| write scope", h1.write_scope, "| slice", len(h1.slice.items), "items | pack", len(h1.pack.targets), "targets,", len(h1.pack.near), "near,", len(h1.pack.common), "common")
    print("2. Story one, with a test of its own criterion alone")
    ok = attempt(e, "under the story's handoff", {lib: "h1"}, under=h1, tests=one)
    if not ok:
        e = shop()
        attempt(e, "under a handoff of story and criterion, with a test of the requirement above too", {lib: "h1"}, under=h._hand(e, "USM-002", "USM-003"), tests={**one, **req})
    base = copy.deepcopy(e.dump())
    print("   evidence of USM-003:", evidence(e, "USM-003"), "| of PRD-001:", evidence(e, "PRD-001"))
    print("3. Story two changes the same file, under a handoff governed by story two alone")
    h2 = h._hand(e, "USM-004") if TRIAL else h._hand(e, "USM-004", "USM-005")
    print("   criteria", h2.criteria, "| slice", len(h2.slice.items), "items | pack", len(h2.pack.targets), "targets,", len(h2.pack.near), "near")
    v = raw(e, h2, {lib: "h2"}, two, relist=())
    print("   it lists no test of story one:", v, found(e))
    e.__dict__.update(copy.deepcopy(base)); h2 = h._hand(e, "USM-004") if TRIAL else h._hand(e, "USM-004", "USM-005")
    ok = attempt(e, "it runs story one's test again", {lib: "h2"}, under=h2, tests=two)
    if not ok:
        e.__dict__.update(copy.deepcopy(base))
        h2 = h._hand(e, "USM-004", "USM-005", "USM-003")
        print("   a handoff that also governs story one's criterion: criteria", h2.criteria, "| slice", len(h2.slice.items), "| pack", len(h2.pack.targets), len(h2.pack.near))
        attempt(e, "under that handoff", {lib: "h2"}, under=h2, tests=two)
    both = copy.deepcopy(e.dump())
    print("   evidence of USM-003:", evidence(e, "USM-003"), "| of USM-005:", evidence(e, "USM-005"))
    print("4. Story two's criterion then changes its meaning")
    e.change("USM-005", "When a user deletes a contact, the system shall ask twice.")
    print("   evidence of USM-003:", evidence(e, "USM-003"), "| of USM-005:", evidence(e, "USM-005"))
    print("5. Story two breaks story one's test")
    e.__dict__.update(copy.deepcopy(base)); h2 = h._hand(e, "USM-004") if TRIAL else h._hand(e, "USM-004", "USM-005", "USM-003")
    attempt(e, "story one's test fails on the new code", {lib: "h2"}, under=h2, tests=two, failing=("t_one",))
    print("6. Story two rewrites story one's test file")
    e.__dict__.update(copy.deepcopy(base)); h2 = h._hand(e, "USM-004") if TRIAL else h._hand(e, "USM-004", "USM-005")
    attempt(e, "story one's test moved into a rewritten file", {lib: "h2"}, under=h2,
            tests={t1f: [("t_one", [lib], ["ears:USM-003"]), ("t_two", [lib], ["ears:USM-005"])]})
    print("7. The requirement above both stories")
    if not TRIAL:
        print("   today it is proven with the first story, in step 2")
    for label, state in (("after story one only", base), ("after both stories", both)) if TRIAL else ():
        e.__dict__.update(copy.deepcopy(state))
        hr = h._hand(e, "PRD-001")
        print(f"   {label}: criteria", hr.criteria)
        attempt(e, "a test that names the requirement", {}, under=hr, tests=req)
    print("8. A plan with no code")
    e = shop()
    attempt(e, "a plan that cites the two stories", {"plan.md": "p1"}, plan={"plan.md": ["USM-002", "USM-004"]})
    print("9. A direct fix with code and no test, where no accepted test runs on it")
    e = shop()
    attempt(e, "code alone", {lib: "h1"})
    print("10. A handoff drawn before another delivery lands on the same component")
    e = shop()
    ha = h._hand(e, "USM-002") if TRIAL else h._hand(e, "USM-002", "USM-003")
    hb = h._hand(e, "USM-004") if TRIAL else h._hand(e, "USM-004", "USM-005", "USM-003")
    if TRIAL: e.submit({lib: "h1"}, under=ha, tests=one)
    else: e.submit({lib: "h1"}, under=ha, tests={**one, **req})
    print("   still current:", e.ns["slice_current"](hb, e.ns["live_graph"](), e.ns["accepted"]()))


def tight():
    ex, sim, e = load(); ns = e.ns
    g = ns["live_graph"]()
    kids = lambda p: [k for k, i in g.items() if p in i.derives_from]
    size = lambda ks: sum(len(getattr(g[k], "title", None) or "") + len(g[k].text) + 60 for k in ks)
    tier = ns["tier"]
    def down(s):
        out, todo = set(), [s]
        while todo:
            k = todo.pop()
            if k not in out:
                out.add(k); todo += kids(k)
        return out
    def context_of(k):
        "The bounded context a model item belongs to."
        while g[k].kind != "bounded_context":
            k = next(p for p in g[k].derives_from if p.startswith("DOM"))
        return k
    rows = []
    for s in sorted(k for k, i in g.items() if i.kind == "story"):
        crit = [k for k in kids(s) if g[k].kind == "acceptance_criterion"]
        own = {s, *crit} | {k for p in [s] + crit for k in kids(p) if g[k].kind == "interaction"}
        screens = {k for k in kids(s) if g[k].kind == "screen"}
        ui = {c for k in screens for c in kids(k) if g[c].kind == "component"}
        x = own | screens | ui | ns["proves"]({s}, g)
        one = x | ns["near"](x, "system", g)
        hosts = {c for k in own for d in g[k].depends_on if d.startswith("DOM")
                 for c in kids(context_of(d)) if g[c].kind == "component"} | {d for c in ui for d in g[c].depends_on}
        x2 = x | hosts
        two = x2 | ns["near"](x2, "system", g)
        by = lambda ks: {t: sum(1 for k in ks if tier(k) == t) for t in ("intent", "prd", "domain", "usm", "ux", "system")}
        rows.append(dict(story=s, one=len(one), one_bytes=size(one), written=sorted(ui), with_hosts=len(two), with_hosts_bytes=size(two),
                         hosts=sorted(hosts), by_tier=by(two)))
        print(s, "one step:", len(one), size(one), "| with the components it writes", sorted(hosts), ":", len(two), size(two), by(two))
    json.dump(rows, open(sys.argv[2], "w"), indent=1)
    med = lambda xs: sorted(xs)[len(xs) // 2]
    print("median one step", med([r["one"] for r in rows]), med([r["one_bytes"] for r in rows]), "| with hosts", med([r["with_hosts"] for r in rows]), med([r["with_hosts_bytes"] for r in rows]),
          "| all", len(g), size(g))


def collect():
    TIER = {"DOM": "domain", "INT": "intent", "PRD": "product", "SYS": "system design", "USM": "story map", "UX-": "UX"}
    def summary(reach, of):
        "One changed item ends the evidence of so many others: over all items and by the tier of the changed item."
        n = {k: len(v) for k, v in sorted(reach.items()) if v is not None}
        by = {}
        for k, x in n.items():
            by.setdefault(TIER[k[:3]], []).append(x)
        def middle(v):
            v, h = sorted(v), len(v) // 2
            m = v[h] if len(v) % 2 else (v[h - 1] + v[h]) / 2
            return int(m) if m == int(m) else m
        tenth = sorted(n) if len(n) <= 13 else sorted(n)[::10]
        return dict(of=of, items_changed=len(n), mean=round(sum(n.values()) / len(n), 1), most=max(n.values()), least=min(n.values()),
                    by_tier={t: dict(items=len(v), mean=round(sum(v) / len(v), 1), median=middle(v), most=max(v)) for t, v in by.items()},
                    every_tenth_item={k: n[k] for k in tenth})
    def brief(r):
        "A closing delivery: its counts."
        row = {k: v for k, v in r.items() if not isinstance(v, list) and k != "attempts"}
        row.update({k + "_count": len(r[k]) for k in ("written", "governed_beyond_the_story", "files_forced") if k in r})
        return row
    out = {"note": "Results of 2026-12-25-d57-story-delivery-measure.py. `today` is the canon of D57 (79c3870), `trial` the text "
                   "story-delivery.md of 2026-12-25-d57-trials.py. Reach: each item changed in turn, the other statements whose evidence ends. "
                   "`items_changed` says how many were changed: all 121, or every tenth in order (13) where the full count was too slow. "
                   "`every_tenth_item` gives the count for those thirteen in every run."}
    for arg in sys.argv[4:]:
        label, path = arg.split("=", 1)
        R = json.load(open(path))
        run = dict(text=R["text"], layout=R["layout"], trial=R["trial"], ears=R["ears"],
                   deliveries=[{k: v for k, v in r.items() if k != "attempts"} for r in R["deliveries"]],
                   after_stories={k: R["after_stories"][k] for k in ("with_evidence", "without_evidence")},
                   closing=[brief(r) for r in R["closing"]], with_evidence_at_the_end=len(R["with_evidence"]))
        if R["after_stories"].get("reach"):
            run["reach_after_stories"] = summary(R["after_stories"]["reach"], len(R["after_stories"]["with_evidence"]))
        if R.get("reach_at_the_end"):
            run["reach_at_the_end"] = summary(R["reach_at_the_end"], len(R["with_evidence"]))
        out[label] = run
    out["one step out"] = [{k: v for k, v in r.items() if k not in ("written", "by_tier")} for r in json.load(open(sys.argv[3]))]
    json.dump(out, open(sys.argv[2], "w"), indent=1)
    print("written", sys.argv[2], "|", ", ".join(k for k in out if k not in ("note", "one step out")))


def figure():
    A, B, C = (json.load(open(p)) for p in sys.argv[2:5])
    W, H = 1280, 812
    INK, MUTED, HAIR, GRID = "#1a1a1a", "#5a5a5a", "#e6e4e0", "#eeece8"
    DARK, MID = "#3d3d3d", "#8f8b84"
    CRIM, CRIM_TEXT = "#e84057", "#7d1330"
    out = []
    add = out.append
    N = len(C["deliveries"])
    add(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
    <title id="t">One story at a time: what each delivery answers for, reads and leaves proven</title>
    <desc id="d">Three line charts over thirteen stories delivered one after another on a test project of 121 items. Under today's rules with one code file per component, the items a story's handoff answers for grow from {A["deliveries"][0]["answers_for"]} to {A["deliveries"][-1]["answers_for"]} and the items it reads from {A["deliveries"][0]["pack"]["all"]} to {A["deliveries"][-1]["pack"]["all"]}. With a file per story the handoff stays small but only {B["deliveries"][-1]["with_evidence"]} of 52 items keep their evidence. In the trial a story answers for {min(r["answers_for"] for r in C["deliveries"])} to {max(r["answers_for"] for r in C["deliveries"])} items, reads {min(r["pack"]["all"] for r in C["deliveries"])} to {max(r["pack"]["all"] for r in C["deliveries"])} and {C["deliveries"][-1]["with_evidence"]} items have evidence at the end.</desc>
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Oswald:wght@500;600&amp;display=swap');
    text{{font-family:Inter,"Helvetica Neue",Arial,sans-serif;font-size:13.5px;fill:{INK};font-feature-settings:"cv08"}}
    .ttl{{font-family:Oswald,"Arial Narrow",sans-serif;font-weight:600;font-size:24px;letter-spacing:.04em;fill:#0a0a0a}}
    .kick{{font-family:Oswald,"Arial Narrow",sans-serif;font-weight:500;font-size:13.5px;letter-spacing:.08em;fill:{MUTED}}}
    .ph{{font-family:Oswald,"Arial Narrow",sans-serif;font-weight:600;font-size:16px;letter-spacing:.06em;fill:{INK}}}
    .mut{{fill:{MUTED}}}
    .num{{font-weight:600;font-variant-numeric:tabular-nums}}
    .ax{{fill:{MUTED};font-variant-numeric:tabular-nums}}
    .end{{text-anchor:end}}
    .mid{{text-anchor:middle}}
    </style>
    <rect width="{W}" height="{H}" fill="#ffffff"/>
    <text class="kick" x="40" y="42">D57 TRIAL · NOT APPLIED</text>
    <text class="ttl" x="40" y="74">ONE STORY AT A TIME</text>
    <text class="mut" x="40" y="98">Thirteen stories delivered one after another on the test project (121 items, 52 of them testable statements). Each point is one delivery.</text>''')

    # legend, one row
    lx, ly = 40, 132
    for label, color, dash, wid in (("Today, one code file per component", DARK, "", 2), ("Today, a file per story", MID, "6 4", 2), ("Trial: a delivery answers for its own slice and keeps the rest passing", CRIM, "", 3)):
        add(f'<path d="M{lx} {ly-4} h34" stroke="{color}" stroke-width="{wid}" fill="none"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
        add(f'<circle cx="{lx+17}" cy="{ly-4}" r="4" fill="{color}" stroke="#fff" stroke-width="2"/>')
        add(f'<text x="{lx+44}" y="{ly}">{label}</text>')
        lx += 44 + 7.2 * len(label) + 36

    PW, PH, TOP, GAP, LEFT = 344, 400, 210, 54, 76

    def panel(n, head, sub, top, series, ticks, notes, ref=None):
        px = LEFT + n * (PW + GAP)
        x = lambda i: px + i * PW / (N - 1)
        y = lambda v: TOP + PH - v * PH / top
        add(f'<text class="ph" x="{px-36}" y="{TOP-44}">{head}</text>')
        add(f'<text class="mut" x="{px-36}" y="{TOP-24}">{sub}</text>')
        for v in ticks:
            add(f'<path d="M{px} {y(v):.1f} h{PW}" stroke="{GRID if v else "#b9b5ad"}" stroke-width="1"/>')
            add(f'<text class="ax end" x="{px-10}" y="{y(v)+4.5:.1f}">{v}</text>')
        for i in (0, 3, 6, 9, 12):
            add(f'<text class="ax mid" x="{x(i):.1f}" y="{TOP+PH+22}">{i+1}</text>')
        add(f'<text class="mut mid" x="{px+PW/2}" y="{TOP+PH+44}">delivery</text>')
        if ref:
            vals, label = ref
            pts = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(vals))
            add(f'<polyline points="{pts}" fill="none" stroke="#b9b5ad" stroke-width="1.5" stroke-dasharray="2 4"/>')
        for vals, color, dash, wid in series:
            pts = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(vals))
            add(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{wid}" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
            for i, v in enumerate(vals):
                add(f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="{4 if i in (0, N-1) else 2.5}" fill="{color}" stroke="#fff" stroke-width="{2 if i in (0, N-1) else 1}"/>')
        for i, v, text, dy, anchor in notes:
            cls = "num end" if anchor == "end" else "num"
            add(f'<text class="{cls}" x="{x(i) + (-10 if anchor == "end" else 10):.1f}" y="{y(v)+dy:.1f}">{text}</text>')

    def col(d, f):
        return [f(r) for r in d["deliveries"]]


    ans = [col(d, lambda r: r["answers_for"]) for d in (A, B, C)]
    own = col(C, lambda r: r["own"])
    read = [col(d, lambda r: r["pack"]["all"]) for d in (A, B, C)]
    have = [col(d, lambda r: r["with_evidence"]) for d in (A, B, C)]
    style = ((DARK, "", 2), (MID, "6 4", 2), (CRIM, "", 3))
    ser = lambda cols: [(v, *s) for v, s in zip(cols, style)]
    panel(0, "WHAT A STORY'S HANDOFF ANSWERS FOR", "statements it must prove, of 52. Dotted: its own", 52, ser(ans), (0, 13, 26, 39, 52),
          [(0, ans[0][0], str(ans[0][0]), -10, "start"), (N-1, ans[0][-1], str(ans[0][-1]), 4.5, "start"), (N-1, ans[1][-1], str(ans[1][-1]), 4.5, "start"),
           (N-1, ans[2][-1], str(ans[2][-1]), -6, "start"), (0, ans[2][0], str(ans[2][0]), -10, "start")], ref=(own, "its own"))
    panel(1, "WHAT IT READS", "items in the handoff's pack, of 121", 121, ser(read), (0, 30, 60, 90, 121),
          [(0, read[0][0], str(read[0][0]), -10, "start"), (N-1, read[0][-1], str(read[0][-1]), 4.5, "start"), (N-1, read[1][-1], str(read[1][-1]), -3, "start"),
           (N-1, read[2][-1], str(read[2][-1]), 13, "start"), (0, read[2][0], str(read[2][0]), 20, "start")])
    panel(2, "WHAT STAYS PROVEN", "statements with evidence after the delivery, of 52", 52, ser(have), (0, 13, 26, 39, 52),
          [(N-1, have[0][-1], str(have[0][-1]), 4.5, "start"), (N-1, have[1][-1], str(have[1][-1]), 4.5, "start"), (N-1, have[2][-1], str(have[2][-1]), 4.5, "start")])

    fy = TOP + PH + 86
    add(f'<path d="M40 {fy-22} H{W-40}" stroke="{HAIR}"/>')
    foot = [
        f"Today a story's handoff must answer for every testable statement above the components it touches. With one code file per component it must also govern",
        f"its neighbours, and by the thirteenth story it reads {read[0][-1]} of 121 items. With a file per story the handoff stays small, and every delivery ends the evidence",
        f"of the stories before it: {have[1][-1]} of 52 statements are proven at the end. A rerun of every test after each delivery brings it back from the third story on, as on the dark line.",
        f"In the trial the {52 - have[2][-1]} statements left at the end are the product and system requirements above the stories, one UX constraint and one rule no story depends on.",
        f"Today the first story has to prove most of them before the product exists: its delivery writes {A['deliveries'][0]['tests_written']} tests, {A['deliveries'][0]['own']} of them its own. In the trial a delivery that governs them does.",
        "Source: v04/archive/2026-12-25-d57-story-delivery-measure.py on the canon of D57 and on the trial text. One synthetic project. The harness plays the developer's tools.",
    ]
    for i, line in enumerate(foot):
        add(f'<text class="{"mut" if i == len(foot) - 1 else ""}" x="40" y="{fy + i * 22}">{line}</text>')
    add("</svg>")
    open(sys.argv[5], "w", encoding="utf-8").write("\n".join(out))
    print("written", sys.argv[5])


{"stories": stories, "two": two, "tight": tight, "figure": figure, "collect": collect}[MODE]()
