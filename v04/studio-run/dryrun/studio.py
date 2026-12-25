"""A stand-in for the application, written straight from the engine port note. The dry run uses it to try the scenario runner and
to hold the rules of the note against the specification. No role of the run sees it."""
import argparse, json, pathlib, sys


class Refusal(Exception):
    pass


def load(project):
    d = pathlib.Path(project) / ".vibeloom"
    if not d.is_dir():
        raise Refusal("no_project", f"{project} is no VibeLoom project.")
    path, waiting = d / "attention.json", d / "next-decisions.jsonl"
    if not path.is_file():
        raise Refusal("no_attention", "The engine has not answered yet.")
    try:
        view = json.loads(path.read_text(encoding="utf-8"))
        done = [json.loads(line) for line in waiting.read_text(encoding="utf-8").splitlines() if line.strip()] if waiting.is_file() else []
        view["entries"][0:0]
    except (ValueError, KeyError, TypeError):
        raise Refusal("damaged", "A file of the project cannot be read.") from None
    return view, done, waiting


def entry(view, id):
    for q in view["entries"]:
        if q["id"] == id:
            return q
    raise Refusal("no_entry", f"No open entry is called {id}.")


def known(view):
    return {k for q in view["entries"] for x in q["targets"] + q["refs"] for k in [x["id"], *x["derives_from"]]} | {
        k for q in view["entries"] for k in q["impact"] + [n["id"] for n in q["near"]]}


def broken(view, done, q, d):
    "The rule of the port note that a decision breaks, or None."
    names = lambda e: [(x["id"], x["revision"]) for x in e["targets"]]
    if d["action"] not in q["options"]:
        return "The entry does not offer this action."
    if not d["by"].strip() or not d["reason"].strip():
        return "Who decides and why must be said."
    if not set(d["redirect"]) <= known(view):
        return "An ID to work on again is unknown."
    if q["targets"] and d["action"] == "reject" and not d["redirect"]:
        return "A reject names what to work on again."
    if not q["targets"] and d["redirect"]:
        return "A decision on a report names nothing to work on again."
    if d["action"] == "accept" and d["redirect"] and q["type"] != "dispute":
        return "An accept names items only on a dispute."
    for other in done:
        if other["entry_id"] == q["id"] or set(names(q)) & set(names(entry(view, other["entry_id"]))):
            return "A decision on this entry or its target already waits."
    return None


def main():
    p = argparse.ArgumentParser(prog="studio")
    sub = p.add_subparsers(dest="command", required=True)
    for name, more in (("list", []), ("show", ["entry"]), ("decide", ["entry", "action"])):
        s = sub.add_parser(name)
        for a in ["project", *more]:
            s.add_argument(a)
    s.add_argument("--by", required=True)
    s.add_argument("--reason", required=True)
    s.add_argument("--redirect", action="append", default=[])
    a = p.parse_args()
    try:
        view, done, waiting = load(a.project)
        if a.command == "list":
            out = {"entries": [{k: q[k] for k in ("id", "type", "options", "reasons")} | {"items": [x["id"] for x in q["targets"] + q["refs"]]}
                               for q in view["entries"]]}
        elif a.command == "show":
            out = {"entry": entry(view, a.entry)}
        else:
            q, d = entry(view, a.entry), {"entry_id": a.entry, "action": a.action, "by": a.by, "reason": a.reason, "redirect": a.redirect}
            why = broken(view, done, q, d)
            if why:
                raise Refusal("refused", why)
            with waiting.open("a", encoding="utf-8") as f:
                f.write(json.dumps(d, ensure_ascii=False) + "\n")
            out = {"recorded": d}
    except Refusal as r:
        print(json.dumps({"error": {"code": r.args[0], "message": r.args[1]}}))
        sys.exit(1)
    print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
