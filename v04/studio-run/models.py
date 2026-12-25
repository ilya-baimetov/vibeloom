"""Calls to the model command-line tools, each logged whole.

Every call runs in a fresh, empty folder with the tool's own tools, memory and project files switched off, so a model
reads the prompt and nothing else. `calls.jsonl` holds one line per call: role, model asked for and model confirmed,
effort, arguments, tool version, times, usage, the prompt by the hashes of its sections, the raw answer and its fate.
`text/` holds each section once, under its hash. An answer that no logged event has used is given again when the same
question is asked, so a run that was cut off goes on without paying twice, and answers can be fetched ahead in parallel."""
import concurrent.futures, datetime, hashlib, json, os, pathlib, re, shutil, signal, subprocess, tempfile, threading, time

from engine import Malformed
from forms import SYSTEM


class CallFailed(Exception):
    "A tool gave no answer after its retries. The operation that asked is undone and the loop stops."


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def command(cli, model, effort, tmp):
    "The arguments of one call. The prompt goes to stdin."
    if cli == "claude":
        return ["claude", "-p", "--safe-mode", "--strict-mcp-config", "--tools", "", "--no-session-persistence", "--model", model,
                "--effort", effort, "--system-prompt", SYSTEM, "--output-format", "json"]
    if cli == "agy":
        return ["agy", "--sandbox", "--mode", "plan", "--model", model, "--effort", effort, "--input-format", "stream-json",
                "--output-format", "stream-json", "-p", ""]
    if cli == "codex":
        off = ["project_doc_max_bytes=0", 'web_search="disabled"', "features.shell_tool=false", "features.view_image=false",
               "memories.use_memories=false", "skills.include_instructions=false", 'approval_policy="never"',
               f'model_reasoning_effort="{effort}"']
        return ["codex", "exec", "--ignore-user-config", "--ignore-rules", "--ephemeral", "--skip-git-repo-check", "--model", model,
                "--sandbox", "read-only"] + [a for o in off for a in ("-c", o)] + ["--json", "-o", str(tmp / "answer.txt"), "-"]
    raise SystemExit(f"no adapter for the tool {cli}")


def read_output(cli, model, out, tmp):
    "(answer, models the tool reports, usage) from a tool's raw output, or ValueError with what is wrong."
    if cli == "claude":
        d = json.loads(out)
        if d.get("is_error"):
            raise ValueError(f"claude: {d.get('result')}")
        return d["result"], sorted(d.get("modelUsage", {})), {k: d.get(k) for k in ("usage", "modelUsage", "total_cost_usd", "num_turns")}
    if cli == "agy":
        events = [json.loads(l) for l in out.splitlines() if l.strip().startswith("{")]
        seen = [e.get("init", {}).get("model") for e in events if e.get("event") == "init" or "init" in e]
        done = [e.get("result", e) for e in events if e.get("event") == "result"]
        if len(done) != 1 or done[0].get("status") != "SUCCESS":
            raise ValueError(f"agy: {str(done)[-400:]}")
        tools = [e for e in events if e.get("event") == "step_update" and (e.get("step_update") or e).get("step_type") == "tool"]
        return done[0]["response"], [m for m in seen if m], {"usage": done[0].get("usage"), "tool_steps": len(tools)}
    events = [json.loads(l) for l in out.splitlines() if l.strip().startswith("{")]
    usage = next((e.get("usage") for e in reversed(events) if e.get("type") == "turn.completed"), None)
    return (tmp / "answer.txt").read_text(encoding="utf-8"), [], {"usage": usage}


class Caller:
    def __init__(self, folder, roles, events=(), parallel=4, timeout=1500, waits=(30, 120, 600)):
        self.dir = pathlib.Path(folder)
        (self.dir / "text").mkdir(parents=True, exist_ok=True)
        self.roles, self.parallel, self.timeout, self.waits = roles, parallel, timeout, waits
        self.lock, self.versions = threading.Lock(), {}
        self.log = self.dir / "calls.jsonl"
        self.calls = [json.loads(l) for l in self.log.read_text(encoding="utf-8").splitlines()] if self.log.exists() else []
        used = set(find_calls(list(events)))
        self.spare = {}
        for c in self.calls:
            if c["ok"] and c["n"] not in used:
                self.spare.setdefault(c["key"], []).append(c)
        self.budget = None                   # the number of new calls this process may still make

    def version(self, cli):
        with self.lock:
            if cli not in self.versions:
                try:
                    self.versions[cli] = subprocess.run([cli, "--version"], capture_output=True, text=True, timeout=60).stdout.strip()
                except (OSError, subprocess.TimeoutExpired):
                    self.versions[cli] = "unknown"
            return self.versions[cli]

    @staticmethod
    def pieces(prompt):
        "The prompt cut before each top-level heading, so that a section many prompts share is stored once."
        return [p for p in re.split(r"(?m)^(?=# (?:Method|Common|Task|Near|Decisions|Signatures|Bases|Targets|Seed|Provenance|Code|"
                                    r"Requested outcomes|Answer|Handoff|Conventions|Declared signatures|Existing|Tests of removed items|Correction|"
                                    r"Result of the last attempt|Your files as they stand)\b)", prompt) if p]

    def key(self, role, prompt):
        r = self.roles[role]
        return sha("\0".join([role, r["model"], r["effort"], SYSTEM, prompt]))

    def ask(self, role, prompt, what=""):
        "One answer. Returns the call's record, which holds `answer`."
        k = self.key(role, prompt)
        with self.lock:
            if self.spare.get(k):
                return self.spare[k].pop(0)
        return self.call(role, prompt, what, k)

    def ahead(self, asks):
        "Fetch answers in parallel. They wait in `spare` until `ask` puts the same question."
        want, seen = [], {}
        for role, prompt, what in asks:
            k = self.key(role, prompt)
            seen[k] = seen.get(k, 0) + 1
            if seen[k] > len(self.spare.get(k, [])):
                want.append((role, prompt, what, k))
        with concurrent.futures.ThreadPoolExecutor(self.parallel) as pool:
            for c in pool.map(lambda w: self.call(*w), want):
                self.spare.setdefault(c["key"], []).append(c)

    def call(self, role, prompt, what, k):
        r = self.roles[role]
        for tries, wait in enumerate((0,) + tuple(self.waits)):
            with self.lock:
                if self.budget is not None:
                    if self.budget <= 0:
                        raise CallFailed("the number of calls allowed for this step is used up")
                    self.budget -= 1
            time.sleep(wait)
            c = self.once(role, r, prompt, what, k, tries)
            if c["ok"]:
                return c
        raise CallFailed(f"{r['cli']} gave no answer for {role} ({what}): {c['error']}")

    def once(self, role, r, prompt, what, k, tries):
        tmp = pathlib.Path(tempfile.mkdtemp(prefix="run-call-"))
        argv = command(r["cli"], r["model"], r["effort"], tmp)
        text = prompt
        if r["cli"] == "agy":
            text = json.dumps({"event": "user", "message": {"content": [{"type": "text", "text": SYSTEM + "\n\n" + prompt}]}}) + "\n"
        elif r["cli"] == "codex":
            text = SYSTEM + "\n\n" + prompt
        env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDECODE", "CLAUDE_CODE_"))} | {"PWD": str(tmp)}
        began, clock = datetime.datetime.now(datetime.timezone.utc), time.time()
        out, err, error, answer, seen, usage = "", "", None, None, [], None
        try:
            p = subprocess.Popen(argv, cwd=tmp, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                 start_new_session=True, text=True, encoding="utf-8", errors="replace")
            try:
                out, err = p.communicate(text, timeout=self.timeout)
            except subprocess.TimeoutExpired:
                os.killpg(p.pid, signal.SIGKILL)
                out, err = p.communicate()
                error = f"no answer within {self.timeout} seconds"
            if error is None and p.returncode:
                error = f"exit {p.returncode}: {(err or out)[-400:]}"
            if error is None:
                answer, seen, usage = read_output(r["cli"], r["model"], out, tmp)
                if not answer.strip():
                    error = "an empty answer"
                elif seen and not any(m.startswith(r["model"]) for m in seen):
                    error = f"the tool reports the model {' '.join(seen)} and not {r['model']}"
        except (OSError, ValueError, KeyError) as ex:
            error = f"{type(ex).__name__}: {ex}"
        left = sorted(q.relative_to(tmp).as_posix() for q in tmp.rglob("*") if q.is_file() and q.name != "answer.txt")
        shutil.rmtree(tmp, ignore_errors=True)
        shown = [("<system prompt>" if a == SYSTEM else a).replace(str(tmp), "<tmp>") for a in argv]
        with self.lock:
            parts = []
            for piece in self.pieces(prompt):
                h = sha(piece)
                f = self.dir / "text" / f"{h}.md"
                if not f.exists():
                    f.write_text(piece, encoding="utf-8")
                parts.append(h)
            c = {"n": 1 + max([x["n"] for x in self.calls], default=0), "role": role, "what": what, "key": k, "try": tries,
                 "ok": error is None, "error": error, "cli": r["cli"], "version": self.versions.get(r["cli"]), "model": r["model"],
                 "confirmed": seen, "family": r["family"], "effort": r["effort"], "argv": shown, "at": began.isoformat(timespec="seconds"),
                 "seconds": round(time.time() - clock, 1), "prompt": parts, "prompt_chars": len(prompt),
                 "answer": answer, "answer_chars": len(answer or ""), "usage": usage, "files_left": left}
            if error:
                c["raw"] = {"stdout": out[-4000:], "stderr": err[-4000:]}
            self.calls.append(c)
            with self.log.open("a", encoding="utf-8") as f:
                f.write(json.dumps(c, ensure_ascii=False) + "\n")
        return c

    def ask_until(self, role, prompt, what, read, corrections=2):
        """An answer that `read` can decode. Where it cannot, the same author gets the message again with the answer and
        what is wrong with it. Returns (decoded, the calls it took) or raises Malformed with the last fault."""
        self.version(self.roles[role]["cli"])
        used, text = [], prompt
        for turn in range(corrections + 1):
            c = self.ask(role, text, what + (f", correction {turn}" if turn else ""))
            used.append(c["n"])
            try:
                return read(c["answer"]), used
            except Malformed as ex:
                fault = str(ex)
                text = (f"{prompt}\n# Correction\n\nYour earlier answer cannot be taken:\n\n" + "\n".join(
                    f"- {l}" for l in fault.splitlines()) + f"\n\nThe earlier answer:\n\n````\n{c['answer'].strip()}\n````\n\n"
                    "Give the whole answer again in the form asked for, with these faults put right.\n")
        ex = Malformed(fault)
        ex.calls = used
        raise ex


def find_calls(v):
    "Every call number an event names."
    if isinstance(v, dict):
        yield from v.get("calls", []) if isinstance(v.get("calls", []), list) else []
        for x in v.values():
            yield from find_calls(x)
    elif isinstance(v, list):
        for x in v:
            yield from find_calls(x)
