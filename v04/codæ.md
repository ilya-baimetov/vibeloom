# codæ: contract-driven agentic engineering (v04)

## §1. Thesis

codæ is the discipline of building and maintaining software through coding agents governed by a contract. Human control moves from the code to the contract.

| Claim | Statement |
|---|---|
| Destination | A dark factory: an approved contract goes in and a production system comes out. |
| Gating constraint | Coherence. Intent, domain meaning, structure and behaviour stay preserved across long-running work by many agents. |
| Control surface | A contract authoritative enough to govern generation, structured enough for agents to consume and bounded enough for a human to mend. |
| Division of labour | Humans mend the contract. Agents derive, generate, verify and repair the work it governs. |
| Trajectory | The factory darkens as checks climb the ladder (§4). Humans keep access to everything generated. |

## §2. The contract

A contract is the authoritative control surface of an agentic engineering system: human-mendable, agent-legible, machine-checkable and traceable from intent to running code.

| Part | Definition |
|---|---|
| Item | The atom. One typed statement with a permanent identity that carries one obligation. |
| Graph | The structure. Typed relations between items, and from items to the work that realizes and verifies them. |
| Obligation | The force. What governed work must satisfy to count as a faithful realization of its items. |
| Check | The enforcement. An evaluation of one obligation that detects a violation. |

| Property | Invariant |
|---|---|
| Tiered | Items sit in tiers that run from intent down to the boundary where generated work begins. Each tier states one aspect of the system at one level of abstraction and derives from the tiers above it. |
| Authoritative | An item takes effect only under a human decision. Governed work is generated to satisfy the contract and is replaced when it fails to. |
| Durable | The contract outlives every conversation, session and agent. It is the memory the next agent inherits. |
| Whole-system | One contract governs the whole system for its whole life. |

| Term | Definition |
|---|---|
| Governed work | Everything generated below the contract: design, code, tests and configuration. |
| Drift | A disagreement between two tiers, or between the contract and the work it governs. |
| Mend | A human change to the contract. |
| Reconcile | Restore agreement after a change, in either direction. A human decides wherever agents disagree. |

## §3. Principles

| Principle | Statement |
|---|---|
| Explicit obligations | Each tier states explicit, checked obligations to the work it governs. |
| Live contract | The contract stays current and authoritative throughout the product’s life. |
| Contract as eval | The same items govern generation and verification. |
| Bounded human surface | A human governs any change through a bounded set of items. Everything else stays accessible. |
| Traceability by ID | Every item has a permanent ID and an explicit derivation, so all governed work traces to the intent it serves. |
| Scoped generation | Every agent task reads the part of the contract that governs it, computed from the graph. |
| Traces inform, decisions change | Records of past work inform proposals. The contract changes only through a decision. |
| False positives beat false negatives | Unconfirmed agreement is flagged. |
| Executable evidence decides | Where an obligation can be executed, its execution decides. Independent judgment covers the rest, and a human settles what stays open. |
| Code presumed wrong | When the contract and the code disagree, the code is presumed wrong, and a human may still rule for the code. |
| Two-way reconciliation | A change enters at any tier or in the code, and reconciliation carries it both ways until contract and code agree. |
| Climb the ladder | Each obligation is checked on the most rigorous rung available, and checks move up the ladder as the practice matures. |

## §4. The ladder

codæ follows Design by Contract in making obligations explicit and in aiming at decidable checks. A check sits on the most rigorous rung that can settle its obligation.

| Rung | Settles by | Typical obligations |
|---|---|---|
| Decidable | Computation over the contract | Identity, form, references, coverage, traceability |
| Mechanical | Running code | Tests, type checks, conformance and other runners |
| Heuristic | Independent judgment | Faithful refinement, preserved intent, omitted obligations |

A heuristic check that becomes expressible as a runner moves to mechanical. A runner that becomes a structural rule moves to decidable. The decidable share of the contract grows as the practice matures.

The compiler is the precedent. People stopped reading its output once its contract was decidable. codæ makes the same move one level up: humans read the contract, agents realize it, and checks stand in for the compiler’s determinism.
