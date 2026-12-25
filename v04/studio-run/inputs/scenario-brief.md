# Brief for the acceptance scenarios

You write acceptance scenarios for an application called Studio. You have three inputs in this folder: the intent of its owner
(`intent.md`), the note that says how it is called and which files it reads and writes (`engine-port.md`), and the fixture
projects (`fixtures/`). Nothing else exists yet, and you ask for nothing else.

Write 24 scenarios to `scenarios.json`. They judge whether an application does what the owner asked for. Each of them would let
the owner say: if this fails, I did not get what I wanted.

- Every scenario follows from a sentence of the intent, and names it. It may use any fact of the port note. It expects nothing that neither of them settles, so that every application that does what the owner asked for passes.
- They cover the attention view: seeing every entry that waits, opening one, and recording a decision. Seven or more test a decision. Eight or more start from a project that is empty, damaged, missing a file or no project, or ask for something that must be refused.
- They differ in what they test. No two fail for the same single defect.
- Every expected value is computed from the fixture's files, and you check it against them before you finish.

`scenarios.json` is one JSON list. An element has these fields:

| Field | Content |
|---|---|
| `id` | `S01`, `S02` and so on |
| `title` | What the scenario shows, in one sentence |
| `intent` | The sentence of the intent it follows from, quoted |
| `fixture` | The folder it starts from: `open`, `empty`, `damaged`, `missing` or `no-project` |
| `steps` | The commands in order. Each has `args` (a list of strings, where the word `PROJECT` stands for the project's folder), `exit` (0 or 1) and, where it matters, `stdout` (the JSON values expected, as Sect. 5 of the note compares them) |
| `files` | Optional: what a file of the project holds after the last step, by path, as the list of its JSON lines, or `null` where the file must not exist. Every file that is not named must be unchanged |

One element as an example of the form, on a fixture that does not exist:

```json
{"id": "S00", "title": "An entry that is not there cannot be opened.", "intent": "See what waits for my decision",
 "fixture": "example", "steps": [{"args": ["show", "PROJECT", "ATT-900"], "exit": 1, "stdout": {"error": {"code": "no_entry"}}}]}
```

When the file is written, answer with the number of scenarios and nothing about their content.
