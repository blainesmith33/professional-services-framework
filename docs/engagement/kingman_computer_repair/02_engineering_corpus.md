# The Engineering Corpus
## A Broad, Provenance-Aware Knowledge Foundation for Engineering Agents

### Executive overview

The Engineering Corpus is a long-term engineering knowledge and capability initiative. Its purpose is to give AI engineering systems access to the technical knowledge needed to understand, plan, build, diagnose, maintain, and improve complex systems across a wide range of engineering domains.

It is not intended to be merely a document library, a vector database, or a question-answering tool. The broader objective is to build a technical foundation that can support engineering agents working across programming languages, software frameworks, operating systems, databases, networking, cloud infrastructure, security, hardware, and AI engineering.

A central part of the design is the separation of knowledge into three source classes:

1. **Official** — information published or maintained by the responsible vendor, standards body, or project.
2. **Community** — practical knowledge and experience contributed by independent developers, users, researchers, and technical communities.
3. **Local** — knowledge specific to the environment and projects in which the engineering agent is operating, including approved templates, configurations, code, procedures, decisions, and validated experience.

These classes serve different purposes. Official sources establish what a product or technology formally documents. Community sources often reveal practical techniques, edge cases, and real-world experience. Local sources explain how a particular environment is actually built, configured, operated, and maintained.

The Corpus is intended to make these sources usable together without erasing their origin, authority, version, context, or validation status.

### The intended engineering capability

The long-term goal is to empower an engineering agent to accept a high-level objective and use relevant technical knowledge to work toward it.

For example:

> “Build a gaming server in Azure, deploy it on a virtual machine, and configure its networking using our approved YAML templates.”

That objective crosses several technical domains. A capable agent would need to understand Azure, virtual machines, networking, the operating system, security, deployment, configuration management, and the application being hosted. It would also need to find and apply the organization's own templates and conventions.

The Corpus is intended to provide the knowledge foundation for that work:

- Official Azure and operating-system documentation can establish supported capabilities and requirements.
- Community material can provide practical implementation experience, troubleshooting patterns, and examples.
- Local sources can provide the actual YAML templates, network conventions, approved configurations, architecture decisions, and operating procedures for the target environment.

The agent must be able to identify which information applies, recognize conflicts or gaps, and distinguish documented facts from assumptions. The Corpus supplies technical knowledge and evidence; other systems and authorized people remain responsible for planning, approvals, execution, and accountability.

### The three source classes

#### 1. Official sources

Official sources are published or maintained by the organization responsible for a technology, product, standard, or project.

Examples include:

- Microsoft Azure and Windows documentation.
- Linux distribution and kernel documentation.
- Official programming-language specifications and references.
- Vendor documentation for CPUs, GPUs, motherboards, storage, and peripherals.
- Official driver, firmware, and compatibility information.
- Database, container, and orchestration documentation.
- Standards bodies and formal technical specifications.
- Official project documentation, source repositories, release notes, and API references.

Official sources are generally the primary reference for supported behavior, documented interfaces, compatibility requirements, and intended product operation.

“Official” does not mean universally applicable or automatically current. The Corpus must still identify the relevant product, version, release, platform, publication or revision date, and scope. An official document for the wrong version can be less useful than a correctly scoped source from another class.

#### 2. Community sources

Community sources are created or maintained by people and groups outside the official authority for the technology.

Examples include:

- Technical forums and discussion boards.
- Independent tutorials and technical articles.
- Community-maintained wikis and reference sites.
- GitHub issues, discussions, and example projects.
- Developer blogs and implementation notes.
- Repair and troubleshooting discussions.
- Benchmarks, experiments, and documented field experience.
- Community-developed tools, scripts, and compatibility findings.

Community knowledge is important because formal documentation cannot cover every environment, unusual failure, workaround, or practical implementation detail.

It can help answer questions such as:

- Has someone encountered this same failure?
- Is there a known workaround?
- Does a feature behave differently in practice than its documentation suggests?
- What additional diagnostic test helped isolate the cause?
- Are there known compatibility issues with a particular hardware or software combination?

Community information must remain identifiable as community information. A popular forum answer is not automatically a verified technical fact. The Corpus should preserve the author or originating community where available, date, version context, supporting evidence, and validation status. Community findings may be corroborated by official documentation, source code, repeatable tests, or local experience.

#### 3. Local sources

Local sources contain knowledge specific to the environment, organization, project, or system being worked on. In this context, “local” means environment-specific—not necessarily stored only on one computer.

Examples include:

- Approved architecture and design decisions.
- Organization- or project-specific configuration files.
- YAML, Terraform, deployment, and automation templates.
- Source code, scripts, build definitions, and infrastructure repositories.
- Network layouts, naming conventions, and environment inventories.
- Internal technical standards and operating procedures.
- Validated troubleshooting and repair records.
- Test results and known-good configurations.
- Deployment histories, incident reports, and maintenance records.
- Local hardware inventories and compatibility findings.
- Project-specific constraints, dependencies, and lessons learned.

Local knowledge is what allows an engineering agent to move beyond generic technical advice and work appropriately within a particular environment.

For example, official Azure documentation may explain how virtual networks work, and community sources may describe a useful deployment pattern. The Local source class can provide the actual network address plan, approved YAML template, naming convention, security requirements, and deployment procedure that the agent is expected to use.

Local sources are not automatically correct simply because they are internal or environment-specific. A configuration may be obsolete, a procedure may have been superseded, and an old repair note may contain an incorrect diagnosis. Local records therefore need context, ownership where known, timestamps, revision information, and validation status.

Access to Local sources must also respect confidentiality and permissions. Customer records, credentials, personal information, proprietary code, and other restricted material must not become generally retrievable merely because they exist in the environment. Source registration and retrieval must account for access boundaries and data sensitivity.

### Source class is not the same as authority or validation

The three source classes describe **where knowledge comes from**. They should not be confused with a universal ranking of correctness.

The Corpus must preserve additional information about each source, including:

- **Authority:** who is responsible for the information and what authority they have over the subject.
- **Applicability:** which product, version, platform, project, or environment the information applies to.
- **Freshness:** when it was published, updated, acquired, or last reviewed.
- **Validation:** whether the information has been independently checked, tested, or confirmed.
- **Provenance:** the original source, location, author or publisher, and acquisition history.
- **Scope and permissions:** who may access or use the information and for what purpose.

For example:

- An official driver page is authoritative for the vendor's published driver release, but it does not prove that installing that driver will resolve a particular computer's problem.
- A community post may describe a useful workaround, but it may apply only to one hardware revision or software version.
- A Local repair record may document a successful fix on a specific machine, but that result does not establish that the same fix is appropriate for every machine with a similar symptom.

The system should therefore avoid treating the source classes as a simplistic ranking such as “Official always wins” or “Local always wins.” The right evidence depends on the question.

A vendor specification may be decisive when determining a supported electrical or compatibility limit. A current Local configuration may be decisive when determining how a particular network is actually configured. A Community report may be useful for identifying a known failure pattern that is not yet described in formal documentation.

When sources disagree, the Corpus should retain the disagreement and its context rather than silently merging the claims. The engineering agent should be able to explain what each source says, why one source may be more applicable, and what remains unresolved.

### Broad engineering coverage

The intended Corpus is designed to expand across engineering domains rather than remain limited to one product or programming language.

Potential coverage includes:

- **Programming and software development:** C, C++, Python, JavaScript, TypeScript, Lua, SQL, APIs, libraries, frameworks, and build systems.
- **Operating systems and systems engineering:** Windows, Linux, services, processes, storage, hardware interfaces, system administration, and performance.
- **Infrastructure and cloud:** Azure, AWS, Google Cloud, virtual machines, networking, identity, storage, and deployment.
- **Containers and automation:** Docker, Kubernetes, CI/CD, infrastructure as code, YAML, shell scripting, and PowerShell.
- **Databases and data systems:** database engines, schemas, migrations, queries, backup, recovery, and performance.
- **Networking and security:** protocols, routing, firewalls, access control, secure configuration, and troubleshooting.
- **Hardware and diagnostics:** component specifications, compatibility, firmware, drivers, diagnostic procedures, and validated troubleshooting knowledge.
- **AI engineering:** model integration, retrieval-augmented generation, evaluation, embeddings, agent tooling, and system architecture.
- **Project-specific engineering:** source code, configuration, templates, architecture decisions, validated fixes, and operational runbooks.

Each domain can draw from all three source classes. The Corpus is not intended to maintain separate, disconnected knowledge silos for Official, Community, and Local information. It is intended to preserve their distinctions while making relevant evidence discoverable across them.

### How the Corpus turns sources into usable knowledge

Collecting information is only the beginning. A source must be acquired, understood, processed, and evaluated before it can be relied upon for engineering work.

The intended source lifecycle is:

1. **Discover and register** the source, including its source class and origin.
2. **Acquire** a specific version, release, commit, or dated snapshot where possible.
3. **Verify** integrity, completeness, licensing, and provenance.
4. **Preserve** an unmodified snapshot so later processing can be reproduced.
5. **Normalize** the source while retaining meaningful structure and relationships.
6. **Segment** it into retrieval units appropriate to its content type.
7. **Index** it for relevant search and retrieval methods.
8. **Retrieve** candidate evidence for a technical question.
9. **Evaluate** whether the evidence is relevant, applicable, and sufficient.
10. **Validate and promote** the source only after it meets its acceptance requirements.

Different material requires different processing. Programming references should preserve symbols and API relationships. Source code should retain class, function, and implementation boundaries. Configuration files should preserve keys and their surrounding context. Tables should retain headers and row relationships. Repair records should preserve the machine, symptoms, tests, findings, and confirmed outcome to which they relate.

The Corpus is designed to preserve the structure that gives technical information its meaning—not simply convert every file into undifferentiated text.

### Evidence quality and knowing when not to answer

Search systems can return their closest matches even when none of those results actually answers a question. An engineering agent must not treat a high search ranking as proof.

The Corpus therefore includes work on evidence sufficiency and abstention: determining whether retrieved information genuinely supports a conclusion, whether it is only partially relevant, or whether the available sources do not answer the question.

For a computer repair example, a community discussion might identify a possible cause of intermittent shutdowns. An official hardware document might define the component's operating limits. A Local repair record might show that a similar symptom was previously caused by a failing power supply.

Those sources can guide an investigation, but they do not prove that the customer's power supply is faulty. The system should distinguish a possible explanation from a confirmed finding and identify what additional inspection or testing is needed.

This distinction is important whenever recommendations could affect customer data, hardware, system stability, security, or business operations.

### A knowledge foundation that can evaluate and improve itself

The longer-term vision includes monitoring the Corpus's own effectiveness and identifying opportunities to improve it.

The system is intended to measure questions such as:

- Are relevant sources being discovered and incorporated?
- Are the correct sources being retrieved for a given question?
- Does the retrieved evidence actually support the answer?
- Are important structures or relationships being lost during processing?
- Are exact identifiers, commands, symbols, and configuration values retrieved correctly?
- Do source updates introduce retrieval regressions?
- Which parsers, chunking strategies, retrieval methods, or ranking approaches produce measurable improvements?
- Are there important gaps in domain or source coverage?

Failed evaluations should be useful engineering feedback. For example, if repeated tests show that a parser separates a configuration key from the explanation that defines it, the system could identify the weakness and propose a revised parsing or segmentation method.

This is a controlled improvement process, not unrestricted self-modification. Experimental changes must be evaluated against an approved baseline, tested with appropriate data, and reviewed before promotion. Human authority remains responsible for approving changes to the system.

### How it could support a computer repair business

The Engineering Corpus is a general engineering initiative, not a computer-repair-only product. Its intended source model and technical coverage nevertheless have direct applications to repair and technical support.

With appropriate source coverage and validated integrations, it could help an AI-assisted repair workflow:

- Consult official manufacturer and operating-system documentation.
- Find community-reported failure patterns and troubleshooting approaches.
- Reference local repair history, known-good configurations, and shop procedures.
- Check driver and firmware guidance against the relevant hardware and operating-system versions.
- Interpret logs, error codes, hardware identifiers, and configuration details.
- Help technicians distinguish confirmed facts from possible causes.
- Provide traceable technical references behind diagnostic recommendations.
- Preserve validated shop knowledge so it can be reused consistently.

The three source classes contribute different kinds of evidence. Official sources help establish documented specifications and supported procedures. Community sources broaden practical troubleshooting knowledge. Local sources capture the shop's own equipment, repair history, procedures, and validated experience.

The Corpus itself does not scan a computer, prove that a physical component has failed, authorize customer work, or execute a repair. Those responsibilities belong to diagnostic tools, workflow and approval systems, technicians, and the applicable business process.

### Current implementation status

The current engineering work is an early, deliberately controlled pilot—not a completed universal engineering knowledge base.

The first pilot source is the official AzerothCore Wiki. The repository documents source acquisition and version pinning, provenance records, deterministic Markdown normalization, structural chunking, local embeddings, dense and lexical retrieval, hybrid ranking, and manually reviewed retrieval evaluations.

The pilot has also tested whether the system can reject questions that its source does not answer. Those tests identified weaknesses in areas such as technical table interpretation, command-signature evidence, and recognition of valid alternative evidence. The next calibration stage is intended to address those issues before the complete source is ingested and promoted.

The broader three-class source architecture and cross-domain coverage are part of the intended design. The current pilot does not yet represent a complete Official, Community, and Local collection. Additional sources, domains, integrations, and controlled self-optimization capabilities remain development work. The self-evaluation vision should not be mistaken for a claim that the Corpus already autonomously improves itself.

The implementation is being developed incrementally so each stage can be tested and its limitations understood before the next stage is added.

### Relationship to the broader AI systems

The Engineering Corpus is intended to be a reusable technical knowledge and capability foundation for engineering agents and other systems.

It can provide evidence to systems that plan and coordinate work, but it has its own independent mission: expanding technical coverage, preserving source provenance, improving retrieval and evidence quality, and evaluating the effectiveness of its own knowledge pipeline.

It is not simply a subordinate document store for one orchestration platform. Multiple systems may use the same validated technical knowledge while retaining their own responsibilities, authority boundaries, and development roadmaps.

### Business significance

The potential business value is not that an AI system replaces an experienced technician. It is that technicians and engineering agents can work from a broader, better-organized technical knowledge base that combines formal documentation, practical community experience, and the business's own validated knowledge.

Over time, a properly developed Corpus could help a business:

- Reduce time spent locating relevant technical information.
- Make troubleshooting more consistent across technicians.
- Preserve local expertise, repair history, and validated procedures.
- Improve the traceability and quality of technical recommendations.
- Support a wider range of hardware, software, and infrastructure problems.
- Give AI-assisted tools access to knowledge specific to the business rather than generic guidance alone.
- Keep decisions and approvals under human control while improving the evidence available to support them.

These are intended benefits. Their realization depends on completing relevant source coverage, validation, access controls, and business-specific integration. They are not claims of measured savings or currently available production features.

### Summary

The Engineering Corpus is being developed as a broad, provenance-aware engineering knowledge foundation for AI-assisted technical work.

Its central source model brings together three distinct classes of knowledge:

- **Official** sources establish what vendors, standards bodies, and projects formally publish.
- **Community** sources contribute practical experience, examples, and independently developed technical knowledge.
- **Local** sources provide the configurations, templates, procedures, decisions, and validated experience of the environment being worked on.

The Corpus is intended to preserve the origin and context of each source, evaluate whether evidence is applicable and sufficient, and expand across engineering domains. Its longer-term direction includes measuring its own effectiveness and proposing evidence-based improvements under human review.

**The Corpus supplies technical knowledge and evidence. The systems and people using it remain responsible for planning, authorization, execution, testing, and accountability.**
