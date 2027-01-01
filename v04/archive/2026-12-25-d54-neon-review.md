Model gemini-4-neon-xhigh, agy 1.6.4, run from 2026-12-25T08:44:43Z to 2026-12-25T08:50:36Z UTC.

## 1. The four decisions

1. **Tier of the term (`Intent` root): Agree, with a structural caveat.** The author’s reasons beat `Product` placement: a `term` refines no capability (forcing an intent parent invents edges and recreates Run 2 on intent edits), intent prose uses the same vocabulary, and later terms require direct accept as upward proposals anyway so `vibe`/`dev` only pay for the initial glossary. *Caveat:* binding `Intent` roots directly into transitive `basis` triggers near-total invalidation (§3, §5) and leaves no `derives_from` path for `upstream accept`.
2. **Placement of the model (keep below `Story map` with optional story parents): Disagree — hold peer placement under `Product`.** Both of the author’s reasons fail:
   - Justifying story parents via story-discovered `invariant`s (even citing `acceptance criterion`, which `Kinds` forbids on `invariant`) gives zero reason for `bounded context`, `aggregate`, or `entity` to derive from stories. Yet `bounded context` still allows *story-only* parentage (`≥1 story or product requirement`) and `Layers and tiers` still reads `story map → domain`, keeping Run 2 churn on structural roots.
   - Conclusion #3 (“the model answers back… a finding on a story”) is impossible when model items derive from product requirements: `common` hides stories from `domain` tasks and hides bounded contexts and invariants from `story_map` and `ux` tasks. Remove `story` parents from `bounded context`, `aggregate`, and `entity` (if story-discovered invariants must avoid upward proposals, allow optional story/AC links on `invariant` alone) and add peer visibility in `common`.
3. **How use is known (bare-text scanning in `binders`): Disagree.** The author’s critique of unassisted manual `depends on` succeeds—humans hand-editing prose will forget links and recreate Run 1. Yet unscoped `whole(w, i.text)` fails worse: it false-binds English idioms (`"in order to"`, `"into account"`), identifier/hyphen tokens (`"account_id"`, `"e-mail"`), and compound terms (`"bank account"` hitting `"account"`), misses `title`, and turns plural additions to `words` into full `meaning` invalidations. Compute bindings from **explicit inline term markers** in text (still zero separate relation table, human-editable, unambiguous) with bare-word scanning as a non-binding lint/review cue—or keep `depends on` enforced by an automated word-scan check.
4. **One term per word: Agree for the global glossary, but incomplete.** Upstream tiers span bounded contexts, so two live meanings for one bare word genuinely break agent clarity. However, checking only exact `fold` equality misses sub-phrase overlap (`account` vs. `bank account`), and the method must state the trade-off explicitly: multi-context homonyms must be qualified (`billing account`, `login account`) rather than context-scoped.

---

## 2. Defects in the diff

1. **Blocker — `uses` ignores `i.title` (`vibeloom-implementation.md`, `vibeloom-methodology.md`).** Domain, UX, and system items put names in `title` (`item(..., title?, text, ...)`), directly violating the diff’s claim that domain items “take their names from the terms” (CE3).
   - *Replace `uses`:* `def uses(i,p): return p.id != i.id and any(whole(w,s) for w in (p.words or ()) for s in (i.title,i.text) if s)`
   - *Replace in `binds`:* `"its text"` → `"its title or text"`.
2. **Blocker — `Naming` criterion is unsatisfiable under English polysemy and compound terms (`vibeloom-methodology.md`).** “Every word of a term carries that term's meaning” bans `"in order to"` if `order` is a term, and bans `"bank account"` if `account` is a term.
   - *Replace `Naming`:* `"Every domain use of a term's meaning uses one of its words, no domain-ambiguous occurrence of a term's word carries a conflicting meaning, and names stay consistent across tiers."`
3. **Blocker — `binders(t,g,i=None)` returns every term when `i` is `None`, and term bindings ride through universal binders (`vibeloom-implementation.md`).** Passing `i=None` injects all terms (even for `t == "intent"`), and binding an intent `constraint` puts that term into every non-intent item’s `basis` (CE1).
   - *Replace term branch in `binders`:* `if i and p.kind == "term" and uses(i,p): out.add(p.id)` — and stop `basis` from expanding `binders` of a universal binder (`constraint`, layer `product_constraint`, `"the system"` `system_requirement`) into items that do not themselves use the term.
4. **Major — `structural` misses sub-phrase overlap (`account` vs. `bank account`) and allows pure-punctuation words (`"."`, `"-"`) (`vibeloom-implementation.md`).**
   - *Replace in `Kind fields`:* `"A term requires nonempty words, each containing a letter or digit and distinct under I5 fold, and only a term carries them."`
   - *Replace `structural` condition:* `if p.id < q.id and any(whole(wp,wq) or whole(wq,wp) for wp in p.words for wq in q.words):` (or switch `uses` to longest-phrase-first matching).
5. **Major — `whole(w,s)` treats `_` as a boundary and leaves Unicode normalization/character class undefined (`vibeloom-implementation.md`).** `"account"` matches `"account_id"`, and decomposed Unicode fails exact `fold`.
   - *Replace `Form` rows:* `fold(s)`: `"s NFC-normalized and case-folded, with each run of whitespace as one space and none at its ends"`; `whole(w,s)`: `"fold(w) occurs in fold(s) with no Unicode letter, digit or underscore adjoining it"`.
6. **Major — `binds` table omits self-exclusion and misstates whitespace matching (`vibeloom-methodology.md`).** Without `"other"`, a term binds itself (contradicting `p.id != i.id`). `"whatever the case or spacing"` is false: `"bankaccount"` does not match `"bank account"`.
   - *Replace `binds` row:* `term → every other item that uses it | An item uses a term when its title or text contains one of the term's words with no letter, digit or underscore beside it, ignoring case and normalizing whitespace runs to one space. Each word belongs to one live term under that normalization.`
7. **Major — `Language` paragraph misstates invalidation scope (`vibeloom-methodology.md`).** It cites only meaning changes and “items below them,” omitting `words` edits, removals, one-hop parents (the run’s own two intent parents), and `depends_on`/`separates` peers.
   - *Replace second sentence:* `"A term binds every other item that uses it, so adding or removing a term, or changing its meaning or words, ends reviews across those items, every item whose basis includes them, and their one-hop parents and separated containers."`
8. **Minor — `Typical starts` comma splice and `One language` cross-reference (`vibeloom-methodology.md`).**
   - *Replace:* `"New projects start at intent (terms first); existing ones with import."` and `"(M3, M4, M5, M6)"`.

---

## 3. Counterexamples

**CE1 — Intent-constraint blast radius (100% project invalidation).**
Intent: `K1` (`constraint`, `limit`: `"Keep contact data in the EU."`), `C1` (`capability`: `"Export billing invoices."`). Product: `FR1` (`derives_from=[C1]`: `"The product shall export invoices as PDF."`). Add or meaning-edit `T` (`term`, `words=["contact","contacts"]`).
- `uses(K1,T)` is `True`; `uses(C1,T)` and `uses(FR1,T)` are `False`.
- `binders("intent",g,K1)={T}`; `binders("product",g,FR1)={K1}` (a `limit` cannot be departed from).
- `basis({FR1},g)={FR1,C1,K1,T}`.
- `context(FR1)` captures `{FR1}` (basis includes `T`); `context(C1)` captures `{C1,FR1}` (basis includes `T`). Both reviews end.
- `walk({T})` sees `T ∈ basis({i},g)` for *every* non-intent item `i` and appends `i.derives_from` (`C1`, etc.). One term word in an intent constraint invalidates essentially the entire contract and system design. (The same occurs via `"the system"` `system_requirement`s across System design.)

**CE2 — Compound term, idiom, and identifier collisions.**
`T1` (`term`, `words=["account","accounts"]`: `"A user login identity."`); `T2` (`term`, `words=["bank account","bank accounts"]`: `"An external payout destination."`); `C1` (`capability`) → `FR1` (`"Transfer funds to the seller's bank account."`); `TR1` (`trait`) → `NFR1` (`"Take fees into account within 5s."`); `Comp1` (`component`, `derives_from=[Cont1,FR1]`, `"Logs account_id on retry."`).
- `structural` passes (`{"account","accounts"} ∩ {"bank account","bank accounts"} = ∅`).
- Edit `T1`: `uses(FR1,T1)`, `uses(NFR1,T1)`, and `uses(Comp1,T1)` are all `True` (space, period, and `_` are non-alphanumeric).
- `binders` adds `T1` to `FR1`, `NFR1`, `Comp1` → `T1 ∈ basis` of all three → `context` ends reviews of `FR1`, `C1`, `NFR1`, `TR1`, `Comp1`, `Cont1`; `walk({T1})` sweeps all of them. Worse, `FR1` and `NFR1` fail `Naming`.

**CE3 — Title-only domain entity silently missed.**
`T` (`term`, `words=["invoice","invoices"]`: `"A finalized demand for payment."`). `C1` (`"Collect payments."`) → `FR1` (`"Record receivables."`) → `BC1` (`title="Billing"`) → `Agg1` (`title="Receivable"`) → `E1` (`entity`, `title="Invoice"`, `text="Identified by UUID; tracks amount due and due date."`).
- Edit `T`’s meaning: `uses(E1,T)` is `False` (ignores `title`), as are all ancestors.
- `binders("domain",g,E1)=∅` → `T ∉ basis({E1},g)` → `context(E1)` excludes `T` → `walk({T})={T}`. The entity literally named `Invoice` keeps a stale review.

---

## 4. What else in the excerpts must change

- **`Layers and tiers`:** Change `story map → domain` to peer notation (`story map (→ UX) and, beside it, domain`), matching Conclusion #2.
- **`Change classes`:** Rewrite `addition`, `removal`, and `meaning` for `term`: a term has no parents, no required realization, no children to re-derive, and no dangling-ID check on removal; adding an inflection to `words` should not behave as a `meaning` edit across already-bound items. Clarify whether executable test runs also unverify when a bound term changes.
- **`Approval paths`:** `upstream accept` requires keeping the accepted source as a `derives_from` parent. Because `term` has no children, any downstream repair after a human edits a `term` becomes an `agent-initiated proposal` requiring direct human accept even in `vibe`/`dev`. Either extend `upstream accept` to bound-item repairs or document this exception in `Modes`.
- **`Kinds` & `common`:** Drop `story` from `bounded context`, `aggregate`, and `entity` parents; add cross-tier visibility between `domain` and `story_map`/`ux` in `common`.
- **Cyclic terms:** `uses` permits `T1 ↔ T2` mutual definitions; either forbid term-binding cycles in `structural` or specify how top-down `Import candidate` (`M8`) resolves cyclic `basis`.

---

## 5. The one objection that should make the author stop

**Selective term binding inside `Intent` + full transitive `basis` closure collapses back into global invalidation.** Your own 16-item benchmark already reveals this: 3 direct uses landed in the `basis` of 13 items and killed 15 of 16 reviews (94%). On a real project, core terms appear in root capabilities and intent constraints; CE1 proves a single term word in one intent `constraint` invalidates ~100% of the contract on every new term, plural addition to `words`, or meaning tweak—compounded by bare-word false hits (`"order"`, `"account"`) and with no `upstream accept` path to repair fallout. Do not ship this until term binding stops amplifying transitively through universal binders and stops firing on ordinary English words.

---

## Uncertainties

- **Callers of `binders(t, g, i=None)`:** Not shown in the excerpt; if `Evidence input` uses `i=None` for any tier-level task, every new term invalidates that task even without CE1.
- **Test-run invalidation:** Unclear whether `Evidence input` invalidates executable test runs (or only reviews) when a bound term changes.
- **Cycle handling in `M8` / `Reconcile`:** Unclear whether any omitted engine routine requires `basis` (not just `derives_from`) to be acyclic.
