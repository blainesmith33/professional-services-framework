# Personal Engineering Intelligence System (PEIS)
## An Evidence-Driven, Self-Optimizing System for Governed Engineering Work

### Executive overview

The Personal Engineering Intelligence System (PEIS) is an engineering intelligence and orchestration environment designed to help a person manage complex technical work across projects, tools, systems, and technical domains.

PEIS is more than a repository of engineering knowledge or a conventional AI assistant. Its purpose is to connect an objective with the context and evidence needed to understand it, the decisions made along the way, the work proposed, the authority required to perform that work, and the results that follow.

PEIS is designed as an **evidence-driven, self-optimizing engineering intelligence system**. It uses recorded decisions, validation outcomes, execution results, corrections, and observed project state to improve how it organizes context, develops plans, coordinates capabilities, and approaches future work.

Self-optimization does not mean unrestricted self-modification or independent authority. AI models can assist with interpretation, reasoning, planning, and proposed improvements. Deterministic software checks defined contracts and constraints. Human authority remains responsible for objectives, priorities, policy, approvals, and consequential decisions. Changes to system behavior and capabilities must remain controlled and reviewable.

The intended result is a system that can become more effective through accumulated evidence and measured outcomes while preserving human control.

### The problem PEIS addresses

Complex engineering work often spans many conversations, repositories, machines, applications, and technical domains. Even when the necessary knowledge exists, execution becomes unreliable when context, decisions, and outcomes are fragmented.

Common problems include:

- Objectives becoming scattered or changing without a clear record.
- Decisions becoming separated from the evidence and reasoning behind them.
- Project state being distributed across conversations, repositories, tools, and computers.
- Plans no longer matching current project state or available capabilities.
- AI-generated instructions being treated as authoritative without adequate validation.
- Work being performed without a clear record of authorization or outcome.
- Failures and discoveries not being preserved in a form that improves later work.
- Repeated tasks being approached from scratch because previous results are not incorporated into future planning.

PEIS is designed to maintain continuity across this process. It aims to connect intention, evidence, planning, validation, authorization, action, and results in a traceable workflow—and use what is learned from that workflow to improve subsequent work.

### The PEIS intelligence and optimization cycle

The broader system is designed around a continuous engineering cycle:

1. **Objective:** A person defines the goal, desired outcome, or problem.
2. **Context and continuity:** Relevant project history, decisions, constraints, and current state are assembled.
3. **Grounding:** Applicable evidence is retrieved and bound to the planning context.
4. **Reasoning and planning:** AI assistance helps produce a structured proposal for accomplishing the objective.
5. **Deterministic validation:** Software checks the proposal against schemas, registered capabilities, policy, and other required constraints.
6. **Human authorization:** Required approvals are obtained before consequential actions.
7. **Bounded execution:** Permitted actions are carried out through registered capabilities and explicit configuration.
8. **Evaluation:** Results are compared with the intended outcome; failures, deviations, and unresolved issues are identified.
9. **Optimization:** Validated results, corrections, and human decisions become evidence that can improve later context selection, planning, and coordination.

This cycle is intended to make technical work more understandable, repeatable, and progressively more effective. It does not treat model output—or the system's own assessment—as authority to bypass validation or approval.

### Two related layers

**The broader intelligence environment**

The complete PEIS vision includes long-term engineering continuity, retrieval and grounding, multi-domain reasoning, planning, coordination of tools and AI systems, outcome evaluation, and the reuse of prior decisions and results. Its optimization function uses those accumulated results to improve future work.

**The governed operational core**

The operational core makes proposed work inspectable and bounded. It checks whether a plan is structurally valid, whether its actions map to registered capabilities, whether required evidence and policy are bound to the plan, whether approval is required, and what may execute under the applicable constraints.

The control plane is essential to the broader system, but it is not the entirety of PEIS. The intelligence environment supplies continuity, context, and improvement; the governed core ensures that proposed work remains within defined operational boundaries.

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

The purpose is not recordkeeping for its own sake. It is to preserve why a plan was considered valid, what authority it had, what was executed, and what resulted. Those records can also provide evidence for evaluating and improving later work.

### Human authority and controlled execution

PEIS treats validation, approval, and execution as separate events.

A plan can be valid without being authorized. Approval, when required, must be explicit and associated with the plan. Rejection is preserved as an authoritative outcome. Execution uses separately configured, registered capabilities.

A halt condition must stop forward execution and create a record of why the system stopped. Recovery requires a new evaluation context rather than silently continuing from an unsafe or ambiguous state.

This separation is important for engineering work because not every technically possible action is appropriate, permitted, or in the user's interest.

The human remains responsible for objectives, priorities, policy, legitimacy, approval, and final authority.

### Self-optimization through evidence—not uncontrolled self-modification

PEIS is intended to improve through recorded evidence and evaluated outcomes rather than unrestricted self-rewriting.

Potential feedback sources include:

- Validated plans and their actual results.
- Validation failures and recurring contract mismatches.
- Model corrections and adjudication outcomes.
- Human approvals, rejections, and revisions.
- Execution failures, recovery events, and verified corrections.
- Differences between expected and observed project outcomes.

These records can help PEIS identify recurring patterns, preserve effective approaches, improve context selection, recognize unsuitable plans, and make better-grounded proposals in later work.

Optimization must remain bounded. A model may recommend a change, but a recommendation does not itself alter authoritative policy, grant new permissions, register a new executable capability, or approve its own implementation. Changes that affect system behavior or operational authority require the appropriate validation and human review.

The feedback and optimization loop is a development objective with partial support in the current prototype. PEIS should therefore be described as an architecture designed for evidence-driven self-optimization—not as a completed autonomous system that independently rewrites and deploys its own improvements.

### Relationship to other knowledge and continuity systems

PEIS deliberately does not attempt to own every adjacent AI or knowledge function.

It does not own the complete ingestion and indexing infrastructure for technical corpora, embedding generation, vector databases, or raw conversation archival. Other systems can provide memory, continuity, or technical retrieval through explicit interfaces.

The Engineering Corpus, for example, has its own independent mission: building broad, provenance-aware engineering knowledge and evaluating the quality of its own retrieval and processing pipeline. PEIS may use relevant technical evidence from that corpus, but the corpus is not merely a PEIS subsystem.

The distinction is:

- **Engineering Corpus:** Develops and supplies technical knowledge and evidence.
- **PEIS:** Uses relevant context and evidence to structure, validate, coordinate, and evaluate engineering work—and uses recorded outcomes to improve future work.

This separation allows multiple systems to use the same knowledge foundation without collapsing their responsibilities or development roadmaps.

### Current implementation status

The current PEIS project is best described as an advanced architecture with a demonstrated functional-core prototype. A working vertical slice has been demonstrated from an engineering objective through planning, validation, registered execution, and deterministic artifact persistence.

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

The strongest verified integrated test checkpoint recorded for the project is **149 of 149 automated tests passing**. That figure describes a verified checkpoint, not a claim that every later design requirement is implemented or that the complete PEIS environment is production-ready.

The project identifies several areas where full runtime coverage remains incomplete, including the human-approval lifecycle, execution-configuration lifecycle, complete halt behavior, broader memory and retrieval integration, and the full feedback and optimization loop.

PEIS is therefore an advanced architecture with a demonstrated functional core—not a completed production platform.

### Development direction

Further development is intended to bring the implementation into closer alignment with the canonical architecture and make it dependable for ordinary engineering use.

Priorities include reconciling remaining contract differences, improving artifact-driven task selection, expanding the registered capability inventory, completing approval and execution-configuration behavior, strengthening halt and recovery behavior, integrating continuity and retrieval through explicit bindings, and developing a reliable feedback and optimization loop.

The system also needs a stable operator experience and validation across real projects, not only controlled test objectives.

### Potential business relevance

Although PEIS originated as a personal engineering intelligence system, its underlying approach has potential relevance to businesses that coordinate technical work.

A business-oriented implementation could help structure requests, maintain project context, create reviewable work plans, check proposed actions against approved procedures and capabilities, route decisions to the appropriate person, preserve approvals, and record execution outcomes. Over time, accumulated service history and verified outcomes could help improve consistency and decision support.

For a computer repair business, the same principles could support a workflow in which diagnostic findings become a structured proposed work plan. The plan could distinguish actions a tool may safely perform from tasks requiring a technician, customer consent, or owner authorization. The system could then record what was approved, what was performed, and whether the result was verified.

That repair-business workflow would require purpose-built diagnostic capabilities, customer and staff interfaces, business policies, and approval integration. It should not be represented as an existing PEIS feature merely because the broader architecture is designed to support governed workflows.

The potential business value is more consistent coordination, clearer responsibility, better traceability, less repeated investigative work, and a process that can improve from documented service outcomes rather than relying solely on individual memory.

### Summary

PEIS is an evidence-driven engineering intelligence system designed to turn objectives into structured, grounded, validated, and appropriately authorized work—and to improve how it performs that work by evaluating accumulated results.

It connects context, planning, deterministic checks, registered execution, persistent records, and outcome evaluation. AI models assist with reasoning and proposals, but they do not become the authority for whether an action is valid or permitted.

Its self-optimization is intended to be evidence-based, bounded, and reviewable. Its purpose is to make increasingly complex engineering work more understandable, traceable, governable, and effective while preserving human control.

**PEIS coordinates the work and improves from its results. It does not replace the human authority responsible for the work.**
