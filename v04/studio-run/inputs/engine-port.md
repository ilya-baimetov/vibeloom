# Engine port of Studio

Status: draft of 26 December 2026, for Ilya's approval before Freeze A. Canon commit: b43c2e9.

No VibeLoom engine is built yet. This note says how Studio meets the engine in the simulated run: which files it reads, what it
may write, and how a test calls it. It settles form alone. What Studio shows, asks and refuses beyond this note follows from the
intent and the contract.

## 1. Files

A project is a folder that holds a folder `.vibeloom/`.

| File | Content | Studio |
|---|---|---|
| `.vibeloom/attention.json` | What the engine answered to `query attention` at the end of its last pass | Reads |
| `.vibeloom/config.json` | The settings of the project | May read |
| `spec/*.md` | The items of the contract | May read |
| `.vibeloom/next-decisions.jsonl` | The decisions that the next pass receives, one JSON object per line. The file is absent until the first one. The engine empties it when it takes them | Reads, and writes this file alone |

Every file is UTF-8. The engine computes each status and each list of open entries. A decision that Studio records changes no
status and closes no entry before the next pass, which the run does not start from Studio.

## 2. The attention file

| Field | Content |
|---|---|
| `schema`, `change` | Version of the form, and the ID of the last pass |
| `entries` | The open entries in the engine's order: those that reach the most items first |
| `pending`, `held` | Revisions that wait, as `{id}@{revision}`. Those in `held` cannot take effect as they stand |
| `unsubmitted` | Code paths that changed and were not submitted, by component |
| `record_findings`, `digest` | Findings on decision records, and the revisions that took effect without a direct decision |

An entry has these fields:

| Field | Content |
|---|---|
| `id`, `type` | For example `ATT-012`. The type is `proposal`, `approval`, `held`, `dispute`, `gap` or `report` |
| `options` | The actions that the engine takes on this entry, from `accept`, `reject` and `defer` |
| `reasons` | Why it is open. A reason of the form `CHG-020/reviews/1` is the `key` of a review of the target |
| `targets` | The revision to decide on, with its fields. A report has none |
| `refs` | For a report, the items it speaks of, with the same fields |
| `near`, `impact` | Items around it (`id`, `revision`, `kind`, `title`, `text`), and the IDs of all items it can reach |

A target has `id`, `revision`, `tier`, `kind`, `title`, `text`, `derives_from`, `depends_on`, `lifecycle` (`pending` or `current`), `origin`,
`removed` (true where the revision removes the item), `status` (`ok`, `unverified` or `drift`), `base` (the revision it replaces, or
null), `decision` (the last decision on it, or null), `findings`, `reviews` and `runs`. An item can be the target of two entries.
Where a revision states why its item cannot be tested or is not realized yet, the target also has `untestable_reason` or
`unrealized_reason`. Where it changes other data than title and text, the target also has `changes`: each changed field with its
value `before` and `after`. No fixture holds any of the three.

## 3. A decision

| Field | Content |
|---|---|
| `entry_id` | The ID of an open entry |
| `action` | One of the `options` of that entry |
| `by` | Who decides, not blank |
| `reason` | Why, not blank |
| `redirect` | IDs of the items to work on again, possibly none |

The engine refuses all decisions of a pass when one of them breaks a rule:

1. The entry is open, and the action is among its options.
2. `by` and `reason` hold more than white space.
3. Every ID in `redirect` is the ID of an item of the project. The IDs in the entry's targets, `refs`, `near`, `impact`, `derives_from` and `depends_on` are such IDs.
4. A `reject` on a target names at least one item in `redirect`. A decision on a report names none.
5. An `accept` names items in `redirect` only on a dispute.
6. No two decisions name the same entry or have the same target.

`next-decisions.jsonl` therefore holds, at any time, only decisions that the engine takes together.

## 4. Commands

Studio's functions are reached through one command, `studio`. The screens sit on the same functions, and are tested as data by the
project's own tests.

| Command | Writes to standard output |
|---|---|
| `studio list PROJECT` | `{"entries": [...]}`: every open entry in the engine's order, each with at least `id`, `type`, `options`, `reasons` and `items`, the IDs of its targets and refs |
| `studio show PROJECT ENTRY` | `{"entry": {...}}`: the entry with at least every field of Sect. 2, unchanged |
| `studio decide PROJECT ENTRY ACTION --by NAME --reason TEXT [--redirect ID]...` | `{"recorded": {...}}`: the decision with the fields of Sect. 3, once it stands in the file |

A command that succeeds ends with exit code 0. One that cannot do what it was asked writes nothing to the project, prints
`{"error": {"code": CODE, "message": TEXT}}` to standard output and ends with exit code 1. The message is for a person.

| Code | Case |
|---|---|
| `no_project` | The folder does not exist or holds no `.vibeloom/` |
| `no_attention` | The project has no `attention.json` |
| `damaged` | A file that the command needs cannot be read as the form of this note |
| `no_entry` | No open entry has that ID |
| `refused` | The decision breaks a rule of Sect. 3 |

A command line that does not follow the table ends with exit code 2. No scenario tests it.

## 5. How a scenario is compared

1. Every scenario starts from a fresh copy of one fixture project and runs one or more commands in turn.
2. For each command it states the exit code and the JSON values it expects. Standard output is parsed. Only the keys that the scenario names are compared, by value; further keys are ignored. The order of `entries` counts, the order of `items` and `redirect` does not. The text of a `message` is never compared.
3. After the last command it may state what a file of the project holds. `next-decisions.jsonl` is compared line by line as parsed JSON, in order. A file that a scenario does not name must be unchanged, byte for byte.
4. Standard error is ignored.

## 6. Fixture projects

The folder `fixtures/` holds five folders: `open`, `empty`, `damaged`, `missing` and `no-project`. Its `README.md` says what each is.
`open` and `empty` were produced by running the specification of the canon, and nobody wrote a status or an entry by hand.
