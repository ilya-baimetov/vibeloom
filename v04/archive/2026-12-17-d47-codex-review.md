Codex review of the v04 canon at 2aea714 (raw output)
Settings: gpt-6.3-astra, reasoning effort xhigh, read-only sandbox, ten lenses, 2026-12-17
Analysis: 2026-12-17-d47-codex-analysis.md

# Adversarial review of v04 at `2aea714`

**Verdict — D47 is a substantial improvement, but the canon is not consistent enough to freeze.** All four findings from the previous check are closed. The change to `admissible` introduces a significant gap between what a generation can reference, what its lineage records and what invalidates its upstream approval.

I reviewed all three files in full, the specified decision-register entries, the archived review and the diff. I also extracted the pseudo-code into memory and exercised selected functions with synthetic graphs and minimal implementations of their primitives. These are targeted consistency tests, not an end-to-end engine execution.

No files were edited. The working tree remains clean.

### Reading the report

| Reference | File |
|---|---|
| C | `v04/codæ.md` |
| M | `v04/vibeloom-methodology.md` |
| I | `v04/vibeloom-implementation.md` |

Line numbers are from `2aea714`. **Major** means a plausible incorrect result, broken workflow, missing authority or unverifiable obligation. **Minor** means ambiguity, unnecessary complexity, incomplete specification or local inconsistency.

I distinguish undefined domain terms from ordinary English, standard programming vocabulary and established external technical terminology.

---

## 1. Definition

The claim that every term is defined exactly once is too strong. Several operationally important terms remain implicit, and several definitions introduce a second meaning.

| Severity | File and line | Finding and counterexample | Suggested fix |
|---|---|---|---|
| Major | C19–25, M32–35, M160–161 | **Tier** changes meaning. C ends tiers where governed work begins. M calls both governed system design and code tiers. A developer working at the code tier is simultaneously inside and beyond the C tier sequence. | Define a tier as an abstraction level of the engineering system. Distinguish contract tiers explicitly. |
| Major | C20, M35, M51–53 | **Item** loses the one-obligation invariant. A component can contain deployment decisions, ownership, dependencies and several behavioural obligations in its text. Nothing limits it to one obligation. | Preserve the invariant explicitly or define which kinds are structural descriptions with separate obligation items. |
| Major | M45, M86, M114, M128, I104, I337–372 | **Basis** denotes a transitive item dependency set, a review context, a request snapshot and a generation currency condition. A child story is in its epic's review basis but generally outside its M2 basis. | Reserve `basis` for the M2 closure. Define review inputs, generation inputs and request snapshots separately. |
| Major | M113–116, M134–137, I69, I132, I397–425 | **Governing items**, **roots** and **targets** overlap without a precise identity rule. A handoff has root A and targets A and I. Only A is governing under I3, although I is also a completion dependency. | Define governing items as supplied roots, targets as expanded presentation items and specify their respective authority. |
| Major | M55, M103, M354, M362, I90, I1130–1158 | **Source**, **derivation basis**, **generation lineage** and **trigger** lack distinct definitions. A second parent from `common` is a source of meaning but absent from `sources`. | Define the initiating source, all semantic inputs, recorded inputs and inherited decision separately. |
| Major | M83–95, M237, M244–246 | **Applicable items**, **relevant decision records**, **relevant paths**, **current evidence**, **consistent executable evidence** and **valid run evidence** have no complete selection definitions. Two unrelated requirements submitted together demonstrate that relevance materially changes status. | Give each evidence class a table defining its inputs, scope, validity and invalidation. |
| Major | M85–89, M104, M255, M309, M319 | **Agreement**, **dissent**, **gap**, **unresolved**, **replacement** and **alternative** are partially explained inside other definitions. A reviewer may agree while reporting a gap. The resulting agreement has different effects on promotion and verification. | Define these as explicit review outcomes, including combinations and resolution conditions. |
| Major | M165, M215–229, M237, M244, M255, I261 | **Realization**, **required realization**, **coverage** and **uncovered** lack a unified definition. A reasoned exemption satisfies executable coverage although the kinds table still requires tests. A completeness gap separately makes an item uncovered. | Define realization categories and the exact conditions for structural, executable and semantic coverage. |
| Major | M55–58, M128, M278–301, M313–327 | **Entry**, **continuation**, **affected**, **resolution**, **surviving revision** and **neighbouring items** are prose-defined or implicit. A changed dependency affects its former endpoint under M295 but that endpoint can fall outside M301. | Define the change vocabulary together and use one authoritative affected-set definition. |
| Major | M102–107, M331–378 | **Human-owned**, **first generation**, **held condition**, **held accept**, **deferral**, **impact**, **revisit** and **approval** are scattered across tables and prose. In `expert` mode, a subsequent downward derivation can promote without a new direct decision despite the ordinary reading of human ownership. | Define ownership as the precise approval policy. Define the remaining decision-state terms in one table. |
| Major | M117–126, M220–227, M392–401 | **Artifact role**, **accepted code**, **work origin**, **write scope**, **completion criterion**, **declaration**, **extraction**, **public signature**, **test inventory**, **build observation** and **runner scope** lack complete standalone definitions. A plan is an artifact and contributes to accepted code, although M161's code tier excludes it. | Define the work and evidence vocabulary together, including the status of the plan. |
| Major | M88, M101, M125, I86, I229, I430–435 | **Model**, **model family**, **author**, **reviewer**, **attribution** and **configured family** lack identity semantics. Two names for the same model can satisfy the string comparison. A human-authored revision has no stored author identity. | Define canonical identities, attribution sources and the human-author case. |
| Minor | C5, C9–13, C19, C34–45, C49 | **codæ**, **dark factory**, **coherence**, **control surface**, **generation**, **agent**, **trace**, **decision** and **ladder** are introduced in prose, claim rows or principle statements instead of a consistent term table. In particular, `generation` includes code generation here but has a narrower meaning in M116. | Give the discipline's technical vocabulary one clearly identified definition surface. Qualify the narrower methodology operation. |
| Minor | M32–44, M155–165, M184–202 | **Intent**, **product**, **story map**, **domain**, **UX**, **system context**, **actor**, **ubiquitous language**, **domain object**, **exemplar**, **contrast**, **delta**, **mockup** and **stack mandate** are named or illustrated but lack their own meanings. An arbitrary product actor can become an EARS subject without a source of identity. | Define tier purposes and the domain-specific inputs needed by authors and reviewers. |
| Minor | M38–39, M165–198, M200, M244 | **Feature**, **state**, **trigger condition**, **unwanted condition**, **subject**, **response**, **root**, **child**, **sibling**, **descendant** and **refinement** lack standalone definitions. `Descendant` is particularly consequential because I6 implements a restricted traversal. | Define EARS parts and graph vocabulary in compact tables. |
| Minor | M44, M144, M163, M202, M262, M409–414 | **Product decision record**, **architecture decision record**, **binding decision**, **process decision**, **justification**, **import evidence**, **confidence** and **uncertainty** are only partially specified. A process decision has an empty scope but no rule choosing its record kind. | Define record classification and import evidence semantics, including empty scope. |
| Minor | I7–25, I69, I85–93, I117–126, I223–265, I291 | **Ref**, **view**, **projection**, **horizon**, **staged prefix**, **working state**, **locator**, **work ID**, **entry route**, **fingerprint**, **alias**, **independent input** and **incidental traversal** are introduced through prose, shapes or primitives. For example, `continued` depends on distinguishing independent inputs from incidental traversal. | Define implementation-specific terms in I3 or I5, with concrete membership rules. |
| Minor | M58, M103–104, M236, M242, I96–109 | **Change**, **status**, **subject**, **target**, **kind** and **graph** remain overloaded across layers. An I3 `change` is a pass, while an M2 change may contain many passes. `graph` names both the data structure and a check. | Use qualified names where types differ. Prefer `pass` for the log record and `graph_check` for the check internally. |
| Minor | M32–34, M195–209, I92, I258 | **Layer** and **container layer** are distinguished in prose, but `item.layer` and `layer(i,g)` still mean container layer. | Rename the implementation field and primitive to `container_layer` at the next schema revision. |

The most consequential definition problem is **basis**. Several later conformance defects originate in the assumption that these different sets are interchangeable.

---

## 2. Concept count

The previous report overstates the case for cutting principles and understates the case for consolidating implementation state.

| Severity | File and line | Finding and counterexample | Suggested fix |
|---|---|---|---|
| Minor | M183, I261, I598–613 | **Milestone** has no required realization or dedicated check. Its only distinct function is grouping stories, which plan entries could express. Generic graph and review rules still apply, so it is not entirely unused. | **Needs owner.** Move delivery grouping into the plan if independent milestone identity and approval have no value. |
| Minor | M37, M176–178, M184–198 | **Product requirement** is an alias for three kinds. However, repeated expansion would lengthen several parent rules. | **Needs owner** if removed. My preference is to retain it as a named kind set, clearly classified as shorthand. |
| Minor | M208, M216, I520–522, I546–553 | **Hosts** is derivable entirely from `derives_from` and the container layer. No separately stored edge exists. | **Needs owner.** Move its cardinality and realization rules into the bounded-context and component definitions. Retain a derived predicate if useful. |
| Minor | M104–107, I24 | **Review cut** is a presentation of an attention entry. It has no independent state, lifecycle or operation. | **Needs owner** if removing the concept. Fold its content into the attention projection. |
| Minor | M34, M41, M80–82, M101 | Several definitions are pointers. `Relation` points to M3, `Rule` to M4, `Role` enumerates titles without defining responsibilities, and `Rung` repeats codæ. | Move definitions to the authoritative tables and use M2 as an index where appropriate. |
| Major | M263, M382, I381–382, I427–428 | The **Plan review criterion** is operationally unused. Reviews target item revisions, and plans are neither items nor review targets. | Add an explicit plan review subject and route. **Needs owner** if cutting the inherited criterion instead. |
| Minor | I74, I77, I87, I183–190 | `item.id` and `item_state.id`, together with `item_state.digest`, duplicate identity and content state. `verify_store` exists partly to reconcile these copies. | Store identity once in the revision record. Retain the digest for integrity and replay. |
| Minor | I105–106, I147–148, I161, I640–651 | Handoff `signatures`, `criteria` and `write_scope` are materialized projections of the slice and declarations. They are useful for delivery, but multiple independently validated representations create divergence risks. | Keep them as generated presentation fields with a single derivation function and equality invariant. |
| Minor | I89, I103, I124, I1095–1107 | `change.rounds` is the maximum of revision-level round counts observed during the pass. It is a summary with no behavioural consumer. | Derive it for reporting, or identify its trace consumer. |
| Minor | I124, I903–908, I1052–1066 | Request kind `evidence` also represents replacement of a rejected hot-fix. That replacement is new work, not supplementary evidence. | Use a distinct replacement obligation or generalize the existing `handoff` request to replacement work. |

**I would retain all twelve codæ principles.** Executable evidence determines which evidence governs a disagreement. Climbing the ladder governs how verification evolves. Presuming code wrong establishes a default resolution. Two-way reconciliation establishes the permitted directions. These are independently testable commitments. Combining their prose would save little.

---

## 3. Layering

| Severity | File and line | Finding and counterexample | Suggested fix |
|---|---|---|---|
| — | C1–59, M1–414, I1–1439 | **Clean.** No downward document or section references, implementation ID prefixes in the methodology, runtime hosts, adapters or templates. The `hosts` occurrences in M208, M216 and I520–609 describe the domain-component relation. `UX` is a concept name in the methodology. | None. |

The dependency direction is correctly observed.

---

## 4. Abstraction level

| Severity | File and line | Finding and counterexample | Suggested fix |
|---|---|---|---|
| Major | C24–25, M32–34, M159–161 | codæ fixes where tiers end and therefore constrains the methodology's choice to treat design and code as tiers. | Keep codæ neutral about the boundary between contract and governed-work tiers. |
| Major | M114, M133–137, I356–359, I397–425 | The method states broad descendant and pack membership rules. The implementation chooses narrower graph traversal, deduplication and task-dependent inclusion semantics. A requirement reached through an intervening story can lose its downstream design. | Put semantic selection rules in M2. Keep traversal and serialization in I6. |
| Major | M88, M319, M341, I72, I86, I430–435, I1337–1348 | Defaults and fallback policies exist only in implementation. Three model rounds, immutable runner configuration and immediate escalation on timeout all affect user-visible behaviour. | Establish the policies and configurable defaults in M4–M6. Retain numeric storage and dispatch in I. |
| Major | M235–238, M244, I590–613, I728–735, I856–874 | The implementation decides which coverage failures count toward a submission and which count only toward item status. M4 does not make this distinction. | Define evidence scope and disposition by operation in M4. |
| Major | M128, M325, I1052–1093 | I8 introduces substantive policies for what constitutes a repair, replacement, derivation response and gap response. An accepted hot-fix can satisfy a code repair despite M325 requiring a handoff. | State matching obligations at the method level. Implement their predicates in I8. |
| Major | I245, I260–265, I270–287 | Some of the engine's most consequential logic remains hidden in prose-defined primitives. `continued`, `valid_shape`, `overlay`, `paths_for` and `send` can produce incompatible implementations. For example, `paths_for` does not specify whether tests exercising newly included paths are recursively included. | Spell out nontrivial graph selection, overlay, continuation and routing logic as pseudo-code. Keep genuinely atomic primitives in the table. |
| Minor | M91–95, M374, M405 | The methodology occasionally specifies processing mechanics, including repeated held-condition evaluation and pass-level trace bookkeeping. | Express observable invariants in M. Leave iteration order and how intermediate states are collected to I. |

The larger problem here is **method policy hidden in the engine**, especially around verification and intervention.

---

## 5. Conformance

### Assessment of the D47 change

The effective data flow is as follows.

```text
                       pack.common + near + targets
                                     │
                                     ▼
generation slice ──────────────► admissible
       │                             │
       │                             ▼
       │                        output relations
       │                             │
       ▼                             ▼
inputs_for → lineage → cascade     context → review
       │                  │           │
       │                  └─────┬─────┘
       │                        ▼
       └─────────────────── promotion
```

The new edge into `admissible` has no corresponding edge into `inputs_for` or `cascade`. The review path does see the additional relation. That distinction matters.

The following table combines the four requested regression checks with the remaining conformance findings.

| Severity | File and line | Finding and concrete counterexample | Suggested fix |
|---|---|---|---|
| — | M135–137, I134–136, I411–422 | **Prior finding 1 — closed.** System task targets A. Its child interface I is in `common`. Its declaration survives because `linked` uses semantic near membership before physical deduplication. Verified in memory. | Preserve this fixture. |
| — | M133–135, I131–134, I407–420 | **Prior finding 2 — closed.** Intent scenario S has parent C. C appears in `common` and `near` is empty. I3 explicitly permits that representation. Verified in memory. | Preserve this fixture. |
| — | M134, I132, I405–406 | **Prior finding 3 — closed.** Handoff on A expands its targets to A and its child interface I. Both tables now authorize the expansion. Verified in memory. | Preserve this fixture. |
| — | M135, M137, I134–136, I412–422 | **Prior finding 4 — closed.** A depends on B, whose touched declaration realizes its parent screen S. S is included in semantic near membership. Verified in memory. | Preserve this fixture. |
| **Major** | M114–116, M354, M362, I961–971, I1130–1158 | **Pack-only parents escape generation lineage and currency.** Derive intent scenario S from capability A, also naming B from `common`. S records only A. Change B's meaning. `lineage` and `cascade` remain true. The old review expires, but a fresh agreeing review permits automatic promotion of the unchanged draft under A's decision. Verified in memory. | Record exact revisions of every output's additional semantic dependencies and their relevant basis. Include them in lineage and derivation currency. Keep incidental pack context outside that set. |
| **Major** | M71, M103, M116, M354, I984–990, I954–955, I1153–1158 | **A derivation can discard its approving parent.** Existing scenario S derives from A. A derivation triggered by A replaces its parents with B alone, visible in `common`. The previous relation satisfies `related`, and A's acceptance is inherited. Verified in memory. | Require the trigger to remain a parent for inherited approval. Treat detachment or reparenting as a proposal requiring direct acceptance. |
| **Major** | M116, I970–990 | **Only `derive` checks every explicit relation.** An import proposes a new component depending on existing unrelated B outside its slice and pack. Its parents are earlier import candidates. `admissible` returns true. An `agent` task can also draft a nonexistent dependency and defer detection until guards. Verified in memory. | Apply the admissible relation predicate uniformly to every generation origin, with an explicit import exception for earlier outputs. |
| **Major** | M116, M133, M195, I407–410, I970–979 | **An import still refuses a visible parent.** A live domain term T appears in `common`. A proposed container legitimately derives from T. With no roots, `seen` excludes T and the import fails. Verified in memory. | Initialize import parent eligibility from permitted exact pack and slice refs. Preserve the earlier-output ordering requirement. |
| Major | M116, M414, I961–979, I1136–1146 | **Import's internal relation exception is absent from M2.** A scan creates a capability followed by a requirement deriving from it. The capability was in neither initial pack nor slice. I8 accepts it. | Explicitly permit earlier candidates from the same import and define their exact revision semantics. |
| Major | M114, M134, I356–359, I405–406 | **System descendants are not general descendants.** Capability C → functional requirement F → container K → component A. A handoff on C produces no K or A in its targets or slice. Traversal follows only immediate system-tier children. Verified in memory. | Traverse derivation descendants before selecting system items, or state the restricted path semantics explicitly and define how a caller obtains a useful handoff. |
| Major | M114, M133, I407–410, I916–924 | **Generation binders are over-approximated.** An application component depends on no presentation-layer stack mandate. `generation_basis` still includes every product constraint for system generation. Editing an unrelated presentation mandate invalidates it. | Compute actual output binders when the output is known. Distinguish conservative pre-generation reads from post-generation currency. |
| Major | M133–135, I130–134, I401–410 | **Import has every tier in its pack but no tier for common membership.** An import sees constraints and terms, while live intent capabilities, bounded contexts and system items are absent despite I3 assigning every tier. | Define import common membership and sibling selection explicitly. Use the same definition in both layers. |
| Major | M113–116, M285, M350–352, I926–957 | **Task names stand in for revision origins without proving them.** An `upward` generation with no downstream roots can create a new capability and receive the upward origin. No check establishes captured downstream behaviour. | Give each origin a required source relationship and validate it before recording the generation. |
| Major | M116, M391–395, I111, I941–947 | **A successful handoff can lack its goal and invariants.** `draft_result` makes these optional. A known model returning `ok=true` with no goal, reasons or invariants enters the successful handoff branch. | Validate task-specific successful result payloads and construct invariant content deterministically. |
| Major | M114, M135, M392–393, I411–414, I661–675, I709–713 | **A handoff shows related work that submission scope refuses.** A owns a file declaring a signature realizing unrelated screen S. The pack contains S and the file is writable. Editing it brings S into `impact`, outside the slice, and yields `refresh`. Regenerating from A produces the same result. Verified in memory. | Include the semantic impact of touched declarations in the handoff's governing snapshot, or narrow write scope and return precise additional roots needed for refresh. |
| Major | M119–120, M382, M392–393, I687–721 | **Delegated plan changes bypass governing scope.** A handoff rooted in capability A submits a plan citing unrelated story B. Plan paths bypass write-scope checking and plan citations enter `roots` only for hot-fixes. Verified in memory. | Make plan work an explicit handoff capability. Validate the cited contract set against its governing scope. |
| Major | M237, M244, M270–274, I598–613, I728–735, I856–874 | **Two implementations of coverage differ.** A component's basis contains story S with no accepted plan. Item inspection returns `coverage/incomplete/plan`. A submission for the component can return no finding and be accepted. Verified in memory. | Share a coverage evaluator or define precisely which realization obligations participate in each verdict. |
| Major | M176–198, M237, M244, I261, I582–588 | **Untestable exemptions contradict required realization.** A functional requirement with a justified exemption and an epic can pass coverage with zero tests, despite M176 requiring tests. | State the exemption directly in the realization legend and specify which independent judgment validates it. |
| Major | M245, M397, I72, I86, I745–748, I780–805 | **Default initialization cannot accept normal test evidence.** Default `runners=[]` is immutable after initialization. An otherwise valid passing test run has no eligible runner and produces `invalid_evidence`. Verified in memory. | Supply a usable default runner, require configuration before executable work, or support logged runner changes with evidence invalidation. |
| Major | M124, M225, M244, I723–726 | **Negative tests need no unwanted condition.** A test tagged `ears:F` and `negative:F` passes `tagged` even when F has no `If` clause. Verified in memory. | Require every negative tag to reference an EARS item with an unwanted condition. |
| Major | M245–246, M309, M318, I469–492, I775–777 | **A failed non-test runner can reject work without establishing item drift.** A type-check runner fails against otherwise identical accepted code. `failing_runs` inspects test rows only. A submission-level request does not enter `requests_for(x)`. | Define current failure semantics for all executable runner families and map each failure to affected item subjects. |
| Major | M401, I677–685 | **An evidence-only retry can change governing declarations.** Keep artifact bytes, tests and extracted signatures identical. Change `declared.realizes` from interface I to screen S. `supplements` still returns true. Verified in memory. | Freeze declarations, links and all work-defining metadata. Explicitly enumerate evidence fields permitted to change. |
| Major | M399, I147–167, I817–854 | **Early signature declarations have no complete workflow.** Before a new bound component has code, its declaration lacks a live artifact and cannot pass declaration scope. The independent test author cannot receive the promised accepted declaration in advance. | Add a governed declaration stage or a provisional signature surface with explicit promotion and extraction checks. |
| Major | M295, M301, I330–350 | **Relation endpoint propagation is incomplete.** A changes its dependency from B to C. `walk({A})` reaches neither B nor C through that outgoing edge. It also misses their other dependents. Verified for a dependency addition. | Seed propagation with the union of old and new relation endpoints, then traverse their reverse basis closures. |
| Major | M93–95, M294, M301, I455–467, I340–350, I1419–1437 | **Evidence invalidation escapes graph propagation.** One accepted submission covers unrelated requirements A and B. B changes meaning. `applicable` invalidates the complete submission and `linked(A)` becomes empty, yet A is absent from `walk({B})`. Its stored status and requests remain stale. Verified in memory. | Index evidence dependencies and propagate through them, or store applicability snapshots per independently verified obligation. |
| Major | M128, M294, M301, I1001–1027, I1412–1416 | **Outstanding derivation obligations can disappear.** Capability C has a pending product derivation request. Its separate intent scenario changes. C's review context changes, invalidating the request. No new product derivation is issued because only the scenario was promoted. Verified in memory. | Separate the persistence of an obligation from the currency of its requested inputs. Reissue still-required work after invalidation. |
| Major | M294, M297, I1083–1086, I1412–1416 | **A derivation request can be answered by unusable outputs.** All due child IDs appear in a generation that introduces an invalid dependency. `matches` accepts the derivation response without evaluating its guards. Removal of a parent similarly creates a generic derivation request with no explicit obsolete-descendant response rule. | Validate output eligibility before satisfying derivation obligations and carry an explicit removal or reparenting obligation. |
| Major | M287, M104, I251, I1225–1230, I1388–1390 | **Unsubmitted changes have incomplete coverage and no loss-of-cause closure.** A changed plan or unowned path is absent from `unsubmitted`. An owned file restored to its accepted bytes leaves the previously raised report open indefinitely. | Detect all governed and newly unowned paths. Associate generated reports with a recomputable cause. |
| Major | M325, I1048–1050, I1076–1080 | **Code-repair matching uses the wrong authority and path horizon.** An accepted hot-fix can answer a handoff-required repair. Deleting the only offending linked code path can fail to answer because `code_paths` is computed after deletion. | Enforce the required route and compare changed paths against the union of before and after relevant code paths. |
| Major | M319, I1330–1349 | **A timeout bypasses the model-round limit.** With three rounds available, a timeout on the first reply breaks the loop and immediately raises a dispute. M5 specifies human escalation at the limit or immediately for alternatives. | Specify timeout escalation in M5 or preserve remaining rounds and retry eligibility. |
| Major | M341, I25, I495–506 | **Mode recommendations are missing.** A project with rapidly growing component counts and recurring disputes receives operation recommendations only. `recommend_next` never recommends broader human ownership. | Define a configurable recommendation policy and expose it through the status projection. |
| Major | M361–366, I621–625, I1164–1190 | **The held-violation rule is broader than `guards`.** An editorial replacement can retain a confirmed executable failure. A direct acceptance bypasses `current_failure`, although M361 says a revision with a violation is held. | Define exactly which violations prevent promotion and which establish drift after approval. Implement separate predicates for those sets. |
| Major | M370–374, I122, I1257–1286 | **Decision redirect rules conflict.** I3 says only a dispute accept may redirect. `valid` requires a redirect for rejection and accepts one on deferral. A deferred revision can therefore cause unrelated work to be revisited. Verified in memory. | Define permitted redirect values by action and attention type. Prohibit redirection on deferral through the positive allowed-value table. |
| Major | M128, M409–412, I195, I287, I563–570, I1067–1069 | **Decision-record repairs have no executable path.** A malformed record yields a repair request. `send` routes it to generation, `draft_result` cannot return a record, and `matches` accepts only a submission for non-item subjects. | Add a record amendment response and matching rule. Preserve the append-only supersession invariant. |
| Major | M409–410, I93, I563–570 | **Decision-record scope is unenforced.** A PDR about a system component or an ADR about a product objective passes structural checking when its IDs are known and it has no `justifies` field. | Validate `about` against record scope, including the empty-scope case. |
| Major | M405, I77–79, I103, I111, I1314–1318, I1434–1438 | **The trace cannot reconstruct every author or cost.** Human edits receive `author=None`, with no author identity at ingestion. `cost` is optional and no pseudo-code populates it. An editor and a later decider can be different people. | Capture edit attribution and model-call accounting at intake. Define explicit zero and unavailable values. |
| Minor | M270–274, I890–893 | **Verdict function itself is clean.** A block dominates incomplete findings, incomplete otherwise waits and an empty set accepts. The substantive defects lie in the supplied finding set. | Preserve the truth table and add regression fixtures for finding selection. |
| Minor | M55–56, M282–287, I887, I895–909, I1308–1313 | Entry routes omit standalone mode changes, decision-record amendments and initial setup even though I8–I9 create independent change lines for them. | Define these as administrative entries or explicitly distinguish administrative passes from governed changes. |
| Minor | M86, M237, M247, M255, I487–493, I615–619 | A completeness gap makes an item uncovered in M4. I6 makes its status unverified, but `inspect_graph` can still return complete realization coverage. | Distinguish structural coverage from unresolved semantic gaps in the check result. |
| Minor | M405, I89, I124, I1102–1107 | `change.rounds` records only calls to `count_round`. A pass entering with an existing count and resetting it may omit the highest count reached during that pass. | State whether this field measures rounds performed or the maximum observed revision count. |

### What downstream consumers actually assume

The D47 concern is more specific than a general failure of the graph algorithms.

| Consumer | Behaviour with a pack-only parent or relation | Assessment |
|---|---|---|
| `inputs_for` | Copies the original slice and earlier import parents | **Broken provenance** |
| `lineage` | Compares against that same incomplete input list | **Cannot detect omission** |
| `cascade` | Recomputes the original root-derived inputs | **Can preserve stale inherited authority** |
| `import_ready` | Requires the parent among sources or import outputs | **Depends on the old restriction** |
| `context` | Reconstructs the revision's actual relations from its projected graph | Correctly detects changes to the additional parent |
| `walk` | Reverses actual basis edges in projections | Correctly reaches a pending dependent when its parent changes. Misses changed relation endpoints |
| `status` | Uses the current review context and outstanding requests | Initially detects stale review. A fresh review can erase the only remaining indication of stale generation |
| Requests | Generally use `context` snapshots | Review renewal works. Durable work obligations can disappear when their context changes |

**My recommendation is to separate three sets explicitly.**

| Set | Purpose | Membership |
|---|---|---|
| Read set | Information available to the agent | Pack contents |
| Generation inputs | Provenance and inherited approval | Governing slice plus actual semantic references introduced by outputs |
| Review inputs | Independent verification | Projected revision, applicable related items and relevant evidence |

Adding every pack item to the generation slice would restore conservatism at considerable cost. A system pack contains the whole system design. That approach would make unrelated design edits invalidate broad classes of generations.

---

## 6. Cold read

The revised `method_text` provides substantially better structural guidance. It still cannot support reliable independent execution using one pack per task.

| Severity | File and line | Finding and counterexample | Suggested fix |
|---|---|---|---|
| Major | M113–116, I69, I217, I379–381, I419–425 | **Tier author — trigger and exact revision identity are missing from the rendering.** Two roots are supplied in trigger-first order but rendered in ID order. Their item-file sections omit revision numbers. The author cannot reliably identify the required trigger or distinguish revisions. | Include task metadata with ordered governing refs, explicit trigger and revision numbers in the rendered pack. |
| Major | M116, I379–380, I965–990 | **Tier author — output eligibility is missing.** The author receives kinds and formats but lacks the derivation trigger rule, relation eligibility, import ordering, uniqueness and task-specific justification criteria. A structurally valid draft can fail `admissible`. | Generate a positive output contract for every task from the admissibility predicates. |
| Major | M40, I30, I74, I230, I938–953 | **Tier author — identity allocation is undefined.** The result requires complete items with IDs. The pack supplies the prefix but no reservation, allocation or temporary-reference protocol. | Reserve IDs before drafting or accept local references and mint permanent IDs before admission. |
| Major | M44, M163, M259, I11, I193, I379–381, I936–938 | **Author and reviewer — source material is inconsistently available.** An item can contain a mockup path. The reviewer must judge agreement with the mockup, yet review code access and the rendered pack do not explicitly grant the underlying provenance content. Intent seed material is a separate draft argument. | Define task-accessible provenance as a pack attachment or an explicitly scoped external resource. |
| Major | M88, M253–266, I379–381, I430–442 | **Reviewer — judgment requirements exceed the tier content.** Reviewing a product item against its intent parents requires understanding those kinds. The product pack includes parent text but only product-tier kind definitions. Design alignment has the same cross-tier problem. | Include definitions and applicable invariants of referenced kinds, selected by the review criteria. |
| Major | M86, M95, M266, I11, I367–372, I381 | **Reviewer — relevant executable evidence is inaccessible.** A test verifies F and exercises code C. The direct test path is available, but C need not link directly to F. The reviewer may be unable to establish whether the test verifies F. | Provide the exercised code and applicable run or extraction evidence needed by each review obligation. |
| Major | M257, M262, I361–372, I407–428 | **Reviewer — pack facts can change without review invalidation.** A domain term used to judge naming is in `common` but outside the review context. Its meaning changes and the old review remains valid. | Track the semantic facts used by each review, including applicable terminology and binding decisions. |
| Major | M263, M382, I379–382, I427–428 | **Reviewer — there is no plan review pack.** The criterion is present but an accepted plan is not an item revision and has no review target. | Add the plan review route or assign the criterion to an explicit plan-validation task. |
| Major | M391–395, I147–148, I161, I217, I382 | **Developer — the pack document excludes the task-specific goal, reasons, write scope, criteria and work ID.** These exist in the handoff envelope. Reading the pack alone cannot identify the delegated assignment. | Make the handoff's task envelope part of the single rendered task input. |
| Major | M245, M397–401, I86, I166, I382, I741–748 | **Developer — runner and evidence construction rules are missing.** The developer must submit runner IDs and an exact digest but receives neither configured runners nor the `inputs_digest` formula. | Include the applicable runner configuration and authoritative digest recipe, or compute these through the delivery interface. |
| Major | M246, M399, I11, I167, I382, I849–854 | **Developer — full extraction exceeds read scope.** The developer may read component A's write scope but must supply extraction for every governed bound component, including unrelated B. | Make full extraction an engine operation or provide an authorized complete extraction snapshot. |
| Major | M135–137, M393, I411–422, I709–713 | **Developer — visible declarations can cause irrecoverable refresh.** The unrelated screen example from lens 5 allows the developer to see the required declaration and edit its code, but no valid submission is possible under the same handoff. | Align the semantic surface of editable declarations with submission scope. |
| Major | M89, M378, I286–287, I379–382 | **Round author and review-walk agent — task contracts are incomplete.** `round_reply` expects an answer to dissent, yet the pack has no designated dissent payload. The agent presenting review cuts has no `method_text` task at all. | Define these task inputs, permitted results and corresponding pack variants. |
| Minor | M132, I379–382 | Definition retrieval is underspecified. M2 definitions reference M3–M8 concepts recursively. Implementations can choose different stopping points while claiming identical method text. | Define a finite dependency closure for method definitions and canonical ordering. |

The weakest cold read is the **developer**. Even allowing access to the complete handoff envelope, runner configuration, evidence construction and global extraction remain missing.

---

## 7. Traceability from codæ

M1 maps every named principle. Several mappings establish intent without fully enforcing it.

| Severity | File and line | Finding and counterexample | Suggested fix |
|---|---|---|---|
| Major | C20, C34, M35, M183, M196 | **Explicit obligations.** A milestone can be an arbitrary grouping with no explicit satisfaction condition. A component can contain many obligations in unstructured notes. | Define the obligation carried by every structural kind and separate behavioural obligations into individually checked items. |
| Major | C24–26, M32–34, M57, M159–161 | **Tier, governed work and drift.** The methodology changes the extent of the tier concept. Its reconciliation definition emphasizes neighbouring items, while codæ explicitly includes disagreement with generated code. | Reconcile the tier vocabulary and make contract-to-work disagreement part of the M2 reconciliation definition. |
| Major | C36, M11, M237, M244, M263 | **Contract as eval.** M1 maps this principle primarily to EARS. Structural obligations, design assertions and plan judgments also govern generation but do not all have equivalent evaluation paths. The plan criterion is unreachable. | Map the principle to all obligation classes and require a reachable evaluation route for each. |
| Major | C38, C40, M103, M116, I961–971, I1130–1158 | **Traceability and human authority.** Pack-only references can influence a revision without being retained in generation sources. A replaced parent can continue supplying approval. | Bind provenance and inherited authority to exact semantic dependencies. |
| Major | C39, M113–115, I11, I167, I382 | **Scoped generation.** Global extraction requires a developer to obtain information outside the task's declared code-read scope. | Keep workspace-wide verification in the engine or supply a scoped, complete evidence service. |
| Major | C41–42, M16–17, M245, M309, I469–492 | **False positives and executable evidence.** A confirmed non-test runner failure may remain isolated at submission level while the associated items appear `ok`. | Propagate every decisive executable failure to its governed subjects. |
| Major | C43–44, M18–19, M301, M318–327 | **Code presumed wrong.** M5 permits several resolution directions but provides no explicit default for code disagreement. A resolver could prefer an upward proposal immediately and still satisfy the direction table. | State the default repair direction and the human ruling required to reverse it. |
| Minor | C37, M12, M105, M376–378 | **Bounded human surface.** One cut at a time bounds presentation count, while a cut can contain an arbitrarily large transitive basis. A heavily connected component defeats the intended reading bound. | Define a bounded initial presentation with expandable evidence and dependency details. |
| Minor | C45, C57, M20, M276 | **Climb the ladder.** The method assigns a rung and repeats the promotion principle without defining when a check becomes eligible for a stronger rung. | Specify a criterion for replacing a heuristic or mechanical check when a stronger equivalent becomes available. |

The remaining mappings are satisfactory. In particular, M70 now connects **mend** to human contract edits, M143–144 distinguishes traces and rationale, and M5–M6 implement persistent governance and human reconciliation.

---

## 8. Duplication

I distinguish intentional schema materialization from repeated normative statements. Matching a method invariant in executable pseudo-code is desirable. Copying the same normative prose into several places is a maintenance risk.

| Severity | File and line | Finding and counterexample | Suggested fix |
|---|---|---|---|
| Major | M114, M134, I356–359, I405–406 | System-descendant closure is implemented twice. Changing one traversal to include intervening contract tiers would immediately make pack targets and slices disagree. | Extract one shared `system_descendants` function. |
| Major | M244, I582–612, I728–735 | Coverage is evaluated through separate paths with different obligations and dispositions. The unplanned-story example demonstrates actual divergence. | Centralize obligation evaluation and parameterize only the operation-specific disposition policy. |
| Major | M133–137, I130–136, I397–425 | Pack membership remains distributed across method definitions, field prose and pseudo-code. Four recently corrected inconsistencies arose from these parallel descriptions. | Keep M2 authoritative for semantics, I3 authoritative for representation and I6 authoritative for construction. Remove I3's repeated expansion prose where a field mapping suffices. |
| Minor | C19, C34–40, M5, M7–20 | Contract properties and their operational principles overlap. Traceability and human authority are stated in the contract definition and repeated as independent principles. | Retain the principles. Shorten the contract definition to its composition and authority. |
| Minor | C49–57, M82, M276 | The ladder and movement between rungs are explained repeatedly. | Let codæ own ladder semantics. M4 should assign checks and describe method-specific evidence ranking. |
| Minor | M44, M144, M262, M412 | The distinction between informative decision records and binding items appears in provenance, record definition, review criterion and record invariants. | Define the authority rule in M8 and preserve the review criterion as its evaluation. |
| Minor | M95, M119, M401, I270 | Accepted code is defined or described repeatedly, including the separate claim that only accepted submissions change it. | Keep the M2 definition and I5 fold. Use references elsewhere. |
| Minor | M397, I9 | The reported-evidence trust boundary is stated twice with different inventories. I adds attempted tags and hashes, while M names versions and inventory. | Make M7 own the trust boundary. I1 should map trusted facts to concrete fields. |
| Minor | M38–39, M176–198, M200, I47–49 | EARS classification exists in form definitions, kind rows, subject prose and an implementation constant. A new kind requires several synchronized changes. | Derive the implementation constant from the authoritative kind table or require an explicit table-equivalence check. |
| Minor | M335–341, I51–55, I72 | Mode ownership and the default are repeated as method data and implementation constants. | Retain executable constants with a mechanical equivalence fixture. |
| Minor | M394, M399, I161, I167, I382, I830–854 | Signature equality is repeated across the handoff invariant, code policy, field descriptions and checks. | Keep the requirement in M4 and its enforcement in I7. Reference it from handoff material. |

---

## 9. Mechanical

I independently checked the pseudo-code's syntax and call inventory, constructor signatures, field-name inventory, Markdown table widths, fence balance and the named renames.

| Severity | File and line | Finding and counterexample | Suggested fix |
|---|---|---|---|
| — | I45–1439 | **Clean for undefined calls and constructor arity.** The extracted pseudo-code parses. Its 102 function definitions, 72 named primitives and 37 constructor shapes account for the calls. | Preserve these checks. |
| — | I67–168, I221–1439 | **Clean for unknown field names at inventory level.** All accessed record-field spellings occur in a declared shape. This does not guarantee that every access has the right receiver type. | Add receiver-aware type checking when the engine becomes executable. |
| — | C1–59, M1–414, I1–1439 | **Clean for all requested renames.** No stale `rules(...)`, `# Rules`, `change.roots`, `source_roots`, `targets(...)`, `contract graph` or `validation runner`. Task `roots` and `targets` fields are legitimate surviving names. | None. |
| — | C1–59, M1–414, I1–1439 | **Clean for table and fence integrity.** Four C tables, 31 M tables and 14 I tables have consistent widths. All fences balance. | None. |
| Major | I69, I100, I122, I1257–1272 | **Schema semantics disagree with validation.** `redirect` is optional by shape, described as exclusive to dispute acceptance, required by rejection and permitted on deferral. A structurally valid deferral can redirect work. | Publish an action-specific field constraint table and use it in `valid`. |
| Major | I111, I147–148, I941–945 | Optional fields of `draft_result` flow directly into required handoff fields. A successful draft can produce `handoff(..., None, None, ..., None)`. | Use task-specific result variants or explicit post-draft validation. |
| Major | I109, I138–144, I272, I577–579 | `subject(type,ref,revision?)` has no precise encoding for composite keys such as relation source, position, kind and target. Two implementations can serialize different subject identities and disagree about outstanding requests. | Define one canonical schema per subject variant, including exact key types. |
| Major | I179, I182–190 | `verify_store` validates stored revisions against history and validates promoted refs, but does not verify every historical pending or retired ref exists in the store. Deleting an unpromoted revision can escape the check. | Validate equality between the historical ref set and the stored ref set, including terminal states. |
| Major | I195, I239, I563–570, I1192–1201 | Decision records use a single free-text field, while M410 requires context, decision and consequences. A one-line reviewer note is passed directly into `append_adr`. | Define the structured record payload or a deterministic transformation that supplies all required content. |
| Minor | I69, I125, I135, I217, I240, I314–317 | Ordering is underspecified for records and signatures. I3 says refs are in ID order, I4 uses file order for decisions, and `same` compares record arrays directly. Equivalent membership can appear unequal after order differences. | Specify canonical comparison order independently of display order. |
| Minor | I69, I87, I96–103, I117, I179 | The schema version policy permits optional additions but does not define migration of the renamed mandatory `change.roots` field. Existing v04 change lines using the previous spelling have no stated compatibility path. | Declare a fresh-store compatibility boundary or specify the migration and schema version. |
| Minor | I163–166, I197–215, I219, I877 | Several formats provide partial grammars. For instance, `The system shall log! Retry.` can satisfy the lexical EARS exclusions while expressing two sentences. Test token boundaries and normalized Rust signature serialization are also incomplete. | Specify exact lexical rules and canonical representations with positive and negative examples. |

The archived report's mechanical lint result is reproducible at the name and arity level. It does not establish semantic type safety.

---

## 10. Style

| Severity | File and line | Finding and counterexample | Suggested fix |
|---|---|---|---|
| — | C1–59, M1–414 | **Clean for procedural step lists and direct agent prohibitions.** The main content is expressed as definitions, obligations and outcomes. The ordered-list requirement for a plan describes an artifact format. | None. |
| Major | I217, I375–382 | `method_text` requires exact content and byte identity without specifying extraction boundaries, term dependency closure, ordering, separators or whitespace. Two conforming renderers can produce different `# Method` bytes. | Define canonical assembly with an ordered list of source rows and normalization rules, implemented as pseudo-code. |
| Major | I69, I99–111, I193–195, I379–382 | Agent-facing result formats remain incomplete. For example, `draft_result.evidence`, `goal`, `reasons`, `invariants`, `review.gap`, report `refs` and several snapshot arrays lack exact payload schemas. | Supply typed result variants and canonical JSON examples for each agent task. |
| Major | M378, I24, I379–382 | The review walk describes a presentation sequence and recommendation policy but lacks an exact agent-facing response format. An agent can present two alternatives without linking either to a revision or decision payload. | Define the required cut, recommendation, alternatives and human-answer structure. |
| Minor | I193–195 | Item and decision-record Markdown serialization admits variation in YAML order, optional fields, blank lines, quoting and paragraph boundaries. This conflicts with deterministic rendering. | Specify canonical serialization separately from tolerant parsing. |
| Minor | I197–215 | The EARS grammar relies on prose exclusions and an informal article-precedence clause. These are useful parser constraints but insufficient as an exact language definition. | Express the lexical classes and precedence through grammar or parser pseudo-code. |
| Minor | I877–883 | The Rust binding combines normalization, extraction, semantic interpretation, build requirements and evidence classification in one paragraph. An author cannot reliably derive the exact signature or assertion output format. | Separate binding obligations, declaration grammar, observable evidence and classification into dedicated tables. |

---

# Five findings I consider most important

| Rank | Finding | Why it matters |
|---|---|---|
| **1** | **Pack-only relations escape lineage and inherited approval** — I961–971, I1130–1158 | The engine can promote a derivation whose actual source changed and whose recorded provenance omits that source. This directly undermines human authority. |
| **2** | **Generation eligibility differs by origin** — I965–990 | Imports reject visible legitimate parents while accepting invisible dependencies. Downward rewrites can abandon the very parent supplying their approval. |
| **3** | **Propagation misses evidence dependencies and loses outstanding obligations** — I340–350, I455–467, I1001–1027, I1412–1416 | The contract can retain stale `ok` statuses or silently stop requesting necessary work. This violates the central false-positive principle. |
| **4** | **Pack, slice and actual submission scope disagree** — I356–359, I397–425, I687–721 | A developer can follow the handoff exactly and still receive a rejection that regenerating the same handoff cannot resolve. |
| **5** | **Verification has multiple inconsistent authorities** — M237–274, I598–613, I728–805, I856–874 | Coverage, evidence applicability and verdicts do not share one obligation model. Default configuration also prevents ordinary passing test evidence. |

**My advice:** stop the terminology and concept-reduction passes temporarily. The highest return now is an executable reference model for generation admission, provenance, evidence currency, propagation and promotion. Turn the four closed regressions and the five findings above into permanent fixtures before changing those functions again.

The distinction between a pack and a slice is worth preserving. D47's mistake was extending reference permission without extending the accounting for references actually used.