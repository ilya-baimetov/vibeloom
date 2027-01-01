# D49: analysis of the third Codex diff check

2026-12-17. Raw output: `2026-12-17-d49-codex-diff-check-3.md` (commit `08a9cf5`), 105 rows: 45 from the edge-case lens (E1 to E45, in file order) and 60 from the verification-gap lens (G1 to G60). Codex reviewed the diff `b8b74ac..afd5446`. This file is Claude's reading of those rows. Nothing in the canon text was changed for it.

## 1. Verdict

| Question | Answer | Basis |
|---|---|---|
| Does any row show a defect in the pseudo-code? | No | Read all 105 |
| Does any row concern the one canon clause the diff changed (M4)? | No | Read |
| Do the harness's own numbers hold? | Yes. Codex reproduced 143 of 143 cases, 114 of 114 named edits, both sweeps and 59 of 59 harness edits | Codex's run and mine |
| Do the cases pin the logic? | No. Codex tried 100 further edits and 78 pass every case. It reports 71 of them with a shown difference in behaviour: 44 to the pseudo-code, 27 to the harness | I applied all 71: each passes the 143 cases. I ran 17 of the 44 engine guards: each holds on the text and fails on its edit |
| Is every fixture that passes `lawful` a state the canon allows? | No. `lawful` checks part of what the canon requires | 11 of Codex's counter-examples run on the unchanged harness: all 11 as stated |
| Did I state something false at `afd5446`? | Yes, one thing. See §4 | Run |

Codex's own summary is fair: "The built-in mutation claim holds. The broader claim that every passing fixture is lawful does not."

## 2. The rows by class

| Class | What the rows show | Rows | Count |
|---|---|---|---|
| A | The canon, outside the diff | E12, E43 | 2 |
| B | `lawful` lets a forbidden fixture through, or refuses a lawful one | E1 to E6, G58, G59 | 8 |
| C | `valid_shape` in the harness is one of the rules I5 gives it | E7 to E11 | 5 |
| D | I7 and I3 rules on accepted code that `lawful` does not apply | E13 to E21, G60 | 10 |
| E | A case rests on a snapshot that cannot exist | E22 to E25 | 4 |
| F | A new or changed case logs what I9 or I6 would refuse | E26 to E32 | 7 |
| G | The shared project's log and the harness's `add` | E33 to E35 | 3 |
| H | A primitive still short of its I5 definition | E36 to E42 | 7 |
| I | A statement of mine is false, and the clause behind it was unpinned | E44 | 1 |
| J | A behaviour no case pins, from the edge lens | E45 | 1 |
| K | An edit to the pseudo-code that passes every case | G2 to G34 | 33 rows, 44 edits |
| L | An edit to the harness that passes every case | G35 to G57 | 23 rows, 27 edits |
| N | A named edit that fails only by an error, already listed | G1 | 1 |

103 of the 105 rows are about the harness or about what its cases leave open. Two are about the canon, and both lie outside the diff.

## 3. What the pass says about the canon

| Row | Finding | Status |
|---|---|---|
| E43 | A handoff governed by a story reaches no component, because `design` follows only system-tier children | Listed since the D47 review (its row 4). Codex marked it new |
| E12 | M3 says of a departure from a default: "A decision record about the item keeps the reason." No check in the implementation asks for that record. `structural` checks only that the target is a live default | New for the build, 47. Either the graph check reports an item that departs with no accepted record about it, or M3 says the reason is unchecked like other provenance. Ilya's ruling |
| from E44 | Nothing in I2 or I3 says whether a revision may change an item's kind. `admissible` admits a derivation that rewrites a scenario under its trigger into a parentless default constraint. `cascade` then gives that default no inherited approval, so a human accepts it. Run: admitted, `cascade` false | New for the build, question 48: may a revision change an item's kind |

No row shows the pseudo-code doing something other than what the canon text says.

## 4. My faults

| Row | Fault | Repaired here |
|---|---|---|
| E44 | I wrote in the report and in the harness that a default is never written in the same derivation as an item that departs from it, and dropped half of a case on that ground. It is reachable: a derivation may rewrite an existing child of its trigger into a default. Run: the revision is admitted, `cascade` is false until the default is current, then true. An engine that ignores co-written departures passed all 143 cases | Yes. The half-case is back on a lawful fixture, with the edit that shows it in NAMED. Report §10 corrected |
| E7 to E11 | I read I5 `valid_shape` as its last sentence, the parents rule. The row also names I2 identity and tier, a closed kind, and the I3 field rules: distinct relation IDs, nonempty `separates`, `depends_on` on components and infrastructure containers only. Run: a capability with a `PRD` ID, a story naming one epic twice, a boundary that separates nothing and a capability that depends on an external system all pass `lawful`, and an unknown kind raises an error | No. Stated in the harness docstring and in the report |
| E1, G58 | Of two pending revisions of one item, `lawful` checks only the later. Run | No. Stated |
| E4, E5, E6, G59 | A removal anywhere among an item's relations excuses a finding the removal did not cause. Run: an infrastructure-hosted component passes once an unrelated parent is removed. The canon has the exact rule in I6 `guards`, which the harness does not use | No. Stated |
| E2, E3 | `lawful` checks a pending revision against every other pending revision at once, where the canon projects each alone, and gives no verdict on the parents when one of them is not live | No. Stated |
| E13 to E21, G60 | Fixtures hold accepted code that I7 would not accept: declarations with no defining file, a negative tag on a requirement with no unwanted condition, code that asserts a requirement no test covers, no configured runner | No. I7 is not run. Stated |
| E26 to E35 | Several cases log decisions, entries, approvals or promotions in an order or shape that I9 refuses. The harness does not run I9 `decide` or `promote` | No. Stated |
| G1 | The named edit for V20 fails by a `KeyError`, not by the assertion meant for it. Listed in the previous analysis and still so | No |

The overclaim was in my wording. The harness docstring, the report and the register said that every case ends in a state the canon allows. They now say that `lawful` refuses some forbidden states, and name the ones it lets through.

## 5. The 71 edits

All 71 pass the 143 cases (run). Codex states a behavioural difference for each. I ran its guard for 17 of the 44 engine edits (G5, G6, G7, G9, G11, G12, G14 to G17, G19, G22, G23 twice, G26, G27, G30): 17 of 17 hold on the text, fail on the edit, and leave a fixture that passes `lawful`. I did not run the other 27 engine guards or the 27 harness guards.

| Shape of the gap, by my reading | Examples | Engine edits |
|---|---|---|
| A position in a list: only the first, only the last, only neighbours | G7 second separated container, G12 interior output, G14 and G15 a repeated ID that is not adjacent, G22 the first parent, G30 a second realized item | 12 |
| A second task, kind, tier or mode that a case exercises for one only | G16 repair and upward, G19 a repair's task, G20 a round's pack and line, G25 the story-map tier, G27 a handoff's model, G34 an external system | 13 |
| A state the case does not reach | G2 a current revision, G4 rulings on separate lines, G5 a signature link, G6 a justification of an earlier revision, G9 a second record, G23 an empty import with a wrong count, G26 a retired parent | 19 |

21 of the 60 gap rows are of Codex's kind "broken verification": a case of mine pins less than its docstring says. G2, G3, G8, G10 and G12 are cases I wrote today for the previous 44.

## 6. Four passes

| Pass | Commit reviewed | Rows | Cases at the time | New canon defects | Hand-written edits that passed every case |
|---|---|---|---|---|---|
| Final review of D48, four lenses | `f5e9664` | 121 | 28 | 31 (11 in what D48 added, 20 older) | 17 of 17 |
| Diff check 1 | `535dbf5` | 56 | 65 | 5 | 27 behaviours (17 of 20 edits I ran) |
| Diff check 2 | `b8b74ac` | 66 | 102 | 1 | 44 of 44 reported |
| Diff check 3 | `afd5446` | 105 | 143 | 0 in the diff. Outside it: 1 unchecked M3 sentence, 1 open question | 78 of 100 tried, 71 reported |

Two series, and they move in opposite directions.

- **Canon defects per pass: 31, 5, 1, 0.** On this measure the review of the engine text has converged.
- **Surviving edits per pass: 17, 27, 44, 71.** This does not converge and I no longer expect it to. Each pass I add a case per edit, and Codex writes the next edit one step past each case: the second element where the case has one, the interior where it has the ends, the other task, the state not reached. Codex itself says the counts are not comparable, because it chooses the edits.

What the second series does show: the harness detects every edit it already knows (115 named, 2 sweeps) and about a quarter of an adversary's fresh ones (22 of 100). Its mutation numbers measure its own list. They are not evidence that the cases pin the logic, and I should stop presenting them as progress toward that.

The object under review has also changed. In this pass 103 of 105 rows are about the harness. The harness is 3,600 lines, against 1,467 lines for the implementation it tests. Another pass reviews the verifier.

## 7. Opinion

1. **Stop the loop.** A fifth pass will return a longer list about the harness and, on the trend, nothing about the canon. That is my recommendation for the third time, and the evidence for it is now a zero.
2. **Keep the harness for what it is good at.** It makes the pseudo-code executable. In build week that is an oracle: run the same generated graphs through the canon's pseudo-code and through the Rust engine, and compare. Generated fixtures reach the second element, the interior position and the other task without anyone writing a case for each. Example cases written by hand cannot keep up with an adversary, as four passes show.
3. **Carry the 71 edits and Codex's two earlier lists to the build as a fixed corpus.** Codex recommends the same. A fixed list can be scored from one run to the next. A list the reviewer re-invents each time cannot.
4. **Do not repair `lawful` further unless the harness is to be used as that oracle.** If it is, the right repair is to drop my hand-written rules and run the canon's own: I6 `guards` at each promotion, the whole of I5 `valid_shape`, and the I7 checks on accepted code. That is about two hours and belongs with the build's first tests, not with a text review.

## 8. For the build, added by this pass

| No. | Item |
|---|---|
| 47 | M3: "A decision record about the item keeps the reason" for a departure. No check asks for the record |
| 48 (question) | May a revision change an item's kind? I2 and I3 are silent, and `admissible` admits it within a tier |
| corpus | The 71 edits of this pass, with exact old and new text in the raw file, and the fixture rules of classes B, C and D as obligations for the engine's tests |

## Appendix: row map

Classes as in §2. "Run" means I ran the claim. "Read" means I checked it against the canon text or the harness by reading.

| Row | Where | Trigger, in Codex's words | Class | Checked |
|---|---|---|---|---|
| E1 | F:333-337 | Two pending revisions share an ID and only the earlier revision has forbidden parents. | B | Run |
| E2 | F:335-337 | A pending flow uses an epic independently proposed for conversion into another flow. | B | Run |
| E3 | F:298-300 | A scenario retains a removed capability and an independently forbidden constraint parent. | B | Run |
| E4 | F:329 | A newly promoted scenario references a capability removed before the scenario existed. | B | Read |
| E5 | F:330 | An infrastructure component also names a removed product parent. | B | Run |
| E6 | F:331 | An assertion names a removed capability that was never an EARS item. | B | Read |
| E7 | F:297 | An item supplies a kind outside the closed M3 table. | C | Run |
| E8 | F:538 | PRD-003 is created as a capability with no parents. | C | Run |
| E9 | F:298-307 | A story repeats the same epic twice in derives_from. | C | Run |
| E10 | F:538 | A trust boundary has valid parents and an empty separates list. | C | Run |
| E11 | F:538 | An intent capability declares a dependency on a live external system. | C | Run |
| E12 | F:322-337 | A current requirement departs from a default without any decision record about it. | A | Read |
| E13 | F:338 | Accepted artifacts contain duplicate paths or a deletion row with a null revision. | D | Read |
| E14 | F:348-349 | Five passing cases declare signatures without any defining artifact in accepted code. | D | Run |
| E15 | F:348-349 | Two accepted declarations share a qualified signature path and valid realization targets. | D | Read |
| E16 | F:350-352 | A stored assertion names an EARS item from a nonexistent code file. | D | Read |
| E17 | F:339-347 | An accepted test has a whitespace-only ID or duplicates another test in its file. | D | Read |
| E18 | F:340-344 | A test has no reported family and its exercised code has a known family. | D | Read |
| E19 | F:339-347 | All four fixtures containing accepted tests retain the default empty runner configuration. | D | Read |
| E20 | F:1729 | The accepted negative test names PRD-001, whose statement has no unwanted condition. | D | Read |
| E21 | F:2470-2475 | V10 accepts and changes asserting code for PRD-001 without tests or an untestable reason. | D | Read |
| E22 | F:2222-2230 | The fingerprint case temporarily changes t1's exercised artifact from code to test. | E | Read |
| E23 | F:2222-2232 | The fingerprint case temporarily changes the exercised code's family to its test's family. | E | Read |
| E24 | F:2233-2236 | The declaration gains a parameter while its defining Rust artifact retains hash h1. | E | Read |
| E25 | F:2240-2241 | An assertion changes position or embedded requirement ID without changing its source hash. | E | Read |
| E26 | F:1311-1315 | The editorial case records dissent with same_meaning true and no explanatory note. | F | Read |
| E27 | F:2365-2370 | V1 raises and accepts a gap entry while INT-005 remains pending. | F | Read |
| E28 | F:1661-1669 | One decision batch repeats INT-005 and ATT-001 across deferral and acceptance. | F | Read |
| E29 | F:2368-2369 | A decision consumes a dispute or gap entry created on that same change line. | F | Read |
| E30 | F:2391-2393 | V3 promotes the accepted revision while approved_by still names DEC-001 instead of DEC-002. | F | Read |
| E31 | F:2644-2649 | V29 promotes three import candidates whose approved_by fields remain null. | F | Read |
| E32 | F:2548-2554 | V18 resets system promotions to zero despite four recorded system promotions. | F | Read |
| E33 | F:638 | The initial promotion list sorts DOM-001 before USM-002 and SYS-002 before SYS-004. | G | Read |
| E34 | F:638 | The initialization line records thirteen promotions but contains no corresponding item states. | G | Read |
| E35 | F:571-594 | A non-editorial human change receives an agreeing same-meaning review after becoming current. | G | Read |
| E36 | F:473-474 | A tag starts with ears: but contains an empty or malformed identifier. | H | Read |
| E37 | F:551 | A previous hot-fix uses W-2 while the work history contains one row. | H | Read |
| E38 | F:514-516 | edits is inspected twice before the first result creates an open human revision. | H | Read |
| E39 | F:520-521 | A structural finding reaches a consumer expecting I3 subjects and finding fields. | H | Read |
| E40 | F:523-525 | An evaluation emits the same check, detail and offending subjects twice. | H | Read |
| E41 | F:518-525 | A structural evaluation starts while an outer evaluation has accumulated findings. | H | Read |
| E42 | F:1608-1616 | A caller invokes generate directly and catches a failed require. | H | Read |
| E43 | I:359-364 | A story governs a handoff through a screen that parents a system component. | A | Read |
| E44 | F:2146-2148 | A derivation rewrites an existing scenario into a root default alongside its departing sibling. | I | Run |
| E45 | F:1557-1575 | Two distinct test files directly verify the same reviewed EARS requirement. | J | Read |
| G1 | F:2562 | V20.1 permits a nonexistent root to reach projection. | N | Read |
| G2 | F:2365-2370 | A human accepts the gap of a current revision whose dissent remains open. | K | 1 edit run: pass every case |
| G3 | F:2391-2396 | An accept through a pending revision's dispute authorizes promotion and a fresh dissent subsequently arrives. | K | 1 edit run: pass every case |
| G4 | I:1248 | Two disputes are accepted on separate decision-bearing change lines. | K | 1 edit run: pass every case |
| G5 | I:372 | A defining artifact linked to a reviewed interface by a signature changes. | K | 1 edit run: pass every case; guard run |
| G6 | I:375 | A design revision has an accepted justification for an earlier revision of the same item. | K | 1 edit run: pass every case; guard run |
| G7 | I:370 | A reviewed container is the second container named by a trust boundary. | K | 1 edit run: pass every case; guard run |
| G8 | I:299 | An intervening retired revision changes structural fields while the editorial successor retains its live base… | K | 1 edit run: pass every case |
| G9 | I:317 | Two accepted records are inputs and only the second is superseded. | K | 1 edit run: pass every case; guard run |
| G10 | F:2548 | The first system revision is drafted in a project that genuinely has no system promotions. | K | 2 edits run: pass every case |
| G11 | I:1174 | Dev mode is selected after the system tier's first promotion. | K | 1 edit run: pass every case; guard run |
| G12 | I:1181 | A generation's only co-written relative occupies an interior output position. | K | 1 edit run: pass every case; guard run |
| G13 | I:958 | A root is retired, either beside a current revision or without any current revision. | K | 2 edits run: pass every case |
| G14 | I:958 | A duplicate root ID is separated from its first occurrence. | K | 1 edit run: pass every case; guard run |
| G15 | I:995 | Three drafted items repeat the first ID in the third position. | K | 1 edit run: pass every case; guard run |
| G16 | I:993 | A repair or upward proposal supplies a whitespace-only reason. | K | 1 edit run: pass every case; guard run |
| G17 | I:1014 | An existing item is a child only of the secondary root and remains so after rewriting. | K | 1 edit run: pass every case; guard run |
| G18 | I:969 | A failed drafting attempt supplies attribution, a reason and a partial scan. | K | 3 edits run: pass every case |
| G19 | I:969 | A repair generation is logged as an ordinary agent generation. | K | 1 edit run: pass every case; guard run |
| G20 | I:426,955 | The generation retains task round while its pack or change line loses the task context. | K | 2 edits run: pass every case |
| G21 | I:968 | An import supplies code or evidence paths to draft. | K | 1 edit run: pass every case |
| G22 | I:1004 | An imported item's first parent is drafted later and its last parent earlier. | K | 1 edit run: pass every case; guard run |
| G23 | I:993,999 | An empty import reports a nonzero count or supplies no reason. | K | 2 edits run: pass every case; guard run |
| G24 | I:983,1007 | Import candidate order differs from sorted ID order and one evidence record has zero confidence. | K | 2 edits run: pass every case |
| G25 | I:1166-1168 | An independent story-map candidate shares an import with a product candidate, in either draft order. | K | 2 edits run: pass every case |
| G26 | I:1171 | A retired import candidate is an actual parent of a remaining candidate. | K | 1 edit run: pass every case; guard run |
| G27 | I:951 | An otherwise complete handoff has a blank model and a valid family. | K | 1 edit run: pass every case; guard run |
| G28 | I:951-952 | Valid nonempty handoff reasons and invariants differ in length or contain repeated text. | K | 2 edits run: pass every case |
| G29 | I:420,974 | A handoff contains a UX EARS criterion reached through a dependency's basis. | K | 2 edits run: pass every case |
| G30 | I:429 | A declaration realizes several items and the reviewed target is its second realization. | K | 1 edit run: pass every case; guard run |
| G31 | I:427 | Common and near references are emitted in reverse order. | K | 1 edit run: pass every case |
| G32 | I:430 | Two pending rewrites are supplied as roots in descending ID order. | K | 1 edit run: pass every case |
| G33 | I:400,426 | A cross-tier derivation has a sibling at the requested tier. | K | 2 edits run: pass every case |
| G34 | I:361 | A product requirement has an external-system design descendant that no dependency reaches. | K | 1 edit run: pass every case |
| G35 | F:327-332 | A component has both a removed container and a nonexistent dependency. | L | 4 edits run: pass every case |
| G36 | F:334 | A pending rewrite of an existing item has an illegal parent. | L | 1 edit run: pass every case |
| G37 | F:335 | A pending import candidate has a prohibited parent that is itself a pending candidate. | L | 1 edit run: pass every case |
| G38 | F:344 | A test exercises two code artifacts and shares its family only with the second. | L | 1 edit run: pass every case |
| G39 | F:346 | A test has one matched negative tag and one unmatched negative tag. | L | 1 edit run: pass every case |
| G40 | F:339 | The first accepted test is valid and a subsequent test exercises nothing. | L | 1 edit run: pass every case |
| G41 | F:348 | A second accepted declaration realizes no item. | L | 1 edit run: pass every case |
| G42 | F:350 | An otherwise valid stored assertion is followed by a stored derived test link. | L | 1 edit run: pass every case |
| G43 | F:286 | A component has a container parent and no product, domain or UX parent. | L | 1 edit run: pass every case |
| G44 | F:281 | An interaction derives from one screen and an acceptance criterion without a direct story parent. | L | 1 edit run: pass every case |
| G45 | F:480 | One test verifies two EARS items. | L | 1 edit run: pass every case |
| G46 | F:482 | A declaration has a valid first target and an invalid second target. | L | 1 edit run: pass every case |
| G47 | F:483 | Two stored assertions exist and the second names a non-EARS item. | L | 1 edit run: pass every case |
| G48 | F:511 | An attention entry is updated on a later change line under the same ATT ID. | L | 1 edit run: pass every case |
| G49 | F:515 | Reconcile receives two distinct human item edits together. | L | 1 edit run: pass every case |
| G50 | F:515 | Reconcile runs twice without another file edit. | L | 1 edit run: pass every case |
| G51 | F:537 | An accepted decision record refers to an item subsequently removed. | L | 1 edit run: pass every case |
| G52 | F:551 | A project publishes a third handoff. | L | 1 edit run: pass every case |
| G53 | F:535 | A live requirement contains shall but violates the whole-statement grammar. | L | 1 edit run: pass every case |
| G54 | F:224 | An EARS condition contains an exclamation mark or question mark followed by a space and lowercase text. | L | 2 edits run: pass every case |
| G55 | F:577 | A tier's first promotion is agent-authored and another revision is subsequently generated at that tier. | L | 1 edit run: pass every case |
| G56 | F:538 | A previously valid live child becomes structurally invalid after its parent's kind changes. | L | 1 edit run: pass every case |
| G57 | F:481 | A declaration realizes a permitted domain aggregate. | L | 1 edit run: pass every case |
| G58 | F:333-337 | Two revisions of the same item remain pending and the earlier revision has illegal parents. | B | Read; run |
| G59 | F:330 | An infrastructure-hosted component loses an unrelated product parent while its infrastructure container remai… | B | Read; run |
| G60 | F:2679-2680,2699 | V32 and V34 construct accepted declarations without their defining code artifacts. | D | Read; run |
