# codæ: contract-driven agentic engineering (v04)

## §1. Thesis

- **For** software builders that rely on coding agents
- **Who** need to eliminate the long-term drift between intent and code
- **codæ** (**c**ontract-**d**riven **a**gentic **e**ngineering) **is** the discipline of governing coding agents through a contract
- **That** moves human control from the code to the contract
- **Unlike** prompting agents and reviewing the plans and the code they generate
- **codæ** enforces consistency between contract and code, which makes a “dark factory” possible

| Claim | Statement |
|---|---|
| Destination | A dark factory: an approved contract goes in and a production system comes out. |
| Invariant | “The invariant is the consistency constraint on observable states” (Meyer, 1992). All tiers (intent, product, domain, system, and code) agree, with nothing missing and nothing extra, however long the work runs and however many agents do it. |
| Control surface | A contract of typed, linked, tiered requirements: structured enough for agents to reason about, and comprehensible enough for humans to mend, one bounded change at a time. |
| Division of responsibility | Humans own the contract. Agents own the implementation: they build and maintain the system in a way that satisfies the contract. |
| Trajectory | The factory darkens as checks climb the ladder (§4). Humans keep access to everything generated. |

## §2. The contract

| Term | Definition |
|---|---|
| Contract | The control surface of an agentic engineering system: human-mendable, agent-legible, machine-checkable and traceable from intent to running code and back. It consists of requirements, their graph, their obligations and the checks on them. |
| Requirement | The atom. One typed statement with a permanent ID that carries one obligation. Goals, capabilities, NFRs, definitions and screens are requirements as much as behaviours are, each of its own type. |
| Graph | The structure. Typed relations between requirements, and from requirements to the work that realizes and verifies them. |
| Obligation | The force. What governed work must satisfy to count as a faithful realization of its requirements. |
| Check | The enforcement. An evaluation of one obligation that detects a violation. |
| Tier | One area of concern, defined by the question it answers: why the software exists (intent), what it does for its users (product), which terms and rules it follows (domain), how it is structured (system), and how it is implemented (code). Every other tier derives from intent, directly or through another tier. |
| Governed work | Everything generated to satisfy the contract, such as design, code, tests and configuration. It is replaced when it fails to. |
| Consistency | No conflicts and no gaps, from intent to code. Requirements do not contradict each other, checks confirm that every obligation is met, and everything built traces to a requirement. One exception breaks it. |
| Drift | Loss of consistency, anywhere from intent to code: requirements that contradict each other, an obligation that the work does not meet, or work that no requirement asks for. One change in any tier can set all of them adrift, and the drift stays hidden until a check finds it. |
| Mend | A human change to the contract. |
| Reconcile | Restore agreement after a change, in either direction. A human decides wherever agents disagree. |

## §3. Principles

| Principle | Statement |
|---|---|
| Explicit obligations | Each tier states explicit, checked obligations to the work it governs. |
| Live contract | One contract governs the whole system for its whole life. It stays current, and it outlives every conversation, session and agent as the memory the next agent inherits. |
| One language | The contract defines the words it is written in. Each definition is a requirement, and it binds every other requirement that uses its word, at every tier. |
| Contract as eval | The same requirements govern generation and verification. |
| Bounded human surface | A human governs any change through a bounded set of requirements. Everything else stays accessible. |
| Traceability by ID | Every requirement has a permanent ID and an explicit derivation, so all governed work traces to the intent it serves. |
| Scoped generation | Every agent task reads the part of the contract that governs it, computed from the graph. |
| Traces inform, decisions change | Records of past work inform proposals. A requirement takes effect, and the contract changes, only under a human decision. |
| False positives beat false negatives | Unconfirmed agreement is flagged. |
| Executable evidence decides | Where an obligation can be executed, its execution decides. Judgment independent of the author covers the rest, and a human settles what stays open. |
| Code presumed wrong | When the contract and the code disagree, the code is presumed wrong, and a human may still rule for the code. |
| Two-way reconciliation | A change enters at any tier or in the code, and reconciliation carries it both ways until contract and code agree. |
| Climb the ladder | Each obligation is checked on the most rigorous rung available, and checks move up the ladder as the practice matures. |

## §4. The ladder

codæ follows Design by Contract in making obligations explicit and in aiming at decidable checks. The ladder ranks the three ways a check can settle its obligation, most rigorous first.

| Rung | Settles by | Typical obligations |
|---|---|---|
| Decidable | Computation over the contract | Identity, form, references, coverage, traceability |
| Mechanical | Running code | Tests, type checks, conformance checks |
| Heuristic | Judgment independent of the author | Faithful refinement, preserved intent, omitted obligations |

A heuristic check moves to mechanical once running code can settle its obligation. A mechanical check moves to decidable once computation over the contract can. The decidable share of the contract grows as the practice matures.

The compiler is the precedent. People stopped reading its output once its contract was decidable. codæ makes the same move one level up: humans read the contract, agents realize it, and checks stand in for the compiler’s determinism.
