# D43 review report (2026-12-16)

Ilya asked (D43, 17:36Z): "let codex fix all the issues using Astra 6.3 / Extra High and you review the fixes". "All the issues" are the open items of the D42 report (`2026-12-16-d42-review-report.md`). Codex (gpt-6.3-astra, reasoning effort xhigh, write access limited to a fresh worktree) fixed them. The ideation thread (Claude) reviewed every fix round. The Mac session ran Codex, checked each round and pushed it. Codex's per-round fix log is `2026-12-16-d43-fix-log.md`.

## Rounds

| Round | Commit | Codex fixed | Claude's review found | Kept as open |
|---|---|---|---|---|
| 1 | b91686b | 37 open D42 items, R3-01..25 rechecked, 6 extras (66 rows) | 6 major, 5 minor (C1-01..11) | — |
| 2 | a7e2c0e | C1-01..11, plus 3 extras (C1-12..14) | 9 of 11 verified; 3 major, 3 minor (C2-01..06) | — |
| 3 | 7ab6a4b | C2-01..06 | All verified; 2 major, 2 minor (C3-01..04) | — |
| 4 | f36db50 | C3-01..04 | All verified; 1 minor (pre-existing), 1 design note | C4-01 |

Codex logged no "decision needed" and no "not fixed" rows in any round. The reviews are in project files as `v04/canon/d43-review-r1.md` to `-r3.md`. Round 4's review is the "Open" and "Design changes" sections below.

## Checks on the final state (f36db50)

| Check | Result |
|---|---|
| Methodology names no document, prefix, path, function, format, language or host | Clean (strict grep, `\bRust\b`) |
| Implementation never names adapters or host products | Clean |
| 10x as a rule, goal or constraint | Absent |
| Every helper the pseudo-code calls has one definition | Yes |
| Counter-instructions in methodology prose (D37) | None |
| Ledger D1–D42 unchanged by Codex | Yes |

| File | D42 end (db830a8) | D43 end | Change |
|---|---|---|---|
| Methodology | 39,028 B | 33,215 B, 380 lines | −15% |
| Implementation | 69,941 B, 938 lines | 67,128 B, 1,328 lines | −4% bytes, +42% lines |

Implementation lines grew because Codex wrapped the pseudo-code into shorter lines. Most of the added mechanism replaced prose rather than adding to it, but D30 still argues for a pruning pass.

## Design changes Ilya should know about

These are fixes, not new decisions, but each one changes behaviour that the D42 canon described differently.

| Area | Now | Why |
|---|---|---|
| Evidence trust boundary | Stated in M2 and I1. VibeLoom trusts the host's reports of work origin, completeness, roles, authorship, tests, tags, exercised code and execution, and checks them against each other after delivery. | D42 open item, resolved per the 2026-12-14 "enforce after the fact" decision |
| Pass end state | Every affected revision ends `ok`, waiting on a human, waiting on requested evidence, or approved and waiting for the next Reconcile. Only Reconcile promotes. | Liveness (C1-01) |
| Propagation scope | Changed items, their dependents (reverse basis, transitive), and one hop up to parents and separated containers. It used to reach the whole connected graph. | C2-01 |
| Review currency | The transitive item basis, plus code only from paths linked directly to the item (and a component's own paths). | C1-06 |
| Completeness | A review records a `gap` separately from dissent. A gap leaves the revision `unverified` and asks for realization. After the round limit it goes to a human as a `gap` entry, the seventh attention type. | C1-04, C2-05, C3-01 |
| Model rounds | Gaps and dissent share one limit per revision. The count resets on gap-free agreement, on any human decision on that revision, or when the review basis changes. Rounds now run in every pass type, including submission checks and generation. | C2-05, C3-02 |
| Work IDs | Single-use. The exception is a follow-up that resubmits unchanged work under the same ID to answer the latest attempt's evidence request, and it gets a full re-evaluation. A rejected attempt needs a fresh handoff, or a fresh hot-fix ID. A stale slice is now a `block` (`refresh`). | B-20, C1-02, C2-03 |
| Plan | Story coverage requires the one valid accepted plan to cite the story, its epic or its flow. Only plan-changing submissions carry the plan, and they must leave it valid. Plan edits no longer stale handoffs or executable evidence. | B-07, C1-03, C2-02, C2-04 |
| Leak criteria | "Each item holds only its tier's detail and refers to items of other tiers through relations". Plan entries refer to requirements by citation alone. | C1-05 (D9) |
| Editorial classification | The latest review before promotion decides, and promotion freezes it. This replaces D41's "first explicit review is final". | C1-13 |
| Store versions | Readers refuse other major versions, instead of supporting every earlier one. | C1-10 |

## Open

| ID | Finding | Suggested fix |
|---|---|---|
| C4-01 | **Pre-existing, minor. Fixed after round 4 (Ilya "ok", 18:52Z), then two follow-ups (4b17d6b, 30c5093); a third Codex check confirmed all targeted findings closed and raised C5-01..05.** A human `accept` on a pending revision that has a dispute entry recorded no review citation, so after promotion the same dissent reopened a dispute. | `decide` now has every decision made through a dispute or gap entry cite the latest review, whether the revision is pending or current (I9, I3 `decisions`, M6 decision table). Follow-ups after two Codex checks (f4d12ab: 2 major, 1 minor; 4b17d6b: 1 major): an upheld dissent, ruled on while pending or current and whenever promotion happens, yields one code-repair request per upheld review, and only for an item that has code paths (`continue_work`, new `fulfilled`); M6 says only acceptance through the dispute entry upholds. |
| C5-01 | **Open, major.** Request machinery, pre-existing: `ask()` dedups by exact snapshot equality while `applies()` uses `same()`, so an editorial parent change can issue a duplicate request for the same review; answering one leaves the other blocking `ok`. | Dedup in `ask()` with `same()`. |
| C5-02 | **Open, major.** Follow-up scope: a held downward design upheld against a dissent, then released by a newer agreeing review on the same basis, loses the code-repair obligation because `continue_work` reads only the latest review. | Decide whether a later agreeing review discharges an upheld dissent; if not, key the obligation to the ruling, not the latest review. |
| C5-03 | **Open, major.** Request machinery, pre-existing: a `code` request is satisfied by any change in `paths_for`, so a test-only edit can discharge a signature repair. | Require the change to touch code the review saw, with a rule for EARS items whose review sees only tests. |
| C5-04 | **Open, major.** Pre-existing: `current_failure()` requests reuse the review key and bypass `fulfilled()`, so historical failure evidence can reissue an answered request. | Give confirmed failures their own request identity. |
| C5-05 | **Open, minor.** An upheld removal with a dangling signature gets a request no submission can answer; repairing the link invalidates it unanswered. | Exclude retired revisions, or route dangling links to the structural repair request. |
| Note | Kept as is (Ilya "ok", 18:52Z, to the recommendation). Model rounds now run in submission checks and generation passes as well as in Reconcile. That fits D17 (models settle what they can before a human sees it). The cost is that `check` on a submission can call models. | Ilya to confirm, or keep rounds in Reconcile only and have other passes request a review. |

## Assessment

The findings shrank with each round, 11 → 6 → 4 → 1, and moved from liveness and semantic regressions to escalation edge cases. Three targeted Codex checks of the C4-01 fix then closed every finding they aimed at, while a deliberate hunt for request loops surfaced C5-01..05 in the request plumbing, mostly pre-existing. The leak and v03-coverage criteria from D42 still hold. I'd treat the methodology as ready for Ilya's hand review. The implementation is coherent pseudo-code with no undefined helpers, but it is only checked by reading. Codex reported passing "in-memory behavioural tests" in rounds 2 to 4, and those are not part of the repository. The next step that adds real assurance is the one the D42 report named: turn the review counterexamples into executable conformance fixtures during the build.
