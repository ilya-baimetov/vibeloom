# Fixture projects

Each folder is what Studio finds on disk. `open` and `empty` were produced by running the canon's specification at commit
`7e4524c` (`python3 fixtures.py`). The others are made from them by hand as named here.

| Folder | What it is |
|---|---|
| `open` | A project of a club library with 8 open entries: `ATT-016` report on INT-004, `ATT-008` dispute on INT-003, `ATT-009` gap on INT-003, `ATT-015` held on PRD-001, `ATT-013` proposal on PRD-003, `ATT-012` approval on DOM-001, `ATT-010` approval on USM-001, `ATT-011` dispute on USM-001 |
| `empty` | A project that was just started. No entry is open |
| `damaged` | The project `open`, with `.vibeloom/attention.json` cut off in the middle |
| `missing` | A project folder without `.vibeloom/attention.json` |
| `no-project` | A folder with a text file and nothing of VibeLoom |
