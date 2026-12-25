"The stand-in for the human of a dry run."
import collections, hashlib


def human(loop, reject=0):
    "Answers every open entry: accepts, and now and then rejects a pending revision."
    pj, rows, done = loop.pj, [], set()
    for q in sorted(pj.open_entries(), key=lambda q: q["type"] != "dispute"):
        if done & set(q["targets"]):            # a batch decides a revision once, and through its dispute where it has one (M6)
            continue
        done |= set(q["targets"])
        pick = int(hashlib.sha256((q["id"] + "".join(q["targets"])).encode()).hexdigest(), 16) % 100
        action = "accept" if "accept" in q["options"] else "defer"
        d = {"action": action, "entry": q["id"], "reason": "It says what I want."}
        if q["type"] in ("approval", "proposal") and pick < reject:
            x = pj.item_of(pj.ns["ref"](pj.state(q["targets"][0])))
            d |= {"action": "reject", "reason": "Too broad for this slice.", "redirect": list(x.derives_from[:1]) or [x.id]}
        x = pj.state(q["targets"][0]) if q["targets"] else None
        if q["type"] == "held" or q["type"] == "dispute" and x.lifecycle == "pending" and pj.ns["tier"](x.id) == "system":
            # nothing lifts a dissent on a design item that is not yet in force: it is replaced (canon, I9 `holds`)
            x = pj.item_of(pj.ns["ref"](pj.state(q["targets"][0])))
            d |= {"action": "reject", "reason": "Settle what holds it.", "redirect": list(x.derives_from[:1]) or [x.id]}
        rows.append(d)
    out = pj.do({"t": "pass", "decisions": rows})
    loop.say(f"[{len(pj.events)}] human: {collections.Counter(r['action'] for r in rows)}; promoted {len(out['promoted'])}"
             + ("; REFUSED" if out["refused_decisions"] else ""))
    if out["refused_decisions"]:
        raise SystemExit("the decision batch was refused")
