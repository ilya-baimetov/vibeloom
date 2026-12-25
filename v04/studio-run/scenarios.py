"""The hidden acceptance scenarios: their form, their hash and their sealed runs. Nothing here prints what a scenario says or
how it ended, because the operator reads neither before scoring.

    python3 scenarios.py form FILE                          counts them, checks their form and prints the hash
    python3 scenarios.py run FILE BINARY OUT [FIXTURES]     runs them and writes OUT, prints count and hash of OUT
    python3 scenarios.py open OUT                           scoring: prints the failures"""
import hashlib, json, pathlib, shutil, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
UNORDERED = {"items", "redirect", "impact"}
COMMANDS = {"list": 0, "show": 1, "decide": 2}          # further positional arguments after the project


def faults(rows, fixtures):
    "What keeps a list of scenarios from running, by number and never by content."
    out, ids = [], [r.get("id") for r in rows if isinstance(r, dict)]
    if len(set(ids)) != len(rows):
        out.append("the IDs are not distinct")
    for n, r in enumerate(rows, 1):
        try:
            if not (pathlib.Path(fixtures) / r["fixture"]).is_dir() or not r["fixture"]:
                out.append(f"{n}: unknown fixture")
            if not r["steps"] or not str(r["intent"]).strip() or not str(r["title"]).strip():
                out.append(f"{n}: a part is empty")
            for s in r["steps"]:
                if s["args"][0] not in COMMANDS or s["args"].count("PROJECT") != 1 or s["args"][1] != "PROJECT":
                    out.append(f"{n}: a command does not follow the port note")
                if s["exit"] not in (0, 1) or not isinstance(s.get("stdout", {}), dict):
                    out.append(f"{n}: an expectation does not follow the port note")
            if not all(v is None or isinstance(v, list) for v in r.get("files", {}).values()):
                out.append(f"{n}: a file expectation is no list and not null")
        except (KeyError, TypeError, IndexError):
            out.append(f"{n}: a field is missing or has another type")
    return out


def differs(want, got, at="", key=None):
    "Where an answer departs from the expectation. Keys that the expectation does not name are ignored."
    if isinstance(want, dict):
        if not isinstance(got, dict):
            return [f"{at}: no object"]
        return [d for k, v in want.items() for d in (differs(v, got[k], f"{at}.{k}", k) if k in got else [f"{at}.{k}: absent"])]
    if isinstance(want, list):
        if not isinstance(got, list) or len(want) != len(got):
            return [f"{at}: expected {len(want)} elements, got {len(got) if isinstance(got, list) else 'no list'}"]
        if key in UNORDERED:
            want, got = (sorted(x, key=lambda v: json.dumps(v, sort_keys=True)) for x in (want, got))
        return [d for i, (a, b) in enumerate(zip(want, got)) for d in differs(a, b, f"{at}[{i}]")]
    return [] if type(want) is type(got) and want == got else [f"{at}: expected {want!r}, got {got!r}"]


def files_of(d):
    return {p.relative_to(d).as_posix(): p.read_bytes() for p in sorted(pathlib.Path(d).rglob("*")) if p.is_file()}


def run_one(r, binary, fixtures):
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        d = pathlib.Path(tmp) / "project"
        shutil.copytree(pathlib.Path(fixtures) / r["fixture"], d)
        before = files_of(d)
        for n, s in enumerate(r["steps"], 1):
            try:
                p = subprocess.run([*binary, *(str(d) if a == "PROJECT" else a for a in s["args"])], capture_output=True, text=True, timeout=20, cwd=tmp)
            except subprocess.TimeoutExpired:
                return out + [f"step {n}: no end after 20 s"]
            if p.returncode != s["exit"]:
                out.append(f"step {n}: expected exit code {s['exit']}, got {p.returncode}")
            if "stdout" in s:
                try:
                    out += [f"step {n}{x}" for x in differs(s["stdout"], json.loads(p.stdout))]
                except json.JSONDecodeError:
                    out.append(f"step {n}: standard output is no JSON")
        after, named = files_of(d), r.get("files", {})
        for name, want in named.items():
            if want is None:
                out += [f"{name}: exists"] if name in after else []
            elif name not in after:
                out += [f"{name}: absent"] if want else []
            else:
                try:
                    out += [f"{name}{x}" for x in differs(want, [json.loads(line) for line in after[name].decode().splitlines() if line.strip()])]
                except (json.JSONDecodeError, UnicodeDecodeError):
                    out.append(f"{name}: a line is no JSON")
        out += [f"{k}: changed" for k in sorted(before.keys() | after.keys()) if k not in named and before.get(k) != after.get(k)]
    return out


def run(path, binary, out, fixtures):
    text = pathlib.Path(path).read_bytes()
    rows = [{"id": r["id"], "differences": run_one(r, binary, fixtures)} for r in json.loads(text)]
    body = json.dumps({"scenarios": hashlib.sha256(text).hexdigest(), "results": rows}, indent=1, ensure_ascii=False) + "\n"
    pathlib.Path(out).write_text(body, encoding="utf-8")
    return len(rows), hashlib.sha256(body.encode()).hexdigest()


def main(verb, path, *rest):
    fixtures = HERE / "inputs" / "fixtures"
    if verb == "form":
        text = pathlib.Path(path).read_bytes()
        try:
            rows = json.loads(text)
        except json.JSONDecodeError:
            sys.exit("the file is no JSON")
        bad = faults(rows, fixtures) if isinstance(rows, list) else ["the file holds no list"]
        print(f"{len(rows)} scenarios, sha256 {hashlib.sha256(text).hexdigest()}" + "".join(f"\n{b}" for b in bad))
        sys.exit(bool(bad))
    if verb == "run":
        n, seal = run(path, rest[0].split(), rest[1], rest[2] if len(rest) > 2 else fixtures)
        print(f"{n} scenarios run, results sealed as sha256 {seal}")
    elif verb == "open":
        rows = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))["results"]
        print(f"{sum(bool(r['differences']) for r in rows)} of {len(rows)} scenarios fail")
        for r in rows:
            for d in r["differences"]:
                print(f"{r['id']}: {d}")


if __name__ == "__main__":
    main(*sys.argv[1:])
