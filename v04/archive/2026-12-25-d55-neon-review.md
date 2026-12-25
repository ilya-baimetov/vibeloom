Model gemini-4-neon-xhigh, agy 1.6.4, run from 2026-12-25T11:13:53Z to 2026-12-25T11:18:16Z UTC.

### 1. Verdict: Disagree with B′ — choose D

Reject **B′** (`domain → story map` via `derives_from`) and **A** (no relation, global invariant read). Choose **D**: keep `domain` and `story map` as **peers** from `product`, linked by a new cross-relation (e.g., `touches: story → model item`) placed in `relatives(i)` and therefore in `basis`, **not** in `derives_from`.

**A** fails for the reasons shown: silent contract drift on model edits/deletions (S1, Run 7), $O(N)$ pack growth from reading all invariants (Run 6), and no domain rules in UX's `basis`.

**B′** fails because it conflates *refinement* (`derives_from`) with *usage*. Because model parents are optional (§1.1, §8), B′ does not even enforce strict `domain → usm` ordering—yet putting model items into `story.derives_from` triggers four unintended engine behaviors coupled to `derives_from`:
1. **`walk` bounces 1 hop up all parents**, leaking changes across unrelated bounded contexts (S1) and from epics into the domain (S8).
2. **`near` pulls all children**, forcing hub-aggregate reviews to load every linked story.
3. **`pack_for("derive")` expands `targets` to all children of every root**, blowing up cross-context derivation on hub aggregates.
4. **`upstream accept` (untested)** lets a domain approval auto-promote human-owned stories in `pm` mode without story-level sign-off, while review gap checks treat stories as obligations that "refine" aggregates or value objects.

**§5's case against D is factually wrong.** D does *not* need "its own propagation." In the engine pseudo-code, `inputs`, `basis`, `near`, `walk`, and `admissible` already traverse `relatives(i)`. D gives identical model-to-story drift detection (S1, S2), UX `basis` inheritance, and live-target removal checks (Run 7) without any of B′'s regressions. Story edits do not need to re-open model reviews: the story's own review reads its model `basis` and raises an upward proposal if the model is insufficient. Authoring domain-first per slice remains a workflow recommendation, not a corrupted parent edge.

---

### 2. Attacking the runs and concrete counterexample

**Where the runs mislead:**
- **Asymmetric distortion from the single `WebComponent`:** §3 claims it inflates A and B′ equally. False. In S1, A never reaches `WebComponent`, whereas B′ hits `WebComponent` and bounces 1 hop up to 3 unrelated screens—explaining Run 9's 5 UX reviews for one Billing rule. Of B′'s 7 non-basis reviews ended in S1, **4 (`Cart` + 3 unrelated screens) are pure false positives**.
- **Run 6 scales breadth, never depth or FR sharing:** Each context has 4 items (0 value objects) on disjoint FRs. Even there, B′ is *larger* than A at 3 contexts (17 vs 11; 8 model items because existing `PayStory` enters `targets` and pulls two contexts). At realistic DDD depth (25–40 items/context), two contexts put 50–80 model items in the pack—worse than A.
- **"Reviews ended" hides review cost and second-wave cascades:** Re-reviewing a hub aggregate under B′ loads all 10 stories; any dissent triggers another `walk` wave.
- **Key cases were omitted:** D was never run; multi-story screens were absent (1 screen per story hides sibling-story invalidation via `screen.derives_from`).

**Concrete counterexample (traced through `basis`, `near`, `pack_for`, `walk`):**
Take Run 5's hub `Cart` (Ordering) with 10 stories across 5 epics, including `PayStory` (`derives_from = [PayingEpic, Cart, BillingInv]`).

1. **Cross-context and epic→domain contagion:** Change `BillingInv` (`ids = {BillingInv}`). `basis({PayStory}, g)` contains `BillingInv`. `walk` runs `out.update([PayStory] + PayStory.derives_from + ...)`, ending **`Cart`'s** review even though `BillingInv ∉ basis({Cart}, g)`. Re-reviewing `Cart` calls `near({Cart}, "domain", g)`, where `k in set(j.derives_from)` pulls **all 10 stories** into `around`. Identically, editing `PayingEpic` (S8's +3) hits `PayStory` and bounces up to end reviews on `Cart` and `BillingInv`. Under D, `walk` expands only `derives_from`, isolating both `Cart` and `BillingInv`.
2. **Cross-context derive explosion:** Derive a new `RefundStory` under `RefundEpic` touching `Cart` via §1.3 (`roots = [RefundEpic, Cart]`). `pack_for("derive", "usm", ...)` sets `targets = {RefundEpic, Cart}`, then adds every `usm` item matching `targets.intersection(j.derives_from)`—pulling **all 10 unrelated `Cart` stories** into `targets`. `near(targets, "usm", g)` then drags in their 5 epics, all sibling stories, all their ACs and screens, and widens the scoped read across all their FRs. Under D, `Cart` is not in `derives_from`, so `targets` stays scoped to `RefundEpic`.

---

### 3. The scoped read and second-root rule

"Model items that share a product requirement with the targets" is underspecified (flows, stories, ACs, aggregates, entities, and VOs do not directly parent on product requirements, so it must mean transitive `basis` intersection) and mis-scoped:
- **Misses:** (a) cross-context stories (Run 3); (b) **NFR- and product-constraint-rooted contexts/invariants** (e.g., Auth, Audit, Compliance)—`epic` can derive *only* from `functional requirement` (+ optional `objective`), never NFRs/product constraints, so no epic ever shares them; (c) sibling FRs under the same capability when PRDs slice by user journey and contexts slice by domain boundary.
- **Over-includes:** (a) all entities and value objects in matched contexts; (b) broad FRs shared by several contexts; (c) secondary contexts dragged in by existing stories in `targets` (Run 6's 8 items).

**The second-root rule (§1.3) is unworkable:**
1. **Silent, not loud (contradicting §7):** `admissible` only rejects an unseen ID. When `pack_for` hides `Cart`, the deriving agent does not know `Cart` exists, omits the link, and passes silently (Run 4). Someone outside the pack must already know the domain to choose the second root.
2. **Hub explosion** in `pack_for` under B′ (counterexample above).
3. **`admissible` only checks `u.roots[0]`**, leaving secondary roots unconstrained and order-sensitive.

**Better scope:** Put a compact **domain index** (bounded contexts + aggregate/invariant summaries, no entities/VOs) or capability-plus-NFR scoped summaries in story-map reads so agents can discover cross-context targets and request them as governing items under D without expanding `targets`.

---

### 4. UX placement, constraints, and `ux` mode

Putting UX below stories gives screens the model rules in their `basis`, which is valuable, **but three defects remain**:
1. **Multi-story screens are hidden hubs:** A screen serving 8 stories puts all 8 in `screen.derives_from`. Changing one story (or one invariant touching it) hits `screen` and `walk` bounces 1 hop up to end reviews on the **7 unrelated stories**.
2. **`ux` mode (mockup-led) clashes with serial tiers:** The UX lead owns `intent, product, UX`, with two agent-owned tiers (`domain`, `story map`) sandwiched between `product` and `UX`. Because derivation requires current sources, the human cannot author screens from mockups until agents derive both middle tiers; conversely, autonomous agent edits in `domain` or `story map` churn human-owned screens (Run 9).
3. **UX constraints (§1.4, §6.6) are inconsistent and unimplementable as written:**
   - "Subject names a screen" has no resolution rule in `binders()` (screens are not terms; string-matching titles breaks on rename), and it silently drops actor-subject UX constraints allowed by M3 Kinds.
   - Refusing to bind `"the user interface"` contradicts §4.1 ("False positives beat false negatives"): behavioral UI-wide constraints (e.g., destructive-action confirmation) drift silently just to avoid Run 8's `walk` bounce into stories.
   - Putting *all* UX constraints in UX `common` re-introduces the $O(N)$ global read removed from `usm`.

---

### 5. Defects in §6

- **§6.1 & §6.2 — Blocker:** Overloads `derives_from` on `story` and forces strict `domain → story map`.
  *Replacement:* Keep `Contract` as `Intent → product → domain and story map (peers) → UX` (note domain-first as default slice order and `import_ready` heuristic). Leave `PARENTS["story"]` unchanged; add M3 relation `touches | story → bounded context, aggregate, entity, value object or invariant | Every target is live` and include `touches` in `relatives(i)`.
- **§6.3 — Blocker:** Places a target-dependent read inside tier-only `Common items`, leaves "share a product requirement" ambiguous, cites non-canonical `READ_SCOPED`, misses NFR-rooted contexts, and dumps all UX constraints into UX `common`.
  *Replacement:* Move model scoping into `Near items` (or a dedicated pack-scoping clause) with explicit transitive traversal from `roots` (pre-expansion) to matched contexts' aggregates/invariants, plus a lightweight BC index in `usm` `common` for cross-context discovery. In `ux` `common`, read only global (`"the user interface"`) UX constraints.
- **§6.4 — Major:** Deleting review criterion `Model` leaves Run 4 (missing links) uncheckable: `Faithful refinement` covers only *declared parents*, not omitted model items.
  *Replacement:* Retain `Model`: *"A story-map revision links every model item it touches and holds within their invariants."*
- **§6.6 — Blocker:** "Subject names a screen" is undefined in `binders()`, breaks on renames, drops actor-subject constraints, and was never tested (and still bounces up to stories/other screens via `walk`).
  *Replacement:* Replace free-text matching with an explicit relation `applies to | UX constraint → screen` (live target), specify actor-subject handling, and explicitly document the drift trade-off for unbound UI-wide constraints (or bind without 1-hop-up story propagation).
- **§6.5 — Major:** Drops the M3 handoff sentence, leaves story-to-domain vs story-to-product upward proposals ambiguous, ignores M6 `Typical starts` (`ux` mode) and `upstream accept`, and embeds the broken second-root rule.
  *Replacement:* Rewrite around peer `touches`, explicit handoff inheritance of touched contexts/invariants, and product-mediated upward proposals.
- **§6.7 — Minor:** Test cases omit D, multi-story screens, split web components, hub + cross-context derive, named-screen binding, and upstream accept.
  *Replacement:* Add all six before merging.

---

### 6. The one objection that should stop B′

Overloading `derives_from` with a usage link breaks four coupled engine invariants (`walk` 1-hop-up isolation, `pack_for` derive target scoping, `near` child loading, and `upstream accept` governance) while enforcing nothing (model parents remain optional), whereas **D** delivers identical drift detection and UX-basis inheritance with zero new propagation code.

---

### What I am unsure of

- Exact implementation of `READ_SCOPED` (direct vs transitive, `roots` vs expanded `targets`, FR-only vs all product requirements).
- Whether `design(targets, g, True)` in `pack_for("handoff")` already traverses `relatives(i)` or only `derives_from` (if the latter, D needs one line there).
- Exact `upstream accept` rule for multi-parent items (whether one accepted parent suffices or all parents must be human-accepted).
- Exact mechanics of `I9 import_ready` for UI-heavy repositories with minimal domain logic.
- Empirical ratio of model churn to story churn at scale, and whether teams actually want direct story edits to invalidate model reviews (if so, a 1-line direct-only check on `touches` in `walk` beats `derives_from`).
