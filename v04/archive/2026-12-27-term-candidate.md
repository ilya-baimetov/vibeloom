# The term for the state codæ aims at

## The term

**Integrity**, recommended by a small margin over **consistency** properly defined. All three seats picked integrity on their own in round 1 and kept it through round 3. Their confidence fell as properly defined consistency was weighed: codex 88 → 85 → 75%, claude 72 → 76 → 60%, gemini 78 → 84 → 74%. All three accept properly defined consistency as a sound alternative, and the last section has it ready to use.

## The three places

a) §1 bullet. Only "between" became "across"; the rest is the author's text.

- **codæ** enforces integrity across contract and code, which makes a “dark factory” possible

b) §1 row. This is the author's sentence with a closing phrase that names the three ways the state fails.

| Gating constraint | Integrity. Intent, domain meaning, structure and behaviour stay preserved and verified across long-running work by many agents, with nothing conflicting, missing or extra. |

c) §2, next to Drift. Drift keeps its wording. It is one way the state fails, not its exact opposite, because a contract with gaps has no drift (all three seats).

| Integrity | A state with no conflict within a tier, between tiers, or between contract and work. Every requirement is fully realized by lower tiers or the work. Every obligation is confirmed by checks that all pass on the latest contract and work: computation or running code wherever that can settle it, otherwise judgment independent of the author. All work and behaviour, whatever its origin, helps realize or verify a requirement it traces to. The contract says what humans last decided. A change may enter on either side; if the two disagree, the work is presumed wrong unless a human rules for it, and then the contract changes. The state must last for the product's whole life, whoever works on it, and a single violation breaks the state until settled. |

## What readers hear before the definition

| Reader | Hears first | Why it does not mislead, or where it still can |
|---|---|---|
| Builder | Structural soundness, conceptual integrity (Brooks, checked), data or checksum integrity | The first two point the right way. Checksums protect bytes, while the row speaks of intent, meaning and behaviour |
| Database researcher | Declared constraints are satisfied, with no orphan rows (PostgreSQL, checked) | Close. But an empty table also passes, so this reader can miss a gap. The row says "nothing missing" |
| Formal-methods or security researcher | Constraints hold; no unauthorized change (from memory, unchecked) | The security sense is too narrow and can survive the bullet. The row and the definition correct it |
| Non-native speaker | Wholeness, where the word is a cognate; otherwise honesty | Honesty makes no sense for code, so the reader looks further |
| Coding agent reading literally | Checksums, or "change nothing" | Only the definition rules this out: it asks for realization and allows change from either side |

## Every word judged

Points: 1 nothing disagrees, 2 nothing missing, 3 nothing extra, 4 lasts, 5 either side, with a human ruling. Each cell holds three marks, one per seat in the order **claude, codex, gemini**, for what the word suggests before codæ defines it. **Y** means it carries the point, **P** partly, **S** silent, **A** against. codex uses no A mark, so its S covers both.

| Word (proposer) | 1 | 2 | 3 | 4 | 5 | Main reason | Result |
|---|---|---|---|---|---|---|---|
| **Integrity** (trio) | YYY | PPP | PPP | PPP | SSS | A whole, true or false; it fits system-wide constraints, but their scope needs defining | **Won**, narrowly |
| Consistency (trio) | YYY | PSA | ASA | SSS | PSP | A relation among parts, and it keeps "between". "Consistent but incomplete" is ordinary usage, so gaps can pass unnoticed | Second, and sound if defined |
| Coherence (trio) | YYP | SPA | SSA | SSP | PSP | Best for the tiers' mutual support, but it comes in degrees and sounds like an essay rubric | Lost |
| Cross-consistency (author) | PPP | ASA | ASA | SSS | PSP | Says "parts across each other" aloud, but checks pairs: {0,1}, {1,2} and {0,2} agree pairwise and share no value. A missing partner is never compared, and "cross-" repeats "between" | Lost: weaker than plain consistency |
| Correspondence (all three) | SYP | PPP | YPP | SSS | PPP | Gaps and extras are audible and it keeps "between", but a mapping can be partial and unverified; it also suggests letters and email | Lost: best outside the trio |
| Parity (gemini) | PPP | PPP | YPY | SSY | PPP | Extras are audible, but it compares equals, while one requirement may need many files | Lost: tiers are not peers |
| Agreement (claude, gemini) | YYY | ASA | ASA | SSS | PPP | Plainest, but a gap is not a disagreement, and it also means "contract" | Lost |
| Alignment (gemini) | PPP | ASA | ASA | SPY | PPP | Familiar, but it comes in degrees and collides with AI alignment | Lost |
| Conformance (codex, claude) | PYP | PPP | ASA | SSS | ASA | Clear verdict, but only the work can fail, and §4 already uses the word | Lost: one-way |
| Correctness (claude) | PYP | PPP | ASA | SSS | ASA | Sharpest verdict, but the specification is never the wrong side, and it sounds like "bug-free" | Lost: one-way |
| Fidelity (codex, claude) | YYY | SPS | SSS | SSS | ASA | Echoes "faithful realization", but needs a fixed original and comes in degrees | Lost: one-way |
| Refinement (codex) | PYP | PPP | ASA | SSS | ASA | Rigorous between tiers, but runs downward, and builders hear backlog grooming | Lost: one-way |
| Traceability (codex) | ASA | PPP | YPY | SPP | SPP | Computable, but wrong code can have perfect links, and §3 already names it | Lost: a part, not the whole |
| Invariance (codex) | SSS | SSS | SSS | YYY | ASA | Says "lasts" but not what lasts, and reads as freezing | Lost |
| Sync (coordinator) | PPP | PSP | PSP | YPY | PPP | The plain opposite of drift, but copying code into the contract also gives sync; it changes the author's verb and suggests file mirroring or time | Lost |

Parity and correspondence make extras easier to hear than integrity does, but neither suggests tests. Integrity spans unequal tiers better than parity and suggests more than an ID mapping. The seats split on point 4 only in earlier rounds.

## The strongest objection, as its best opponent states it

"You define consistency and call it integrity. Nuseibeh, Easterbrook and Russo (2001, p. 3, checked) call it inconsistency when descriptions break *any* relationship prescribed between them. Prescribe coverage and tracing, and gaps and extras become inconsistencies. Meyer calls even the invariant 'the consistency constraint on observable states' (checked). Consistency is a relation among parts, as the author wants, and it keeps 'between'. Integrity belongs to security, where a signed program that does the wrong thing still has it, and to databases, where an empty table has perfect referential integrity."

**Answer.** Most of this is right, and a definition can repair consistency. All three seats find no technical objection that a definition cannot fix. The preference rests on one narrow point: what the word suggests when it travels without its definition, in a summary or in a prompt to another agent.
- "Consistent but incomplete" is an ordinary sentence to a requirements engineer. The INCOSE sense (checked) asks for no conflict, no overlap and uniform language, and says nothing about realization.
- "Integrity" without an adjective suggests a whole with nothing missing (everyday sense, from memory, unchecked). The database sense usually comes with its adjective, "referential".

**Conceded:**
- A reader who does hear referential integrity can miss a gap, just as with consistency.
- A security reader can misread the bullet on its own.
- The row's "nothing conflicting, missing or extra" would help consistency just as much.
- Between a contract and code, many builders would call a promised but missing feature an inconsistency.
- The margin is small (codex: "modest").

## Remaining dissent

- **Can a definition repair consistency?** claude and codex: yes, and the choice is linguistic. gemini: the first impression remains a cost that no definition removes, whenever the word travels without §2.
- **Mutual support.** Coherence fits "the parts across each other" best. Integrity names the whole that those relations make up.
- **Length.** The definition is 128 words, while sibling §2 rows run 6 to 37. A 33-word version fits the register: "Nothing conflicts, nothing is missing and nothing is extra, across all tiers and the work. Up-to-date checks confirm every obligation. The contract says what humans last decided. One violation breaks it until settled." It works under either word. It leaves duration to the row, and the ladder, the presumption against the code and two-way change to §3, so it does not meet the `state` criterion on its own (claude prefers it for codæ; codex prefers the long one).
- **History.** One snapshot cannot show lifelong integrity or human approval. Both need recorded decisions.

## If the author chooses consistency

The definition and the rest of the row stay as they are; only the word changes. The bullet keeps the author's "between":

- **codæ** enforces consistency between contract and code, which makes a “dark factory” possible

| Gating constraint | Consistency. Intent, domain meaning, structure and behaviour stay preserved and verified across long-running work by many agents, with nothing conflicting, missing or extra. |

| Consistency | (the same definition as above, word for word) |

Choose it if keeping "between" and naming a relation among the parts matter more than what the word suggests on its own. All three seats warn that the row must then say "nothing missing", or "agree" alone invites the no-conflict reading.

## Open at the end of round 3

The collaboration ended with disputes after three rounds. The dispute concerns the wording on this page, not the term. The fixes below were raised in the round 3 reviews and are not applied to the text above.

**Final votes**
- gemini: approve, all six criteria met. It noted three small copyedits: "6 to 37" should read "6 to 32", "On integrity," should prefix the sentence on point 4, and the seat labels could be restored in the table.
- codex: changes. state not met, places met, connotation met, alternatives not met, objection met, fit met. Integrity at 75%.
- claude: changes. state not met, places met, connotation met, alternatives not met, objection not met, fit met. Integrity at about 55%.

**Open fixes**
1. **Point 2** (codex, claude). "computation or running code wherever that can settle it" lets static analysis stand in for tests. Case: "a refund never exceeds the amount paid", shown by static analysis with no test ever run. Fix, from both: replace the clause after the colon with "computation where decidable, executed tests wherever possible, and judgment independent of the author where neither suffices" (129 words).
2. **Objection** (claude). The answer's example "or in a prompt to another agent" is defeated by the reader table, which says only the definition rules out a coding agent's checksum and "change nothing" readings. Fix: delete that phrase and concede: "A coding agent given the bare word may check hashes or refuse changes, so integrity has no clear advantage there. The preference rests on human readers."
3. **Word table** (codex, claude). The legend "codex uses no A mark, so its S covers both" is wrong: codex's S means unspecified, and on consistency's points 2 and 3 that is a real split. "The seats split on point 4 only in earlier rounds" is true only of integrity. Merging the seats' views into one unattributed "Main reason" hides who said what. Fix: restore the three per-seat columns.
4. **Dissent** (codex, claude). The dispute over repairing consistency does not exist. All three say a definition repairs the logic but not the first impression where the word travels alone, and they differ only in how much that weighs. Sibling §2 rows run 6 to 32 words. Gemini's view on the long versus the 33-word definition is missing.
5. **Length** (codex). The page is longer than one page. The confidence history, the consistency variant and the short form could move to a log.
