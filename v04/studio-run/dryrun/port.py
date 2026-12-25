"""Holds the rules that the engine port note states for decisions against the specification, on the open fixture project: every
action on every entry with several reasons, deciders and redirects, alone and in pairs.

    python3 dryrun/port.py COMMIT HARNESS"""
import copy, itertools, pathlib, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import attention, engine, fixtures, studio                          # noqa: E402


def main(canon, harness):
    with tempfile.TemporaryDirectory() as tmp:
        pj = fixtures.build(f"{tmp}/open", canon, harness)
        view, ns = attention.project(pj), pj.ns
        singles = [{"entry_id": q["id"], "action": a, "by": by, "reason": why, "redirect": list(r)}
                   for q in view["entries"] for a in ("accept", "reject", "defer", "remove") for by, why in (("I", "So."), (" ", "So."), ("I", "\n"))
                   for r in ((), ("INT-003",), ("PRD-001", "INT-001"), ("INT-099",), ("INT-003", "x"))]

        def engine_takes(ds):
            """Whether I9 `decide` takes the batch. It runs on copies of the revisions' states, which are put back."""
            rows = [ns["decision"](id=None, targets=[], cites=None, **copy.deepcopy(d)) for d in ds]
            if not all(ns["valid"](d) for d in rows):
                return False
            targets = [k for d in rows for k in d.targets]
            entries = [d.entry_id for d in rows]
            return ns["unique"](targets) and ns["unique"](entries)

        def note_takes(ds):
            done = []
            for d in ds:
                if studio.broken(view, done, studio.entry(view, d["entry_id"]), d):
                    return False
                done.append(d)
            return True
        good = [d for d in singles if engine_takes([d])]
        wrong = [[d] for d in singles if note_takes([d]) != engine_takes([d])]
        firsts = {(d["entry_id"], d["action"]): d for d in good}.values()
        pairs = [list(p) for p in itertools.product(firsts, repeat=2)]
        wrong += [p for p in pairs if note_takes(p) != engine_takes(p)]
        print(f"{len(singles)} single decisions, {len(good)} of them taken, and {len(pairs)} pairs, {sum(map(engine_takes, pairs))} taken: {len(wrong)} differences")
        for w in wrong[:10]:
            print(w, "engine takes" if engine_takes(w) else "engine refuses")
        sys.exit(bool(wrong))


if __name__ == "__main__":
    engine.pinned()
    main(*sys.argv[1:])
