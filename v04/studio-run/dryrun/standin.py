"""A stand-in for the model tools `claude` and `agy`, for dry runs of the loop. No model is called.

It reads the same arguments and the same prompt as the real tool, answers in the tool's output format, and writes items,
reviews and Rust code about a made-up reading list. Its texts have the right form and little sense: a dry run shows that
the machinery works and says nothing about the method. From a hash of the prompt it now and then misbehaves on purpose:
it dissents, reports a gap, concedes, breaks the answer form, writes failing code or fails as a tool. The variable
STANDIN_FAULTS sets the share of each, for example `dissent=8,gap=5` in percent."""
import hashlib, json, os, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from engine import parse_sections                                  # noqa: E402
from models import Caller                                          # noqa: E402

RATES = {"dissent": 8, "gap": 4, "concede": 40, "malformed": 5, "badcode": 50, "badtest": 25, "tool": 3, "meaning": 100, "dispute": 0}
RATES |= {k: int(v) for k, v in (p.split("=") for p in os.environ.get("STANDIN_FAULTS", "").split(",") if p)}
OPTIONAL = ("provenance", "container_layer", "owns", "depends_on", "constraint_type", "words", "departs_from", "separates",
            "untestable_reason", "unrealized_reason", "removed")
TIER = {"term": "INT", "capability": "INT", "trait": "INT", "constraint": "INT", "scenario": "INT", "objective": "PRD", "key_result": "PRD",
        "metric": "PRD", "functional_requirement": "PRD", "non_functional_requirement": "PRD", "product_constraint": "PRD", "epic": "USM",
        "flow": "USM", "story": "USM", "acceptance_criterion": "USM", "bounded_context": "DOM", "aggregate": "DOM", "entity": "DOM",
        "value_object": "DOM", "invariant": "DOM", "screen": "UX", "interaction": "UX", "ux_constraint": "UX", "container": "SYS",
        "component": "SYS", "interface": "SYS", "system_requirement": "SYS", "external_system": "SYS", "trust_boundary": "SYS"}
NEED = {"scenario": [{"capability", "trait"}], "functional_requirement": [{"capability", "trait", "scenario"}],
        "non_functional_requirement": [{"constraint", "trait", "objective"}], "product_constraint": [{"constraint"}],
        "epic": [{"functional_requirement"}], "flow": [{"epic"}], "story": [{"epic", "flow"}], "acceptance_criterion": [{"story"}],
        "bounded_context": [{"functional_requirement"}], "aggregate": [{"bounded_context"}], "entity": [{"aggregate"}],
        "invariant": [{"aggregate"}], "screen": [{"story"}], "interaction": [{"screen"}, {"story", "acceptance_criterion"}],
        "container": [{"bounded_context", "screen"}], "component": [{"container"}], "interface": [{"component"}],
        "system_requirement": [{"container", "component", "functional_requirement"}], "objective": [{"capability", "trait"}],
        "key_result": [{"objective"}], "metric": [{"key_result"}]}
ASKED = "in the item's `provenance`"
PREFIX = {"prd": "PRD", "usm": "USM", "domain": "DOM", "ux": "UX", "system": "SYS", "intent": "INT"}
NOUNS = "title author shelf cover chapter page note rating reader date source order tag quote summary index volume edition".split()

SEED = """Reason: These items state what the seed asks for.

## INT-list — Reading list

```yaml
kind: term
words: ["reading list", "reading lists"]
```

The ordered set of works a person means to read.

## INT-work — Work

```yaml
kind: term
words: [work, works]
```

A book or an article on a reading list.

## INT-see — See what comes next

```yaml
kind: capability
```

A person sees the works of the reading list in their order.

## INT-open — Read one work

```yaml
kind: capability
```

A person opens one work and sees everything known about it.

## INT-mark — Mark a work as read

```yaml
kind: capability
```

A person marks a work as read, and the reading list keeps the mark.

## INT-local — Local files

```yaml
kind: constraint
constraint_type: limit
```

The reading list stays in files on the person's own computer.
"""


def main():
    cli, argv = sys.argv[1], sys.argv[2:]
    if "--version" in argv:
        return print(f"stand-in for {cli} 0")
    model, raw = argv[argv.index("--model") + 1], sys.stdin.read()
    prompt = raw if cli == "claude" else json.loads(raw)["message"]["content"][0]["text"].split("\n\n", 1)[1]
    if hits("tool", prompt + os.environ.get("STANDIN_TRY", "") + str(os.getpid())):
        sys.stderr.write("overloaded, try again\n")
        return sys.exit(1)
    text = answer(prompt)
    count = {"input_tokens": len(prompt) // 4, "output_tokens": len(text) // 4}
    if cli == "claude":
        print(json.dumps({"type": "result", "is_error": False, "result": text, "num_turns": 1, "usage": count,
                          "modelUsage": {model: count}, "total_cost_usd": 0}))
    else:
        print(json.dumps({"event": "init", "init": {"model": model}}))
        print(json.dumps({"event": "result", "result": {"status": "SUCCESS", "response": text, "usage": count}}))


def hits(what, text):
    "Whether the stand-in misbehaves here: a fixed share of all prompts, the same ones in every run."
    return int(hashlib.sha256((what + os.environ.get("STANDIN_SEED", "") + text).encode()).hexdigest(), 16) % 100 < RATES[what]


def parts(prompt):
    return {p.split("\n", 1)[0][2:].split()[0]: p for p in Caller.pieces(prompt)}


def items(part):
    return parse_sections(part or "", OPTIONAL + ("revision",)) if part else {}


def answer(prompt):
    p = parts(prompt)
    if "Answer" not in p:                       # the preflight asks what else the model was given
        return "[]"
    form, again = p["Answer"], "# Correction" in prompt or "# Result of the last attempt" in prompt
    if not again and "FILE" not in form and hits("malformed", prompt):
        return "I am sorry, I cannot answer in that form."
    task = p.get("Task", "")
    if "You fix this bug" in form:
        body = re.search(r"`(src/core/mod\.rs)`\n\n````\n(.*?)\n````", p["Code"], re.S)
        return f"=== FILE {body.group(1)}\n" + re.sub(r'(= &\[)"[^"]+", ', r"\1", body.group(2), count=1) + "\n=== END"
    if "You are the product owner" in form:
        ids = re.findall(r"USM-\d+", form.split("It must cite")[1])
        return "\n".join(f"{n}. {k} comes here because the works need it." for n, k in enumerate(dict.fromkeys(ids), 1))
    if "Judge the one item" in form:
        return review(prompt, p, form)
    if "An independent reviewer dissents" in form:
        return json.dumps({"stance": "alternative" if hits("concede", prompt) else "defend", "argument": "The item says what its parents ask for."})
    if "Write the handoff" in form:
        return json.dumps({"goal": "The governing items run as tested code.", "reasons": ["The stories need them."],
                           "invariants": ["The files of the reading list stay readable."]})
    if "declare the public surface" in form:
        return json.dumps(declare(p))
    if "You are the tester" in form:
        return tests(prompt, p, again)
    if "You are the developer" in form:
        return code(prompt, p, again)
    if "task: agent" in task and "tier: intent" in task and "roots: []" in task:
        return SEED if ASKED not in prompt else SEED.split("## ")[0] + "\n".join(
            section(noted(i, prompt) if i["kind"] == "constraint" else i) for i in items(SEED[SEED.index("## "):]).values())
    return draft(prompt, p, task)


def review(prompt, p, form):
    x = next(iter(items(p["Targets"]).values()))
    told = "# Answer of the author" in prompt
    # A reviewer judges the same item the same way each time: the dice see the item, and for a gap also its children.
    said = x["id"] + x["text"]
    kids = sorted(i["id"] + i["text"] for i in items(p.get("Near")).values() if x["id"] in i.get("derives_from", []))
    fickle = bool(os.environ.get("STANDIN_FICKLE"))         # a reviewer who throws the dice again whenever anything in the message changed
    no = not told and hits("dissent", prompt if fickle else said)
    gap = "One duty has no child." if kids and not no and hits("gap", prompt if fickle else said + " ".join(kids)) else None
    based = '"same_meaning": true or false' in form
    base = next(iter(items(p.get("Bases")).values()), None)
    duties = lambda i: {k: v for k, v in i.items() if k not in ("revision", "title")}
    alike = base is not None and duties(base) == duties(x)         # derived again and come back as it was
    tiers = re.findall(r"`(\w+)`", form.split("then names one tier:")[1].split("\n")[0])
    return "```json\n" + json.dumps({"agrees": not no, "same_meaning": (alike or not hits("meaning", prompt)) if based else None, "gap": gap, "gap_tier": tiers[0] if gap else None,
                                     "note": "The item goes beyond its parents. A narrower text would settle it." if no else "It follows from its parents."}) + "\n```"


# ---------------------------------------------------------------- items
def draft(prompt, p, task):
    pool = {}
    for name in ("Common", "Near", "Targets"):
        pool |= items(p.get(name))
    roots = re.findall(r"([A-Z]+-\d+)@\d+", re.search(r"roots: \[(.*?)\]", task).group(1))
    name = re.search(r"task: (\w+)", task).group(1)
    wanted, out, n = p.get("Requested", ""), {}, int(hashlib.sha256(prompt.encode()).hexdigest(), 16)

    def add(kind, first, k=0):
        i = make(kind, first, pool, roots, n + 7 * k + 131 * len(out), k)
        if i:
            out[f"{i['id']}{len(out)}"] = i
    for line in wanted.split("\n"):
        if m := re.search(r"([A-Z]+-\d+)@\d+ needs at least one child of the kind (.+?)\.", line):
            kind = m.group(2).split(" or ")[-1]
            if kind == "epic" and out:
                continue
            box = next((i for i in pool.values() if kind == "container" and i["kind"] == kind and not i["id"].startswith("SYS-c") and pool[m.group(1)]["kind"] in
                        {pool[q]["kind"] for q in i["derives_from"] if q in pool}), None)
            if box:                             # a further screen joins the unit that runs the others
                out[box["id"]] = box | {"derives_from": [*box["derives_from"], m.group(1)]}
                continue
            twice = kind == "functional_requirement" and m.group(1) == "INT-003"       # C6 removes one, and the intent item keeps the other
            for k in range({"acceptance_criterion": 2, "story": 3, "interaction": 2}.get(kind, 1 + twice)):
                add("component" if kind == "component" else kind, m.group(1), k)
        elif m := re.search(r"Derive the items of the kinds? (.+?) that", line):
            late = re.findall(r"([A-Z]+-\d+)@\d+(?= (?:[A-Z]+-\d+@\d+ )*came after the others)", wanted)
            box = next((i for i in pool.values() if i["kind"] == "container" == m.group(1) and late and pool[late[0]]["kind"] in
                        {pool[q]["kind"] for q in i["derives_from"] if q in pool}), None)
            if box:
                out[box["id"]] = box | {"derives_from": [*box["derives_from"], *late]}
                continue
            for kind in m.group(1).split(", "):
                for k in range(2 if kind == "invariant" else 1):
                    add(kind, roots[0], k)
        elif m := re.search(r"children of ([A-Z]+-\d+)@\d+ leave an obligation open", line):
            kids = [i for i in pool.values() if m.group(1) in i["derives_from"]
                    and i["id"].startswith(PREFIX[re.search(r"tier: (\w+)", task).group(1)])]
            prefix = PREFIX[re.search(r"tier: (\w+)", task).group(1)]
            if kids and os.environ.get("STANDIN_GAPS") != "add":       # else every gap is answered with a new child
                out[kids[0]["id"]] = kids[0] | {"text": narrower(kids[0]["text"], n)}
            else:
                add(next(k for k, need in NEED.items() if TIER[k] == prefix and pool[m.group(1)]["kind"] in set().union(*need)), m.group(1), 5)
        elif m := re.search(r"([A-Z]+-\d+)@\d+ is new in its present meaning", line):
            tier = re.search(r"tier: (\w+)", task).group(1)
            prefix = PREFIX[tier]
            for i in pool.values():
                if m.group(1) in i["derives_from"] and i["id"].startswith(prefix + "-"):
                    out[i["id"]] = i
        elif m := re.search(r"([A-Z]+-\d+) is removed from the contract", line):
            for i in pool.values():
                if m.group(1) in i["derives_from"] and i["id"].startswith(PREFIX[re.search(r"tier: (\w+)", task).group(1)] + "-"):
                    out[i["id"]] = without(i, {m.group(1)})
        elif m := re.search(r"(?:revision of|replace|Repair) ([A-Z]+-\d+)@\d+(.*)", line):
            i = pool[m.group(1)]
            out[i["id"]] = without(i, set(i["derives_from"]) - pool.keys()) if "missing" in m.group(2) else i | {"text": narrower(i["text"], n)}
    if not out:
        r = pool[roots[0]]
        out[r["id"]] = r | {"text": narrower(r["text"], n)}
    out = {k: noted(i, prompt) for k, i in out.items()}
    for i in out.values():                      # where the layout asks for an owner of the program's entry, the shell takes it
        if "`src/main.rs`" in prompt and "src/lib.rs" in i.get("owns", []) and "src/main.rs" not in i["owns"]:
            i["owns"] = i["owns"] + ["src/main.rs"]
    head = "" if name == "derive" else "Reason: The review asks for a narrower text.\n\n"
    return head + "\n".join(section(i) for i in out.values())


def noted(i, prompt):
    "Where the run asks for it, an item names the notes that were shown to its author."
    seen = sorted(set(re.findall(r"(?m)^`(notes/[^`]+)`$", prompt))) if ASKED in prompt else []
    return i | {"provenance": seen} if seen else i


def without(i, gone):
    left = [q for q in i["derives_from"] if q not in gone]
    return i | ({"derives_from": left} if left else {"removed": True})


def narrower(text, n):
    w = NOUNS[n % len(NOUNS)]
    return re.sub(r"( for each \w+)?\.$", f" for each {w}.", text)


def make(kind, first, pool, roots, n, k):
    "One item of a kind under a root, with the parents its kind needs from the items the pack shows."
    parents, w = [first], NOUNS[n % len(NOUNS)] + " " + NOUNS[n // 97 % len(NOUNS)]
    layer = None
    if kind == "component":
        box = next((i for i in [pool[first]] + list(pool.values()) if i["kind"] == "container"
                    and (i["container_layer"] == "domain") == (pool[first]["kind"] == "bounded_context") or i["id"] == first and i["kind"] == "container"), None)
        if box is None:
            return None
        layer = box["container_layer"]
        want = {"bounded_context"} if layer == "domain" else {"screen", "interaction", "functional_requirement"}
        other = [i["id"] for i in pool.values() if i["kind"] in want]
        parents = list(dict.fromkeys([first, box["id"]] + (other[:1] if first == box["id"] else [])))
    elif kind == "epic":
        parents = [r for r in roots if pool[r]["kind"] == "functional_requirement"]
    elif kind in ("bounded_context", "container", "screen"):
        parents = [r for r in roots if pool[r]["kind"] in NEED[kind][0]]
        if kind == "container":
            layer = "domain" if pool[roots[0]]["kind"] == "bounded_context" else "application"
    for group in NEED[kind]:
        if kind != "component" and not any(pool[q]["kind"] in group for q in parents):
            parents += [i["id"] for i in pool.values() if i["kind"] in group][:1]
    tag = f"{kind.replace('_', '')}{n % 9973}"
    i = {"id": f"{TIER[kind]}-{tag}", "title": f"{w} {kind.replace('_', ' ')}", "kind": kind, "derives_from": parents}
    if kind in ("functional_requirement", "acceptance_criterion"):
        i["text"] = (f"If the {w} is missing, then the system shall name the {w} in words." if n % 3 == 0
                     else f"When a person opens the {w}, the system shall show the {w}.")
    elif kind in ("non_functional_requirement", "product_constraint"):
        i["text"] = f"The system shall keep the {w} on the computer of the person."
    elif kind == "invariant":
        i["text"] = f"The {pool[first]['title']} shall keep one {w}."
    elif kind == "interaction":
        box = next(q for q in parents if pool[q]["kind"] == "screen")
        i["text"] = f"When a person selects the {w}, the {pool[box]['title']} shall show the {w}."
    elif kind == "system_requirement":          # of one component, and of a contract item it helps to keep
        i["text"] = f"The {pool[first]['title']} shall write the {w} in one step."
        serves = [q["id"] for q in pool.values() if q["kind"] in ("invariant", "aggregate", "interaction", "screen")]
        i["derives_from"] = parents + serves[:1]
    elif kind == "container":
        i["container_layer"] = layer
        i["text"] = f"The {w} unit runs on the computer of the person as one process."
    elif kind == "component":
        i["owns"] = ["src/core/"] if layer == "domain" else ["src/lib.rs", "src/shell/", "Cargo.toml", "Cargo.lock"]
        i["depends_on"] = [] if layer == "domain" or not os.environ.get("STANDIN_LINKED") else [
            q["id"] for q in pool.values() if q["kind"] == "component" and "src/core/" in q["owns"]]
        i["text"] = f"It holds the code for the {w}."
    else:
        i["text"] = f"It covers the {w} for the person."
    relied = {"epic": {"bounded_context"}, "story": {"aggregate"}, "screen": {"aggregate"},
              "acceptance_criterion": {"invariant"}, "interaction": {"invariant"}}.get(kind, set())
    on = [q["id"] for q in pool.values() if q["kind"] in relied][:2 if kind in ("epic", "story", "screen") else 1]
    if on:                                      # the model stands above the story map and UX, and their items name what they rely on
        i["depends_on"] = on
    return i


def section(i):
    keys = [k for k in ("kind", "derives_from") + OPTIONAL if k in i]
    body = "\n".join(f"{k}: {json.dumps(i[k])}" for k in keys)
    return f"## {i['id']}" + (f" — {i['title']}" if i.get("title") else "") + f"\n\n```yaml\n{body}\n```\n\n{i['text']}\n"


# ---------------------------------------------------------------- code
def shown(p):
    out = {}
    for name in ("Common", "Near", "Targets"):
        out |= items(p.get(name))
    return out


def folders(p):
    scope = re.findall(r"^- `(src/[a-z]+)/?`", p["Handoff"].split("Write scope:")[1].split("Completion criteria")[0], re.M)
    return sorted({s.split("/")[1] for s in scope})


def criteria(p):
    body = p["Handoff"].split("Completion criteria")[1].split("Invariants:")[0]
    return re.findall(r"^- ([A-Z]+-\d+)( \(its `If`)?", body, re.M)


def declare(p):
    pool = shown(p)
    real = [k for k, i in pool.items() if i["kind"] in ("aggregate", "entity", "value_object", "invariant", "screen", "interface")]
    return [{"path": f"{f}::holds", "artifact": f"src/{f}/mod.rs", "sig": "pub fn holds(id: &str) -> bool", "realizes": real[:2],
             "doc": "True for the ID of an item the code realizes."} for f in folders(p)]


def tests(prompt, p, again):
    "One file per criterion, only those that are new or changed, and a line for each file whose item has left the contract."
    fs, out, pool = folders(p), [], shown(p)
    rows = criteria(p)
    if not again and hits("badtest", prompt):
        rows = rows[:-1]
    stands = dict(re.findall(r"^`(src/\S+?/tests/\w+\.rs)`\n\n````\n(.*?)\n````$", p.get("Your", "") or p.get("Existing", ""), re.M | re.S))
    gone = set(re.findall(r"^- `t_(\w+)` in ", p.get("Tests", ""), re.M))
    homes = {q.split("/")[-1][:-3]: q.split("/")[1] for q in stands}
    for f in fs:
        home, body = f"src/{f}/tests/", {}
        for m, (k, neg) in enumerate(rows):
            name = k.lower().replace("-", "_")
            if homes.get(name, fs[m % len(fs)]) == f:
                stamp = hashlib.sha256(pool.get(k, {}).get("text", "").encode()).hexdigest()[:12]
                body[name] = f"//! Written for {stamp}.\nuse super::super::holds;\n\n// ears:{k}{f' negative:{k}' if neg else ''}\n#[test]\nfn t_{name}() {{\n    assert!(holds(\"{k}\"));\n}}\n"
        names = {q[len(home):-3] for q in stands if q.startswith(home)} - {"mod"}
        out += [f"=== DELETE {home}{k}.rs" for k in sorted(names & gone)]
        out.append(f"=== FILE {home}mod.rs\n" + "".join(f"mod {k};\n" for k in sorted((names | set(body)) - gone)) + "=== END")
        out += [f"=== FILE {home}{k}.rs\n{t}=== END" for k, t in body.items() if stands.get(f"{home}{k}.rs") != t.rstrip()]
    return "\n".join(out)


def code(prompt, p, again):
    fs, rows, pool = folders(p), criteria(p), shown(p)
    stamp = hashlib.sha256("".join(sorted(k + i["text"] for k, i in pool.items())).encode()).hexdigest()[:12]
    ids = sorted(set(k for k, _ in rows) | set(re.findall(r'"([A-Z]+-\d+)"', p.get("Existing", ""))))
    if not again and hits("badcode", prompt):
        ids = ids[1:]
    out = ['=== FILE Cargo.toml\n[package]\nname = "reading"\nversion = "0.1.0"\nedition = "2021"\n\n[dependencies]\ncontracts = "0.6"\n=== END',
           "=== FILE src/lib.rs\n" + "\n".join(f"pub mod {f};" for f in sorted({*fs, *re.findall(r"^pub mod (\w+);", p.get("Existing", ""), re.M)})) + "\n=== END"]
    for f in fs:
        known = ", ".join(f'"{k}"' for k in ids)
        out.append(f"=== FILE src/{f}/mod.rs\n//! Written for {stamp}.\n#[cfg(test)]\nmod tests;\n\nconst KNOWN: &[&str] = &[{known}];\n\n"
                   f"#[contracts::ensures(!ret || !id.is_empty(), \"{rows[0][0]}\")]\npub fn holds(id: &str) -> bool {{\n    KNOWN.contains(&id)\n}}\n=== END")
    return "\n".join(out)


main()
