# Codex review of the v04 canon at 2aea714: analysis

2026-12-17. Raw output: `2026-12-17-d47-codex-review.md`. Reviewer: Codex (gpt-6.3-astra, extra high, read-only), through the ten lenses of D47. Analysis: Claude, ideation thread, each row checked against the three files at `2aea714`. The canon is unchanged.

## Bottom line

Codex's verdict is "a substantial improvement, but the canon is not consistent enough to freeze". I agree. Of its 120 rows I confirm 77 against the text, 15 are design choices that belong to Ilya, and I reject 28. The single line of engine logic changed in D47 produced its top finding. My eighth round reported zero issues, and that result measured my blind spots, not the canon.

## 1. Verdict on the 120 rows

| My verdict | Rows | Of them "major" for Codex | Distinct issues | Meaning |
|---|---|---|---|---|
| Regression from D47 | 7 | 7 | 1 | Caused or widened by my change to `admissible` |
| Engine defect that predates D47 | 24 | 24 | 20 | Wrong or missing logic. Two were already logged in D46 |
| Text or format gap | 46 | 30 | about 30 | Method and engine disagree in wording, a term is overloaded, or an exact format is missing |
| Ilya's call | 15 | 10 | 8 | Design choices, not errors |
| Not a defect | 28 | 11 | n/a | Already decided, by design, over-strict or wrong |
| Total | 120 | 82 | | |

| Lens | Rows | Regression | Engine defect | Text or format | Ilya's call | Not a defect |
|---|---|---|---|---|---|---|
| 1 Definition | 19 | 1 | 1 | 8 | 1 | 8 |
| 2 Concept count | 10 | 0 | 0 | 2 | 5 | 3 |
| 3 Layering | clean | | | | | |
| 4 Abstraction level | 7 | 0 | 2 | 3 | 1 | 1 |
| 5 Conformance | 36 | 5 | 17 | 9 | 0 | 5 |
| 6 Cold read | 14 | 0 | 2 | 6 | 3 | 3 |
| 7 Traceability | 9 | 1 | 1 | 1 | 5 | 1 |
| 8 Duplication | 11 | 0 | 0 | 8 | 0 | 3 |
| 9 Mechanical | 8 | 0 | 1 | 5 | 0 | 2 |
| 10 Style | 6 | 0 | 0 | 4 | 0 | 2 |
| Total | 120 | 7 | 24 | 46 | 15 | 28 |

Codex found these clean: layering, with no downstream reference, no prefix in the methodology and no adapter or template in the implementation; calls, arities, field names, renames, tables and fences; step lists and prohibitions; and the four pack findings from its check of `c3b7656`, each re-verified on a synthetic graph.

Codex inflates severity. By my reading about a dozen distinct issues are major, meaning a wrong result or a broken workflow: the regression, eight engine defects in section 3 (rows 1 to 8) and four missing formats in section 4.

## 2. The regression

D47 let a generated revision relate to any item in its pack. Until then it could relate only to its slice. The review path follows the new relations. The provenance path does not.

```text
pack (what the agent reads) ──► admissible ──► output relations ──► context ──► review     sees the relation
slice (what is recorded)    ──► inputs_for ──► sources ──► lineage ──► cascade ──► upstream accept     does not
```

| Facet | Counterexample | Where |
|---|---|---|
| A pack-only parent escapes provenance | Scenario S is derived from capability A and also names B, read from `common`. B changes meaning. S's review goes stale and S is reviewed again, but `cascade` stays true and `sources` never names B. A fresh agreeing review promotes the draft, which was never regenerated, under A's approval. | I8 `inputs_for`, I9 `lineage` and `cascade` |
| Reparenting inherits approval | S derives from A. A derivation triggered by A rewrites S to derive from B alone. The old parent passes the trigger test and A's approval carries over. This existed inside the slice before D47, and D47 widened it to the whole pack. | I8 `admissible`, `generate` |
| The relation test differs by task | M2 now says every revision relates only to items in the pack or slice. I8 tests every relation only for `derive`. Other tasks test parents only. | M2 Generation, I8 `admissible` |
| Import is inconsistent | I left the import branch unchanged, so it refuses a parent it can see in `common` and accepts a dependency it cannot see. M2's sentence also omits import's earlier candidates. | I8 `admissible` |

The harm is bounded. The stale draft cannot become current without a fresh independent review against the changed item. What breaks is the premise of D28, that an upstream accept covers only drafts whose recorded inputs are unchanged, and the trace's claim to reconstruct every source.

Reverting is not the answer. Before D47 a system-tier derivation could not place a new component in an existing container, or make it depend on an existing component, unless the caller passed those items as extra roots. The caller cannot know them before the draft exists. The old line failed closed on ordinary design work.

Fix shape, which is Codex's and which I support: keep three sets apart.

| Set | Purpose | Members |
|---|---|---|
| Read set | What the agent may use | The pack |
| Generation inputs | Provenance and inherited approval | The slice, plus the exact revisions of the pack items that the outputs relate to |
| Review inputs | Independent verification | The revision's context |

In the engine that is four changes: `sources` adds the pack refs each output relates to; `cascade` requires each of them unchanged, editorial revisions allowed; an inherited approval requires the trigger to remain a parent; one relation test serves every task, with import's earlier candidates as the stated exception. Adding the whole pack to the slice instead would make every design edit invalidate every system-tier generation.

## 3. Engine defects that predate D47

Ordered by consequence. "Checked" names what I read to confirm the row.

| # | Defect | Counterexample | Consequence | Checked |
|---|---|---|---|---|
| 1 | Evidence invalidation does not propagate | One accepted submission covers unrelated A and B. B changes meaning. The whole submission stops applying, A loses its linked tests, and `walk({B})` never reaches A. | A's stored status stays `ok`. This is a false negative against "false positives beat false negatives" | I6 `applicable`, `linked`, `walk` |
| 2 | Draft IDs are unallocated | Outputs carry full IDs and nothing reserves or checks them. My extension of Codex's row: a derive output that reuses the ID of an unrelated live item passes `admissible` when it names the trigger as a parent, and becomes a pending revision of that item. | An unrelated item can be overwritten under an upstream accept | I8 `admissible`, `create` |
| 3 | Runners are fixed at initialization | `runners` defaults to empty and settings stay fixed. A runner's scope may be a component ID, yet no component exists at initialization. | By default no test evidence is ever valid, and a component-scoped runner cannot be configured at all | I3 settings, I7 `runners`, `run` |
| 4 | System-design descendants follow only chains of system-tier children | Components derive from product, domain or UX items. A handoff rooted at a story, an epic or a capability therefore gets no component, no write scope and no design. M2 says "the system-design items that descend from them". | The unit of a handoff is undefined, while the plan cites stories | I6 `slice`, `pack_for` |
| 5 | A changed relation's endpoints are not affected | A changes its dependency from B to C. Neither B nor C is reached. | Logged in D46 | I6 `walk` |
| 6 | A decision-record repair has no path | A malformed record raises a repair request that no response can answer. | Logged in D46 | I8 `matches` |
| 7 | An outstanding derivation obligation can vanish | A derive request is keyed on the item's context. A sibling edit changes the context, the request lapses, and a new one is issued only on promotion. | Children are re-reviewed but not re-derived | I8 `applies`, I9 `reconcile_pass` |
| 8 | Handoff scope and submission impact disagree | A file in write scope declares a signature that realizes an item outside the slice. Editing it yields `refresh`. | Not a livelock, because the handoff request carries the basis the next handoff must cover, but the recovery is unstated | I7 `scope`, I8 `check_submission` |
| 9 | Plan changes under a handoff bypass its governing scope | A handoff rooted in A submits a plan that cites unrelated story B. | Unscoped plan edits | I7 `scope` |
| 10 | A failing non-test runner on accepted code causes no drift | A type check fails on unchanged accepted code. | Items stay `ok` | I6 `failing_runs` |
| 11 | Prose primitives hold real logic | `continued`, `overlay`, `paths_for`, `valid_shape`, `edits` and `resolve` are defined in a sentence each. | Two builders can implement them differently. This is against D37, which wants VibeLoom's own logic spelled out | I5 |
| 12 to 20 | Nine small predicates | A negative tag on an item with no `If` clause. An evidence-only retry may change `declared`. A derive request is answered by outputs that have violations. A code repair goes unmatched when the offending path is deleted. A PDR may be about a system item and an ADR about a product item. `verify_store` misses a deleted unpromoted revision. An import's `common` ignores the tiers it writes. An `upward` task with no roots is admitted. A report on an unsubmitted change stays open after the file is restored. | One or two lines each | I7, I8 |

## 4. Text and format gaps

These do not touch the staleness machinery, so prose can fix them.

| Group | Gaps |
|---|---|
| Method and engine say different things | I3 says only a dispute accept may redirect, while `valid` requires a redirect on every reject and allows one on a deferral. A timeout escalates at once, M5 says at the limit. M5 says a handoff repairs code, the engine also accepts a hot-fix. M6 promises a mode recommendation that no rule computes. The kinds legend omits the untestable reason that M4 allows. M4 does not say which coverage findings count for a submission and which for an item. M5 never states that upholding upstream is the default direction. The entry table omits mode changes, record appends and initialization. |
| Overloaded terms | "Basis" has four senses: an item's closure, a review's inputs, a request's snapshot and a derivation's inputs. "Accepted code" includes the plan, which is my doing in D47. The `change` shape records a pass. The `layer` field holds a container layer. "Uncovered" has two causes. |
| Formats an agent cannot guess (D37) | A pack has no task header: task, tier, ordered roots, trigger and revision numbers. The method text omits the eligibility rules that `admissible` enforces. Provenance paths such as mockups are outside the read boundary, though a review criterion judges them. A handoff carries neither the runners in scope nor the digest recipe. The round pack has no place for the dissent it answers, and the review walk has no task. Draft results, subjects and decision records lack exact payloads and a canonical serialization. |
| Duplication | Pack membership is stated in M2, I3 and I6. The I3 copy is mine, from D47. The descendant closure is written twice. The ladder, the authority of decision records, accepted code, reported evidence and signature equality are each stated more than once. The Rust binding is one dense paragraph and should be tables. M2 keeps four rows that only point elsewhere. |

## 5. Ilya's call

| Choice | Codex | My recommendation |
|---|---|---|
| Tier vocabulary. codæ ends tiers where governed work begins, and M2 calls system design and code tiers | Define tier neutrally in codæ | Agree. Reword the last sentence of codæ's Tier row to "Contract tiers run from intent down to where governed work begins." This is register §9 row 4 |
| Kind `milestone` | Cut unless it needs its own approval | Cut |
| Relation `hosts` | Fold into the kind definitions | Cut as a named relation |
| Review cut | Fold into the attention view | Cut, and bound what a cut shows to near items, since a transitive basis has no size limit |
| "Product requirement" alias | Keep as shorthand | Keep. I withdraw this cut candidate |
| Plan review criterion. No review can target a plan | Add a plan review route, or cut | Cut the criterion. The decidable citation check stays |
| A review stays valid when a `common` item changes, for example a domain term | Track the facts each review used | Accept for now as the price of D46. A term change reaches only the term's parents. Decide with fixtures |
| A submission must report the extraction that the engine computes anyway | Make extraction an engine operation | Agree. Drop `submission.extracted`, one concept fewer |

Codex also argues for keeping all twelve codæ principles, because each is an independently testable commitment. That holds, and I withdraw my candidate to merge them into ten.

## 6. Not a defect

| Reason | Rows | Examples |
|---|---|---|
| Already decided | 4 | In `expert` mode a later derivation promotes under an upstream accept (D28). Declaring signatures first is enforced after the fact (Ilya, 2026-12-14). A system generation reads every product constraint (narrowing reverted in D46). Method text assembly belongs to templates, which are outside the canon (Ilya, 2026-12-17) |
| By design and stated | 5 | A reviewer reads only directly linked tests and code (M2 evidence table). A violation holds a revision, a confirmed failure causes drift (M5, M6). The handoff, not its pack, carries goal and scope |
| Over-strict | 16 | Rows that ask for a table definition of every English or EARS word. Constants repeated between M and I by necessity |
| Wrong | 2 | A migration for the renamed `change.roots` field, though no v04 store exists. Record order in `same`, though records are append-only in file order |
| Not a finding | 1 | "The verdict function is clean" |

The Definition lens asks for about sixty more defined terms. Ilya's rule is fewer concepts (D30). Lenses 2 and 8 pull the other way inside the same report. I side with D30 and reject most of lens 1.

## 7. What this says about the review method

| Observation | Evidence |
|---|---|
| A single-model review converges on its own blind spots | My eight rounds made 110 revisions and ended clean. Codex then confirmed 77 rows on the result, and at least the 46 text and format rows were within reach of my own lenses |
| Prose edits to engine logic do not converge | D42, D43, D46 and D47 each closed what they were given and opened new defects in the same machinery: admission, provenance, evidence currency, propagation and promotion. In D47 one changed line did it |
| The second reviewer has to execute | Codex found its top rows by running the pseudo-code on synthetic graphs. My lint checks names and arities only |

## 8. Recommendation

1. Complete the D47 change against runnable fixtures: Codex's four closed cases and its five new counterexamples, then the four engine changes of section 2.
2. Fix the 46 text and format rows in prose, with one Codex check afterwards.
3. Rule on the eight choices of section 5.
4. Keep section 3 as the ranked defect list for an executable reference model. Rows 1 to 4 come first.
5. Run no further concept-reduction pass until that model exists.

## Appendix: row map

Rows are counted per lens in the order of Codex's tables. In lens 5 the count starts after the four closed rows. R regression, E engine defect, T text or format, O Ilya's call, N not a defect.

| Lens | Rows |
|---|---|
| 1 | 1 O, 2 T, 3 T, 4 N, 5 R, 6 N, 7 N, 8 T, 9 E, 10 N, 11 T, 12 T, 13 N, 14 N, 15 N, 16 T, 17 N, 18 T, 19 T |
| 2 | 1 O, 2 O, 3 O, 4 O, 5 T, 6 O, 7 N, 8 N, 9 N, 10 T |
| 4 | 1 O, 2 E, 3 T, 4 T, 5 T, 6 E, 7 N |
| 5 | 1 R, 2 R, 3 R, 4 R, 5 R, 6 E, 7 N, 8 E, 9 E, 10 T, 11 E, 12 E, 13 T, 14 T, 15 E, 16 E, 17 E, 18 E, 19 N, 20 E, 21 E, 22 E, 23 E, 24 E, 25 E, 26 T, 27 T, 28 N, 29 T, 30 E, 31 E, 32 T, 33 N, 34 T, 35 T, 36 N |
| 6 | 1 T, 2 T, 3 E, 4 T, 5 N, 6 N, 7 O, 8 O, 9 N, 10 T, 11 O, 12 E, 13 T, 14 T |
| 7 | 1 O, 2 O, 3 O, 4 R, 5 O, 6 E, 7 T, 8 O, 9 N |
| 8 | 1 T, 2 T, 3 T, 4 N, 5 T, 6 T, 7 T, 8 T, 9 N, 10 N, 11 T |
| 9 | 1 T, 2 T, 3 T, 4 E, 5 T, 6 N, 7 N, 8 T |
| 10 | 1 N, 2 T, 3 T, 4 T, 5 N, 6 T |

Not verified here: nothing was executed in this analysis. Each confirmed row was checked by reading the cited functions and tables at `2aea714`. Codex's own counterexamples ran on its in-memory model, which I have not seen.
