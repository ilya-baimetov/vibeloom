# Freezes of the simulated run on VibeLoom Studio

The run lives in the repository vibeloom-studio, which becomes public before the paper is submitted. Until then this file fixes what was frozen and when.

| Freeze | Commit of vibeloom-studio | sha256 of its list in `freeze/` | Hidden scenarios |
|---|---|---|---|
| A, 27 December 2026 | `8b6dd7681f63e59da4e578966b433070b689cc33` | `681aecd7927165bc863915c483542a5240e0f47c0c4833f4ee0a9cf89b0c7b60` (`freeze-a.md`) | 24, sha256 `c0dbece0e53b05766a3462bca9b41bca9ebc06f82ca56844fd72c5096b5ba7ba` |
| B, 30 December 2026 | `1a7759c9fe2e1df435e520b2f3f10a74a8066712` | `5b61bd1b1b9a21afe5aefdfcb8d028f2bed5e23ccc6c3b481bb985d1089e1164` (`freeze-b.md`) | The same 24. Sealed result on the closed baseline: sha256 `230a44485facb4eb18a962a811b67272a99531c2d2c25273df221b4ec8dcefc1` |

The list of Freeze A names the protocol, the canon commit `57d3363`, the models and every file of the driver, each with its hash.

The list of Freeze B names the closed baseline, its log, contract and code, and the exact text of the twelve events, before any of them is applied.
