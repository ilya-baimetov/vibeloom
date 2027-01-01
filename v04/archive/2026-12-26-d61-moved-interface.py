"""A repair on the canon of D61: work may drop a signature that realizes an interface of another component.

    python3 -B v04/archive/2026-12-26-d61-moved-interface.py {v04} {out}
    python3 -B {out}/moved-interface-fixtures.py {out}/moved-interface.md

The first writes `moved-interface.md` (the implementation), `moved-interface-methodology.md` (one sentence of M2 made
exact, by the ideation thread) and `moved-interface-fixtures.py` (the harness with the cases below). M2 counts the items that the signatures in a handoff's write scope realize among its near items, and M7 lets the
work link them. An interface is a common item of every handoff, and `pack.near` leaves out what is common. So D61 refused
the work with "refresh" where a component's code realizes an interface of another component, because the interface moved
there or because earlier work covered both, and a new handoff of the component met the same refusal. The canon of D60
took the work.
"""
import importlib.util
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

MOVED = [(
    "        allowed = need | {t.id for t in expected + h.pack.near if in_force([t]) and not is_ears(g[t.id])}\n",
    "        own = [t for t in h.pack.common if any(t.id in d.realizes for d in h.signatures)]\n"
    "        allowed = need | {t.id for t in expected + h.pack.near + own if in_force([t]) and not is_ears(g[t.id])}\n",
)]

# M2 Slice: the slice holds the basis of what a handoff adds as well (`generation_basis` captures it). Built by the
# checks thread: a criterion of the story depends on an invariant, the invariant's aggregate changes, and the handoff
# is no longer current
METHODOLOGY = [(
    "A handoff's slice adds the items that realize its governing items and the items those depend on.",
    "A handoff's slice adds the items that realize its governing items and the items those depend on, with the basis "
    "of both.",
)]

CASES = r'''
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
        assert "SYS-005" in ids(h.pack.common) - ids(h.pack.near) - ids(h.slice.items)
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


DROPPED = ("joined trial: a story may realize what its slice holds and not what its pack shows",)

NAMED = {
    "D61: a story may realize what its slice holds and not what its pack shows": (
        "for t in expected + h.pack.near + own if in_force([t])", "for t in expected + own if in_force([t])"),
    "D61: a component cannot let go of an interface that moved": (
        "for t in expected + h.pack.near + own if in_force([t])", "for t in expected + h.pack.near if in_force([t])"),
    "D61: a story may realize every interface that its pack shows": (
        "for t in h.pack.common if any(t.id in d.realizes for d in h.signatures)]", "for t in h.pack.common]"),
}
'''


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main(v04, out):
    v04, out = pathlib.Path(v04), pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    delivery = load("2026-12-25-d58-story-delivery-trial")
    read = lambda path: path.read_text(encoding="utf-8")
    text = delivery.apply(read(v04 / "vibeloom-implementation.md"), MOVED)
    (out / "moved-interface.md").write_text(text, encoding="utf-8")
    (out / "moved-interface-methodology.md").write_text(
        delivery.apply(read(v04 / "vibeloom-methodology.md"), METHODOLOGY), encoding="utf-8")
    harness = delivery.with_cases(read(HERE / "2026-12-25-d54-fixtures.py"), CASES)
    (out / "moved-interface-fixtures.py").write_text(harness, encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
