"""What the developer's tools report about a Rust crate: files, tests, signatures, assertions, runs, build evidence."""
import hashlib, json, os, pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
ITEM_ID = r"[A-Z]+-\d{3,}"
TAG = re.compile(rf"(?<![\w-])(ears|negative):({ITEM_ID})(?![\w-])")
RESULT = re.compile(r"^test (\S+)(?: - should panic)? \.\.\. (ok|FAILED|ignored)")
BUILD_FILES = ("Cargo.toml", "Cargo.lock", "build.rs")
CRATES = ("contracts", "serde", "serde_json")
PLAN = "spec/plan.md"

CONVENTIONS = """# Conventions

These conventions bind the code and the tests to the tools that read them. They add no obligation of the product.

- The project is one Rust crate (edition 2021) at the project root. `src/lib.rs` declares its modules. A binary, where the design has one, is `src/main.rs` and only calls the library.
- A component's code lives in the folders and files it `owns`. The code of a folder component starts in `<folder>/mod.rs`.
- The tests of a folder component live in `<folder>/tests/`, one file per completion criterion, named by its ID in lower case: `tests/prd_001.rs` for PRD-001. A test that names several criteria stands in the file of one of them. `mod.rs` there declares each of these files (`mod prd_001;`) and holds no test itself. Helpers that several tests share stand there too, or in further files without tests. The component's `mod.rs` holds the line `#[cfg(test)] mod tests;`. No test stands anywhere else.
- The comment lines directly above a test, with no blank line between, name what it verifies: `// ears:PRD-001`. A test that triggers the unwanted condition of an `If` clause names the item twice: `// ears:PRD-002 negative:PRD-002`. Every test names at least one completion criterion and names no other tag.
- A test exercises the code of the folder its `tests` folder stands in. Where it exercises other files, a comment line says so: `// exercises: src/a/mod.rs src/b/mod.rs`.
- The manifest depends on `contracts = "0.6"` with its default features. Beyond it only `serde` (with `derive`) and `serde_json` are available. `Cargo.lock` is written by cargo and never by hand.
- A code contract is an attribute of the crate `contracts` whose last argument is the ID of the item it enforces: `#[ensures(ret.len() > 0, "PRD-001")]`. A condition that is always true or always false is refused.
- No macro produces a public item.
- The fixture projects lie under `fixtures/` at the project root. A test reads them through `env!("CARGO_MANIFEST_DIR")` and copies one to a temporary folder before it writes to it."""

PROBE = '''// Written by the driver into the tested build, and part of no submission. It violates a code contract on purpose:
// the panic shows that this build keeps the assertions of the crate `contracts` active (canon, I7 "Rust binding").
#[contracts::ensures(ret > 0, "PROBE")]
fn broken(x: i32) -> i32 { x }

#[test]
#[should_panic(expected = "Post-condition of broken violated")]
fn contracts_are_active() { broken(-1); }
'''


def extractor():
    exe = HERE / "extract" / "target" / "release" / "extract"
    if not exe.exists():
        subprocess.run(["cargo", "build", "--release", "--quiet"], cwd=HERE / "extract", check=True)
    return exe


def extract(files, declared=()):
    out = subprocess.run([str(extractor())], input=json.dumps({"files": files, "declared": list(declared)}), capture_output=True, text=True)
    if out.returncode:
        raise RuntimeError(f"the extractor failed: {out.stderr[-400:]}")
    return json.loads(out.stdout)


def normal_signatures(texts):
    "Declared signatures in the extractor's normal form. None where a text is no Rust signature."
    return extract({}, texts)["declared"]


def module_of(rel):
    "src/lib.rs -> '', src/a/mod.rs -> 'a', src/a/tests/neg.rs -> 'a::tests::neg'."
    parts = list(pathlib.PurePosixPath(rel).with_suffix("").parts[1:])
    if parts and parts[-1] in ("mod", "lib", "main"):
        parts.pop()
    return "::".join(parts)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def plan_entries(text):
    "The items of the one ordered list of a plan (I3 \"Plan\"), each on one line."
    out = []
    for line in text.split("\n"):
        m = re.match(r"^\d+[.)]\s+(.*)$", line)
        if m:
            out.append(m.group(1).strip())
        elif out and line.startswith((" ", "\t")) and line.strip():
            out[-1] += " " + line.strip()
    return out


def scan(root):
    "The code as it stands: every file's hash, the tests with tags and exercised paths, what extraction finds."
    root = pathlib.Path(root)
    found = sorted(p for p in (root / "src").rglob("*") if p.is_file()) if (root / "src").is_dir() else []
    files = {n: digest(root / n) for n in BUILD_FILES + (PLAN,) if (root / n).is_file()}
    rels = [p.relative_to(root).as_posix() for p in found]
    files.update({r: digest(p) for r, p in zip(rels, found)})
    rust = {r: {"module": module_of(r), "text": p.read_text(encoding="utf-8")} for r, p in zip(rels, found) if r.endswith(".rs")}
    read = extract(rust)["files"] if rust else {}
    tests, extracted, faults = {}, {}, []
    for r, x in read.items():
        if x["error"]:
            faults.append(f"{r}: {x['error']}")
        if "/tests/" in r:
            home = r.split("/tests/")[0] + "/"
            near = [q for q in rust if q.startswith(home) and "/tests/" not in q]
            rows = []
            for name, lead in x["tests"]:
                notes = [l[l.index("//"):] for l in lead if "//" in l]
                named = [w for l in notes if l.startswith("// exercises:") for w in l.split(":", 1)[1].split()]
                rows.append([name, named or near, [f"{k}:{i}" for l in notes for k, i in TAG.findall(l)]])
            tests[r] = rows
        else:
            whole = not x["error"] and not [m for m in x["macros"] if m != "macro_rules"]
            extracted[r] = {"signatures": sorted(x["signatures"]) if whole else None, "assertions": x["assertions"]}
            faults += [f"{r}: the test {n} stands outside a `tests` folder" for n, _ in x["tests"]]
    plans = {PLAN: plan_entries((root / PLAN).read_text(encoding="utf-8"))} if PLAN in files else {}
    return {"files": files, "tests": tests, "extracted": extracted, "plans": plans, "faults": faults}


def sandboxed(argv, writable):
    """On a Mac, model-written code runs without network and may write only to the work copy, the build folder and the
    temporary folder. Elsewhere the container is the boundary."""
    if sys.platform != "darwin":
        return argv
    allowed = " ".join(f'(subpath "{os.path.realpath(p)}")' for p in writable)
    profile = (f'(version 1)(allow default)(deny network*)(deny file-write*)(allow file-write* {allowed} (literal "/dev/null") '
               f'(literal "/dev/tty") (subpath "/private/tmp") (subpath "/private/var/folders"))')
    return ["sandbox-exec", "-p", profile] + argv


def run(work, target, timeout=600):
    """Build and test a work copy. Returns the results per test, the build evidence, and the output for its developer.
    The manifest is resolved first, with network, and the tests then run without."""
    work, target = pathlib.Path(work), pathlib.Path(target)
    env = dict(os.environ, CARGO_TARGET_DIR=str(target), CARGO_TERM_COLOR="never", RUST_BACKTRACE="0")
    probe = work / "tests" / "contracts_probe.rs"
    probe.parent.mkdir(exist_ok=True)
    probe.write_text(PROBE, encoding="utf-8")

    def cargo(*args, sandbox=True):
        argv = ["cargo", *args]
        try:
            p = subprocess.run(sandboxed(argv, [work, target]) if sandbox else argv, cwd=work, env=env, capture_output=True, text=True,
                               timeout=timeout, errors="replace")
            return p.returncode, p.stdout, p.stderr
        except subprocess.TimeoutExpired:
            return 124, "", f"`{' '.join(argv)}` did not end within {timeout} seconds"
    try:
        code, out, err = cargo("fetch", sandbox=False)
        if code:
            return {"built": False, "results": None, "ci_evidence": None, "output": trim(err)}
        code, out, err = cargo("test", "--offline", "--lib", "--no-fail-fast")
        results = {m.group(1): m.group(2) for l in out.split("\n") for m in [RESULT.match(l)] if m}
        if not re.search(r"^test result:", out, re.M):
            return {"built": False, "results": None, "ci_evidence": None, "output": trim(err)}
        pcode, pout, perr = cargo("test", "--offline", "--test", "contracts_probe")
        active = bool(re.search(r"^test contracts_are_active - should panic \.\.\. ok", pout, re.M))
        failed = [k for k, v in results.items() if v == "FAILED"]
        text = out[out.index("\nfailures:"):] if failed and "\nfailures:" in out else ""
        return {"built": True, "results": results, "ci_evidence": active, "failed": failed,
                "violated": sorted(set(re.findall(rf"violated: ({ITEM_ID})", out + err))),
                "output": trim(text) + ("" if active else "\nThe build does not keep the assertions of `contracts` active:\n" + trim(perr, 1500))}
    finally:
        probe.unlink(missing_ok=True)
        if not any(probe.parent.iterdir()):
            probe.parent.rmdir()


def trim(text, limit=9000):
    "The errors of a build log: warnings and progress lines dropped, the middle cut where it is long."
    blocks = re.split(r"\n\n", text)
    keep = [b for b in blocks if not b.lstrip().startswith("warning") and not re.match(r"\s*(Compiling|Finished|Running|Blocking|Updating|Locking)", b)]
    text = "\n\n".join(keep).strip()
    return text if len(text) <= limit else text[:limit * 2 // 3] + "\n\n[...]\n\n" + text[-limit // 3:]


def report(root, target):
    "The scan and the run of one work copy, as the `scan` of a submission event."
    s = scan(root)
    r = run(root, target) if any(p.endswith(".rs") for p in s["files"]) else {"built": True, "results": {}, "ci_evidence": None, "output": ""}
    s["files"] = {**s["files"], **{n: digest(pathlib.Path(root) / n) for n in BUILD_FILES if (pathlib.Path(root) / n).is_file()}}
    return s | {k: r.get(k) for k in ("results", "ci_evidence", "built", "failed", "violated", "output")}


def copy_tree(src, dst):
    "The files a submission may hold, copied into a clean work folder."
    src, dst = pathlib.Path(src), pathlib.Path(dst)
    shutil.rmtree(dst, ignore_errors=True)
    dst.mkdir(parents=True)
    for n in BUILD_FILES + (PLAN,):
        if (src / n).is_file():
            (dst / n).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src / n, dst / n)
    for d in ("src", "fixtures"):
        if (src / d).is_dir():
            shutil.copytree(src / d, dst / d)


def bring_back(work, root):
    "The accepted work copy replaces the code of the project."
    work, root = pathlib.Path(work), pathlib.Path(root)
    if (work / "src").is_dir():
        shutil.rmtree(root / "src", ignore_errors=True)
        shutil.copytree(work / "src", root / "src")
    for n in BUILD_FILES + (PLAN,):
        if (work / n).is_file():
            (root / n).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(work / n, root / n)
        elif (root / n).is_file():
            (root / n).unlink()
