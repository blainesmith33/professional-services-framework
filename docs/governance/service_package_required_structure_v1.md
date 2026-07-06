# Service Package Required Structure v1

## Status

Framework governance artifact.

This document defines the required structure for service packages in the Professional Services Framework.

It is an internal service-development standard.

It is not a public service listing.

It is not a pricing document.

It is not a marketing document.

It is not a proposal.

It is not a contract.

## Current Remote Checkpoint

Latest known remote main at time of structure creation:

65f6a054fd68192f0f6e30e84f723992fee36e9a

## Purpose

The purpose of this artifact is to prevent service packages from being developed inconsistently.

Every service should have a recognizable internal structure before it is treated as ready for review, private use, public presentation, or paid use.

This artifact defines:

- required service-package components
- required governance fields
- required client-facing private artifacts
- required internal review artifacts
- required boundary statements
- required stop conditions
- optional package extensions
- prohibited assumptions
- advancement requirements

## Relationship to Existing Framework Artifacts

This artifact depends on the service catalog:

docs/services/professional_services_catalog_v1.md

This artifact depends on the service maturity and activation model:

docs/governance/service_maturity_and_activation_model_v1.md

The catalog identifies services.

The maturity model defines readiness and activation states.

This artifact defines what each service package must contain.

## Authority

This artifact may define required service-package structure.

This artifact may define minimum package components.

This artifact may define missing-package conditions.

This artifact may define when a service package is incomplete.

This artifact may define package-level review requirements.

This artifact does not authorize:

- public service listing
- public marketing
- public posting
- paid use
- pilot use
- outreach
- quote sharing
- pricing
- pricing tiers
- rates
- fees
- packages for sale
- payment terms
- proposal language
- contract language
- guarantees
- claims of certification
- claims of formal audit authority
- public proof
- public samples
- public case studies
- public testimonials
- general service activation

## Core Rule

A service package is not complete because it has one good document.

A service package requires a structured set of artifacts that define the service, bound the service, intake the situation, guide the review, produce the deliverable, and govern what remains unauthorized.

## Required Service Package Components

Each service package should eventually include the following components.

### 1. Service Definition

Purpose:

Define the service clearly enough that it can be evaluated.

Required content:

- service name
- service family
- maturity state
- activation state
- primary client problem
- service objective
- target client context
- non-target client context
- service boundary
- excluded work
- prohibited claims
- current readiness
- next required artifact

Minimum maturity supported:

S1 — Candidate

### 2. Private Service Explanation

Purpose:

Explain the service privately in plain language without turning it into public marketing.

Required content:

- what the service is
- what problem it helps examine
- what the service does
- what the service does not do
- what the client may receive
- what input may be needed
- what remains unauthorized
- plain-language boundary statement

Minimum maturity supported:

S2 — Internally Structured

### 3. Intake Structure

Purpose:

Collect enough information to decide whether the service can proceed, pause, stop, or be rescoped.

Required content:

- client/project context
- current problem
- goals
- constraints
- existing materials
- risks
- expected outcome
- prior work
- authority or ownership context
- access limitations
- urgency
- boundary confirmation
- stop-condition prompts

Minimum maturity supported:

S2 — Internally Structured

### 4. Walkthrough or Review Checklist

Purpose:

Guide service execution in a repeatable way.

Required content:

- review sequence
- evidence or source materials needed
- evaluation questions
- issue categories
- risk categories
- boundary checks
- stop conditions
- output requirements
- non-authority reminders

Minimum maturity supported:

S2 — Internally Structured

### 5. Summary Deliverable Template

Purpose:

Define the primary output the client or internal reviewer would receive.

Required content:

- scope reviewed
- materials reviewed
- observations
- findings
- risks
- gaps
- recommendations
- next steps
- limitations
- what was not reviewed
- what remains uncertain
- non-guarantee statement

Minimum maturity supported:

S2 — Internally Structured

### 6. Boundary and Prohibition Statement

Purpose:

Prevent the service from implying authority it does not have.

Required content:

- what the service is not
- what claims are prohibited
- what decisions remain with the client
- what requires separate approval
- what requires a different professional
- what requires legal, medical, financial, regulatory, or technical authority outside this framework
- destructive-action prohibition, if applicable
- automation-action prohibition, if applicable

Minimum maturity supported:

S2 — Internally Structured

### 7. Readiness Review

Purpose:

Evaluate whether the service package is ready for a specific next state.

Required content:

- current maturity state
- requested next maturity state
- current activation state
- requested activation state
- existing artifacts
- missing artifacts
- blockers
- risks
- allowed next action
- prohibited next actions
- decision

Minimum maturity supported:

S3 — Private Package Draft

### 8. Approval or Hold Record

Purpose:

Record whether a service path may proceed, must pause, or is blocked.

Required content:

- decision
- reason
- scope
- allowed action
- unauthorized actions
- resume condition, if held
- reconsideration condition, if blocked
- relationship to predecessor artifacts

Minimum maturity supported:

S3 — Private Package Draft

## Optional Service Package Components

The following components may be added when useful.

### Quote Artifact Template

Purpose:

Structure a possible quote or estimate artifact.

Important limitation:

A quote artifact template does not authorize quote sharing, pricing, paid use, payment terms, proposal language, or contract language.

Those require separate approval.

### PDF Export Workflow

Purpose:

Generate controlled PDF versions of approved private artifacts.

Important limitation:

PDF creation does not make a service public-ready.

### Outreach Workflow

Purpose:

Govern how a service might be mentioned privately to one real recipient.

Important limitation:

Outreach requires separate readiness review, recipient-specific input, recipient-specific review, and explicit send authorization.

### Public Service Page Draft

Purpose:

Prepare possible public-facing language.

Important limitation:

A public service page draft does not authorize public posting.

### Pricing Model Draft

Purpose:

Explore possible pricing structures internally.

Important limitation:

A pricing model draft does not authorize actual prices, rates, fees, packages, payment terms, quote sharing, or paid use.

### Case Study or Proof Artifact

Purpose:

Structure a possible example, sample, proof point, or case study.

Important limitation:

No proof artifact may be public unless separately authorized.

## Required Naming Pattern

Service package artifacts should use descriptive lowercase snake_case filenames.

The preferred pattern is:

service_name_artifact_type_v1.md

Examples:

- documentation_system_audit_private_service_explanation_v1.md
- documentation_system_audit_private_intake_message_v1.md
- documentation_system_audit_private_walkthrough_checklist_v1.md
- documentation_system_audit_private_summary_deliverable_template_v1.md

Governance artifacts should live under:

docs/governance/

Engagement and private package artifacts should live under:

docs/engagement/

Catalog artifacts should live under:

docs/services/

Export workflows may live under:

working/

Generated exports may live under:

exports/

## Required Package Status Fields

Each service package should track:

- service name
- service family
- maturity state
- activation state
- internal readiness
- private readiness
- engagement readiness
- outreach readiness
- public readiness
- paid-use readiness
- proof readiness
- current blockers
- next required artifact
- latest governing artifact
- latest commit, when known

## Minimum Package for S2 — Internally Structured

A service may be considered S2 only when it has, at minimum:

- service definition or equivalent service explanation
- stated client problem
- stated service boundary
- stated exclusions
- intake structure or intake draft
- checklist or review workflow draft
- deliverable template or deliverable draft
- public-readiness boundary
- paid-use boundary

S2 does not authorize public use, paid use, outreach, or delivery.

## Minimum Package for S3 — Private Package Draft

A service may be considered S3 only when it has, at minimum:

- private service explanation
- private intake artifact
- private review checklist
- private summary deliverable template
- explicit boundary/prohibition statement
- package status review
- known blockers list
- next action recommendation

S3 does not authorize use with a real client unless separately reviewed.

## Minimum Package for S4 — Private Review Ready

A service may be considered S4 only when it has, at minimum:

- complete private package draft
- readiness review artifact
- defined required client/project inputs
- defined stop conditions
- defined allowed private review scope
- defined prohibited actions
- decision record allowing one specific private-use review path

S4 does not authorize general use.

## Package Completeness Rule

If any required component is missing, the service package must identify the missing component rather than assume completion.

Missing components should be recorded as blockers or next required artifacts.

## Drift Rule

If a service package begins to expand into a different service, the package must pause and either:

- narrow the service back to its approved boundary
- create a new candidate service
- record a boundary review
- mark the current path held

## Public Boundary Rule

No private service package becomes public-ready by accumulation.

Public readiness requires a dedicated public readiness review.

## Paid-Use Boundary Rule

No private service package becomes paid-use authorized by usefulness.

Paid use requires a dedicated paid-use authorization model or approval record.

## Outreach Boundary Rule

No service package authorizes outreach by default.

Outreach requires a separate governed workflow.

If no real recipient-specific target exists, outreach must be held.

## Summary

This artifact defines the required structure for service packages in the Professional Services Framework.

A complete package requires definition, intake, review method, deliverable structure, boundaries, readiness review, and decision records.

No service package becomes public-ready by default.

No service package becomes paid-use authorized by default.

No outreach is authorized by default.

No service activation occurs by implication.
