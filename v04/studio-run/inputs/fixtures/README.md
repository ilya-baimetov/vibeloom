# Fixture projects

Each folder is what Studio finds on disk. `open` and `empty` were produced by running the canon's specification at commit
`48cc4c4` (`python3 fixtures.py`). The others are made from them by hand as named here.

| Folder | What it is |
|---|---|
| `open` | A project of a club library with 8 open entries: `ATT-017` report on INT-004, `ATT-009` dispute on INT-003, `ATT-010` gap on INT-003, `ATT-016` held on PRD-001, `ATT-014` proposal on PRD-003, `ATT-013` approval on DOM-001, `ATT-011` approval on USM-001, `ATT-012` dispute on USM-001 |
| `empty` | A project that was just started. No entry is open |
| `damaged` | The project `open`, with `.vibeloom/attention.json` cut off in the middle |
| `missing` | A project folder without `.vibeloom/attention.json` |
| `no-project` | A folder with a text file and nothing of VibeLoom |
