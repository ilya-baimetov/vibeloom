"""What a model reads and what it answers: packs (I4 "Packs"), prompts and the decoding of answers.

A prompt is the pack, then what the canon lets an agent read in place (code, provenance), then the requested outcomes
and the form of the answer. The form of the answer is the driver's own and holds no rule of the method beyond the canon."""
import json, pathlib, re

import engine
from engine import Malformed, parse_sections, record_section, section

SYSTEM = ("You carry out one task of the VibeLoom method. The message holds everything the task needs. Use no tools and "
          "read nothing else. Answer in the form that the last section of the message asks for, and add nothing around it.")

ITEM_FORM = """Answer with item sections as the paragraph "Item files" describes them: `## {id}`, optionally ` \u2014 {title}`, then a fenced `yaml` block, then one paragraph of text.

- An item you revise keeps its ID. A new item is named by a label: the prefix of the tier, a hyphen and a word that is no number, such as `%(prefix)s-export`. Other sections may refer to the label.
- Every ID you name must appear in this message, or be a label of your answer.
- Leave the key `revision` out. Leave optional keys out where they do not apply.
- Write nothing before the first section%(reason)s and nothing after the last."""

REVIEW_FORM = """Judge the one item under `# Targets` against the review criteria. Answer with one JSON object and nothing else:

{"agrees": true or false, "same_meaning": %(same)s, "gap": null or "the obligation that the item's children leave unrefined", "gap_tier": null or "the tier the missing child belongs to", "note": "one to three sentences"}

- `agrees` is false when any applicable criterion except Completeness fails. The note then names the criterion, what fails and what would settle it.
- `gap` concerns Completeness alone. It is a string only where the item has children and they leave an obligation of the item open. An item without children has no gap: the coverage check reports it. `gap_tier` then names one tier: %(tiers)s.
- %(meaning)s
- The note is required for every dissent and for every item of the system tier."""

ROUND_FORM = """An independent reviewer dissents from the item under `# Targets`. The review and its note are in the `# Task` block. You answer for the author. Answer with one JSON object and nothing else:

{"stance": "defend" or "alternative", "argument": "one to four sentences"}

- "defend" keeps the item as it is. The argument answers the note with evidence from this message.
- "alternative" concedes the point. You will then be asked for a revision, and a human decides on it. The argument says what will change."""

HANDOFF_FORM = """Write the handoff for the governing items under `# Targets`. Answer with one JSON object and nothing else:

{"goal": "the outcome in one sentence", "reasons": ["why the work is done, naming the items it serves"], "invariants": ["what the work shall keep"]}"""


# ---------------------------------------------------------------- packs
def render_pack(pj, p):
    ns, e = pj.ns, pj.e

    def items(refs):
        return "\n".join(section(pj.as_dict(pj.item_of(t)), pj.optional, t.revision) for t in sorted(refs or [], key=lambda t: t.id))
    task = [f"task: {p.task}", f"tier: {p.tier}", "roots: [" + ", ".join(pj.name(t) for t in p.roots) + "]"]
    if p.review:
        r = ns["review_at"](p.review)
        task += [f"review: {p.review}", f"note: {json.dumps(r.note or '', ensure_ascii=False)}"]
        task += [f"gap: {json.dumps(r.gap, ensure_ascii=False)}"] if r.gap else []
    wanted = set(p.records or [])
    runners = tuple(f"{r.id}, {r.family}, {r.scope}" for r in ns["config"].runners)
    parts = [("Method", pj.canon.method_text(p.task, p.tier, runners if p.task == "handoff" else ())), ("Common", items(p.common)),
             ("Task", "```yaml\n" + "\n".join(task) + "\n```"), ("Near", items(p.near)),
             ("Decisions", "\n".join(record_section(r) for r in e.records if r.id in wanted)),
             ("Signatures", "\n".join(signature_line(d) for d in sorted(p.signatures or [], key=lambda d: d.path))),
             ("Bases", items(p.bases)), ("Targets", items(p.targets))]
    return "\n".join(f"# {name}\n\n{body.strip()}\n" if body and body.strip() else f"# {name}\n" for name, body in parts)


def signature_line(d):
    return f"- `{d.path}` in `{d.artifact}`: `{d.sig}` realizes {', '.join(d.realizes)}"


def in_place(title, files):
    "Files an agent may read in place (I1 \"Context boundary\"), shown under their paths."
    body = "\n\n".join(f"`{p}`\n\n````\n{text.rstrip()}\n````" for p, text in sorted(files.items()))
    return f"# {title}\n\n{body}\n" if body else ""


def provenance(pj, refs, seed=None, paths=()):
    "The provenance of the pack's items that is a file of the project and, for intent work, the seed."
    out, names = "", {q for t in refs for q in (pj.item_of(t).provenance or [])} | set(paths)
    if seed is not None:
        out += f"# Seed\n\n{seed.text.strip()}\n\n"
        names |= set(seed.paths)
    files = {}
    for q in sorted(names):
        path = pj.root / q
        for f in sorted(path.rglob("*")) if path.is_dir() else [path]:
            if f.is_file():
                files[f.relative_to(pj.root).as_posix()] = f.read_text(encoding="utf-8")
    return out + in_place("Provenance", files)


def refs_of(p):
    return {t for part in (p.common, p.near, p.targets, p.bases) for t in part or []}


# ---------------------------------------------------------------- prompts
def item_prompt(pj, task, tier, p, seed, paths, requests, brief):
    prefix = next(k for k, v in pj.ns["TIERS"].items() if v == tier)
    reason = "" if task == "derive" else ', except one first line `Reason: ` that says in one or two sentences why the change is proposed,'
    wanted = [outcome(pj, q, tier) for q in requests] + ([brief] if brief else [])
    return "\n".join(x for x in [
        render_pack(pj, p), provenance(pj, refs_of(p), seed, paths),
        "# Requested outcomes\n\n" + "\n".join(f"- {w}" for w in wanted or ["What the task and its targets call for."]) + "\n",
        "# Answer\n\n" + ITEM_FORM % {"prefix": prefix, "reason": reason} + "\n"] if x)


def outcome(pj, q, tier):
    "One request in words: what its receipt asks for and what would answer it (I8 `matches`)."
    x, d = pj.name(pj.ns["item_rev"](q.subjects[0].ref, q.subjects[0].revision)), q.detail
    if q.kind == "derive" and pj.item_of(pj.ns["item_rev"](q.subjects[0].ref, q.subjects[0].revision)).removed:
        id = q.subjects[0].ref
        return (f"{id} is removed from the contract. Return every existing child of {id} at this tier as a whole section and without {id} "
                f"among its parents: changed where it loses something with {id}, unchanged where its other parents still call for it, and "
                f"with `removed: true` where no other parent does.")
    if q.kind == "derive":
        return (f"{x} is new in its present meaning. Derive its children at this tier again. Return every existing child of {x} at "
                f"this tier as a whole section: changed where {x} now requires it, unchanged where it still fits, and with "
                f"`removed: true` where it has lost its purpose. Add children that are missing.")
    if q.kind == "realization" and isinstance(d, str):
        return f"A review found that the children of {x} leave an obligation open: {pj.ns['review_at'](d).gap} Add or revise children so that they cover it."
    if q.kind == "realization":
        return (f"{x} needs at least one child of the kind {' or '.join(sorted(d.detail[1]))}. Where an existing item of that kind now serves {x} too, "
                f"return that item with {x} added to its parents.")
    if q.kind == "repair" and d == "replacement":
        ruling = [r for r in pj.ns["rulings"]("dispute") if r.action == "reject" and any(t.id == q.subjects[0].ref for t in r.targets)]
        return f"A human asked to replace {x}: {ruling[-1].reason if ruling else 'see the dispute'}"
    if q.kind == "repair" and isinstance(d, str):
        return f"Write the revision of {x} that answers the review."
    if q.kind == "repair":
        return f"Repair {x}: the check `{d.check}` reports {pj.plain(d.detail)}."
    return f"{q.kind} of {x}: {pj.detail(d)}"


def lower_tiers(pj, x):
    "The tiers whose kinds may take an item of this kind as a parent."
    fx, kind = pj.fx, pj.item_of(pj.ns["ref"](x)).kind
    return sorted({fx.KIND_TIER[k] for k, (groups, more) in fx.PARENTS.items() if kind in set(more).union(*(s for _, _, s in groups))})


def review_prompt(pj, x, argument=None):
    ns = pj.ns
    p, b = ns["review_pack"](x), ns["context"](x)
    code = {row[0]: pj.read_code_file(row[0]) for row in b.code}
    based = x.base is not None
    form = REVIEW_FORM % {"tiers": " or ".join(f"`{t}`" for t in lower_tiers(pj, x)) or "none, because nothing derives from this kind", "same": "true or false" if based else "null", "meaning": (
        "`same_meaning` is true only where the item under `# Targets` obliges exactly what its base under `# Bases` obliges."
        if based else "`same_meaning` is null, because this revision has no base.")}
    said = ("# Answer of the author\n\nAn earlier review dissented. The author answers:\n\n"
            f"> {argument}\n\nJudge the item afresh in the light of this answer.\n") if argument else ""
    return "\n".join(t for t in [render_pack(pj, p), provenance(pj, refs_of(p)), in_place("Code", code), said,
                                 f"# Answer\n\n{form}\n"] if t)


def round_prompt(pj, x):
    "The round pack of a dissent, for the author's side of the exchange."
    ns = pj.ns
    g, a, t = ns["live_graph"](), ns["accepted"](), ns["ref"](x)
    tier = ns["tier"](x.id)
    p = ns["pack_for"]("round", tier, [t], ns["generation_basis"]("round", tier, [t], g, a), g, a)
    return "\n".join(s for s in [render_pack(pj, p), provenance(pj, refs_of(p)), f"# Answer\n\n{ROUND_FORM}\n"] if s)


def handoff_prompt(pj, p, brief):
    return "\n".join(s for s in [render_pack(pj, p), provenance(pj, refs_of(p)),
                                 f"# Requested outcomes\n\n- {brief}\n" if brief else "", f"# Answer\n\n{HANDOFF_FORM}\n"] if s)


def handoff_text(pj, h):
    "What a developer reads: the handoff's pack and its own fields."
    kinds = {t.id: pj.item_of(t) for t in h.slice.items}
    rows = [f"- {k}" + (" (its `If` clause needs a negative test)" if (pj.ns["ears"](kinds[k]) or ("", False))[1] else "")
            for k in h.criteria]
    return "\n".join([render_pack(pj, h.pack), provenance(pj, refs_of(h.pack)), f"# Handoff {h.work_id}\n",
                      f"Goal: {h.goal}\n", "Reasons:\n" + "\n".join(f"- {r}" for r in h.reasons) + "\n",
                      "Write scope:\n" + "\n".join(f"- `{p}`" for p in h.write_scope) + "\n",
                      "Completion criteria (every one needs a passing test that names it):\n" + "\n".join(rows) + "\n",
                      "Invariants:\n" + "\n".join(f"- {r}" for r in h.invariants) + "\n"])


# ---------------------------------------------------------------- answers
def json_answer(text, need):
    "The one JSON object or array of an answer, fenced or bare."
    m = re.search(r"```(?:json)?\s*\n(.*?)```", text, re.S)
    body = (m.group(1) if m else text).strip()
    if not m:
        a = min([i for i in (body.find("{"), body.find("[")) if i >= 0], default=0)
        body = body[a:max(body.rfind("}"), body.rfind("]")) + 1]
    try:
        d = json.loads(body)
    except ValueError as ex:
        raise Malformed(f"the answer is no JSON: {ex}")
    for k, test in need.items():
        if not isinstance(d, dict) or k not in d or not test(d[k]):
            raise Malformed(f"the field `{k}` is missing or has the wrong form")
    return d


def words(v):
    return isinstance(v, str) and bool(v.strip())


def read_review(text, x, tier, lower=()):
    d = json_answer(text, {"agrees": lambda v: isinstance(v, bool), "gap": lambda v: v is None or words(v)})
    d.setdefault("note", None)
    if not words(d["note"]) and (not d["agrees"] or tier == "system"):
        raise Malformed("this review needs a note")
    if d["gap"] and lower and d.get("gap_tier") not in lower:
        raise Malformed(f"`gap_tier` must name the tier the missing child belongs to: {' or '.join(lower)}")
    if x.base is not None and not isinstance(d.get("same_meaning"), bool):
        raise Malformed("`same_meaning` must be true or false, because the revision has a base")
    return {"agrees": d["agrees"], "same_meaning": d.get("same_meaning") if x.base is not None else None,
            "gap": d["gap"], "gap_tier": d.get("gap_tier") if d["gap"] else None, "note": d["note"]}


def read_round(text):
    return json_answer(text, {"stance": lambda v: v in ("defend", "alternative"), "argument": words})


def read_handoff(text):
    lists = lambda v: isinstance(v, list) and v and all(map(words, v))
    return json_answer(text, {"goal": words, "reasons": lists, "invariants": lists})


def read_items(pj, text, task, tier, roots, p):
    """A draft, decoded: its items and its reason. What the engine would hold against the draft at once (form, shape,
    relations, admission) is an error here, so that its author can put it right within the same attempt."""
    ns, fx = pj.ns, pj.fx
    reason = None
    m = re.match(r"\s*Reason:\s*(.+?)\s*(?=\n## |\Z)", text, re.S)
    if m:
        reason = " ".join(m.group(1).split())
    items = list(parse_sections(text, pj.optional, "the answer").values())
    faults = []
    if task != "derive" and not reason:
        faults.append("the first line `Reason: ...` is missing")
    if not items:
        faults.append("the answer holds no item section")
    made = [pj.item(d) for d in items]
    g = ns["live_graph"]()
    g = g | {k.id: ns["revision_view"](k) for k in roots}
    read = {t.id for part in (p.targets, p.common, p.near) for t in part}
    own = {i.id for i in made}
    for i in made:
        if i.id.split("-")[0] not in ns["TIERS"] or ns["tier"](i.id) != tier:
            faults.append(f"{i.id} does not belong to the tier {tier}")
            continue
        for k in ns["relatives"](i):
            if k not in read:
                faults.append(f"{i.id} names {k}, which is " + (
                    "written in this same answer. An item takes only items of this message as its parents and relations. Leave "
                    "the dependent item out: it is asked for once the other is in force" if k in own else "no item of this message"))
        if i.id in ns["known_ids"]() and i.id not in read:
            faults.append(f"{i.id} is the ID of an item that this message does not show")
        if task == "derive" and roots[0].id not in list(i.derives_from) + (list(g[i.id].derives_from) if i.id in g else []):
            faults.append(f"{i.id} must name {roots[0].id}, the first root, among its parents")
        if ns["is_ears"](i) and not ns["ears"](i):
            faults.append(f"{i.id} is of an EARS kind, and its text is not exactly one EARS statement")
    if not faults:
        faults += structural_faults(pj, g, made)
    if faults:
        raise Malformed("\n".join(dict.fromkeys(faults)))
    return items, reason


def structural_faults(pj, g, made):
    """The findings I7 `structural` would add for these items, in words. New items stand under numbers of their own here,
    because the shape of an item includes a permanent ID, and the words name them by their labels again."""
    ns, fx = pj.ns, pj.fx
    a, known = ns["accepted"](), ns["known_ids"]()
    names = {i.id: f"{i.id.split('-')[0]}-{99000 + n}" for n, i in enumerate(made) if i.id not in known}
    views = {}
    for i in (ns["renamed"](i, names) for i in made):
        st = ns["item_state"](i.id, 1 + max([r for k, r in pj.e.store if k == i.id], default=0), "", "pending", None, "agent")
        if not i.removed:
            views[i.id] = fx.View(i, st)
    before = ns["structural"](g, a)
    after = ns["structural"]({k: v for k, v in g.items() if k not in {i.id for i in made if i.removed}} | views, a)
    ids = set(views)
    said = [f"{f.check} finds {pj.plain(f.detail)} at {', '.join(s.ref for s in f.subjects)}" for f in after
            if (f not in before or pj.plain(f.detail).startswith("missing"))
            and any(s.type == "item" and s.ref in ids for s in f.subjects)]
    labels = {v: k for k, v in names.items()}
    return [re.sub(r"[A-Z]+-99\d{3}", lambda m: labels.get(m.group(0), m.group(0)), l) for l in said]


FILE = re.compile(r"^=== FILE (\S+)\s*$")


def read_files(text, allowed):
    """The files of an answer: `=== FILE path`, its lines, `=== END`, and None for the path of a `=== DELETE path` line. Also the
    disputes about tests it raises."""
    out, disputes, lines, i = {}, [], text.split("\n"), 0
    while i < len(lines):
        m = FILE.match(lines[i])
        if m:
            path, body = m.group(1), []
            i += 1
            while i < len(lines) and lines[i].strip() != "=== END":
                body.append(lines[i])
                i += 1
            if i == len(lines):
                raise Malformed(f"the file {path} has no `=== END`")
            if path.startswith("/") or ".." in pathlib.PurePosixPath(path).parts or not allowed(path):
                raise Malformed(f"the path {path} lies outside what this task may write")
            if body and body[0].startswith("```") and body[-1].startswith("```"):
                body = body[1:-1]
            out[path] = "\n".join(body).rstrip("\n") + "\n"
        elif lines[i].startswith("=== DELETE "):
            path = lines[i][11:].strip()
            if not allowed(path):
                raise Malformed(f"the path {path} lies outside what this task may delete")
            out[path] = None
        elif lines[i].startswith("=== DISPUTE "):
            disputes.append(lines[i][12:].strip())
        i += 1
    if not out and not disputes:
        raise Malformed("the answer holds no `=== FILE path` block")
    return out, disputes
