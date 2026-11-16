# How the Systems Work Together
## A Governed Architecture for AI-Assisted Technical Work

### Executive overview

The systems described in this briefing are separate projects with different responsibilities. They are designed to complement one another, not duplicate one another or collapse into a single AI model.

Together, they represent an approach to AI-assisted engineering in which technical knowledge, planning, diagnosis, authorization, execution, and verification remain distinct and traceable.

The principal components are:

- **RAG and LoRA:** Techniques that can improve how AI systems access technical information and perform specialized tasks.
- **Engineering Corpus:** A broad, provenance-aware engineering knowledge foundation intended to supply source-grounded technical evidence.
- **Personal Engineering Intelligence System (PEIS):** An orchestration and intelligence environment intended to turn objectives into structured, validated, governed work.
- **Deterministic AI Operations Platform (DAIOP):** An operational governance platform intended to control how AI-proposed technical operations are validated, authorized, executed, and recorded.
- **AI Computer Diagnostician:** A proposed application capability that can use these foundations for computer diagnostics and controlled remediation.

These systems have independent missions and development roadmaps. Their combined architecture is a direction for integration, not a claim that every connection or workflow is already implemented.

### The responsibilities are different

**RAG and LoRA — information access and model adaptation**

Retrieval-augmented generation (RAG) allows an AI system to retrieve relevant external information at the time of a request and use it as supporting context. It can help ground an answer in current documentation, validated repair procedures, or project-specific information.

Low-rank adaptation (LoRA) is a parameter-efficient fine-tuning technique that can adapt a model's response behavior, terminology, task patterns, or output style. It does not replace current technical references and should not be treated as a live source of changing facts.

RAG and LoRA solve different problems: RAG supplies relevant information; LoRA can influence how a model performs a task.

**Engineering Corpus — technical knowledge and evidence**

The Engineering Corpus is intended to build broad technical coverage across programming, software engineering, infrastructure, cloud platforms, databases, operating systems, networking, security, hardware diagnostics, and AI engineering.

It preserves source provenance and authority, processes technical material into searchable structures, evaluates retrieval quality, and is intended to propose evidence-based improvements to its own knowledge pipeline under human review.

Its independent mission is to expand and improve the technical knowledge foundation. It is not simply a document folder or a subordinate PEIS database.

**PEIS — intelligence, planning, and coordination**

PEIS is intended to take a human objective and help convert it into structured work. It brings together relevant context, evidence, reasoning, planning, deterministic validation, required authorization, bounded execution support, and outcome records.

It coordinates work across capabilities and systems. It does not own every adjacent knowledge, memory, or execution platform.

**DAIOP — governed technical operations**

DAIOP is designed to place deterministic controls around probabilistic AI analysis. It governs the operational path from evidence and a structured action plan through capability resolution, policy evaluation, required human approval, controlled execution, and audit records.

Its purpose extends beyond computer repair. Diagnostics and remediation are its first application area, while the platform is intended to support a broader range of consequential technical operations.

**AI Computer Diagnostician — an application capability**

The diagnostician is the proposed computer-repair application that uses evidence collection and AI analysis to identify system conditions, explain likely causes, recommend next steps, and prepare a diagnostic report.

It can request governed remediation through DAIOP where the necessary diagnostic collectors, capabilities, policies, approvals, and execution controls exist.

### A conceptual architecture

The following is a conceptual integration model, not a diagram of a fully deployed, completed system.

- **Human objective or customer need** enters the workflow.
- **PEIS** coordinates context, planning, and the broader work sequence.
- **Engineering Corpus and other approved tools** supply technical evidence and operational context.
- **RAG-supported AI analysis** uses retrieved evidence; LoRA may adapt specialized model behavior.
- The application produces a **structured recommendation**.
- **DAIOP** resolves requested operations against registered capabilities, applies policy, obtains required authorization, and governs controlled execution.
- **Results and verification evidence** are recorded and returned for human review.

PEIS and DAIOP have related but distinct responsibilities: PEIS coordinates engineering work, while DAIOP governs consequential operations. They may exchange structured plans, requests, approvals, and results through explicit interfaces; neither should be assumed to replace the other.

### Example: a computer arrives for repair

Consider a customer who brings in a computer that is running slowly, reporting intermittent errors, and occasionally crashing. The intended workflow illustrates how the separate capabilities could cooperate.

**1. Establish the repair objective**

The customer describes the symptoms and authorizes an agreed diagnostic scope. The shop creates a repair case and identifies the target computer.

PEIS could help structure the objective, preserve relevant case context, identify required steps, and coordinate the workflow. The customer-facing application would present the applicable consent and service terms.

**2. Collect diagnostic evidence**

The AI Computer Diagnostician connects through an authorized diagnostic session and collects available system information. Depending on support and permissions, evidence may include hardware inventory, driver status, operating-system logs, storage health indicators, memory results, temperatures, software failures, and network conditions.

The system records what was actually collected and which tests could not be performed.

**3. Retrieve technical evidence**

RAG can retrieve relevant technical material from the Engineering Corpus and other approved sources. Examples include manufacturer documentation, operating-system references, driver compatibility guidance, known diagnostic procedures, and validated internal repair records.

The corpus preserves source identity and authority so an official specification is not confused with a community suggestion or an unverified internal note.

**4. Analyze findings**

An AI model interprets diagnostic evidence in the context of retrieved technical references. If an appropriately adapted model is available, LoRA may help it follow a specialized diagnostic format or use consistent repair terminology. The model still needs current evidence; adaptation does not prove that a particular component is faulty.

The analysis produces structured findings, likely causes, alternatives, uncertainty, and recommended confirmation tests.

**5. Prepare a report and proposed work plan**

The diagnostician presents findings in a customer-readable report and a more detailed technician view. PEIS could coordinate the next steps and preserve the relationship between the original objective, evidence, decisions, and proposed work.

The report distinguishes confirmed findings from suspected causes and identifies which work requires a technician.

**6. Obtain required approvals**

The customer reviews and approves or declines the specific proposed work. The system separately checks business policy. If a repair exceeds technician authority—for example, a costly motherboard replacement—owner or management approval may also be required.

Where both customer and business authorization are required, neither substitutes for the other. A materially changed operation requires renewed authorization.

**7. Perform approved remediation**

For a software operation supported by a registered capability, DAIOP can evaluate the proposed operation, validate its parameters and target, apply policy, confirm required approvals, and execute only the authorized scope.

A physical repair remains technician work. AI may help document the procedure and subsequent tests, but it does not replace physical inspection or component replacement.

**8. Verify and record the result**

The system repeats relevant tests, compares new evidence with the original findings, and records whether the expected result was achieved.

The record should show what was recommended, what was authorized, who authorized it, what was performed, what verification occurred, and what remains unresolved.

PEIS can use the recorded outcome as project context for follow-up work. Validated findings may later become candidates for internal engineering knowledge, subject to review and appropriate provenance controls.

### What each participant and system contributes

| Component or role | Contribution |
|---|---|
| RAG | Retrieves relevant technical information at the time of analysis |
| LoRA | Can adapt model behavior or specialized output patterns |
| Engineering Corpus | Supplies source-grounded technical knowledge and preserves provenance |
| PEIS | Coordinates the objective, context, planning, workflow, and outcome continuity |
| AI Computer Diagnostician | Collects and interprets computer evidence and prepares findings |
| DAIOP | Governs capabilities, policy, authorization, execution, and operational records |
| Technician | Provides professional judgment, physical inspection, and hands-on repair |
| Customer | Consents to work on their computer and approves defined proposed work |
| Owner or management | Authorizes work that business policy reserves to that role |

### Evidence, authority, and execution remain separate

A central design principle is that one stage must not silently acquire the authority of another.

- Retrieved information is not automatically correct or sufficient.
- An AI conclusion is not proof of a hardware failure.
- A proposed plan is not an approved plan.
- A technically valid operation is not automatically permitted.
- Customer consent does not replace business authorization.
- Business authorization does not replace customer consent.
- A command reporting success does not prove that the original problem was resolved.

Each transition requires its own evidence, validation, and authority where applicable.

### How the systems can improve over time

The systems are intended to preserve useful results without allowing unreviewed self-modification.

The Engineering Corpus can use retrieval evaluations to identify weaknesses in source processing, chunking, ranking, and evidence-sufficiency decisions. It can propose changes and measure them against an approved baseline before human review and promotion.

PEIS can use recorded plans, decisions, failures, and outcomes to improve future planning and preserve continuity across projects.

DAIOP can retain governed run records, execution outcomes, and verification evidence to support audit, replay, and later validation as those capabilities mature.

Validated repair outcomes may contribute to internal knowledge, but they should not automatically become authoritative procedures. They require review, context, and a clear record of what was tested.

### Current maturity and integration boundaries

The projects are at different stages of development.

- **Engineering Corpus:** An active pilot with a single official documentation source, normalization, structural chunking, local embeddings, hybrid retrieval, and evidence-sufficiency evaluation. Broad domain coverage and the full self-optimization roadmap remain future work.
- **PEIS:** An advanced architecture with a demonstrated functional-core prototype for planning, validation, registered execution, and artifact persistence. Complete approval, execution-configuration, continuity integration, and learning workflows remain incomplete.
- **DAIOP:** An active research and development platform with an early diagnostic vertical slice, capability-registry foundations, policy and approval contracts, and partial execution and audit infrastructure. It is not production-ready.
- **AI Computer Diagnostician:** A proposed repair-business application workflow. A complete customer application, technician portal, owner approval interface, comprehensive diagnostic collectors, and safe automated remediation suite are not established as completed products.
- **RAG and LoRA:** Established techniques that can be used within AI applications. Their usefulness depends on source quality, model selection, task design, evaluation, and operational controls.

The combined workflow described here is an architectural direction and business opportunity. It should not be presented as a fully integrated product currently ready for deployment.

### Potential business value

For a computer repair business, the potential value is the combination of better technical information, more consistent diagnostic reasoning, clearer work plans, defined approval responsibilities, and traceable results.

When the necessary components are implemented and validated, the approach could help make reports more consistent, give technicians faster access to references, preserve shop knowledge, distinguish suspected causes from confirmed faults, route work to the correct person, reduce unauthorized changes, maintain approval and execution records, and support improvement based on reviewed repair outcomes.

These are intended benefits, not measured performance claims. Real results would depend on integration, diagnostic coverage, source quality, policy design, validation, and shop adoption.

### Summary

The systems form a complementary architecture:

- RAG and LoRA improve information access and specialized model behavior.
- The Engineering Corpus builds and evaluates the technical knowledge foundation.
- PEIS coordinates objectives, context, planning, validation, and continuity.
- The AI Computer Diagnostician applies those capabilities to computer-repair diagnostics.
- DAIOP governs consequential operations and controlled remediation.
- Technicians, customers, and business owners retain their distinct responsibilities and authority.

The objective is not to give an AI unrestricted control over a repair process. It is to use AI to improve analysis and coordination while keeping evidence, authorization, execution, and accountability explicit.

**Knowledge informs the work. Intelligence coordinates it. Governance controls consequential action. Humans retain authority.**
