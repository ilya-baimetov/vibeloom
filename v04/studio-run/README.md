# Driver of the simulated run

The run builds one application, VibeLoom Studio, by the canon of VibeLoom v04. No engine is built yet, so the canon's own pseudo-code
(`v04/vibeloom-implementation.md`, executed through its test harness) is the engine here. This folder holds what surrounds it: the loop that puts
the engine's requests to the models, the tools that read a Rust crate, the record sheets, and a dry run with stand-ins for the models.

The protocol of the run is a separate document. Nothing here is frozen yet.

## Files

| File | What it does |
|---|---|
| `run.py` | The one command. `python3 run.py -h` lists its verbs |
| `canon.py` | Loads the canon and its harness at any commit, and cuts the `# Method` section of a pack from the methodology |
| `engine.py` | A project: an append-only log of inputs (`.run/events.jsonl`), replayed through the specification |
| `loop.py` | Decides what to ask next from the open requests, and stops where a human decides |
| `forms.py`, `models.py` | The prompts and their decoders. The calls to `claude`, `agy` and `codex`, each logged whole |
| `delivery.py`, `crate.py`, `extract/` | One handoff: declarations, tests, code, `cargo test`, extraction with `syn`, submission |
| `events.py`, `sheet.py`, `attention.py` | The human's edits and decisions, hot-fixes. The record sheets. The canon's `query attention` as JSON |
| `fixtures.py`, `scenarios.py` | The fixture projects, produced by the specification. The runner of the hidden scenarios |
| `inputs/` | The settings of the run (`config.json`), the engine port note, the fixtures and the brief for the scenario session |
| `dryrun/` | Stand-ins for the models, the human and Studio, and the checks that use them |

## Rules it keeps

1. Every input is an event in the log, and every state is a replay of the log. The trace hash of a replay is the same on the harness as it stands and on the faster one (`run.py verify`).
2. The specification alone computes findings, statuses, requests, entries and verdicts. The loop chooses the order of the work.
3. A model sees one prompt in an empty folder, with the tools, the memory and the project files of its command-line tool switched off. `run.py preflight` checks what still leaks in.
4. An answer that cannot be decoded goes back to its author with the faults, twice. Three attempts that do not settle a matter bring it to the human as a report.
5. Each completion criterion has its own test file, and an answer can delete a file. A review rests on the files whose tests name its item, so one shared test file would end the reviews of every item in it whenever a story is added.
6. `scenarios.py` prints counts and hashes. It never prints what a hidden scenario says or how it ended before `open` is called for scoring.

The harness iterates over sets, so a trace depends on Python's hash seed. Every entry point starts again with `PYTHONHASHSEED=0`.

## Checks without a model

```
python3 dryrun/dry.py /tmp/dry                       # a made-up project from its seed to accepted code, about a minute
python3 dryrun/changes.py /tmp/dry /tmp/events       # the six changes and six faults, each on its own copy, four at a time
python3 dryrun/settle.py OUT CANON 8/4 1,2,3,4       # whether it settles when reviewers change their minds, about two minutes
python3 dryrun/reach.py CANON TEXT TEXT ...          # how far one change reaches in the larger project of the D55 simulation, under several texts
python3 dryrun/stories.py OUT CANON --more 5 --renew  # what a handoff governs, answers for and holds, story after story
python3 run.py verify /tmp/dry                       # one trace on both harnesses. Slow: a minute for 40 events, over ten for 67
python3 fixtures.py COMMIT HARNESS                   # writes inputs/fixtures again
python3 dryrun/port.py COMMIT HARNESS                # the port note's rules for decisions against the specification
```

With `SETTLE_DESIGN=1`, `settle.py` gives each component a system requirement. Without it the made-up project has none, and rules about them show no effect.
A trial text of the implementation can take the place of the commit's: `settle.py` takes it as `COMMIT+FILE`, and a project that holds
`.run/implementation.md` runs on that text. `run.py verify` says so in its line.

The settings of the run are rehearsed with `run.py init FOLDER --config inputs/config.json --intent FILE --note inputs/engine-port.md --fixtures inputs/fixtures`
and then `dryrun/dry.py FOLDER`. Set `waits` to zeros in a copy of the settings first, because the stand-ins fail on purpose now and then.

## First calls to real models

`python3 run.py preflight inputs/config.json`, then `python3 dryrun/pilot.py FOLDER --calls 15` and `python3 run.py cost FOLDER --expect 180`. The pilot is a
throwaway project that has nothing to do with Studio. With `dryrun/bin` on the PATH it calls the stand-ins instead.

They need Python 3 with PyYAML, `cargo`, and the canon commit in the local clone (`git fetch origin BRANCH`).
