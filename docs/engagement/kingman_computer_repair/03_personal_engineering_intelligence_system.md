# Personal Engineering Intelligence System (PEIS)
## Turning Engineering Objectives into Structured, Validated, Governed Work

### Executive overview

The Personal Engineering Intelligence System (PEIS) is an engineering intelligence and orchestration environment designed to help a person manage complex technical work across projects, tools, systems, and AI capabilities.

Its purpose is to preserve the connection between what a person wants to accomplish, what is known about the task, what decisions are made, what actions are permitted, and what actually happens.

PEIS is intended to take an objective—whether a small troubleshooting task or a large, multi-stage engineering project—and help turn it into structured work that can be examined, planned, validated, authorized, executed through defined capabilities, and evaluated afterward.

It is not intended to be an AI agent that independently decides what should happen and then acts without oversight. AI models can assist with interpretation, reasoning, planning, and proposed corrections. Deterministic software checks whether proposed work satisfies defined contracts and constraints. Human authority remains responsible for objectives, policy, approval, and consequential decisions.

### The problem PEIS addresses

Complex engineering work often spans many conversations, repositories, machines, applications, and technical domains. Even when the necessary knowledge exists, execution can become unreliable when context and decisions are fragmented.

Common problems include:

- Objectives becoming scattered or changing without a clear record.
- Decisions becoming separated from the evidence and reasoning behind them.
- Project state being distributed across conversations, repositories, tools, and computers.
- Plans no longer matching current project state or available capabilities.
- AI-generated instructions being treated as authoritative without adequate validation.
- Work being performed without a clear record of authorization or outcome.
- Failures and discoveries not being preserved in a form that improves later work.

PEIS is designed to maintain continuity across that process. It aims to connect intention, evidence, planning, validation, authorization, action, and results in a traceable workflow.

### The PEIS intelligence cycle

The broader system is designed around a continuous engineering cycle:

1. **Objective:** A person defines the goal or problem.
2. **Context and continuity:** Relevant project history, decisions, constraints, and current state are assembled.
3. **Grounding:** Applicable evidence is retrieved and bound to the planning context.
4. **Reasoning and planning:** AI assistance helps produce a structured proposal for accomplishing the objective.
5. **Deterministic validation:** Software checks the proposal against schemas, registered capabilities, policy, and other required constraints.
6. **Human authorization:** Required approvals are obtained before consequential actions.
7. **Bounded execution:** Permitted actions are carried out through registered capabilities and explicit configuration.
8. **Evaluation and learning:** Results, failures, corrections, and decisions are recorded for future use.

The cycle is intended to make technical work more understandable and repeatable without treating model output as authority.

### PEIS has two related layers

**The broader intelligence environment**

The complete PEIS vision includes long-term engineering continuity, retrieval and grounding, multi-domain reasoning, planning, coordination of tools and AI systems, outcome evaluation, and the reuse of prior decisions and results.

**The governed operational core**

The operational core is the control plane that makes proposed work inspectable and bounded. It checks whether a plan is structurally valid, whether its actions map to registered capabilities, whether required evidence and policy are bound to the plan, whether approval is required, and what may execute under the applicable constraints.

The control plane is essential to the broader system, but it is not the entirety of PEIS.

### How PEIS handles AI-generated plans

PEIS separates ordinary conversation from authoritative planning.

Conversation can be used for exploration, explanation, and advice. It is advisory and cannot authorize execution.

Planning is a distinct mode in which a model may produce a structured proposal. That proposal is not automatically accepted. It must pass deterministic checks before it can become an admissible plan.

The intended bounded flow is:

1. A model produces a non-authoritative draft.
2. The draft is checked against schemas, policies, evidence, and the registered capability inventory.
3. A bounded repair or adjudication step may be used when appropriate.
4. The result is validated again.
5. Material ambiguity is escalated to the human.
6. If a valid result cannot be produced, the process stops rather than inventing a path forward.

Canonical planning outcomes include VALID, REPAIRED_VALID, ESCALATE_USER, and HARD_FAIL.

A model cannot validate its own output, invent executable capabilities, approve a plan, or create authority by repeatedly reconsidering an invalid proposal.

### Execution is constrained by registered capabilities

PEIS is not designed to execute arbitrary commands merely because a model generated them.

A plan may invoke only capabilities represented in a registered capability inventory and permitted by current policy. This provides a defined boundary between a proposed action and an action the system is actually able to perform.

The prototype has demonstrated a narrow capability surface, including test execution and repository or runtime review tasks. These capabilities demonstrate the execution pattern; they do not represent the full range of capabilities intended for the completed system.

The goal is to expand the capability inventory deliberately, with each capability having a defined contract and appropriate constraints.

### Persistent records and traceability

PEIS is designed to preserve authoritative state as structured records rather than leaving critical decisions only in conversation transcripts.

The documented artifact chain includes:

- **Planning session snapshot:** Captures the relevant evidence, policies, capabilities, versions, and context used to create a plan.
- **Plan record:** Represents an admissible, validated plan.
- **Approval record:** Records explicit human approval or rejection when policy requires it.
- **Execution configuration record:** Binds execution to an explicit configuration.
- **Execution result record:** Preserves overall and per-step outcomes.
- **Stop artifact:** Records a terminal halt condition and prevents silent continuation.

Artifact identity is tied to canonicalized content and relevant authoritative bindings. This helps make decisions inspectable and exposes situations where the evidence, policy, capabilities, or other planning context have changed.

The purpose is not recordkeeping for its own sake. It is to preserve why a plan was considered valid, what authority it had, what was executed, and what resulted.

### Human authority and controlled execution

PEIS treats validation, approval, and execution as separate events.

A plan can be valid without being authorized. Approval, when required, must be explicit and associated with the plan. Rejection is preserved as an authoritative outcome. Execution uses separately configured, registered capabilities.

A halt condition must stop forward execution and create a record of why the system stopped. Recovery requires a new evaluation context rather than silently continuing from an unsafe or ambiguous state.

This separation is important for engineering work because not every technically possible action is appropriate, permitted, or in the user's interest.

The human remains responsible for objectives, priorities, policy, legitimacy, approval, and final authority.

### Learning from results without uncontrolled self-modification

PEIS is intended to improve through recorded evidence rather than unrestricted self-rewriting.

Potential feedback sources include validated plans, validation failures, model corrections, human decisions, execution results, and observed project outcomes.

These records can provide grounded inputs to later planning. Over time, this should help the system preserve useful decisions, recognize recurring problems, and improve how it proposes and coordinates work.

The feedback loop is a development objective with partial support in the current prototype. It should not be confused with a fully implemented autonomous learning system.

### Relationship to other knowledge and continuity systems

PEIS deliberately does not attempt to own every adjacent AI or knowledge function.

It does not own the complete ingestion and indexing infrastructure for technical corpora, embedding generation, vector databases, or raw conversation archival. Other systems can provide memory, continuity, or technical retrieval through explicit interfaces.

The Engineering Corpus, for example, has its own independent mission: building broad, provenance-aware engineering knowledge and evaluating the quality of its own retrieval and processing pipeline. PEIS may use relevant technical evidence from that corpus, but the corpus is not merely a PEIS subsystem.

The distinction is:

- **Engineering Corpus:** Develops and supplies technical knowledge and evidence.
- **PEIS:** Uses relevant context and evidence to structure, validate, coordinate, and evaluate engineering work.

This separation allows multiple systems to use the same knowledge foundation without collapsing their responsibilities or development roadmaps.

### Current implementation status

The current PEIS repository describes the project as an advanced architecture with a functional-core prototype. A working vertical slice has been demonstrated from an engineering objective through planning, validation, registered execution, and deterministic artifact persistence.

Documented working components include:

- Planning-session snapshot construction.
- Local-model draft generation through an Ollama adapter.
- Schema and contract validation.
- Bounded escalation, repair, and adjudication.
- Deterministic plan, failure, correction, and result artifacts.
- Persistent planning and execution artifact stores.
- A registered capability framework and plan-driven executor.
- A command-line execution surface.
- A FastAPI-compatible runtime gateway.

The strongest verified integrated test checkpoint recorded in the repository is 149 of 149 automated tests passing. That figure describes a verified checkpoint, not a claim that every later design requirement is implemented or that the complete PEIS environment is production-ready.

The repository identifies several areas where full runtime coverage remains incomplete, including the human-approval lifecycle, execution-configuration lifecycle, complete halt behavior, broader memory and retrieval integration, and the full feedback and learning loop.

PEIS is therefore best described as an advanced architecture with a demonstrated functional core—not a completed production platform.

### Development direction

The next development stages focus on bringing the implementation into closer alignment with the canonical architecture and making it dependable for ordinary engineering use.

Priorities include reconciling remaining contract differences, improving artifact-driven task selection, expanding the registered capability inventory, completing approval and execution-configuration behavior, strengthening halt and recovery behavior, integrating continuity and retrieval through explicit bindings, and turning stored outcomes into a reliable feedback loop.

The system also needs a stable operator experience and validation across real projects, not only controlled test objectives.

### Potential business relevance

Although PEIS originated as a personal engineering intelligence system, its underlying approach has potential relevance to businesses that coordinate technical work.

A business-oriented implementation could help structure requests, maintain project context, create reviewable work plans, check proposed actions against approved procedures and capabilities, route decisions to the appropriate person, preserve approvals, and record execution outcomes.

For a computer repair business, the same principles could support a workflow in which diagnostic findings become a structured proposed work plan. The plan could distinguish actions a tool may safely perform from tasks requiring a technician, customer consent, or owner authorization. The system could then record what was approved, what was performed, and whether the result was verified.

That repair-business workflow would require purpose-built diagnostic capabilities, customer and staff interfaces, business policies, and approval integration. It should not be represented as an existing PEIS feature merely because the broader architecture is designed to support governed workflows.

The business value is the potential for more consistent coordination, clearer responsibility, better traceability, and fewer undocumented transitions between recommendation and action.

### Summary

PEIS is designed to turn engineering objectives into structured, evidence-grounded, validated, and appropriately authorized work.

It connects context, planning, deterministic checks, registered execution, persistent records, and outcome evaluation. AI models assist with reasoning and proposals, but they do not become the authority for whether an action is valid or permitted.

Its central purpose is to make increasingly complex engineering work more understandable, traceable, governable, and executable while preserving human control.

**PEIS coordinates the work. It does not replace the human authority responsible for the work.**
