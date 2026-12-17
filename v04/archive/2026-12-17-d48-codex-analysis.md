# D48: analysis of the Codex final review

2026-12-17. Subject: the canon at `f5e9664`. Raw output: `2026-12-17-d48-codex-review.md` (gpt-6.3-astra, extra high, read-only, one call per lens). Lenses: adversarial, edge-case hunter, verification gap and structure, from the BMad review skill, each given its lens file verbatim. Nothing in the canon was changed for this analysis.

## 1. Bottom line

The regression is closed: no lens re-raised any of its seven rows. The fix is not finished, though. Codex found 11 defects in what D48 added, and it showed that my cases pin the headline behaviour but not its boundaries: 17 mutations of the changed logic that it proposed all pass my 28 cases. I reproduced every one of them.

The engine sections still do not converge under review. This pass named 20 older engine defects that no earlier pass had named, on top of the 21 already listed.

## 2. Verdict on the 121 rows

| Bucket | Rows | Distinct | What it means |
|---|---|---|---|
| A. Defects in what D48 added | 25 | 11 | Mine to fix. Six are sentences I wrote that the engine does not bear out |
| B. Cases that do not pin the logic | 33 | about 25 | The fixtures file is weaker than its 28 of 28 suggests |
| C. Older engine defects already listed | 26 | 20 of the 21 listed, 2 choices | Codex marked them `listed`, as asked |
| D. Older engine defects, new to the list | 30 | 20 | Predate D48. None was in an earlier review |
| E. Restructuring proposals | 5 | 5 | Would save about 85 words. Section 7 |
| F. Not a defect | 2 | 2 | One reading of a commit message, one "preserve" |

| Lens | Rows | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|
| Adversarial | 25 | 8 | 4 | 3 | 10 | 0 | 0 |
| Edge-case hunter | 58 | 11 | 8 | 23 | 15 | 0 | 1 |
| Verification gap | 22 | 2 | 20 | 0 | 0 | 0 | 0 |
| Structure | 16 | 4 | 1 | 0 | 5 | 5 | 1 |
| Total | 121 | 25 | 33 | 26 | 30 | 5 | 2 |

Codex counted 85 rows as new. By my count 88 are (A, B, D), because three rows it tied to a choice of mine are defects in that choice.

## 3. Defects in what D48 added

"Run" means I executed the case in the harness. "Read" means I checked the cited lines.

| # | Defect | Rows | Checked | Weight |
|---|---|---|---|---|
| 1 | Revisions written together are exempt from each other for ever. A flow and its story are rewritten, the flow is promoted, a human then rewrites the flow again: the story still inherits the upstream accept, given a fresh agreeing review | Adv 1, Edge 1 | Run | High. It is the original regression, narrowed to co-written revisions. I knew the trade-off and did not state it in the report |
| 2 | A generation records one set of inputs for all its revisions. A parent that only the second scenario names becomes an input of the first, so its change ends both approvals, and the pass that changes it does not revisit the first | Adv 3, Edge 2, Structure 4 | Run | High. The silent half predates D48 for slice members outside a revision's basis. D48 widened it |
| 3 | A round's pack names the review of its first root. A request may target another root, so the author can be handed the wrong dissent and still close the request | Adv 13, Edge 16, Gap 11 | Read. Codex ran it | Medium |
| 4 | A round whose subject has no current review is admitted with no review in its pack. The `# Task` format has no variant for a missing review, note or gap | Edge 15, Edge 22, Gap 10, Structure 10 | Run | Medium |
| 5 | I3 now says a reject always redirects. `valid` requires a report rejection to carry none | Adv 16, Edge 21, Structure 7 | Read | Medium. An agent following I3 invalidates the batch |
| 6 | M5 now says a reply that fails or times out goes to a human at once. That holds for a dissent round. A failed response to a gap raises nothing and counts no round | Adv 15, Edge 18 | Read | Medium. The sentence overstates the engine |
| 7 | M6 says contributors. The status projection counts distinct deciders | Adv 20 | Read | Low |
| 8 | The M4 verdict sentence is narrower than the engine, which also counts every violation in the code links and artifacts of the resulting code | Edge 25 | Read | Low |
| 9 | The subject key rule does not say whether the revision joins the key, nor how a deleted artifact's null hash is written | Adv 17, Edge 23, Structure 8 | Read | Medium. Requests match on subjects |
| 10 | The EARS exclusions still pass two sentences through the entity field or across a line break | Adv 21, Edge 24 | Read | Low |
| 11 | A handoff draft with items, no reasons or blank invariants is refused only by the prose of a primitive | Edge 13 | Read | Low |

Rows 5 to 10 are text I added in D48. Each described the engine from one branch of it.

## 4. The cases

| Finding | Rows | Checked |
|---|---|---|
| 17 mutations of the changed logic leave all 28 cases passing: recording only the first output's relations, dropping `separates`, a one-hop `design`, sorting the roots, dropping the pack or the slice from the read set, any existing parent, exempting repair, round and upward, the import ID check, any root as trigger, an early return for removals, and more | Gap 1–3, 6, 7, 13–19, 21, 22, Adv 22, Edge 27, Structure 15 | Run: 17 of 17 survive. Of 20 mutations, the cases kill only the three I wrote them for |
| Records and code of a related item are never exercised: the harness returns no decision records and fingerprints by path alone | Gap 4, 5, Adv 24, Edge 29 | Read. Choice 1 of the D48 report is therefore untested |
| Two import cases build an aggregate under a term, which M3 does not allow | Adv 23, Edge 28 | Read |
| The format cases check pack fields in memory. Nothing renders the Markdown | Adv 25 | Read. The rendering is prose in I4, so there is nothing to execute |
| Other gaps: a pending root with a live base, several reviews, a refused batch with a valid output, an import ancestor that changes | Gap 8, 9, 12, 20 | Read |
| Harness faults: the `system_subject` stub ignores EARS prefixes, optional arrays default to empty, `known` accepts blank names, a helper can overwrite a pending revision, and `python -O` skips every assertion | Edge 30–34 | Read |

This lens is the most useful result of the review. It is mutation testing done by reading, and it is right.

## 5. Older defects, already listed

Codex re-found 20 of the 21 listed defects (§3 of the D47 analysis, and defect 21 of the D48 report) and choices 6 and 7. Rows: Adv 2, 5, 6; Edge 4–8, 38–55. Nothing to add.

## 6. Older defects, new to the list

All predate D48. Numbering continues the build list.

| # | Defect | Rows | Checked |
|---|---|---|---|
| 22 | Admission accepts a relation to any slice item, but the agent reads only the pack. A story can cite a requirement it was never shown | Adv 4, Edge 12, Structure 1 | Run |
| 23 | An import records no layer-scoped product constraint or system-wide requirement for the design it creates, because it has no single tier | Adv 7, Edge 3 | Read |
| 24 | Two new components that depend on each other can never be promoted: each one alone has a missing dependency | Adv 8, Edge 10 | Read |
| 25 | Import order is checked for parents only. Intent, product, intent is admitted | Adv 9, Edge 9 | Run |
| 26 | The `import` operation takes paths only. Governing roots, which `generate` accepts, are not in the interface | Adv 10 | Read. Two of my cases use them |
| 27 | A scan does not record the paths it was asked to inspect | Adv 11, Edge 11 | Read |
| 28 | A derivation that supplies an evidence map gets import evidence on its revisions | Adv 12, Edge 14 | Run |
| 29 | A request's detail (the gap, a human redirect) does not reach the drafting agent. Only a `round` pack carries a review | Adv 14, Structure 5 | Read |
| 30 | A second decision record that names a promoted revision in `justifies` is skipped by that revision's review context | Adv 18, Edge 26 | Read |
| 31 | I4 says agents append decision records through `generate`. No result carries a record | Adv 19, Structure 13 | Read. Related to listed row 6 |
| 32 | An alternative request survives a later agreeing review | Edge 17 | Read |
| 33 | An incoming review is matched to its request before it is staged, so the answer's locator does not exist yet | Edge 19 | Read |
| 34 | A deferral that redirects does not resurface when only the redirected item changes | Edge 20 | Read |
| 35 | Changed authorship with the same path, hash and role is not a change | Edge 35 | Read |
| 36 | A declaration-only change omits the affected component's runners | Edge 36 | Read |
| 37 | A manifest-only change can disable assertions without build evidence | Edge 37 | Read |
| 38 | A later import candidate is not reconsidered in the pass that resolves its earlier tier | Edge 57 | Read |
| 39 | A stale confirming review still classifies a revision as editorial | Edge 58 | Read |
| 40 | A generation's slice adds every product constraint at the system tier, not only those that bind what it writes, as M2 says | Structure 2 | Read |
| 41 | A review's inputs are the basis of the revision, its children and the boundaries that separate it. M2 says "its basis" | Structure 3 | Read |

## 7. Restructuring proposals

| Proposal | Rows | My view |
|---|---|---|
| One table for the pack: section, source field, rendering, order | Structure 9 | Do it. Saves about 90 words and removes the "refs in ID order" clash with trigger-first roots |
| `draft_result` as a task-by-field table | Structure 6 | Do it. It is the format an author needs |
| The upstream-accept sentence inside its approval-path row | Structure 11 | Do it |
| Status precedence in the M5 status table | Structure 12 | Do it. A review with both dissent and a gap is `drift` |
| Base: "the revision current when this revision was created, if any" | Structure 14 | Do it |

## 8. What this says about the method

| Observation | Evidence |
|---|---|
| Executing beats reading, and mutating beats executing | My eight read-only rounds in D47 found nothing Codex then found. My 28 cases closed the regression. Codex's mutations show what the cases miss |
| My solo pass still stops early | I wrote cases for what I had changed, not for the boundaries around it. 3 of 20 mutations killed |
| Describing the engine in prose from one branch produces false sentences | Six of the eleven D48 defects |
| The engine sections are not converging | New engine defects per external review: 13 (D46), 24 (D47), 20 older plus 5 in new logic (D48) |
| Four lenses were enough | 121 rows against 120 from ten lenses, and 73% actionable against 64% |

## 9. Recommendation

1. Harden the cases until every probe mutation fails, and give the harness real decision records and content fingerprints.
2. Fix the 11 defects of section 3 against those cases. For 1 and 2 that means recording inputs per revision and comparing against the graph without the generation's own promoted revisions.
3. Apply the five proposals of section 7.
4. Add defects 22 to 41 to the build list and change none of them now.
5. Then stop editing the engine sections by review. Forty-one listed defects say they need to run before they are trusted.

A last Codex pass on the diff alone, through the edge-case and verification-gap lenses, is cheap and is the only check that has caught my own mistakes so far.

## Appendix: row map

| Lens | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| Adversarial (25) | 1, 3, 13, 15, 16, 17, 20, 21 | 22–25 | 2, 5, 6 | 4, 7–12, 14, 18, 19 | | |
| Edge-case hunter (58) | 1, 2, 13, 15, 16, 18, 21–25 | 27–34 | 4–8, 38–55 | 3, 9–12, 14, 17, 19, 20, 26, 35–37, 57, 58 | | 56 |
| Verification gap (22) | 10, 11 | 1–9, 12–22 | | | | |
| Structure (16) | 4, 7, 8, 10 | 15 | | 1, 2, 3, 5, 13 | 6, 9, 11, 12, 14 | 16 |
