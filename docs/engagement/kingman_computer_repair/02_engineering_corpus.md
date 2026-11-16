# The Engineering Corpus
## A Source-Grounded Technical Knowledge Foundation for AI-Assisted Engineering

### Executive overview

The Engineering Corpus is a long-term engineering knowledge and capability initiative. Its purpose is to give AI engineering systems a dependable technical foundation they can draw on when planning, building, diagnosing, maintaining, and improving complex systems.

The ambition extends well beyond storing documents or answering questions. The intended corpus will span programming languages, software frameworks, databases, operating systems, cloud platforms, infrastructure, networking, security, hardware diagnostics, and AI engineering. It is being designed to help an engineering agent turn a high-level objective into informed technical work using authoritative references, validated internal knowledge, and the conventions and templates of the environment in which it is operating.

For example, an engineering agent should eventually be able to receive an objective such as:

> “Build a gaming server in Azure, deploy it on a virtual machine, and configure its networking using our approved YAML templates.”

To work responsibly, the agent needs more than general familiarity with cloud computing. It needs access to the relevant Azure documentation, operating-system and networking references, deployment procedures, the project's own templates, and any applicable internal decisions. It must be able to distinguish reliable evidence from assumptions, then use that evidence to plan and carry out work through an appropriately governed execution system.

The Engineering Corpus is being built to provide that technical foundation.

### Why it matters

General-purpose AI models can be useful engineering assistants, but their built-in knowledge has limitations. It may be incomplete, outdated, overly general, or insufficiently specific to the versions and conventions of a particular environment.

Engineering work often depends on exact details:

- Whether a command, API, configuration key, or software feature actually exists.
- Which version of a platform or framework is in use.
- What the authoritative documentation says.
- How a vendor's implementation differs from another vendor's equivalent feature.
- Which internal templates, standards, and procedures apply.
- Whether a proposed fix is supported by evidence or merely sounds plausible.
- Whether a previous solution was tested and validated in the relevant environment.

The corpus is intended to reduce unsupported assumptions by making technical evidence available at the time an engineering task is performed.

It does not replace source-code inspection, testing, vendor documentation, or technician judgment. It strengthens the information available to the people and AI systems performing that work.

### What the corpus is intended to contain

The long-term design is organized around broad engineering domains. Each domain can contain multiple technologies, projects, vendors, source types, and versions.

Potential coverage includes:

- **Programming and software development:** C, C++, Python, JavaScript, TypeScript, Lua, SQL, APIs, libraries, frameworks, and build systems.
- **Operating systems and systems engineering:** Linux, Windows, services, processes, storage, hardware interfaces, and system administration.
- **Infrastructure and cloud:** Azure, AWS, Google Cloud, virtual machines, networking, identity, storage, and deployment.
- **Containers and automation:** Docker, Kubernetes, CI/CD, infrastructure as code, YAML, shell scripting, and PowerShell.
- **Databases and data systems:** database engines, schemas, migrations, queries, backup, recovery, and performance.
- **Networking and security:** protocols, routing, firewalls, access control, secure configuration, and troubleshooting.
- **Hardware and diagnostics:** component specifications, compatibility, firmware, drivers, diagnostic procedures, and validated troubleshooting knowledge.
- **AI engineering:** model integration, retrieval-augmented generation, evaluation, embeddings, agent tooling, and system architecture.
- **Project-specific engineering:** source code, configuration, templates, architecture decisions, validated fixes, and operational runbooks.

This is intended coverage, not a claim that every domain has already been collected or validated. Each source and domain must be developed and evaluated independently.

### Knowledge is kept distinguishable

The corpus is designed to preserve where information came from and how much authority it carries. Three broad knowledge classes are central to the design:

**Official documentation**

Material published by the relevant vendor, standards body, language project, or software project. Examples include Microsoft Azure documentation, programming-language references, framework documentation, and official hardware or operating-system guidance.

**Community documentation**

Technical articles, tutorials, discussions, examples, and community-maintained references. These can provide valuable practical experience and edge cases, but they should not silently be treated as equivalent to official specifications.

**Internal engineering work**

Knowledge developed through actual projects: approved architecture decisions, local templates, validated fixes, test results, deployment procedures, troubleshooting records, and operational runbooks.

Internal information is not automatically correct simply because it was created in-house. Its project context and validation status need to remain visible.

This separation matters when sources disagree. An AI system should be able to identify whether a statement comes from an official specification, a community example, or a procedure validated in a particular local environment.

### How the knowledge becomes useful

The corpus is not intended to treat ingestion as proof of quality. Collecting files, extracting text, generating chunks, and creating embeddings are processing steps—not evidence that the system can answer engineering questions correctly.

The intended lifecycle is:

1. Identify and register a source.
2. Acquire a specific version and verify its integrity.
3. Preserve an unmodified source snapshot.
4. Normalize its content while retaining useful structure.
5. Divide it into meaningful retrieval units.
6. Generate searchable representations and indexes.
7. Retrieve evidence relevant to an engineering question.
8. Evaluate whether that evidence is accurate and sufficient.
9. Validate the processing and retrieval results.
10. Promote the source into an approved corpus only after it meets its acceptance criteria.

For example, a programming reference should retain function and class boundaries. A configuration guide should preserve key names and their surrounding explanations. A technical table should retain its headings and row relationships. A source-code corpus should preserve symbols and implementation context.

This structure helps an AI system retrieve the specific information it needs rather than relying on a loosely related passage.

### Evidence quality and knowing when not to answer

A critical design objective is the ability to recognize when available evidence does not support a conclusion.

A search engine can always return its closest matches, even when none actually answers the question. An engineering system that treats every search result as authoritative can produce confident but incorrect instructions.

The corpus therefore includes work on evidence sufficiency and abstention: distinguishing supported answers from cases where evidence is incomplete or irrelevant.

For a repair-related question, for example, a retrieved document might describe a common cause of a symptom without proving that the cause applies to the customer's computer. The system should identify what the reference supports, what remains uncertain, and what additional inspection or testing is needed.

This is especially important when recommendations could affect customer data, system stability, hardware, security, or business operations.

### An engineering foundation that can evaluate itself

The longer-term vision includes monitoring the corpus's own effectiveness and identifying opportunities to improve it.

The system is intended to measure areas such as:

- Whether relevant sources are being found.
- Whether retrieved passages actually support the question.
- Whether important technical structures are being lost during processing.
- Whether exact identifiers, commands, and configuration values are retrieved correctly.
- Whether source updates introduce regressions.
- Whether different retrieval methods produce better results.
- Whether new parsers, chunking strategies, or ranking methods improve measured performance.

It should be able to use failed evaluations to propose improvements to its processing and retrieval pipeline.

For example, if testing repeatedly shows that a parser separates a configuration key from the explanation that defines it, the system could identify that weakness and propose a revised parsing or chunking approach.

This is a controlled improvement process, not unrestricted self-modification. Experimental changes must be measured against an approved baseline, evaluated on appropriate test data, and reviewed before promotion. Human authority remains responsible for approving changes to the system.

### How it could support a computer repair business

The Engineering Corpus is a general engineering initiative, not a computer-repair-only product. However, its intended knowledge domains have direct relevance to repair and technical support.

With appropriate source coverage and validated workflows, it could help an AI-assisted repair system:

- Consult manufacturer and operating-system documentation while investigating a problem.
- Check driver, firmware, and software guidance against the relevant hardware and operating-system versions.
- Retrieve known troubleshooting procedures and distinguish them from unverified suggestions.
- Interpret technical logs, error codes, hardware identifiers, and configuration details.
- Reference prior repair records and validated shop procedures.
- Support technicians with explanations and evidence behind proposed diagnostic steps.
- Help prepare clear, source-grounded findings for a customer or technician.

The corpus would provide technical references and validated knowledge. It would not, by itself, scan a computer, prove that a physical component has failed, authorize a repair, or execute a fix. Those responsibilities belong to diagnostic tools, workflow systems, technicians, and the applicable approval process.

### Current implementation status

The current engineering work is an early, deliberately controlled pilot—not a completed universal engineering knowledge base.

The first pilot source is the official AzerothCore Wiki. The repository documents source acquisition and version pinning, provenance records, deterministic Markdown normalization, structural chunking, local embeddings, dense and lexical retrieval, hybrid ranking, and manually reviewed retrieval evaluations.

The pilot has also tested whether the system can reject questions that its source does not answer. Those tests identified weaknesses in areas such as technical table interpretation, command-signature evidence, and recognition of valid alternative evidence. The next calibration stage is intended to address those issues before the complete source is ingested and promoted.

Broader source coverage—including raw source code, additional official and community references, internal engineering material, cloud platforms, programming languages, and hardware diagnostics—remains planned work. The self-evaluation and controlled optimization architecture is also a development objective, not a claim that the corpus already autonomously improves itself.

The implementation is being developed incrementally so that each stage can be tested and its limitations understood before the next stage is added.

### Relationship to the broader AI systems

The Engineering Corpus is intended to serve as a reusable technical knowledge foundation for AI engineering agents and other systems.

It can provide technical evidence to a system that plans and coordinates work, but it has its own independent purpose: expanding engineering knowledge coverage, improving the quality of retrieval, and evaluating the effectiveness of its own knowledge pipeline.

It is therefore not simply a subcomponent whose only purpose is to support one orchestration platform. Multiple tools and systems may use the same validated technical knowledge while retaining their own responsibilities and development roadmaps.

### Business significance

The potential business value is not that an AI system replaces an experienced technician. It is that technicians and engineering agents can work with better-organized technical evidence, more consistent reference material, and clearer distinctions between verified information and assumptions.

Over time, a properly developed corpus could help a business:

- Reduce time spent locating technical references.
- Make troubleshooting more consistent across technicians.
- Preserve validated shop knowledge instead of repeatedly rediscovering it.
- Improve the quality and traceability of technical recommendations.
- Support a wider range of hardware, software, and infrastructure problems.
- Give AI-assisted tools a stronger technical foundation while keeping decisions and approvals under human control.

These are intended benefits that depend on completing the relevant source coverage, validation, and business-specific integration. They are not claims of measured savings or currently available production features.

### Summary

The Engineering Corpus is being developed as a broad, provenance-aware engineering knowledge foundation for AI-assisted technical work.

Its long-term purpose is to help engineering agents move from high-level objectives to technically informed work by providing access to authoritative documentation, community knowledge, and validated internal engineering experience. It is also intended to evaluate its own retrieval and processing quality and propose measurable improvements under human review.

The guiding distinction is simple:

**The corpus supplies technical knowledge and evidence. The systems using it remain responsible for planning, authorization, execution, testing, and accountability.**
