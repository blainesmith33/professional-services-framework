# Capability Inventory v1

## Purpose

This document is the first structured inventory of candidate Capability nodes for the blAIne Professional Services Framework.

It identifies candidate Capabilities, organizes them by taxonomy category, assigns provisional maturity levels, and marks public/private status.

This is an inventory, not a final authority on maturity or service readiness. It does not define Services, pricing, client-facing marketing copy, templates, or full individual Capability definitions.

## Relationship to Capability Framework

This document consumes the Capability Framework.

The Capability Framework defines what a Capability is, how Capabilities are represented, governed, validated, related to other framework concepts, and how they mature into professional services.

This inventory lists candidate Capability nodes that may later be defined, validated, governed, related to Services, and represented publicly where appropriate.

## Relationship to Capability Taxonomy

This document consumes the Capability Taxonomy.

The Capability Taxonomy defines the high-level categories used to organize candidate Capabilities. This inventory uses those categories for initial grouping while recognizing that a Capability may belong to more than one category.

Categories clarify relationships and support navigation. They do not define Services.

## Relationship to Capability Maturity Model

This document consumes the Capability Maturity Model.

Provisional maturity levels use the M0-M7 maturity scale:

- M0 — Concept.
- M1 — Explored.
- M2 — Practiced.
- M3 — Structured.
- M4 — Validated.
- M5 — Service-Ready.
- M6 — Public Reference Capability.
- M7 — Flagship Capability.

Maturity assignments in this inventory are conservative and provisional. Most Capabilities are marked M2-M4. A Capability is marked M5 only when it appears clearly structured, repeatable, evidence-supported, and service-relevant. No Capability is marked M7 in this initial inventory.

## Inventory Rules

This inventory follows these rules:

- It identifies candidate Capabilities only.
- It does not define individual Capabilities in full.
- It does not define Services.
- It does not define pricing.
- It does not create templates.
- It does not create client-facing marketing copy.
- Public status is provisional.
- Maturity is provisional and subject to governance review.
- Candidate Capabilities may be split, merged, renamed, deprecated, or reclassified later.
- Duplicate or overlapping Capabilities should be reviewed before formal activation.

Public Status values are:

- Private.
- Public Candidate.
- Public Reference Candidate.
- Public-Ready Later.

## Initial Capability Inventory

| Capability Name | Primary Category | Secondary Categories | Short Description | Provisional Maturity | Public Status | Potential Service Relevance | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Systems Architecture | Systems Architecture | Strategy; Knowledge Architecture | Designing coherent system structures, relationships, boundaries, and evolution paths. | M4 | Public Reference Candidate | High | Strong foundation capability; should be formally defined before service packaging. |
| Ecosystem Architecture | Systems Architecture | Representation & Navigation; Knowledge Architecture | Designing connected ecosystems across platforms, artifacts, audiences, and authority layers. | M4 | Public Reference Candidate | High | Closely tied to public/private representation architecture. |
| Operating Model Design | Systems Architecture | Workflow Analysis; Strategy | Structuring how people, processes, tools, decisions, and artifacts operate together. | M3 | Public-Ready Later | Medium | Needs clearer boundaries from workflow and strategy capabilities. |
| Modular System Design | Systems Architecture | Implementation; Tooling & Automation | Designing systems as composable components with clear boundaries and interfaces. | M3 | Public-Ready Later | Medium | Useful across architecture, documentation, and tooling contexts. |
| Dependency Mapping | Systems Architecture | Diagnostics; Workflow Analysis | Identifying relationships, dependencies, constraints, and downstream effects. | M3 | Public Candidate | Medium | Likely supports diagnostic and architecture services. |
| Boundary Definition | Systems Architecture | Governance; Diagnostics | Clarifying what belongs inside or outside a system, service, process, or artifact. | M3 | Public Candidate | Medium | Important governance and service-definition support capability. |
| Knowledge Architecture | Knowledge Architecture | Systems Architecture; Documentation | Structuring knowledge so it can be governed, navigated, reused, and represented. | M5 | Public Reference Candidate | High | Strong service-relevant candidate; central to framework direction. |
| Knowledge Graph Design | Knowledge Architecture | Representation & Navigation; AI Systems | Designing conceptual node and relationship structures for reusable knowledge. | M4 | Public Reference Candidate | High | Strong architecture capability; not an implementation claim. |
| Information Architecture | Knowledge Architecture | Documentation; Human-Centered Design | Organizing information for clarity, navigation, findability, and use. | M4 | Public Reference Candidate | High | Publicly understandable and service-relevant. |
| Taxonomy Design | Knowledge Architecture | Governance; Representation & Navigation | Creating durable categories that organize knowledge without artificial silos. | M4 | Public Reference Candidate | High | Supported by current taxonomy work. |
| Multi-Perspective Navigation | Representation & Navigation | Knowledge Architecture; Human-Centered Design | Designing multiple valid paths through the same underlying knowledge. | M4 | Public Reference Candidate | High | Distinctive ecosystem capability. |
| Public Knowledge Repository Design | Knowledge Architecture | Documentation; Representation & Navigation | Structuring public documentation repositories for transparency and client decision support. | M4 | Public Reference Candidate | High | Directly related to public GitHub architecture. |
| Authority Modeling | Knowledge Architecture | Governance; Systems Architecture | Defining which artifacts or sources control truth, transformation, and representation. | M4 | Public Reference Candidate | High | Core cross-framework capability. |
| AI Workflow Design | AI Systems | Workflow Analysis; Tooling & Automation | Designing AI-assisted workflows with clear human roles, inputs, outputs, and controls. | M4 | Public Reference Candidate | High | Strong service candidate after service boundaries are defined. |
| AI Assistant Architecture | AI Systems | Knowledge Architecture; Human-Centered Design | Designing assistant behavior, knowledge access, interaction boundaries, and user experience. | M3 | Public-Ready Later | Medium | Needs more formal examples and boundaries. |
| AI Knowledge System Design | AI Systems | Knowledge Architecture; Governance | Designing AI-usable knowledge structures grounded in governed documentation. | M4 | Public Reference Candidate | High | Strong connection to knowledge graph and governance docs. |
| Prompt System Design | AI Systems | Documentation; Tooling & Automation | Structuring reusable prompts, instructions, context, and interaction patterns. | M3 | Public Candidate | Medium | Should avoid implying implementation or model-specific tooling. |
| Human-in-the-Loop AI Design | AI Systems | Governance; Human-Centered Design | Designing AI workflows with human judgment, review, escalation, and accountability. | M3 | Public Candidate | Medium | Needs clearer evidence and examples before service readiness. |
| AI Use-Case Assessment | AI Systems | Diagnostics; Strategy | Evaluating whether an AI use case is useful, feasible, bounded, and governable. | M4 | Public Reference Candidate | High | Strong diagnostic/service candidate. |
| Local AI Strategy | AI Systems | Strategy; Governance | Planning AI use with attention to privacy, control, infrastructure, and fit. | M2 | Private | Medium | Needs more validation and service boundary work. |
| AI Workstation Architecture | AI Systems | Systems Architecture; Tooling & Automation | Designing the structure of a local AI workstation or private AI node, including hardware role, software stack, knowledge context, access model, and support boundaries. | M2 | Private | High | Strong commercial possibility; needs clearer build process, support boundaries, hardware risk rules, and deployment methodology. |
| Local AI Hardware Planning | Systems Architecture | AI Systems; Tooling & Automation | Planning hardware components for local AI use based on workload, budget, privacy needs, expansion path, and operational constraints. | M2 | Private | High | Needs validated hardware selection methodology, component boundary rules, warranty assumptions, and client responsibility boundaries. |
| Private AI Node Deployment | Implementation | AI Systems; Tooling & Automation | Deploying a private AI node or workstation as a configured system for client-controlled local use. | M1 | Private | High | Potential future service capability; requires strict scope, support, shipping, warranty, security, and handoff governance before public use. |
| On-Prem AI System Setup | Implementation | AI Systems; Governance | Setting up local or client-controlled AI systems with attention to security, handoff, documentation, and operating boundaries. | M1 | Private | High | Needs clearer distinction from hardware build, software configuration, client IT responsibilities, and ongoing support. |
| Local Model Runtime Configuration | Tooling & Automation | AI Systems; Implementation | Configuring local model runtimes, interfaces, and basic operating patterns for private AI use. | M2 | Public-Ready Later | Medium | Supported by local experimentation; should avoid overclaiming production readiness until methodology and support boundaries mature. |
| Remote Administration Planning | Systems Architecture | Governance; Tooling & Automation | Planning how remote support, access, permissions, maintenance, and client control work after a deployed system is delivered. | M1 | Private | High | Critical risk and support capability; must define consent, access, auditability, revocation, client IT responsibility, and security boundaries. |
| AI Infrastructure Documentation | Documentation | AI Systems; Implementation | Documenting the configuration, operating assumptions, maintenance expectations, and handoff details for a local AI system. | M3 | Public Candidate | High | Strongly service-relevant; likely supports hardware-backed AI workstation offerings and handoff quality. |
| Hardware Handoff Documentation | Documentation | Implementation; Communication | Creating client-facing documentation that explains what was built, how it should be operated, what is included, and what remains the client’s responsibility. | M3 | Public Candidate | High | Important for reducing support ambiguity, client confusion, and post-delivery risk. |
| Private Knowledge System Deployment | Implementation | Knowledge Architecture; AI Systems | Deploying a private knowledge structure onto a local or client-controlled AI system so the system has usable, governed context. | M2 | Private | High | Bridges Knowledge Architecture and local AI deployment; needs governance, privacy, and repeatability work before service packaging. |
| AI Node Support Boundary Design | Governance | AI Systems; Implementation | Defining what support, maintenance, access, responsibility, warranty assumptions, and escalation boundaries apply to a private AI node. | M1 | Private | High | Required before any hardware-backed AI node service can safely become public-facing. |
| AI Governance Design | Governance | AI Systems; Human-Centered Design | Defining rules, boundaries, oversight, and review practices for AI-enabled work. | M3 | Public Candidate | Medium | Needs maturation before public reference positioning. |
| Documentation Governance | Governance | Documentation; Knowledge Architecture | Defining how documentation evolves, stays consistent, and preserves authority. | M4 | Public Reference Candidate | High | Strongly evidenced by framework work. |
| Public Release Governance | Governance | Communication; Representation & Navigation | Defining how private materials are reviewed, selected, and released publicly. | M4 | Public Reference Candidate | High | Strong framework-supported capability. |
| Decision Traceability | Governance | Documentation; Strategy | Preserving why decisions were made and what evidence, constraints, or authority supported them. | M3 | Public Candidate | Medium | Potentially service-relevant in diagnostics and governance work. |
| Framework Governance | Governance | Knowledge Architecture; Systems Architecture | Defining rules for how a structured framework evolves over time. | M4 | Public Reference Candidate | High | Core professional-services framework capability. |
| Privacy Boundary Design | Governance | Human-Centered Design; Representation & Navigation | Defining boundaries between private, client-sensitive, internal, and public information. | M4 | Public Reference Candidate | High | Important for public/private ecosystem design. |
| Systems Diagnostics | Diagnostics | Systems Architecture; Strategy | Identifying structural problems, gaps, risks, and misalignments in a system. | M4 | Public Reference Candidate | High | Strong diagnostic service candidate. |
| Workflow Diagnostics | Diagnostics | Workflow Analysis; Implementation | Identifying friction, unclear handoffs, bottlenecks, and process breakdowns. | M4 | Public Reference Candidate | High | Strong candidate for structured engagement. |
| Documentation Audit | Diagnostics | Documentation; Governance | Reviewing documentation for clarity, consistency, authority, completeness, and usability. | M5 | Public Reference Candidate | High | Service-ready candidate based on repeatable pattern. |
| AI Workflow Audit | Diagnostics | AI Systems; Workflow Analysis | Reviewing AI-assisted workflows for clarity, control, risk, usefulness, and governance. | M3 | Public Candidate | Medium | Needs examples and engagement methodology. |
| Gap Analysis | Diagnostics | Strategy; Documentation | Identifying missing elements between current state and desired state. | M4 | Public Candidate | High | Broadly useful but should be bounded by context. |
| Ambiguity Detection | Diagnostics | Documentation; Knowledge Architecture | Identifying unclear terms, responsibilities, authority gaps, or conflicting interpretations. | M4 | Public Candidate | Medium | Strong support capability; may be embedded in audits. |
| Root-Cause Analysis | Diagnostics | Workflow Analysis; Strategy | Identifying underlying causes behind visible symptoms or recurring problems. | M3 | Public Candidate | Medium | Needs boundary from generic business consulting. |
| Workflow Mapping | Workflow Analysis | Documentation; Human-Centered Design | Mapping how work, information, decisions, and artifacts move through a process. | M4 | Public Reference Candidate | High | Strong engagement and deliverable relevance. |
| Process Simplification | Workflow Analysis | Strategy; Implementation | Reducing unnecessary complexity in workflows or operating processes. | M3 | Public Candidate | Medium | Needs clearer service boundaries and evidence. |
| Handoff Analysis | Workflow Analysis | Diagnostics; Communication | Examining transitions between people, tools, steps, or artifacts. | M3 | Public Candidate | Medium | Useful in workflow diagnostics. |
| Bottleneck Identification | Workflow Analysis | Diagnostics; Strategy | Identifying where work slows, blocks, loops, or accumulates unnecessary friction. | M3 | Public Candidate | Medium | Service-relevant as part of workflow review. |
| Repeatable Process Design | Workflow Analysis | Governance; Implementation | Designing processes that can be repeated, taught, reviewed, and improved. | M4 | Public Reference Candidate | High | Strongly aligned with service framework principles. |
| Operational Documentation | Documentation | Workflow Analysis; Implementation | Creating documentation that supports consistent execution of operational work. | M4 | Public Candidate | High | Likely service-relevant with documentation offerings. |
| Technical Documentation | Documentation | Communication; Knowledge Architecture | Explaining technical systems, workflows, architecture, or decisions clearly and accurately. | M5 | Public Reference Candidate | High | Strong service-ready candidate. |
| Framework Documentation | Documentation | Knowledge Architecture; Governance | Creating structured documentation for governed frameworks and systems. | M5 | Public Reference Candidate | High | Strongly evidenced by current framework work. |
| README Architecture | Documentation | Knowledge Architecture; Communication | Designing README files as navigable entry points into repositories or frameworks. | M4 | Public Reference Candidate | Medium | Strong public repository relevance. |
| Service Documentation | Documentation | Communication; Strategy | Documenting service scope, boundaries, methodology, deliverables, and success criteria. | M3 | Public-Ready Later | High | Should mature after services are defined. |
| Executive Summary Writing | Communication | Documentation; Strategy | Condensing complex material into concise decision-ready summaries. | M4 | Public Candidate | Medium | Service relevance likely as deliverable support. |
| Complex Idea Translation | Communication | Education; Documentation | Translating complex technical or structural concepts for different audiences. | M4 | Public Reference Candidate | High | Strong cross-category support capability. |
| Positioning Architecture | Communication | Strategy; Representation & Navigation | Structuring how an offering, framework, or capability is explained to a target audience. | M3 | Public Candidate | Medium | Needs care to avoid becoming marketing-first. |
| Research Synthesis | Research | Strategy; Documentation | Combining sources, notes, and findings into coherent conclusions or decision support. | M4 | Public Candidate | High | Strong decision-support relevance. |
| Evidence Mapping | Research | Governance; Diagnostics | Mapping claims, sources, examples, and supporting evidence for traceability. | M4 | Public Candidate | Medium | Strong governance alignment. |
| Technology Scan | Research | Strategy; AI Systems | Reviewing technologies, tools, or trends for relevance, fit, and implications. | M3 | Public Candidate | Medium | Needs scoped methodology. |
| Strategic Roadmapping | Strategy | Systems Architecture; Implementation | Sequencing work, decisions, and milestones toward a desired future state. | M3 | Public Candidate | Medium | Needs boundary from broad strategy consulting. |
| Option Analysis | Strategy | Research; Communication | Comparing choices, constraints, tradeoffs, risks, and likely implications. | M4 | Public Candidate | High | Strong deliverable relevance. |
| Decision Support | Strategy | Research; Communication | Structuring information so a person or team can make a better decision. | M4 | Public Reference Candidate | High | Cross-cutting and service-relevant. |
| Client Education | Education | Communication; Documentation | Helping clients understand concepts, systems, methods, and decisions. | M3 | Public Candidate | Medium | Often embedded in engagements. |
| Knowledge Transfer | Education | Documentation; Implementation | Helping knowledge move from consultant to client in reusable form. | M3 | Public Candidate | Medium | Needs deliverable examples. |
| Guided Walkthrough Design | Education | Human-Centered Design; Documentation | Designing step-by-step explanations or walkthroughs through systems or documents. | M3 | Public Candidate | Medium | Useful for onboarding and deliverables. |
| Onboarding Flow Design | Education | Human-Centered Design; Representation & Navigation | Designing flows that help users or clients understand where to start and what to do next. | M4 | Public Reference Candidate | High | Strong website/client journey relevance. |
| Learning Path Design | Education | Documentation; Human-Centered Design | Structuring progressive learning sequences around concepts, tools, or workflows. | M2 | Private | Medium | Needs practice and examples. |
| Tool Evaluation | Tooling & Automation | Research; Strategy | Evaluating tools for fit, constraints, usefulness, risks, and operational context. | M4 | Public Candidate | Medium | Strong but should be bounded by domain. |
| Automation Opportunity Assessment | Tooling & Automation | Diagnostics; Workflow Analysis | Identifying where automation may reduce friction or improve repeatability. | M3 | Public Candidate | Medium | Needs methodology and guardrails. |
| Lightweight Workflow Automation Design | Tooling & Automation | Workflow Analysis; Implementation | Designing small-scale automation approaches that support practical workflows. | M3 | Public-Ready Later | Medium | Avoid overclaiming implementation scope. |
| AI Toolchain Planning | Tooling & Automation | AI Systems; Strategy | Planning tool combinations for AI-assisted work with governance and usability in mind. | M3 | Public Candidate | Medium | Needs stronger validation before service readiness. |
| Repository Structure Design | Tooling & Automation | Documentation; Knowledge Architecture | Designing repository structure for documentation, governance, examples, and future work. | M4 | Public Reference Candidate | Medium | Strongly supported by framework work. |
| Client Journey Design | Human-Centered Design | Representation & Navigation; Communication | Designing the path from discovery through inquiry, engagement, delivery, and follow-up. | M3 | Public Candidate | High | Needs service-specific validation. |
| Intent-Driven Onboarding | Human-Centered Design | Representation & Navigation; Education | Designing onboarding paths around user intent rather than fixed navigation. | M4 | Public Reference Candidate | High | Strongly aligned with ecosystem architecture. |
| Usability-Oriented Documentation | Human-Centered Design | Documentation; Communication | Designing documentation around comprehension, navigation, adoption, and user needs. | M4 | Public Reference Candidate | High | Strong public and service relevance. |
| Cognitive Load Reduction | Human-Centered Design | Communication; Documentation | Reducing unnecessary mental effort in systems, documents, workflows, and interfaces. | M3 | Public Candidate | Medium | Needs clearer evidence and examples. |
| Trust-Centered System Design | Human-Centered Design | Governance; Representation & Navigation | Designing systems that demonstrate transparency, consistency, privacy, and reliability. | M3 | Public Candidate | Medium | Strong ecosystem relevance; needs maturation. |

## Cross-Category Capability Notes

Many candidate Capabilities are intentionally cross-category.

Knowledge Architecture, Governance, Documentation, Representation & Navigation, and Human-Centered Design frequently overlap. This is expected and should be represented through relationships rather than forced into single silos.

Cross-category Capabilities should be reviewed carefully to prevent duplicates. For example, Public Knowledge Repository Design, Repository Structure Design, and Information Architecture are related but not necessarily identical.

## Hardware / Local AI Infrastructure Notes

Hardware-backed local AI workstations and private AI nodes are now recognized as a potential future capability track.

These candidates are not services yet.

These candidates should remain conservative until build, deployment, handoff, support, warranty, shipping, remote access, and client IT responsibility boundaries are defined.

This track may eventually support private AI workstation, local AI node, or blAIne Node service offerings.

Hardware and infrastructure work introduces additional risk and therefore requires stronger governance before public release.

Client networking, firewall policy, enterprise identity management, physical installation, and internal security approval should remain client responsibilities unless separately scoped.

## Provisional Maturity Notes

Maturity levels in this inventory are provisional.

M5 is used sparingly for Capabilities that appear clearly structured, repeatable, evidence-supported, and service-relevant. M6 and M7 are not assigned in this initial inventory because public reference and flagship status should require additional governance review.

M2 and M3 Capabilities may still be valuable. Their lower maturity indicates that they need clearer definition, evidence, repeatability, boundaries, or service relationships before they become service-ready.

## Public/Private Notes

Public Status is provisional and does not authorize publication by itself.

Public Candidate means a Capability may be suitable for future public explanation after review.

Public Reference Candidate means a Capability appears likely to support public documentation or positioning once a formal Capability definition exists.

Public-Ready Later means the Capability may become public-facing, but needs more structure, evidence, or service context first.

Private means the Capability should remain internal for now.

## Normalization Notes

The inventory has been normalized to the approved Capability Taxonomy.

Non-taxonomy labels should not be used as categories in this inventory.

Future Capability definitions may still reference concepts such as privacy, marketing, services, operations, decision support, website experience, and engagement, but those concepts should not be used as taxonomy categories unless the taxonomy is formally updated.

## Next-Step Candidate Capabilities

The following candidates may be prioritized for fuller Capability definitions:

- Knowledge Architecture.
- Systems Architecture.
- Documentation Audit.
- Technical Documentation.
- Framework Documentation.
- Public Knowledge Repository Design.
- AI Workflow Design.
- AI Use-Case Assessment.
- Workflow Mapping.
- Decision Support.
- Intent-Driven Onboarding.
- Usability-Oriented Documentation.
- AI Workstation Architecture.
- Local AI Hardware Planning.
- AI Infrastructure Documentation.
- Hardware Handoff Documentation.
- AI Node Support Boundary Design.

These are candidates only. Prioritization should consider maturity, service relevance, evidence, public readiness, and strategic fit.

## Governance Notes

This inventory should be reviewed before any Capability is promoted to a formal definition.

Governance review should check:

- Duplicate or overlapping Capability names.
- Category fit.
- Maturity level.
- Public/private status.
- Relationship to Services, Deliverables, Research, Methodologies, and Marketing.
- Evidence or rationale.
- Boundaries and exclusions.

No Service should be created directly from this inventory without a defined Capability mapping, engagement methodology, deliverables, boundaries, and success criteria.

## Summary

This document is the first structured inventory of candidate Capability nodes for the blAIne Professional Services Framework.

It consumes the Ecosystem Knowledge Graph, Capability Framework, Capability Taxonomy, and Capability Maturity Model.

It identifies candidate Capabilities, organizes them by taxonomy category, assigns conservative provisional maturity levels, and marks provisional public/private status.

It does not define individual Capabilities in full, define Services, define pricing, create templates, or create client-facing marketing copy.
